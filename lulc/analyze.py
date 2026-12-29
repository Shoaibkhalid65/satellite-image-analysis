"""Report figures and tables for a trained LULC model (test split, reporting only).

python -m lulc.analyze --run L2 --ckpt weights/L2_best.pt
"""
import argparse
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
import yaml
from PIL import Image
from sklearn.metrics import classification_report, confusion_matrix

from common.checkpoint import load_checkpoint
from common.seed import set_seed
from lulc.data import CLASS_NAMES, eval_transform, load_split, make_loader
from lulc.evaluate import ROOT, compute_metrics, predict
from lulc.model import build_lulc_model

DPI = 200
# Values from the recorded test evaluation of the final model.
EXPECTED = {"L2": {"accuracy": 0.98988, "macro_f1": 0.98953, "kappa": 0.98873}}


def wilson_interval(correct, n, z=1.959964):
    """95% confidence interval for a proportion; behaves well close to 100%."""
    p = correct / n
    denom = 1 + z**2 / n
    centre = (p + z**2 / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / denom
    return centre - half, centre + half


def plot_matrix(cm, path, title, normalised):
    share = cm / np.maximum(cm.sum(axis=1, keepdims=True), 1)
    values = share if normalised else cm
    fig, ax = plt.subplots(figsize=(10, 8.5))
    im = ax.imshow(values, cmap="Blues", vmin=0, vmax=1 if normalised else None)
    ax.set_xticks(range(len(CLASS_NAMES)), CLASS_NAMES, rotation=45, ha="right")
    ax.set_yticks(range(len(CLASS_NAMES)), CLASS_NAMES)
    ax.set_xlabel("Predicted class")
    ax.set_ylabel("True class")
    ax.set_title(title)
    for i in range(len(CLASS_NAMES)):
        for j in range(len(CLASS_NAMES)):
            if cm[i, j]:
                text = f"{share[i, j]:.3f}" if normalised else str(cm[i, j])
                ax.text(j, i, text, ha="center", va="center", fontsize=8,
                        color="white" if share[i, j] > 0.5 else "black")
    fig.colorbar(im, ax=ax, label="Share of true class" if normalised else "Images")
    fig.tight_layout()
    fig.savefig(path, dpi=DPI)
    plt.close(fig)


def plot_f1(per_class, path, title):
    ordered = per_class.sort_values("f1", ascending=False)
    fig, ax = plt.subplots(figsize=(11, 5.5))
    bars = ax.bar(ordered.index, ordered["f1"], color="#2b6ca3")
    ax.bar_label(bars, fmt="%.4f", padding=3, fontsize=8)
    ax.set_ylim(0, 1.06)
    ax.set_ylabel("F1 score")
    ax.set_xlabel("Class")
    ax.set_title(title)
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    fig.tight_layout()
    fig.savefig(path, dpi=DPI)
    plt.close(fig)


def image_grid(rows, data_root, ncols, path, title):
    """rows: DataFrame with path, true_class, predicted_class, confidence."""
    if rows.empty:
        print(f"No images for {path.name}; skipped")
        return
    nrows = math.ceil(len(rows) / ncols)
    fig, axes = plt.subplots(nrows, ncols, figsize=(3.1 * ncols, 3.3 * nrows), squeeze=False)
    for ax in axes.flat:
        ax.axis("off")
    for ax, row in zip(axes.flat, rows.itertuples()):
        with Image.open(data_root / row.path) as img:
            # "nearest" shows the real 64x64 pixels without smoothing.
            ax.imshow(img.convert("RGB"), interpolation="nearest")
        ax.set_title(f"{row.true_class} ->\n{row.predicted_class} ({row.confidence:.3f})",
                     fontsize=9)
    fig.suptitle(title)
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    fig.savefig(path, dpi=DPI)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default="L2")
    ap.add_argument("--ckpt", default="weights/L2_best.pt")
    ap.add_argument("--config", default="configs/lulc.yaml")
    args = ap.parse_args()

    cfg = yaml.safe_load((ROOT / args.config).read_text())
    set_seed(cfg["seed"])
    ckpt = load_checkpoint(ROOT / args.ckpt)
    if ckpt["model_name"] != cfg["runs"][args.run]:
        raise SystemExit(f"Checkpoint is {ckpt['model_name']}, not the model of {args.run}")

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = build_lulc_model(ckpt["model_name"], len(ckpt["class_names"]), pretrained=False)
    model.load_state_dict(ckpt["state_dict"])
    model.to(device)

    data_root = ROOT / cfg["data_root"]
    df = load_split(ROOT / cfg["split_csv"], data_root)
    loader = make_loader(df, data_root, "test",
                         eval_transform(ckpt["img_size"], ckpt["mean"], ckpt["std"]),
                         cfg["batch_size"], cfg["num_workers"], seed=cfg["seed"])
    probs, y_true, _ = predict(model, loader, device)
    y_pred = probs.argmax(1)

    figures = ROOT / "results" / args.run / "figures"
    tables = ROOT / "results" / args.run / "tables"
    figures.mkdir(parents=True, exist_ok=True)
    tables.mkdir(parents=True, exist_ok=True)
    label = f"{args.run} {ckpt['model_name']}, EuroSAT test set (n={len(y_true)})"
    ids = list(range(len(CLASS_NAMES)))

    cm = confusion_matrix(y_true, y_pred, labels=ids)
    plot_matrix(cm, figures / "confusion_matrix_counts.png",
                f"Confusion matrix (counts)\n{label}", normalised=False)
    plot_matrix(cm, figures / "confusion_matrix_normalized.png",
                f"Confusion matrix (normalised by true class)\n{label}", normalised=True)

    report = classification_report(y_true, y_pred, labels=ids, target_names=CLASS_NAMES,
                                   output_dict=True, zero_division=0)
    per_class = pd.DataFrame({n: report[n] for n in CLASS_NAMES}).T
    per_class = per_class.rename(columns={"f1-score": "f1"})
    per_class["support"] = per_class["support"].astype(int)
    per_class.to_csv(tables / "per_class_metrics.csv", index_label="class")
    plot_f1(per_class, figures / "per_class_f1.png", f"Per-class F1\n{label}")

    preds = pd.DataFrame({
        "path": loader.dataset.paths,  # loader is not shuffled, so order matches
        "true_class": [CLASS_NAMES[i] for i in y_true],
        "predicted_class": [CLASS_NAMES[i] for i in y_pred],
        "confidence": probs.max(1)})
    wrong = preds[preds["true_class"] != preds["predicted_class"]].sort_values(
        ["confidence", "path"], ascending=[False, True])
    wrong.to_csv(tables / "misclassified_test.csv", index=False)

    pairs = (wrong.groupby(["true_class", "predicted_class"]).size().reset_index(name="count")
             .sort_values(["count", "true_class", "predicted_class"],
                          ascending=[False, True, True]).head(10))
    pairs.to_csv(tables / "top_confused_pairs.csv", index=False)

    image_grid(wrong.head(24), data_root, 6, figures / "most_confused_examples.png",
               f"Most confident mistakes: true -> predicted (confidence)\n{label}")
    right = preds[preds["true_class"] == preds["predicted_class"]]
    sample = pd.concat([right[right["true_class"] == n].sample(
        min(2, (right["true_class"] == n).sum()), random_state=42) for n in CLASS_NAMES])
    image_grid(sample, data_root, 4, figures / "correct_examples.png",
               f"Random correct predictions, 2 per class (seed 42)\n{label}")

    metrics = compute_metrics(y_true, y_pred)
    correct = int((y_true == y_pred).sum())
    low, high = wilson_interval(correct, len(y_true))
    summary = {"run": args.run, "model": ckpt["model_name"], "n_images": len(y_true),
               **metrics, "errors": len(y_true) - correct,
               "accuracy_95ci_wilson": [low, high]}
    (tables / "summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))

    expected = EXPECTED.get(args.run, {})
    bad = [f"{k}: got {metrics[k]:.5f}, recorded {v:.5f}"
           for k, v in expected.items() if round(metrics[k], 4) != round(v, 4)]
    if bad:
        print("\n*** WARNING: results differ from the recorded test evaluation ***")
        print("\n".join(bad))
    elif expected:
        print("Cross-check passed: matches the recorded values to 4 decimals.")


if __name__ == "__main__":
    main()
