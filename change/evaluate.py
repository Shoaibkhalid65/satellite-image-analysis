"""Choose the threshold on validation; optionally evaluate the test split once.

    python -m change.evaluate --run C2           validation only: pick the threshold
    python -m change.evaluate --run C2 --test    also evaluate test with that threshold
    python -m change.evaluate --run C2 --smoke   uses validation tiles only, never test
"""
import argparse
import json
import time

import matplotlib
import numpy as np
import torch
from PIL import Image
from torch.utils.data import DataLoader

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common.checkpoint import load_checkpoint, save_checkpoint

from .data import MEAN, STD, LevirDataset, binarise_mask, normalise
from .metrics import ROOT, PixelCounter, load_config, log_experiment, scores
from .model import build_change_model

THRESHOLDS = [i / 100 for i in range(5, 96)]


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--run", required=True)
    p.add_argument("--config", default=str(ROOT / "configs" / "change.yaml"))
    p.add_argument("--test", action="store_true")
    p.add_argument("--smoke", action="store_true")
    p.add_argument("--force", action="store_true", help="re-run test to check reproducibility")
    return p.parse_args()


@torch.no_grad()
def predict(model, a, b, device):
    with torch.autocast(device.type, enabled=device.type == "cuda"):
        logits = model(a.to(device), b.to(device))
    return torch.sigmoid(logits.float())


def select_threshold(model, loader, device):
    counter = PixelCounter(THRESHOLDS, device)
    for a, b, mask, _ in loader:
        counter.update(predict(model, a, b, device), mask.to(device))
    results = counter.results()
    # highest F1; ties go to the threshold closest to 0.5
    return max(results, key=lambda r: (r["f1"], -abs(r["threshold"] - 0.5)))


def run_test(model, loader, threshold, device, mask_dir):
    """Accumulate pixel counts over the whole split and save every predicted mask."""
    mask_dir.mkdir(parents=True, exist_ok=True)
    counter = PixelCounter([threshold], device)
    per_tile = []
    for a, b, mask, indices in loader:
        prob = predict(model, a, b, device)
        counter.update(prob, mask.to(device))
        pred = (prob >= threshold).cpu().numpy()[:, 0]
        truth = mask.numpy()[:, 0] > 0.5
        for p, t, index in zip(pred, truth, indices.tolist()):
            Image.fromarray(p.astype(np.uint8) * 255).save(mask_dir / f"{index:05d}.png")
            per_tile.append({"index": index, "gt_pixels": int(t.sum())}
                            | scores(int((p & t).sum()), int((p & ~t).sum()), int((~p & t).sum())))
    return counter.results()[0], per_tile


def pick_examples(per_tile):
    """Best, typical, failure and false-alarm tiles, chosen by fixed rules (not by eye)."""
    changed = sorted((t for t in per_tile if t["gt_pixels"] >= 1000), key=lambda t: t["f1"])
    empty = sorted((t for t in per_tile if t["gt_pixels"] == 0), key=lambda t: -t["fp"])
    mid = len(changed) // 2
    picks = ([("best", t) for t in changed[::-1][:4]]
             + [("typical", t) for t in changed[mid:mid + 2]]
             + [("failure", t) for t in changed[:4]]
             + [("false alarm", t) for t in empty[:2] if t["fp"] > 0])
    seen, unique = set(), []
    for label, tile in picks:
        if tile["index"] not in seen:
            seen.add(tile["index"])
            unique.append((label, tile))
    return unique


def error_overlay(image, pred, truth):
    """Green = true positive, red = false positive, blue = false negative."""
    out = image.astype(np.float32)
    for where, colour in ((pred & truth, (0, 255, 0)), (pred & ~truth, (255, 0, 0)),
                          (~pred & truth, (0, 0, 255))):
        out[where] = 0.4 * out[where] + 0.6 * np.array(colour, dtype=np.float32)
    return out.astype(np.uint8)


