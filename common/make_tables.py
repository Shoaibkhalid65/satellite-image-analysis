"""Build the model comparison table and normalise dates in the experiment log.

python -m common.make_tables
"""
import json
import shutil
from datetime import datetime
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
NA = "n/a"
# Day-first formats cover what spreadsheet programs wrote into this log.
DATE_FORMATS = ("%Y-%m-%d", "%d-%m-%y", "%d-%m-%Y", "%d/%m/%y", "%d/%m/%Y")
COLUMNS = ["run", "task", "model", "loss_or_fusion", "parameters_M", "checkpoint_MB",
           "cpu_ms", "cpu_input", "best_val_score", "val_metric", "threshold",
           "test_accuracy", "test_macro_f1", "test_kappa",
           "test_precision", "test_recall", "test_f1", "test_iou"]


def num(value, digits=4, scale=1.0):
    return NA if value is None else f"{value / scale:.{digits}f}"


def table_row(run_dir: Path) -> dict:
    metrics = json.loads((run_dir / "metrics.json").read_text())
    config = json.loads((run_dir / "config.json").read_text())
    val, test = metrics.get("val", {}), metrics.get("test", {})
    row = {c: NA for c in COLUMNS}
    row["run"] = run_dir.name

    if "macro_f1" in val:  # classification runs
        info = metrics.get("model", {})
        row.update({
            "task": "LULC classification",
            "model": info.get("name", config.get("model", NA)),
            # The LULC config has no loss key; lulc/train.py uses cross-entropy.
            "loss_or_fusion": "cross-entropy",
            "parameters_M": num(info.get("parameters"), 2, 1e6),
            "checkpoint_MB": num(info.get("weights_mb"), 2),
            "cpu_ms": num(info.get("cpu_ms_per_image"), 1),
            "cpu_input": f"1 image {config.get('img_size', '?')}px",
            "best_val_score": num(val.get("macro_f1")),
            "val_metric": "macro-F1",
            "test_accuracy": num(test.get("accuracy")),
            "test_macro_f1": num(test.get("macro_f1")),
            "test_kappa": num(test.get("kappa"))})
    elif "iou" in val:  # change detection runs
        fusion = {"early_fusion": "early fusion",
                  "siamese_diff": "Siamese difference"}.get(config.get("model"), NA)
        row.update({
            "task": "Change detection",
            "model": config.get("model", NA),
            "loss_or_fusion": f"{fusion} + {config.get('loss', NA)}",
            "parameters_M": num(metrics.get("parameters"), 2, 1e6),
            "checkpoint_MB": num(metrics.get("checkpoint_mb"), 2),
            "cpu_ms": num(metrics.get("cpu_ms_per_tile"), 1),
            "cpu_input": f"1 tile pair {config.get('img_size', '?')}px",
            "best_val_score": num(val.get("f1")),
            "val_metric": "F1 (changed class)",
            "threshold": num(metrics.get("threshold"), 2),
            "test_precision": num(test.get("precision")),
            "test_recall": num(test.get("recall")),
            "test_f1": num(test.get("f1")),
            "test_iou": num(test.get("iou"))})
    else:
        raise ValueError(f"{run_dir.name}: unrecognised metrics.json keys")
    return row


NOTES = [
    "best_val_score: LULC = validation macro-F1; change = validation F1 at the chosen threshold.",
    "checkpoint_MB: LULC = size of the model weights; change = size of the saved file.",
    "cpu_ms: inputs differ between tasks, so do not compare times across tasks.",
]


def write_table():
    rows = []
    for run_dir in sorted(p for p in RESULTS.iterdir() if p.is_dir()):
        if run_dir.name.endswith("_smoke"):
            continue
        if not all((run_dir / f).exists() for f in ("metrics.json", "config.json")):
            print(f"Skipped {run_dir.name}: metrics.json or config.json missing")
            continue
        rows.append(table_row(run_dir))
    table = pd.DataFrame(rows, columns=COLUMNS)
    table.to_csv(RESULTS / "comparison_table.csv", index=False)

    lines = ["| " + " | ".join(COLUMNS) + " |", "|" + "---|" * len(COLUMNS)]
    lines += ["| " + " | ".join(str(v) for v in r) + " |" for r in table.values]
    lines += [""] + [f"- {n}" for n in NOTES]
    (RESULTS / "comparison_table.md").write_text("\n".join(lines) + "\n")
    print(table.to_string(index=False))


def normalise_date(text: str) -> str:
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text.strip(), fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    print(f"WARNING: date '{text}' not recognised; left unchanged")
    return text


def fix_log():
    log_file = RESULTS / "experiment_log.csv"
    backup = RESULTS / "experiment_log_backup.csv"
    if not backup.exists():  # never replace the original backup on a second run
        shutil.copy2(log_file, backup)
    log = pd.read_csv(log_file, dtype=str, keep_default_na=False)
    log["date"] = log["date"].map(normalise_date)
    log.to_csv(log_file, index=False)
    print("\n" + log[["run_id", "date"]].to_string(index=False))


if __name__ == "__main__":
    write_table()
    fix_log()
