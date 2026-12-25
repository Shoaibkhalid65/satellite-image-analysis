"""Save and load checkpoints with the keys fixed in the interface contract."""
import os
from pathlib import Path

import numpy as np
import torch

REQUIRED_KEYS = ("model_name", "class_names", "mean", "std",
                 "img_size", "threshold", "val_metrics")


def _to_plain(value):
    """Turn NumPy/Path objects into plain Python so torch can load them safely."""
    if isinstance(value, dict):
        return {k: _to_plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return type(value)(_to_plain(v) for v in value)
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, Path):
        return str(value)
    return value


def save_checkpoint(path, model, meta: dict) -> None:
    missing = [k for k in REQUIRED_KEYS if k not in meta]
    if missing:
        raise KeyError(f"Checkpoint meta is missing: {missing}")
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = _to_plain(dict(meta))
    payload["state_dict"] = model.state_dict()
    # Write to a temporary file first: a disconnect cannot leave a half-written file.
    tmp = path.with_name(path.name + ".tmp")
    torch.save(payload, tmp)
    os.replace(tmp, path)


def load_checkpoint(path) -> dict:
    # weights_only=True refuses to run arbitrary code hidden in a file.
    return torch.load(Path(path), map_location="cpu", weights_only=True)
