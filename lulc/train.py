"""Train a LULC classifier.

python -m lulc.train --run L1 --smoke    # 1 epoch, 500 images, all layers
python -m lulc.train --run L1            # full run
python -m lulc.train --run L1 --resume   # continue after a disconnect
"""
import argparse
import datetime
import json
import subprocess
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import torch
import torchvision
import yaml

from common.checkpoint import load_checkpoint, save_checkpoint
from common.seed import set_seed
from lulc.data import (CLASS_NAMES, IMAGENET_MEAN, IMAGENET_STD, eval_transform,
                       load_split, make_loader, train_transform)
from lulc.evaluate import ROOT, compute_metrics, log_path_for, predict, upsert_log
from lulc.model import build_lulc_model, set_backbone_frozen, set_train_mode


def git_commit():
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT,
                                       text=True, stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def train_one_epoch(model, loader, optimizer, scaler, device, frozen):
    set_train_mode(model, frozen)
    total_loss, correct, seen = 0.0, 0, 0
    for x, y in loader:
        x, y = x.to(device, non_blocking=True), y.to(device, non_blocking=True)
        optimizer.zero_grad(set_to_none=True)
        with torch.autocast(device.type, enabled=device.type == "cuda"):
            logits = model(x)
            loss = torch.nn.functional.cross_entropy(logits, y)
        if not torch.isfinite(loss):
            raise RuntimeError("Loss became NaN/inf")
        scaler.scale(loss).backward()
        scaler.step(optimizer)
        scaler.update()
        total_loss += loss.item() * len(y)
        correct += (logits.argmax(1) == y).sum().item()
        seen += len(y)
    return total_loss / seen, correct / seen


