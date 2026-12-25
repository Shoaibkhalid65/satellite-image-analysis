"""Evaluate a trained LULC model.

python -m lulc.evaluate --run L1              # validation set
python -m lulc.evaluate --run L1 --split test # once, after model selection
"""
import argparse
import json
import statistics
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
import yaml
from sklearn.metrics import (accuracy_score, classification_report, cohen_kappa_score,
                             confusion_matrix, f1_score)

from common.checkpoint import load_checkpoint
from common.seed import set_seed
from lulc.data import CLASS_NAMES, eval_transform, load_split, make_loader
from lulc.model import build_lulc_model

ROOT = Path(__file__).resolve().parents[1]
LOG_COLUMNS = ["run_id", "date", "model", "split", "image_size", "batch_size",
               "learning_rate", "epochs", "best_val_score", "test_score",
               "checkpoint_path"]


def upsert_log(log_path, run_id, values: dict) -> None:
    """Keep exactly one row per run id; rows of other runs are untouched."""
    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    if log_path.exists():
        log = pd.read_csv(log_path, dtype=str, keep_default_na=False)
    else:
        log = pd.DataFrame(columns=LOG_COLUMNS)
    old = log[log["run_id"] == run_id]
    row = old.iloc[0].to_dict() if len(old) else {c: "" for c in LOG_COLUMNS}
    row.update({"run_id": run_id, **{k: str(v) for k, v in values.items()}})
    log = pd.concat([log[log["run_id"] != run_id], pd.DataFrame([row])], ignore_index=True)
    log.reindex(columns=LOG_COLUMNS).to_csv(log_path, index=False)


def log_path_for(smoke: bool) -> Path:
    return ROOT / "results" / ("smoke_experiment_log.csv" if smoke else "experiment_log.csv")


@torch.no_grad()
def predict(model, loader, device):
    """Return (probabilities, true labels, mean cross-entropy loss)."""
    model.eval()
    probs, labels, total_loss = [], [], 0.0
    for x, y in loader:
        x, y = x.to(device), y.to(device)
        with torch.autocast(device.type, enabled=device.type == "cuda"):
            logits = model(x)
        logits = logits.float()
        total_loss += torch.nn.functional.cross_entropy(logits, y, reduction="sum").item()
        probs.append(logits.softmax(1).cpu())
        labels.append(y.cpu())
    labels = torch.cat(labels).numpy()
    return torch.cat(probs).numpy(), labels, total_loss / len(labels)


def compute_metrics(y_true, y_pred) -> dict:
    ids = list(range(len(CLASS_NAMES)))
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "macro_f1": float(f1_score(y_true, y_pred, labels=ids,
                                   average="macro", zero_division=0)),
        "kappa": float(cohen_kappa_score(y_true, y_pred, labels=ids)),
    }


def plot_confusion(cm, path, title):
    share = cm / np.maximum(cm.sum(axis=1, keepdims=True), 1)
    fig, ax = plt.subplots(figsize=(9, 8))
    im = ax.imshow(share, cmap="Blues", vmin=0, vmax=1)
    ax.set_xticks(range(len(CLASS_NAMES)), CLASS_NAMES, rotation=45, ha="right")
    ax.set_yticks(range(len(CLASS_NAMES)), CLASS_NAMES)
    ax.set_xlabel("Predicted")
    ax.set_ylabel("True")
    ax.set_title(title)
    for i in range(len(CLASS_NAMES)):
        for j in range(len(CLASS_NAMES)):
            if cm[i, j]:
                ax.text(j, i, int(cm[i, j]), ha="center", va="center", fontsize=8,
                        color="white" if share[i, j] > 0.5 else "black")
    fig.colorbar(im, ax=ax, label="Share of true class")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


