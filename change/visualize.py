"""Figures and error analysis for a trained change detection model. No training.

    python -m change.visualize --run C3 --ckpt weights/C3_best.pt \
        --ckpt-c1 weights/C1_best.pt --ckpt-c2 weights/C2_best.pt

The threshold is read from each checkpoint (chosen earlier on validation). The test split
is only reported on; the threshold curve uses the validation split only.

Writes to results/<run>/figures (PNG, 200 dpi) and results/<run>/tables (CSV).

SCENE SELECTION RULE (fixed before looking at any picture)
  Eligible tiles have at least 500 ground-truth changed pixels. They are sorted by
  (tile F1, tile index).
    best        : 4 highest F1 (ties: lower tile index first)
    median      : the 4 tiles at the centre of the sorted list
    worst       : 4 lowest F1 (ties: lower tile index first)
    false_alarm : 2 tiles with zero ground-truth change and the most predicted pixels
"""
import argparse
import csv
from pathlib import Path

import matplotlib
import numpy as np
import torch
from torch.utils.data import DataLoader

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from common.checkpoint import load_checkpoint

from .data import LevirDataset, binarise_mask
from .evaluate import THRESHOLDS, error_overlay, predict
from .metrics import ROOT, PixelCounter, load_config, scores
from .model import build_change_model

DPI = 200
MIN_GT_PIXELS = 500
# Pooled test result of C3, as reported by change.evaluate.
EXPECTED_C3 = {"precision": 0.90500, "recall": 0.88998, "f1": 0.89742, "iou": 0.81393,
               "tp": 6085135, "fp": 638806, "fn": 752269}
# (label, smallest, largest) ground-truth changed pixels in one tile
SIZE_BUCKETS = [("1-500", 1, 500), ("501-2000", 501, 2000),
                ("2001-10000", 2001, 10000), ("over 10000", 10001, 256 * 256)]
ERROR_LEGEND = [Patch(color=(0, 1, 0), label="true positive"),
                Patch(color=(1, 0, 0), label="false positive"),
                Patch(color=(0, 0, 1), label="false negative")]


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--run", default="C3")
    p.add_argument("--ckpt", required=True, help="checkpoint of --run")
    p.add_argument("--ckpt-c1", default=str(ROOT / "weights" / "C1_best.pt"))
    p.add_argument("--ckpt-c2", default=str(ROOT / "weights" / "C2_best.pt"))
    p.add_argument("--config", default=str(ROOT / "configs" / "change.yaml"))
    return p.parse_args()


def load_model(path, device):
    ckpt = load_checkpoint(path)
    model = build_change_model(ckpt["model_name"], pretrained=False)
    model.load_state_dict(ckpt["state_dict"])
    return model.to(device).eval(), float(ckpt["threshold"])