def plot_curves(history, path, title):
    h = pd.DataFrame(history)
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4))
    a.plot(h["epoch"], h["train_loss"], marker="o", label="train")
    a.plot(h["epoch"], h["val_loss"], marker="o", label="validation")
    a.set_ylabel("Cross-entropy loss")
    b.plot(h["epoch"], h["train_accuracy"], marker="o", label="train accuracy")
    b.plot(h["epoch"], h["val_macro_f1"], marker="o", label="validation macro-F1")
    for ax in (a, b):
        ax.set_xlabel("Epoch")
        ax.legend()
    fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/lulc.yaml")
    ap.add_argument("--run", required=True, help="L1 or L2")
    ap.add_argument("--model", help="override the model, e.g. efficientnet_b0 (FR-15)")
    ap.add_argument("--smoke", action="store_true", help="1 epoch on 500 images, all layers training")
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--overwrite", action="store_true", help="discard an earlier run")
    args = ap.parse_args()

    cfg = yaml.safe_load((ROOT / args.config).read_text())
    if args.run not in cfg["runs"]:
        ap.error(f"--run must be one of {list(cfg['runs'])}")
    model_name = args.model or cfg["runs"][args.run]
    epochs = 1 if args.smoke else cfg["epochs"]
    limit = cfg["smoke_images"] if args.smoke else None
    # The smoke test trains the whole network, so GPU memory problems show up now.
    freeze_epochs = 0 if args.smoke else cfg["freeze_epochs"]
    run_id = f"{args.run}_smoke" if args.smoke else args.run
    out = ROOT / "results" / run_id
    weights = ROOT / "weights" / run_id
    last_path, best_path = weights / "last.pt", weights / "best.pt"

    if last_path.exists() and not (args.resume or args.overwrite or args.smoke):
        ap.error(f"{run_id} already exists. Use --resume or --overwrite.")
    if args.resume and not last_path.exists():
        ap.error(f"Nothing to resume: {last_path} not found")

    set_seed(cfg["seed"])
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    use_amp = device.type == "cuda"
    data_root = ROOT / cfg["data_root"]
    df = load_split(ROOT / cfg["split_csv"], data_root)
    size, batch, workers, seed = (cfg["img_size"], cfg["batch_size"],
                                  cfg["num_workers"], cfg["seed"])
    train_loader = make_loader(df, data_root, "train", train_transform(size), batch,
                               workers, shuffle=True, limit=limit, seed=seed)
    val_loader = make_loader(df, data_root, "val", eval_transform(size), batch,
                             workers, limit=limit, seed=seed)

    model = build_lulc_model(model_name, len(CLASS_NAMES),
                             pretrained=cfg["pretrained"] and not args.resume).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=cfg["lr"],
                                  weight_decay=cfg["weight_decay"])
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs)
    scaler = torch.amp.GradScaler("cuda", enabled=use_amp)

    settings = {"model": model_name, "seed": seed, "img_size": size, "batch_size": batch,
                "lr": cfg["lr"], "weight_decay": cfg["weight_decay"], "epochs": epochs,
                "freeze_epochs": freeze_epochs, "patience": cfg["patience"]}
    start, best_f1, bad_epochs, history, finished = 0, -1.0, 0, [], False

    if args.resume:
        state = load_checkpoint(last_path)
        if state["settings"] != settings:
            raise SystemExit(f"Config changed since this run began: {state['settings']}")
        model.load_state_dict(state["state_dict"])
        optimizer.load_state_dict(state["optimizer"])
        scheduler.load_state_dict(state["scheduler"])
        if use_amp and state["scaler"]:
            scaler.load_state_dict(state["scaler"])
        start, best_f1 = state["epoch"] + 1, state["best_f1"]
        bad_epochs, history = state["bad_epochs"], state["history"]
        finished = state["finished"]
        print(f"Resuming at epoch {start + 1}")

    out.mkdir(parents=True, exist_ok=True)
    if not args.resume:  # a new model makes old results meaningless
        for old in [out / "metrics.json", out / "predictions.csv", best_path, last_path]:
            old.unlink(missing_ok=True)
    (out / "config.json").write_text(json.dumps(
        {**cfg, **settings, "run_id": run_id, "smoke": args.smoke,
         "torch": torch.__version__, "torchvision": torchvision.__version__,
         "device": str(device), "git_commit": git_commit()}, indent=2))
    print(f"{run_id}: {model_name} on {device}, train={len(train_loader.dataset)}, "
          f"val={len(val_loader.dataset)}")

    for epoch in range(start, epochs):
        if finished:
            break
        began = time.time()
        # Seed by epoch number so a resumed run sees the same order and augmentations.
        torch.manual_seed(seed + epoch)
        train_loader.generator.manual_seed(seed + epoch)
        frozen = epoch < freeze_epochs
        set_backbone_frozen(model, frozen)
        lr = optimizer.param_groups[0]["lr"]

        train_loss, train_acc = train_one_epoch(model, train_loader, optimizer,
                                                scaler, device, frozen)
        probs, y_true, val_loss = predict(model, val_loader, device)
        val = compute_metrics(y_true, probs.argmax(1))
        scheduler.step()

        improved = val["macro_f1"] > best_f1
        if improved:
            best_f1, bad_epochs = val["macro_f1"], 0
        elif not frozen:  # patience only counts once the whole network trains
            bad_epochs += 1
        finished = bad_epochs >= cfg["patience"] or epoch == epochs - 1

        history.append({"epoch": epoch + 1, "frozen": frozen, "lr": lr,
                        "train_loss": train_loss, "train_accuracy": train_acc,
                        "val_loss": val_loss, "val_accuracy": val["accuracy"],
                        "val_macro_f1": val["macro_f1"], "val_kappa": val["kappa"],
                        "seconds": round(time.time() - began, 1)})
        meta = {"model_name": model_name, "class_names": CLASS_NAMES,
                "mean": IMAGENET_MEAN, "std": IMAGENET_STD, "img_size": size,
                "threshold": None, "val_metrics": {**val, "loss": val_loss}}
        if improved:
            save_checkpoint(best_path, model, meta)
        save_checkpoint(last_path, model, {
            **meta, "settings": settings, "epoch": epoch, "best_f1": best_f1,
            "bad_epochs": bad_epochs, "history": history, "finished": finished,
            "optimizer": optimizer.state_dict(), "scheduler": scheduler.state_dict(),
            "scaler": scaler.state_dict()})

        pd.DataFrame(history).to_csv(out / "history.csv", index=False)
        plot_curves(history, out / "curves.png", f"{run_id} {model_name}")
        upsert_log(log_path_for(args.smoke), run_id, {
            "date": datetime.date.today().isoformat(), "model": model_name,
            "split": Path(cfg["split_csv"]).name, "image_size": size,
            "batch_size": batch, "learning_rate": cfg["lr"], "epochs": len(history),
            "best_val_score": f"{best_f1:.4f}",
            "checkpoint_path": str(best_path.relative_to(ROOT))})
        print(f"epoch {epoch + 1}/{epochs} {'(head only) ' if frozen else ''}"
              f"train_loss={train_loss:.4f} val_loss={val_loss:.4f} "
              f"val_macro_f1={val['macro_f1']:.4f} {history[-1]['seconds']}s"
              f"{' *best' if improved else ''}")

    print(f"Done. Best validation macro-F1: {best_f1:.4f}. Checkpoint: {best_path}")


if __name__ == "__main__":
    main()
