"""Model loading, validation and CPU inference. No Streamlit imports."""
import io
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
import torch
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:  # makes lulc/, change/, common/ importable from anywhere
    sys.path.insert(0, str(ROOT))

from change.model import build_change_model  # noqa: E402
from common.checkpoint import load_checkpoint  # noqa: E402
from lulc.data import eval_transform  # noqa: E402  (the exact training-time transform)
from lulc.model import build_lulc_model  # noqa: E402

LULC_WEIGHTS = ROOT / "weights" / "L2_best.pt"
CHANGE_WEIGHTS = ROOT / "weights" / "C3_best.pt"
MAX_BYTES = 10 * 1024 * 1024
MAX_SIDE = 2048


def load_image(data: bytes) -> Image.Image:
    """Validate an uploaded file and return an upright RGB image."""
    if len(data) > MAX_BYTES:
        raise ValueError("The file is larger than 10 MB. Upload a smaller file.")
    try:
        image = Image.open(io.BytesIO(data))  # reads the header only
        if image.format not in ("JPEG", "PNG"):
            raise ValueError("Wrong file type. Upload a JPG or PNG image.")
        if max(image.size) > MAX_SIDE:  # checked before decoding, to protect memory
            raise ValueError(f"The image is {image.width}x{image.height}. "
                             f"The maximum is {MAX_SIDE}x{MAX_SIDE}.")
        image.load()
    except (OSError, SyntaxError, Image.DecompressionBombError) as error:
        raise ValueError("The file could not be read as an image.") from error
    if image.mode.startswith(("I", "F")):
        raise ValueError("16-bit images are not supported. Save it as 8-bit RGB.")
    return to_rgb(image)


def to_rgb(image: Image.Image) -> Image.Image:
    """Apply EXIF orientation; place any transparency on black; return RGB."""
    image = ImageOps.exif_transpose(image)
    if image.mode in ("RGBA", "LA") or "transparency" in image.info:
        rgba = image.convert("RGBA")
        image = Image.alpha_composite(Image.new("RGBA", rgba.size, (0, 0, 0, 255)), rgba)
    return image.convert("RGB")


def _load(path: Path, builder, **kwargs):
    ckpt = load_checkpoint(path)
    model = builder(ckpt["model_name"], pretrained=False, **kwargs)
    model.load_state_dict(ckpt.pop("state_dict"))  # strict: any mismatch raises
    return model.eval(), ckpt


@lru_cache(maxsize=1)
def load_lulc():
    classes = len(load_checkpoint(LULC_WEIGHTS)["class_names"])
    return _load(LULC_WEIGHTS, build_lulc_model, num_classes=classes)


@lru_cache(maxsize=1)
def load_change():
    return _load(CHANGE_WEIGHTS, build_change_model)


@torch.inference_mode()
def predict_lulc(image: Image.Image) -> list[tuple[str, float]]:
    model, meta = load_lulc()
    transform = eval_transform(meta["img_size"], meta["mean"], meta["std"])
    probs = model(transform(to_rgb(image))[None]).softmax(1)[0]
    top = probs.topk(3)
    return [(meta["class_names"][i], p) for p, i in zip(top.values.tolist(), top.indices.tolist())]


def _normalise(image: np.ndarray, mean, std) -> torch.Tensor:
    """Same arithmetic as change.data.normalise (not imported: it needs `datasets`)."""
    x = image.astype(np.float32) / 255.0
    x = (x - np.array(mean, np.float32)) / np.array(std, np.float32)
    return torch.from_numpy(x).permute(2, 0, 1)


@torch.inference_mode()
def predict_change(before: Image.Image, after: Image.Image, threshold: float | None = None):
    """Return (probability map, 0/1 mask, changed percent) at the input size."""
    before, after = to_rgb(before), to_rgb(after)
    if before.size != after.size:
        raise ValueError(f"Image sizes differ: before is {before.width}x{before.height}, "
                         f"after is {after.width}x{after.height}.")
    model, meta = load_change()
    threshold = meta["threshold"] if threshold is None else threshold
    size = meta["img_size"]
    width, height = before.size
    pad = ((0, -height % size), (0, -width % size), (0, 0))  # edge padding, bottom/right
    a, b = (np.pad(np.asarray(i), pad, mode="edge") for i in (before, after))
    prob = np.zeros(a.shape[:2], np.float32)
    for y in range(0, a.shape[0], size):  # non-overlapping tiles, one at a time
        for x in range(0, a.shape[1], size):
            ta, tb = (_normalise(i[y:y + size, x:x + size], meta["mean"], meta["std"])[None]
                      for i in (a, b))
            prob[y:y + size, x:x + size] = torch.sigmoid(model(ta, tb))[0, 0].numpy()
    prob = prob[:height, :width]
    mask = (prob >= threshold).astype(np.uint8)  # >= matches change/evaluate.py
    return prob, mask, float(mask.mean() * 100)
