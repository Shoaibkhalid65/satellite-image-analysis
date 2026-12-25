"""Train one change detection run.

    python -m change.train --run C2              full run (resumes if a checkpoint exists)
    python -m change.train --run C2 --smoke      1 epoch on a few tiles
    python -m change.train --run C2 --overfit8   memorise 8 tiles (pipeline check)
"""
import argparse
import csv
import datetime
import json
import time

import datasets
import matplotlib
import segmentation_models_pytorch as smp
import torch
from torch.utils.data import DataLoader

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common.checkpoint import save_checkpoint
from common.seed import set_seed

from .data import MEAN, STD, LevirDataset
from .losses import build_loss
from .metrics import ROOT, PixelCounter, load_config, log_experiment
from .model import build_change_model

HISTORY_COLUMNS = ["epoch", "train_loss", "val_loss", "val_precision", "val_recall",
                   "val_f1", "val_iou", "seconds"]


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--run", required=True, help="C1, C2 or C3")
    p.add_argument("--config", default=str(ROOT / "configs" / "change.yaml"))
    p.add_argument("--batch-size", type=int)
    p.add_argument("--smoke", action="store_true")
    p.add_argument("--overfit8", action="store_true")
    p.add_argument("--fresh", action="store_true", help="ignore an existing last checkpoint")
    return p.parse_args()


def build_datasets(cfg, args):
    if args.overfit8:
        train = LevirDataset("train", augment=False)
        train.subset(train.tiles_with_change(8))
        return train, train  # same tiles on purpose
    train = LevirDataset("train", augment=True)
    val = LevirDataset("val")
    if args.smoke:
        train.subset(range(64))
        val.subset(range(32))
    return train, val


@torch.no_grad()
def validate(model, loader, loss_fn, device):
    model.eval()
    counter = PixelCounter([0.5], device)
    total, seen = 0.0, 0
    for a, b, mask, _ in loader:
        a, b, mask = a.to(device), b.to(device), mask.to(device)
        with torch.autocast(device.type, enabled=device.type == "cuda"):
            logits = model(a, b)
        total += loss_fn(logits, mask).item() * len(a)
        seen += len(a)
        counter.update(torch.sigmoid(logits.float()), mask)
    return total / seen, counter.results()[0]


