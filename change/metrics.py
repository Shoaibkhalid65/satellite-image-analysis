"""Pixel-count metrics, config loading and the experiment log."""
import csv
from pathlib import Path

import torch
import yaml

ROOT = Path(__file__).resolve().parents[1]
LOG_COLUMNS = ["run_id", "date", "model", "split", "image_size", "batch_size",
               "learning_rate", "epochs", "best_val_score", "test_score", "checkpoint_path"]


def load_config(path, run_id: str) -> dict:
    """Shared settings from the yaml plus the settings of one run."""
    raw = yaml.safe_load(Path(path).read_text())
    if run_id not in raw["runs"]:
        raise SystemExit(f"run {run_id!r} is not in {path}; choose from {list(raw['runs'])}")
    cfg = {k: v for k, v in raw.items() if k != "runs"}
    cfg.update(raw["runs"][run_id])
    cfg["run_id"] = run_id
    return cfg


class PixelCounter:
    """Adds up TP/FP/FN pixel counts over many batches, for several thresholds at once."""

    def __init__(self, thresholds, device="cpu"):
        self.thresholds = [float(t) for t in thresholds]
        self.edges = torch.tensor(self.thresholds, dtype=torch.float32, device=device)
        size = len(self.thresholds) + 1
        self.pos = torch.zeros(size, dtype=torch.int64, device=device)
        self.neg = torch.zeros(size, dtype=torch.int64, device=device)

    def update(self, prob, target):
        # bins[i] = number of thresholds <= prob[i], so prob >= thresholds[k] <=> bins > k
        bins = torch.bucketize(prob.float().flatten(), self.edges, right=True)
        changed = target.flatten() > 0.5
        self.pos += torch.bincount(bins[changed], minlength=len(self.pos))
        self.neg += torch.bincount(bins[~changed], minlength=len(self.neg))

    def results(self) -> list:
        """One metrics dict per threshold."""
        total_pos = int(self.pos.sum())
        out = []
        for k, threshold in enumerate(self.thresholds):
            tp = int(self.pos[k + 1:].sum())
            fp = int(self.neg[k + 1:].sum())
            out.append(scores(tp, fp, total_pos - tp) | {"threshold": threshold})
        return out


def scores(tp: int, fp: int, fn: int) -> dict:
    """Precision, recall, F1 and IoU of the changed class (0 when undefined)."""
    div = lambda a, b: a / b if b else 0.0
    return {"precision": div(tp, tp + fp), "recall": div(tp, tp + fn),
            "f1": div(2 * tp, 2 * tp + fp + fn), "iou": div(tp, tp + fp + fn),
            "tp": tp, "fp": fp, "fn": fn}


def log_experiment(row: dict, path: Path = ROOT / "results" / "experiment_log.csv"):
    """Insert or update the row with this run_id; other rows are left alone."""
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    if path.exists():
        with path.open(newline="") as f:
            rows = list(csv.DictReader(f))
    old = next((r for r in rows if r["run_id"] == row["run_id"]), None)
    if old is None:
        rows.append(row)
    else:
        old.update(row)
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=LOG_COLUMNS, restval="", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