@torch.no_grad()
def cpu_ms_per_image(model, img_size, repeats=20):
    model = model.cpu().eval()
    x = torch.zeros(1, 3, img_size, img_size)
    model(x)  # warm-up
    times = []
    for _ in range(repeats):
        start = time.perf_counter()
        model(x)
        times.append((time.perf_counter() - start) * 1000)
    return statistics.median(times)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/lulc.yaml")
    ap.add_argument("--run", required=True, help="L1 or L2")
    ap.add_argument("--split", default="val", choices=["val", "test"])
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--force", action="store_true", help="repeat a test evaluation")
    args = ap.parse_args()
    if args.smoke and args.split == "test":
        ap.error("A smoke run must never touch the test set")

    cfg = yaml.safe_load((ROOT / args.config).read_text())
    set_seed(cfg["seed"])
    run_id = f"{args.run}_smoke" if args.smoke else args.run
    out = ROOT / "results" / run_id
    weights = ROOT / "weights" / run_id
    metrics_file = out / "metrics.json"
    metrics = json.loads(metrics_file.read_text()) if metrics_file.exists() else {}

    if args.split == "test":
        last = load_checkpoint(weights / "last.pt")
        if not last["finished"]:
            raise SystemExit("Training is not finished. Run train.py with --resume first.")
        if "test" in metrics and not args.force:
            raise SystemExit("Test set already evaluated for this run (NFR-07).")

    ckpt = load_checkpoint(weights / "best.pt")
    model = build_lulc_model(ckpt["model_name"], len(ckpt["class_names"]), pretrained=False)
    model.load_state_dict(ckpt["state_dict"])
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)

    df = load_split(ROOT / cfg["split_csv"], ROOT / cfg["data_root"])
    loader = make_loader(df, ROOT / cfg["data_root"], args.split,
                         eval_transform(ckpt["img_size"], ckpt["mean"], ckpt["std"]),
                         cfg["batch_size"], cfg["num_workers"],
                         limit=cfg["smoke_images"] if args.smoke else None, seed=cfg["seed"])
    probs, y_true, loss = predict(model, loader, device)
    y_pred = probs.argmax(1)

    ids = list(range(len(CLASS_NAMES)))
    report = classification_report(y_true, y_pred, labels=ids, target_names=CLASS_NAMES,
                                   output_dict=True, zero_division=0)
    per_class = {name: report[name] for name in CLASS_NAMES}
    cm = confusion_matrix(y_true, y_pred, labels=ids)

    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(per_class).T.to_csv(out / f"per_class_{args.split}.csv", index_label="class")
    pd.DataFrame(cm, index=CLASS_NAMES, columns=CLASS_NAMES).to_csv(
        out / f"confusion_matrix_{args.split}.csv")
    plot_confusion(cm, out / f"confusion_matrix_{args.split}.png",
                   f"{run_id} {ckpt['model_name']} ({args.split})")

    name = "predictions.csv" if args.split == "test" else "predictions_val.csv"
    pd.DataFrame({
        "path": loader.dataset.paths,          # loader is not shuffled, so order matches
        "true_label": [CLASS_NAMES[i] for i in y_true],
        "pred_label": [CLASS_NAMES[i] for i in y_pred],
        "confidence": probs.max(1),
        "correct": y_true == y_pred,
    }).to_csv(out / name, index=False)

    result = {**compute_metrics(y_true, y_pred), "loss": loss, "n_images": len(y_true),
              "per_class": per_class}
    metrics[args.split] = result
    metrics["model"] = {
        "name": ckpt["model_name"],
        "parameters": sum(p.numel() for p in model.parameters()),
        "weights_mb": sum(v.numel() * v.element_size()
                          for v in model.state_dict().values()) / 1e6,
        "cpu_ms_per_image": cpu_ms_per_image(model, ckpt["img_size"]),
    }
    metrics_file.write_text(json.dumps(metrics, indent=2))

    if args.split == "test":
        upsert_log(log_path_for(False), run_id, {"test_score": f"{result['macro_f1']:.4f}"})

    print(f"{run_id} [{args.split}] n={len(y_true)} accuracy={result['accuracy']:.4f} "
          f"macro_f1={result['macro_f1']:.4f} kappa={result['kappa']:.4f}")
    print(f"Saved to {out}")


if __name__ == "__main__":
    main()