def plot_history(history, path):
    epochs = [h["epoch"] for h in history]
    fig, (left, right) = plt.subplots(1, 2, figsize=(10, 4))
    left.plot(epochs, [h["train_loss"] for h in history], label="train")
    left.plot(epochs, [h["val_loss"] for h in history], label="validation")
    left.set(xlabel="epoch", ylabel="loss")
    left.legend()
    right.plot(epochs, [h["val_f1"] for h in history], label="F1")
    right.plot(epochs, [h["val_iou"] for h in history], label="IoU")
    right.set(xlabel="epoch", ylabel="validation score @0.5", ylim=(0, 1))
    right.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def main():
    args = parse_args()
    if args.smoke and args.overfit8:
        raise SystemExit("use --smoke or --overfit8, not both")
    cfg = load_config(args.config, args.run)
    if args.batch_size:
        cfg["batch_size"] = args.batch_size
    debug = args.smoke or args.overfit8
    name = args.run + ("-smoke" if args.smoke else "-overfit8" if args.overfit8 else "")
    if args.smoke:
        cfg.update(max_epochs=1, batch_size=min(cfg["batch_size"], 8))
    if args.overfit8:
        cfg.update(max_epochs=200, batch_size=8, patience=10**6)

    set_seed(cfg["seed"])
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    if device.type == "cpu" and not debug:
        raise SystemExit("no GPU found: turn on the T4 accelerator (or use --smoke)")

    out_dir = ROOT / "results" / name
    out_dir.mkdir(parents=True, exist_ok=True)
    (ROOT / "weights").mkdir(exist_ok=True)
    best_path = ROOT / "weights" / f"{name}_best.pt"
    last_path = ROOT / "weights" / f"{name}_last.pt"

    train_set, val_set = build_datasets(cfg, args)
    order = torch.Generator()  # reseeded every epoch, so a resumed run repeats the same order
    loader_args = dict(batch_size=cfg["batch_size"], num_workers=cfg["num_workers"],
                       pin_memory=device.type == "cuda")
    train_loader = DataLoader(train_set, shuffle=True, generator=order,
                              drop_last=len(train_set) > cfg["batch_size"], **loader_args)
    val_loader = DataLoader(val_set, **loader_args)

    model = build_change_model(cfg["model"], cfg["pretrained"]).to(device)
    loss_fn = build_loss(cfg["loss"], cfg["focal_gamma"], cfg["focal_alpha"])
    optimizer = torch.optim.AdamW(model.parameters(), lr=cfg["learning_rate"],
                                  weight_decay=cfg["weight_decay"])
    scaler = torch.amp.GradScaler("cuda", enabled=device.type == "cuda")

    start, best_f1, bad_epochs, history = 1, -1.0, 0, []
    if last_path.exists() and not args.fresh and not debug:
        state = torch.load(last_path, map_location=device, weights_only=False)
        for key in ("model", "loss", "batch_size", "learning_rate"):
            assert state["cfg"][key] == cfg[key], f"cannot resume: '{key}' changed (use --fresh)"
        model.load_state_dict(state["model"])
        optimizer.load_state_dict(state["optimizer"])
        scaler.load_state_dict(state["scaler"])
        start, best_f1 = state["epoch"] + 1, state["best_f1"]
        bad_epochs, history = state["bad_epochs"], state["history"]
        print(f"[resume] from epoch {start}, best val F1 {best_f1:.4f}")

    versions = {"torch": torch.__version__, "segmentation_models_pytorch": smp.__version__,
                "datasets": datasets.__version__}
    (out_dir / "config.json").write_text(json.dumps(cfg | {"versions": versions}, indent=2))

    for epoch in range(start, cfg["max_epochs"] + 1):
        if bad_epochs >= cfg["patience"]:
            break
        began = time.time()
        order.manual_seed(cfg["seed"] + epoch)
        model.train()
        total, seen = 0.0, 0
        for a, b, mask, _ in train_loader:
            a, b, mask = a.to(device), b.to(device), mask.to(device)
            optimizer.zero_grad(set_to_none=True)
            with torch.autocast(device.type, enabled=device.type == "cuda"):
                logits = model(a, b)
            loss = loss_fn(logits, mask)
            assert torch.isfinite(loss), "loss is NaN or infinite"
            scaler.scale(loss).backward()
            scaler.step(optimizer)
            scaler.update()
            total += loss.item() * len(a)
            seen += len(a)

        val_loss, m = validate(model, val_loader, loss_fn, device)
        row = {"epoch": epoch, "train_loss": total / seen, "val_loss": val_loss,
               "val_precision": m["precision"], "val_recall": m["recall"],
               "val_f1": m["f1"], "val_iou": m["iou"], "seconds": round(time.time() - began, 1)}
        history.append(row)
        print(f"epoch {epoch:3d}  train {row['train_loss']:.4f}  val {val_loss:.4f}  "
              f"P {m['precision']:.3f}  R {m['recall']:.3f}  F1 {m['f1']:.4f}  "
              f"IoU {m['iou']:.4f}  {row['seconds']}s", flush=True)

        if m["f1"] > best_f1:
            best_f1, bad_epochs = m["f1"], 0
            save_checkpoint(best_path, model, {
                "model_name": cfg["model"], "class_names": ["no_change", "change"],
                "mean": MEAN, "std": STD, "img_size": cfg["img_size"], "threshold": 0.5,
                "val_metrics": {k: m[k] for k in ("precision", "recall", "f1", "iou")}})
        else:
            bad_epochs += 1

        tmp = last_path.with_suffix(".tmp")  # write then rename: never a half-written file
        torch.save({"cfg": cfg, "epoch": epoch, "model": model.state_dict(),
                    "optimizer": optimizer.state_dict(), "scaler": scaler.state_dict(),
                    "best_f1": best_f1, "bad_epochs": bad_epochs, "history": history}, tmp)
        tmp.replace(last_path)
        with (out_dir / "history.csv").open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=HISTORY_COLUMNS)
            writer.writeheader()
            writer.writerows(history)

    plot_history(history, out_dir / "curves.png")
    print(f"best val F1 @0.5: {best_f1:.4f}  ->  {best_path}")

    if args.overfit8:
        final = history[-1]["val_f1"]
        verdict = "PASS" if best_f1 > 0.9 else "FAIL: check masks, alignment and the model"
        print(f"[overfit8] best F1 {best_f1:.4f}, final F1 {final:.4f}  ->  {verdict}")
    if not debug:
        log_experiment({
            "run_id": args.run, "date": datetime.date.today().isoformat(),
            "model": cfg["model"], "split": f"levir_official_train{len(train_set)}",
            "image_size": cfg["img_size"], "batch_size": cfg["batch_size"],
            "learning_rate": cfg["learning_rate"], "epochs": len(history),
            "best_val_score": f"{best_f1:.4f}", "test_score": "",
            "checkpoint_path": str(best_path.relative_to(ROOT))})


if __name__ == "__main__":
    main()