def save_qualitative(dataset, per_tile, mask_dir, path):
    examples = pick_examples(per_tile)
    if not examples:
        return
    fig, axes = plt.subplots(len(examples), 4, figsize=(12, 3 * len(examples)), squeeze=False)
    for row, (label, tile) in zip(axes, examples):
        sample = dataset.hf[tile["index"]]
        before = np.array(sample["imageA"].convert("RGB"))
        after = np.array(sample["imageB"].convert("RGB"))
        truth = binarise_mask(sample["label"]).astype(bool)
        pred = np.array(Image.open(mask_dir / f"{tile['index']:05d}.png")) > 127
        panels = [before, after, truth, error_overlay(after, pred, truth)]
        titles = [f"before (tile {tile['index']})", "after", "ground truth",
                  f"{label}: F1 {tile['f1']:.2f}, FP {tile['fp']}, FN {tile['fn']}"]
        for ax, panel, title in zip(row, panels, titles):
            ax.imshow(panel, cmap="gray" if panel.ndim == 2 else None, vmin=0,
                      vmax=1 if panel.ndim == 2 else None)
            ax.set_title(title, fontsize=9)
            ax.axis("off")
    fig.suptitle("Overlay: green = TP, red = FP, blue = FN")
    fig.tight_layout(rect=(0, 0, 1, 0.99))
    fig.savefig(path, dpi=100)
    plt.close(fig)


@torch.no_grad()
def cpu_time_ms(model, repeats=10):
    """Median CPU time for one 256x256 image pair on this machine."""
    model = model.cpu().eval()
    x = normalise(Image.new("RGB", (256, 256)))[None]
    model(x, x)  # warm-up
    times = []
    for _ in range(repeats):
        start = time.perf_counter()
        model(x, x)
        times.append(time.perf_counter() - start)
    return float(np.median(times) * 1000)


def main():
    args = parse_args()
    cfg = load_config(args.config, args.run)
    name = args.run + ("-smoke" if args.smoke else "")
    out_dir = ROOT / "results" / name
    out_dir.mkdir(parents=True, exist_ok=True)
    metrics_path = out_dir / "metrics.json"
    metrics = json.loads(metrics_path.read_text()) if metrics_path.exists() else {}
    run_on_test = args.test or args.smoke
    if args.test and not args.smoke and "test" in metrics and not args.force:
        raise SystemExit(f"test already evaluated (see {metrics_path}); "
                         "use --force only to check reproducibility")

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    ckpt_path = ROOT / "weights" / f"{name}_best.pt"
    ckpt = load_checkpoint(ckpt_path)
    model = build_change_model(ckpt["model_name"], pretrained=False)
    model.load_state_dict(ckpt["state_dict"])
    model.to(device).eval()

    loader_args = dict(batch_size=cfg["batch_size"], num_workers=cfg["num_workers"])
    val_set = LevirDataset("val")
    if args.smoke:
        val_set.subset(range(32))
    best = select_threshold(model, DataLoader(val_set, **loader_args), device)
    threshold = best["threshold"]
    metrics["val"] = best
    metrics["threshold"] = threshold
    print(f"[val ] threshold {threshold:.2f}  P {best['precision']:.4f}  "
          f"R {best['recall']:.4f}  F1 {best['f1']:.4f}  IoU {best['iou']:.4f}")

    meta = {k: v for k, v in ckpt.items() if k != "state_dict"}
    meta["threshold"] = threshold
    meta["val_metrics"] = {k: best[k] for k in ("precision", "recall", "f1", "iou")}
    save_checkpoint(ckpt_path, model, meta)

    if run_on_test:
        test_set = val_set if args.smoke else LevirDataset("test")
        split_name = "val-subset (smoke)" if args.smoke else "test"
        mask_dir = out_dir / "predictions"
        result, per_tile = run_test(model, DataLoader(test_set, **loader_args),
                                    threshold, device, mask_dir)
        key = "smoke_eval" if args.smoke else "test"
        metrics[key] = result
        print(f"[{split_name}] tiles {len(per_tile)}  P {result['precision']:.4f}  "
              f"R {result['recall']:.4f}  F1 {result['f1']:.4f}  IoU {result['iou']:.4f}")
        save_qualitative(test_set, per_tile, mask_dir, out_dir / "qualitative.png")
        metrics["parameters"] = sum(p.numel() for p in model.parameters())
        metrics["checkpoint_mb"] = round(ckpt_path.stat().st_size / 1e6, 2)
        metrics["cpu_ms_per_tile"] = round(cpu_time_ms(model), 1)
        if not args.smoke:
            log_experiment({"run_id": args.run, "model": ckpt["model_name"],
                            "test_score": f"{result['f1']:.4f}"})

    metrics_path.write_text(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