def write_csv(path, rows):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def save(fig, path):
    fig.savefig(path, dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    print("  wrote", path.relative_to(ROOT))


# ---------------------------------------------------------------- inference

def run_test_split(model, threshold, loader, device):
    """Predicted and true masks for the whole split, in tile order."""
    preds, truths, indices = [], [], []
    edge = torch.tensor(threshold, dtype=torch.float32, device=device)
    for a, b, mask, index in loader:
        preds.append((predict(model, a, b, device) >= edge).cpu().numpy()[:, 0])
        truths.append(mask.numpy()[:, 0] > 0.5)
        indices.extend(index.tolist())
    return np.concatenate(preds), np.concatenate(truths), indices


def per_tile_stats(preds, truths, indices):
    rows = []
    for pred, truth, index in zip(preds, truths, indices):
        tp = int((pred & truth).sum())
        fp = int((pred & ~truth).sum())
        fn = int((~pred & truth).sum())
        rows.append({"index": index, "gt_pixels": tp + fn, "pred_pixels": tp + fp,
                     "tp": tp, "fp": fp, "fn": fn, "f1": scores(tp, fp, fn)["f1"]})
    return rows


# ---------------------------------------------------------------- verification

def verify(tiles, run, path):
    total = scores(*(sum(t[k] for t in tiles) for k in ("tp", "fp", "fn")))
    write_csv(path, [{"split": "test", "tiles": len(tiles), **total}])
    print(f"[test] tiles {len(tiles)}  P {total['precision']:.5f}  R {total['recall']:.5f}  "
          f"F1 {total['f1']:.5f}  IoU {total['iou']:.5f}  "
          f"tp {total['tp']} fp {total['fp']} fn {total['fn']}")
    if run != "C3":
        return
    wrong = {k: (v, total[k]) for k, v in EXPECTED_C3.items()
             if (total[k] != v if isinstance(v, int) else abs(total[k] - v) > 5e-6)}
    if wrong:
        print("\n" + "!" * 70)
        print("WARNING: recomputed test metrics DIFFER from the reported values")
        for key, (expected, got) in wrong.items():
            print(f"  {key}: expected {expected}, got {got}")
        print("Check the checkpoint, the GPU type (T4) and the library versions.")
        print("!" * 70 + "\n")
    else:
        print("[verify] all seven values match the reported C3 test result")


# ---------------------------------------------------------------- scenes

def select_scenes(tiles):
    eligible = sorted((t for t in tiles if t["gt_pixels"] >= MIN_GT_PIXELS),
                      key=lambda t: (t["f1"], t["index"]))
    if len(eligible) < 12:
        raise RuntimeError(f"only {len(eligible)} eligible tiles; need 12")
    best = sorted(eligible, key=lambda t: (-t["f1"], t["index"]))[:4]
    mid = len(eligible) // 2
    empty = sorted((t for t in tiles if t["gt_pixels"] == 0 and t["pred_pixels"] > 0),
                   key=lambda t: (-t["pred_pixels"], t["index"]))
    zero = sum(t["f1"] == 0 for t in eligible)
    print(f"[scenes] {len(eligible)} eligible tiles, {zero} of them with F1 = 0")
    return {"best": best, "median": eligible[mid - 2:mid + 2],
            "worst": eligible[:4], "false_alarm": empty[:2]}


def images_of(dataset, index):
    sample = dataset.hf[index]
    return (np.array(sample["imageA"].convert("RGB")),
            np.array(sample["imageB"].convert("RGB")),
            binarise_mask(sample["label"]).astype(bool))


def draw_scene_row(axes, dataset, tile, category, pred):
    before, after, truth = images_of(dataset, tile["index"])
    note = (f"{tile['pred_pixels']} predicted px" if category == "false_alarm"
            else f"F1 {tile['f1']:.3f}")
    panels = [(before, f"before (tile {tile['index']})"), (after, "after"),
              (truth, "ground truth"), (pred, "prediction"),
              (error_overlay(after, pred, truth), f"{category.replace('_', ' ')}: {note}")]
    for ax, (image, title) in zip(axes, panels):
        if image.dtype == bool:
            ax.imshow(image, cmap="gray", vmin=0, vmax=1, interpolation="nearest")
        else:
            ax.imshow(image)
        ax.set_title(title, fontsize=10)
        ax.set_xticks([])
        ax.set_yticks([])


def scene_figure(rows, dataset, preds, position, path):
    fig, axes = plt.subplots(len(rows), 5, figsize=(15, 3.1 * len(rows) + 0.5),
                             squeeze=False, layout="constrained")
    for ax_row, (category, tile) in zip(axes, rows):
        draw_scene_row(ax_row, dataset, tile, category, preds[position[tile["index"]]])
    fig.legend(handles=ERROR_LEGEND, loc="outside lower center", ncols=3,
               title="Error map (drawn on the after image)")
    save(fig, path)


def make_scenes(scenes, dataset, preds, position, fig_dir, table_dir):
    for old in fig_dir.glob("scene_*.png"):
        old.unlink()
    table, number = [], 0
    for category, tiles in scenes.items():
        for tile in tiles:
            number += 1
            scene_figure([(category, tile)], dataset, preds, position,
                         fig_dir / f"scene_{number:02d}_{category}.png")
            table.append({"scene": number, "category": category, "tile_index": tile["index"],
                          "gt_pixels": tile["gt_pixels"], "pred_pixels": tile["pred_pixels"],
                          "tile_f1": round(tile["f1"], 4)})
    write_csv(table_dir / "scenes.csv", table)
    # Overview: 2 of each. For the median group these are the two central tiles.
    overview = ([("best", t) for t in scenes["best"][:2]]
                + [("median", t) for t in scenes["median"][1:3]]
                + [("worst", t) for t in scenes["worst"][:2]]
                + [("false_alarm", t) for t in scenes["false_alarm"]])
    scene_figure(overview, dataset, preds, position, fig_dir / "scenes_overview.png")


# ---------------------------------------------------------------- model comparison

def comparison_figure(models, median_tiles, dataset, device, path):
    """models: {run name: (model, threshold)}. Same four tiles for every model."""
    names = list(models)
    fig, axes = plt.subplots(len(median_tiles), 3 + len(names), squeeze=False,
                             figsize=(3 * (3 + len(names)), 3.1 * len(median_tiles)),
                             layout="constrained")
    for row, tile in zip(axes, median_tiles):
        a, b, _, _ = dataset[dataset.indices.index(tile["index"])]
        before, after, truth = images_of(dataset, tile["index"])
        panels = [(before, f"before (tile {tile['index']})"), (after, "after"),
                  (truth, "ground truth")]
        for name in names:
            model, threshold = models[name]
            pred = (predict(model, a[None], b[None], device) >= torch.tensor(
                threshold, dtype=torch.float32, device=device))[0, 0].cpu().numpy()
            f1 = scores(int((pred & truth).sum()), int((pred & ~truth).sum()),
                        int((~pred & truth).sum()))["f1"]
            panels.append((pred, f"{name} (t={threshold:.2f}): F1 {f1:.3f}"))
        for ax, (image, title) in zip(row, panels):
            if image.dtype == bool:
                ax.imshow(image, cmap="gray", vmin=0, vmax=1, interpolation="nearest")
            else:
                ax.imshow(image)
            ax.set_title(title, fontsize=10)
            ax.set_xticks([])
            ax.set_yticks([])
    fig.suptitle("Predicted masks on 4 median tiles (median by C3 F1); "
                 "white = change, black = no change")
    save(fig, path)


# ---------------------------------------------------------------- curves

def training_curves(path):
    labels = {"C1": "C1: early fusion, focal", "C2": "C2: Siamese, focal",
              "C3": "C3: Siamese, BCE + Dice"}
    histories = {}
    for run in labels:
        file = ROOT / "results" / run / "history.csv"
        if not file.exists():
            print(f"  {run}: no history.csv, left out of training_curves.png")
            continue
        with file.open(newline="") as f:
            histories[run] = list(csv.DictReader(f))
    if not histories:
        return
    fig, axes = plt.subplots(len(histories), 2, figsize=(11, 3.2 * len(histories)),
                             squeeze=False, layout="constrained")
    for (left, right), (run, rows) in zip(axes, histories.items()):
        epoch = [int(r["epoch"]) for r in rows]
        f1 = [float(r["val_f1"]) for r in rows]
        top = int(np.argmax(f1))
        left.plot(epoch, [float(r["train_loss"]) for r in rows], label="training loss")
        left.plot(epoch, [float(r["val_loss"]) for r in rows], label="validation loss")
        right.plot(epoch, f1, color="tab:green", label="validation F1 (threshold 0.5)")
        right.plot(epoch[top], f1[top], "ko", label=f"best: {f1[top]:.4f}, epoch {epoch[top]}")
        for ax, ylabel in ((left, "loss"), (right, "F1")):
            ax.axvline(epoch[top], color="grey", linestyle=":")
            ax.set(title=labels[run], xlabel="epoch", ylabel=ylabel, xlim=(0, 51))
            ax.grid(alpha=0.3)
        right.set_ylim(0.6, 0.95)
        left.legend()
        right.legend(loc="lower right")
    fig.suptitle("Training curves (loss scales differ between focal and BCE + Dice)")
    save(fig, path)


def threshold_curve(model, chosen, loader, device, fig_path, table_path):
    """VALIDATION split only."""
    counter = PixelCounter(THRESHOLDS, device)
    for a, b, mask, _ in loader:
        counter.update(predict(model, a, b, device), mask.to(device))
    results = counter.results()
    write_csv(table_path, [{k: r[k] for k in ("threshold", "precision", "recall", "f1", "iou")}
                           for r in results])
    at = min(results, key=lambda r: abs(r["threshold"] - chosen))
    top = max(results, key=lambda r: r["f1"])
    print(f"[val ] F1 at chosen {chosen:.2f}: {at['f1']:.6f}; "
          f"highest F1 {top['f1']:.6f} at {top['threshold']:.2f}")
    fig, ax = plt.subplots(figsize=(8, 5), layout="constrained")
    x = [r["threshold"] for r in results]
    for key, label in (("precision", "precision"), ("recall", "recall"), ("f1", "F1")):
        ax.plot(x, [r[key] for r in results], label=label)
    ax.axvline(chosen, color="black", linestyle="--",
               label=f"chosen threshold {chosen:.2f} (F1 {at['f1']:.4f})")
    ax.set(xlabel="probability threshold", ylabel="score",
           title="Validation split: metrics of the change class against threshold")
    ax.grid(alpha=0.3)
    ax.legend(loc="lower center")
    save(fig, fig_path)


# ---------------------------------------------------------------- error analysis

def error_tables(tiles, fig_dir, table_dir):
    empty = [t for t in tiles if t["gt_pixels"] == 0]
    rows = []
    for minimum in (1, 100):
        count = sum(t["pred_pixels"] >= minimum for t in empty)
        rows.append({"min_predicted_pixels": minimum, "tiles_without_change": len(empty),
                     "tiles_flagged": count,
                     "false_alarm_rate": round(count / len(empty), 4) if empty else 0.0})
    write_csv(table_dir / "false_alarm_rate.csv", rows)

    rows = []
    for label, low, high in SIZE_BUCKETS:
        group = [t for t in tiles if low <= t["gt_pixels"] <= high]
        tp = sum(t["tp"] for t in group)
        gt = sum(t["gt_pixels"] for t in group)
        rows.append({"gt_pixels_per_tile": label, "tiles": len(group), "gt_pixels": gt,
                     "tp_pixels": tp, "pooled_recall": round(tp / gt, 4) if gt else ""})
    write_csv(table_dir / "recall_by_change_size.csv", rows)

    values = [t["f1"] for t in tiles if t["gt_pixels"] > 0]
    write_csv(table_dir / "tile_stats.csv", tiles)
    fig, ax = plt.subplots(figsize=(8, 5), layout="constrained")
    ax.hist(values, bins=np.linspace(0, 1, 21), edgecolor="black",
            label=f"{len(values)} test tiles that contain change")
    ax.axvline(float(np.median(values)), color="red", linestyle="--",
               label=f"median tile F1 = {np.median(values):.3f}")
    ax.set(xlabel="tile-level F1", ylabel="number of tiles",
           title="Distribution of tile-level F1 (test split)")
    ax.legend()
    save(fig, fig_dir / "tile_f1_histogram.png")


def main():
    args = parse_args()
    cfg = load_config(args.config, args.run)
    fig_dir = ROOT / "results" / args.run / "figures"
    table_dir = ROOT / "results" / args.run / "tables"
    fig_dir.mkdir(parents=True, exist_ok=True)
    table_dir.mkdir(parents=True, exist_ok=True)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    if device.type == "cpu":
        print("WARNING: no GPU. Very slow, and pixel counts may differ from the T4 run.")

    model, threshold = load_model(args.ckpt, device)
    print(f"{args.run}: {args.ckpt}, threshold from checkpoint = {threshold}")
    if args.run == "C3" and abs(threshold - 0.39) > 1e-9:
        print("WARNING: expected threshold 0.39; is this the right checkpoint?")

    loader_args = dict(batch_size=cfg["batch_size"], num_workers=cfg["num_workers"])
    test_set = LevirDataset("test")
    preds, truths, indices = run_test_split(
        model, threshold, DataLoader(test_set, **loader_args), device)
    tiles = per_tile_stats(preds, truths, indices)
    position = {index: i for i, index in enumerate(indices)}

    verify(tiles, args.run, table_dir / "test_verification.csv")
    error_tables(tiles, fig_dir, table_dir)
    scenes = select_scenes(tiles)
    make_scenes(scenes, test_set, preds, position, fig_dir, table_dir)

    models = {}
    for name, path in (("C1", args.ckpt_c1), ("C2", args.ckpt_c2)):
        if name == args.run:
            continue
        if Path(path).is_file():
            models[name] = load_model(path, device)
            print(f"{name}: {path}, threshold {models[name][1]}")
        else:
            print(f"{name}: checkpoint not found ({path}), skipped")
    models[args.run] = (model, threshold)
    if len(models) > 1:
        models = dict(sorted(models.items()))
        comparison_figure(models, scenes["median"], test_set, device,
                          fig_dir / "comparison_C1_C2_C3.png")
    else:
        print("only one checkpoint: comparison figure skipped")

    training_curves(fig_dir / "training_curves.png")
    threshold_curve(model, threshold, DataLoader(LevirDataset("val"), **loader_args), device,
                    fig_dir / "threshold_curve_val.png",
                    table_dir / "threshold_curve_val.csv")
    print("done")


if __name__ == "__main__":
    main()
