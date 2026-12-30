# GIT LOG (latest 60 commits)

2026-12-30 add example visuals
2026-12-30 change: add C3 figures and error analysis tables
2026-12-30 change: add visualisation and error analysis
2026-12-30 add the main streamlit app code
2026-12-30 Update .gitignore to manage weights exceptions
2026-12-30 Add L2 analysis figures, Grad-CAM and comparison table
2026-12-30 Add LULC analysis, Grad-CAM and comparison table
2026-12-29 Add L2 and C3 best model weights
2026-12-29 Update .gitignore to include specific weight files
2026-12-28 change: add validation and test results
2026-12-28 Add LULC validation and test results
2026-12-26 Add change pipline
2026-12-26 Add common and LULC pipeline
2026-12-26 Exclude 5 train tiles duplicated in test
2026-12-23 Add fixed EuroSAT split (seed 42)
2026-12-22 Add project skeleton and planning documents
2026-12-22 Initial commit


# FILE TREE

.gitignore  (4.9 KB)
.pytest_cache/.gitignore  (0.0 KB)
.pytest_cache/CACHEDIR.TAG  (0.2 KB)
.pytest_cache/README.md  (0.3 KB)
.pytest_cache/v/cache/nodeids  (0.6 KB)
app/__init__.py  (0.0 KB)
app/examples/.gitkeep  (0.0 KB)
app/examples/eurosat_AnnualCrop.png  (6.2 KB)
app/examples/eurosat_Forest.png  (6.2 KB)
app/examples/eurosat_Industrial.png  (9.3 KB)
app/examples/eurosat_SeaLake.png  (3.9 KB)
app/examples/levir_1_after.png  (134.4 KB)
app/examples/levir_1_before.png  (165.5 KB)
app/examples/levir_2_after.png  (120.9 KB)
app/examples/levir_2_before.png  (134.0 KB)
app/examples/levir_3_after.png  (108.2 KB)
app/examples/levir_3_before.png  (150.4 KB)
app/fallback_cells.py  (1.1 KB)
app/inference.py  (4.6 KB)
app/make_examples.py  (1.4 KB)
app/requirements.txt  (0.2 KB)
app/streamlit_app.py  (5.6 KB)
app/tests/test_inference.py  (1.8 KB)
change/__init__.py  (0.0 KB)
change/data.py  (5.1 KB)
change/evaluate.py  (8.2 KB)
change/losses.py  (1.5 KB)
change/metrics.py  (3.0 KB)
change/model.py  (2.1 KB)
change/train.py  (8.9 KB)
change/visualize.py  (16.9 KB)
common/__init__.py  (0.0 KB)
common/checkpoint.py  (1.5 KB)
common/make_tables.py  (4.9 KB)
common/seed.py  (0.5 KB)
configs/change.yaml  (0.4 KB)
configs/lulc.yaml  (0.3 KB)
docs/FYP_Plan_FINAL.md  (10.5 KB)
docs/FYP_SRS_FINAL.md  (12.6 KB)
lulc/__init__.py  (0.0 KB)
lulc/analyze.py  (7.9 KB)
lulc/data.py  (3.9 KB)
lulc/evaluate.py  (7.8 KB)
lulc/gradcam.py  (4.7 KB)
lulc/model.py  (1.6 KB)
lulc/train.py  (9.5 KB)
make_digest.py  (1.2 KB)
notebooks/.gitkeep  (0.0 KB)
README.md  (0.0 KB)
report/.gitkeep  (0.0 KB)
requirements.txt  (0.0 KB)
results/.gitkeep  (0.0 KB)
results/C1/config.json  (0.4 KB)
results/C1/curves.png  (80.5 KB)
results/C1/history.csv  (6.3 KB)
results/C1/metrics.json  (0.5 KB)
results/C1/qualitative.png  (3797.7 KB)
results/C2/config.json  (0.4 KB)
results/C2/curves.png  (65.7 KB)
results/C2/history.csv  (3.3 KB)
results/C2/metrics.json  (0.5 KB)
results/C2/qualitative.png  (3660.8 KB)
results/C3/config.json  (0.4 KB)
results/C3/curves.png  (67.6 KB)
results/C3/figures/comparison_C1_C2_C3.png  (4333.9 KB)
results/C3/figures/scene_01_best.png  (1017.6 KB)
results/C3/figures/scene_02_best.png  (871.9 KB)
results/C3/figures/scene_03_best.png  (841.6 KB)
results/C3/figures/scene_04_best.png  (973.7 KB)
results/C3/figures/scene_05_median.png  (1234.3 KB)
results/C3/figures/scene_06_median.png  (1062.7 KB)
results/C3/figures/scene_07_median.png  (1227.7 KB)
results/C3/figures/scene_08_median.png  (1280.5 KB)
results/C3/figures/scene_09_worst.png  (1103.7 KB)
results/C3/figures/scene_10_worst.png  (917.4 KB)
results/C3/figures/scene_11_worst.png  (983.3 KB)
results/C3/figures/scene_12_worst.png  (927.9 KB)
results/C3/figures/scene_13_false_alarm.png  (1299.9 KB)
results/C3/figures/scene_14_false_alarm.png  (983.1 KB)
results/C3/figures/scenes_overview.png  (8393.4 KB)
results/C3/figures/threshold_curve_val.png  (116.6 KB)
results/C3/figures/tile_f1_histogram.png  (56.4 KB)
results/C3/figures/training_curves.png  (374.2 KB)
results/C3/history.csv  (4.8 KB)
results/C3/metrics.json  (0.5 KB)
results/C3/qualitative.png  (3940.2 KB)
results/C3/tables/false_alarm_rate.csv  (0.1 KB)
results/C3/tables/recall_by_change_size.csv  (0.2 KB)
results/C3/tables/scenes.csv  (0.4 KB)
results/C3/tables/test_verification.csv  (0.2 KB)
results/C3/tables/threshold_curve_val.csv  (7.3 KB)
results/C3/tables/tile_stats.csv  (63.0 KB)
results/comparison_table.csv  (0.9 KB)
results/comparison_table.md  (1.5 KB)
results/experiment_log.csv  (0.6 KB)
results/experiment_log_backup.csv  (0.6 KB)
results/L1/config.json  (0.5 KB)
results/L1/confusion_matrix_test.csv  (0.4 KB)
results/L1/confusion_matrix_test.png  (104.5 KB)
results/L1/confusion_matrix_val.csv  (0.4 KB)
results/L1/confusion_matrix_val.png  (102.8 KB)
results/L1/curves.png  (75.1 KB)
results/L1/history.csv  (3.0 KB)
results/L1/metrics.json  (3.8 KB)
results/L1/per_class_test.csv  (0.7 KB)
results/L1/per_class_val.csv  (0.7 KB)
results/L1/predictions.csv  (316.1 KB)
results/L1/predictions_val.csv  (316.3 KB)
results/L2/config.json  (0.6 KB)
results/L2/confusion_matrix_test.csv  (0.4 KB)
results/L2/confusion_matrix_test.png  (105.5 KB)
results/L2/confusion_matrix_val.csv  (0.4 KB)
results/L2/confusion_matrix_val.png  (105.2 KB)
results/L2/curves.png  (79.6 KB)
results/L2/figures/confusion_matrix_counts.png  (173.8 KB)
results/L2/figures/confusion_matrix_normalized.png  (204.2 KB)
results/L2/figures/correct_examples.png  (414.6 KB)
results/L2/figures/gradcam.png  (4252.8 KB)
results/L2/figures/most_confused_examples.png  (520.9 KB)
results/L2/figures/per_class_f1.png  (110.6 KB)
results/L2/history.csv  (3.0 KB)
results/L2/metrics.json  (3.8 KB)
results/L2/per_class_test.csv  (0.7 KB)
results/L2/per_class_val.csv  (0.7 KB)
results/L2/predictions.csv  (316.3 KB)
results/L2/predictions_val.csv  (316.4 KB)
results/L2/tables/gradcam_samples.csv  (1.1 KB)
results/L2/tables/misclassified_test.csv  (3.3 KB)
results/L2/tables/per_class_metrics.csv  (0.6 KB)
results/L2/tables/summary.json  (0.3 KB)
results/L2/tables/top_confused_pairs.csv  (0.3 KB)
splits/.gitkeep  (0.0 KB)
splits/eurosat_split.csv  (1335.7 KB)
splits/levir_train_exclude.json  (0.4 KB)
weights/.gitkeep  (0.0 KB)
weights/C3_best.pt  (56080.7 KB)
weights/L2_best.pt  (42385.1 KB)

# FILE CONTENTS



===== .pytest_cache/README.md =====
# pytest cache directory #

This directory contains data from the pytest's cache plugin,
which provides the `--lf` and `--ff` options, as well as the `cache` fixture.

**Do not** commit this to version control.

See [the docs](https://docs.pytest.org/en/stable/how-to/cache.html) for more information.



===== app/__init__.py =====



===== app/fallback_cells.py =====
# %% Cell 1: run from the repo root (VS Code cells, or paste into a notebook)
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path.cwd() / "app"))
import inference

examples, out = Path("app/examples"), Path("results/demo")
out.mkdir(parents=True, exist_ok=True)

# %% Cell 2: land cover
for path in sorted(examples.glob("eurosat_*.png")):
    image = Image.open(path)
    print(path.name, inference.predict_lulc(image))
    image.resize((224, 224)).save(out / path.name)

# %% Cell 3: change detection
for path in sorted(examples.glob("levir_*_before.png")):
    before = Image.open(path).convert("RGB")
    after = Image.open(str(path).replace("_before", "_after")).convert("RGB")
    _, mask, percent = inference.predict_change(before, after)
    overlay = np.array(after)
    overlay[mask == 1] = overlay[mask == 1] * 0.5 + np.array([255, 0, 0]) * 0.5
    panel = np.hstack([np.array(before), np.array(after), overlay])
    Image.fromarray(panel).save(out / path.name.replace("before", "result"))
    print(path.name, f"{percent:.2f}% changed")



===== app/inference.py =====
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



===== app/make_examples.py =====
"""Pick fixed-seed examples from the TEST splits. Run once: python app/make_examples.py"""
import argparse
import random
from pathlib import Path

from datasets import load_dataset
from PIL import Image

import inference  # noqa: F401  (adds the repo root to sys.path)
from change.data import DATASET_ID, binarise_mask
from lulc.data import load_split

parser = argparse.ArgumentParser()
parser.add_argument("--data-root", default="data")
args = parser.parse_args()
out = Path(__file__).parent / "examples"
rng = random.Random(42)

df = load_split(inference.ROOT / "splits" / "eurosat_split.csv", args.data_root)
test = df[df["split"] == "test"]
for label in rng.sample(sorted(test["target"].unique().tolist()), 4):
    path = rng.choice(test[test["target"] == label]["path"].tolist())
    name = Path(path).parent.name
    Image.open(Path(args.data_root) / path).convert("RGB").save(out / f"eurosat_{name}.png")

levir = load_dataset(DATASET_ID, split="test")
order = list(range(len(levir)))
rng.shuffle(order)
saved = 0
for i in order:
    row = levir[i]
    if binarise_mask(row["label"]).mean() < 0.05:  # need visible change in a demo
        continue
    saved += 1
    row["imageA"].convert("RGB").save(out / f"levir_{saved}_before.png")
    row["imageB"].convert("RGB").save(out / f"levir_{saved}_after.png")
    if saved == 3:
        break
print("Saved:", sorted(p.name for p in out.glob("*.png")))



===== app/requirements.txt =====
--extra-index-url https://download.pytorch.org/whl/cpu
torch==2.11.0+cpu
torchvision==0.26.0+cpu
segmentation-models-pytorch==0.5.0
timm==1.0.32
streamlit==1.69.0
matplotlib
pandas
numpy
pillow



===== app/streamlit_app.py =====
import time
from pathlib import Path

import matplotlib
import numpy as np
import streamlit as st
from matplotlib.figure import Figure
from PIL import Image

import inference

EXAMPLES = Path(__file__).parent / "examples"
st.set_page_config(page_title="Satellite image analysis", layout="wide")


@st.cache_resource(show_spinner="Loading model...")
def lulc_model():
    return inference.load_lulc()


@st.cache_resource(show_spinner="Loading model...")
def change_model():
    return inference.load_change()


def use_example(tab, paths):
    st.session_state[f"ex_{tab}"] = paths
    st.session_state[f"n_{tab}"] = st.session_state.get(f"n_{tab}", 0) + 1  # clears uploads


def sources(tab, labels, examples):
    """Show uploaders and example buttons; return one file source per label, or None."""
    n = st.session_state.get(f"n_{tab}", 0)
    columns = st.columns(len(labels))
    files = [c.file_uploader(label, type=["jpg", "jpeg", "png"], key=f"{tab}{label}{n}")
             for c, label in zip(columns, labels)]
    if examples:
        for c, (name, paths) in zip(st.columns(len(examples)), examples.items()):
            c.button(name, key=f"{tab}{name}", on_click=use_example, args=(tab, paths))
    if any(files):
        st.session_state.pop(f"ex_{tab}", None)
        if not all(files):
            st.info("Upload both images to continue.")
            return None
        return [f.getvalue() for f in files]
    paths = st.session_state.get(f"ex_{tab}")
    return [p.read_bytes() for p in paths] if paths else None


st.title("Satellite image analysis")
lulc_tab, change_tab, about_tab = st.tabs(["Land cover", "Building change", "About"])

with lulc_tab:
    st.caption("The model was trained on 64×64 Sentinel-2 patches. The whole image is "
               "resized, so a square crop works best.")
    examples = {p.stem.split("_", 1)[-1]: [p] for p in sorted(EXAMPLES.glob("eurosat_*.png"))}
    data = sources("lulc", ["Image"], examples)
    if data:
        try:
            image = inference.load_image(data[0])
            lulc_model()
            start = time.perf_counter()
            with st.spinner("Classifying..."):
                top = inference.predict_lulc(image)
            seconds = time.perf_counter() - start
        except ValueError as error:
            st.error(str(error))
        else:
            left, right = st.columns(2)
            left.image(image, width="stretch")
            fig = Figure(figsize=(5, 2.5), layout="tight")
            ax = fig.subplots()
            ax.barh([n for n, _ in top][::-1], [p for _, p in top][::-1])
            ax.set(xlim=(0, 1), xlabel="Probability")
            right.pyplot(fig)
            right.write(f"**{top[0][0]}**: {top[0][1]:.1%} ({seconds:.2f} s)")
            if top[0][1] < 0.6:
                right.warning("Low confidence (below 60%). Treat this result with caution.")

with change_tab:
    st.caption("Both images must show the same place, aligned, at the same size.")
    pairs = {}
    for i, before in enumerate(sorted(EXAMPLES.glob("levir_*_before.png")), 1):
        pairs[f"Example pair {i}"] = [before, Path(str(before).replace("_before", "_after"))]
    data = sources("change", ["Before", "After"], pairs)
    if data:
        try:
            before, after = (inference.load_image(d) for d in data)
            default = float(change_model()[1]["threshold"])
            with st.expander("Advanced"):
                threshold = st.slider("Decision threshold", 0.05, 0.95, default, 0.01,
                                      help=f"{default} was selected on validation data.")
            start = time.perf_counter()
            with st.spinner("Detecting changes..."):
                prob, mask, percent = inference.predict_change(before, after, threshold)
            seconds = time.perf_counter() - start
        except ValueError as error:
            st.error(str(error))
        else:
            heat = (matplotlib.colormaps["inferno"](prob)[..., :3] * 255).astype(np.uint8)
            overlay = np.array(after)
            overlay[mask == 1] = (overlay[mask == 1] * 0.5 + np.array([255, 0, 0]) * 0.5)
            st.metric("Changed area", f"{percent:.2f}%")
            st.caption(f"Processed in {seconds:.2f} s")
            shown = [("Before", before), ("After", after),
                     ("Change probability (0 dark, 1 bright)", Image.fromarray(heat)),
                     ("Predicted change in red", Image.fromarray(overlay))]
            for i in (0, 2):
                for c, (caption, img) in zip(st.columns(2), shown[i:i + 2]):
                    c.image(img, caption=caption, width="stretch")

with about_tab:
    st.markdown("""
**Land cover: EfficientNet-B3, EuroSAT RGB test split.** Accuracy 98.99%, macro-F1 0.9895.

**Building change: Siamese U-Net (ResNet-18), LEVIR-CD test split.**
Precision 0.905, recall 0.890, F1 0.897, IoU 0.814.

**Datasets**
- Helber, P., Bischke, B., Dengel, A., & Borth, D. (2019). EuroSAT: A novel dataset and deep
  learning benchmark for land use and land cover classification. *IEEE JSTARS*, 12(7),
  2217–2226.
- Chen, H., & Shi, Z. (2020). A spatial-temporal attention-based method and a new dataset for
  remote sensing image change detection. *Remote Sensing*, 12(10), 1662.

**Licence note:** LEVIR-CD is for academic use only. Follow each dataset’s licence.
""")

with st.expander("Limitations"):
    st.markdown("""
- Land cover was trained on European Sentinel-2 RGB patches.
- Change detection was trained on 0.5 m RGB aerial images of buildings in Texas.
- No accuracy is claimed for other regions, sensors or resolutions.
- Change detection covers buildings only and needs aligned images.
- This is a research demonstration, not for operational decisions.
""")



===== app/tests/test_inference.py =====
import io
import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import inference  # noqa: E402


def noise(width, height, seed=0):
    rng = np.random.default_rng(seed)
    return Image.fromarray(rng.integers(0, 256, (height, width, 3), dtype=np.uint8))


def test_lulc_top3():
    top = inference.predict_lulc(noise(64, 64))
    assert len(top) == 3 and top[0][1] >= top[1][1] >= top[2][1]
    assert sum(p for _, p in top) <= 1 + 1e-5


def test_lulc_all_probabilities_sum_to_one():
    model, meta = inference.load_lulc()
    x = inference.eval_transform(meta["img_size"])(noise(64, 64))[None]
    with inference.torch.inference_mode():
        assert model(x).softmax(1).sum().item() == pytest.approx(1, abs=1e-5)


@pytest.mark.parametrize("size", [(100, 80), (256, 256), (300, 520)])
def test_change_shapes_and_mask(size):
    prob, mask, percent = inference.predict_change(noise(*size), noise(*size, seed=1))
    assert prob.shape == mask.shape == (size[1], size[0])
    assert mask.dtype == np.uint8 and set(np.unique(mask)) <= {0, 1}
    assert 0 <= percent <= 100


def test_threshold_comes_from_checkpoint():
    assert inference.load_change()[1]["threshold"] == pytest.approx(0.39)


def test_size_mismatch():
    with pytest.raises(ValueError, match="sizes differ"):
        inference.predict_change(noise(64, 64), noise(65, 64))


@pytest.mark.parametrize("fmt,size", [("GIF", (10, 10)), ("PNG", (2049, 10))])
def test_bad_uploads(fmt, size):
    buffer = io.BytesIO()
    noise(*size).save(buffer, fmt)
    with pytest.raises(ValueError):
        inference.load_image(buffer.getvalue())


def test_unreadable():
    with pytest.raises(ValueError):
        inference.load_image(b"not an image")



===== change/__init__.py =====



===== change/data.py =====
"""LEVIR-CD 256x256 tiles (Hugging Face: ericyu/LEVIRCD_Cropped256).

Official train/val/test splits are used as they are. Only the train tiles listed in
splits/levir_train_exclude.json (duplicates of test tiles) are removed.
"""
import hashlib
import io
import json
from pathlib import Path

import numpy as np
import torch
from datasets import Image as HFImage
from datasets import load_dataset
from PIL import Image
from torch.utils.data import Dataset

DATASET_ID = "ericyu/LEVIRCD_Cropped256"
EXCLUDE_FILE = Path(__file__).resolve().parents[1] / "splits" / "levir_train_exclude.json"
EXPECTED_SIZES = {"train": 7120, "val": 1024, "test": 2048}
MEAN = [0.485, 0.456, 0.406]  # ImageNet
STD = [0.229, 0.224, 0.225]
MASK_THRESHOLD = 127  # raw masks contain 0, 156, 254, 255


def binarise_mask(label: Image.Image) -> np.ndarray:
    """PIL mask -> uint8 array of 0/1."""
    return (np.asarray(label.convert("L")) > MASK_THRESHOLD).astype(np.uint8)


def normalise(image: Image.Image) -> torch.Tensor:
    """PIL image -> normalised float tensor (3, H, W)."""
    array = np.array(image.convert("RGB"), dtype=np.float32) / 255.0
    array = (array - np.array(MEAN, dtype=np.float32)) / np.array(STD, dtype=np.float32)
    return torch.from_numpy(array).permute(2, 0, 1)


def random_flip_rotate(*tensors: torch.Tensor) -> list:
    """Apply ONE random flip/90-degree rotation to every tensor (A, B and mask)."""
    hflip, vflip = (torch.rand(2) < 0.5).tolist()
    k = int(torch.randint(0, 4, (1,)))
    dims = ([-1] if hflip else []) + ([-2] if vflip else [])
    out = []
    for t in tensors:
        if dims:
            t = torch.flip(t, dims)
        out.append(torch.rot90(t, k, dims=(-2, -1)).contiguous())
    return out


def excluded_indices(train_split, exclude_file: Path = EXCLUDE_FILE) -> set:
    """Return the train indices to drop, after checking each one against its md5.

    The json does not record what was hashed, so two exact definitions are accepted:
    the stored file bytes of imageA, or its decoded RGB pixels. All five tiles must
    match under the same definition.
    """
    spec = json.loads(Path(exclude_file).read_text())
    indices, expected = spec["indices"], spec["md5_imageA"]
    assert len(indices) == len(expected), "exclude file: indices and md5 lists differ in length"

    raw = train_split.cast_column("imageA", HFImage(decode=False))
    found = {"file_bytes": [], "rgb_pixels": []}
    for index in indices:
        cell = raw[index]["imageA"]
        data = cell["bytes"] if cell["bytes"] is not None else Path(cell["path"]).read_bytes()
        pixels = np.asarray(Image.open(io.BytesIO(data)).convert("RGB")).tobytes()
        found["file_bytes"].append(hashlib.md5(data).hexdigest())
        found["rgb_pixels"].append(hashlib.md5(pixels).hexdigest())

    for method, hashes in found.items():
        if hashes == expected:
            print(f"[data] exclusion md5 verified ({method}): dropping train tiles {indices}")
            return set(indices)
    raise AssertionError(
        "md5 mismatch for the excluded train tiles. The dataset changed or was reordered, "
        f"or the hashes were made differently.\nexpected: {expected}\nfound: {found}"
    )


class LevirDataset(Dataset):
    """Items are (imageA, imageB, mask, index): (3,H,W), (3,H,W), (1,H,W), int.

    `index` is the row number in the original Hugging Face split.
    """

    def __init__(self, split: str, augment: bool = False, hf_split=None):
        if augment and split != "train":
            raise ValueError("augmentation is only allowed on the train split")
        if hf_split is None:
            hf_split = load_dataset(DATASET_ID, split=split)
            assert len(hf_split) == EXPECTED_SIZES[split], (
                f"{split}: expected {EXPECTED_SIZES[split]} tiles, got {len(hf_split)}")
        self.hf = hf_split
        self.augment = augment
        skip = excluded_indices(hf_split) if split == "train" else set()
        self.indices = [i for i in range(len(hf_split)) if i not in skip]

    def __len__(self):
        return len(self.indices)

    def __getitem__(self, item):
        index = self.indices[item]
        row = self.hf[index]
        a, b = normalise(row["imageA"]), normalise(row["imageB"])
        mask = torch.from_numpy(binarise_mask(row["label"]))[None].float()
        if self.augment:
            a, b, mask = random_flip_rotate(a, b, mask)
        return a, b, mask, index

    def subset(self, positions):
        """Keep only these positions (used by --smoke and --overfit8)."""
        self.indices = [self.indices[p] for p in positions]
        return self

    def tiles_with_change(self, count: int, min_fraction: float = 0.05) -> list:
        """Positions of the first `count` tiles with at least `min_fraction` changed pixels."""
        picked = []
        for position, index in enumerate(self.indices):
            if binarise_mask(self.hf[index]["label"]).mean() >= min_fraction:
                picked.append(position)
                if len(picked) == count:
                    return picked
        raise RuntimeError(f"found only {len(picked)} tiles with enough change")



===== change/evaluate.py =====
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



===== change/losses.py =====
"""Losses for binary change masks. All take raw logits and 0/1 targets, shape (B,1,H,W)."""
import torch
import torch.nn.functional as F


def focal_loss(logits, target, gamma: float = 2.0, alpha: float = 0.75):
    """Mean focal loss. alpha weights changed pixels, (1 - alpha) unchanged ones."""
    logits, target = logits.float(), target.float()
    bce = F.binary_cross_entropy_with_logits(logits, target, reduction="none")
    p_true = torch.exp(-bce)  # probability given to the correct class
    weight = alpha * target + (1 - alpha) * (1 - target)
    return (weight * (1 - p_true) ** gamma * bce).mean()


def bce_dice_loss(logits, target, smooth: float = 1.0):
    """BCE + soft Dice on the changed class.

    Dice is computed over the whole batch, not per tile, because many tiles have no change.
    """
    logits, target = logits.float(), target.float()
    prob = torch.sigmoid(logits)
    dice = (2 * (prob * target).sum() + smooth) / (prob.sum() + target.sum() + smooth)
    return F.binary_cross_entropy_with_logits(logits, target) + (1 - dice)


def build_loss(name: str, gamma: float = 2.0, alpha: float = 0.75):
    if name == "focal":
        return lambda logits, target: focal_loss(logits, target, gamma, alpha)
    if name == "bce_dice":
        return bce_dice_loss
    if name == "bce":  # debugging fallback only
        return lambda logits, target: F.binary_cross_entropy_with_logits(logits.float(), target)
    raise ValueError(f"unknown loss {name!r}")



===== change/metrics.py =====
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



===== change/model.py =====
"""Change detection models. Both use a ResNet-18 encoder and a plain U-Net decoder.

Needs segmentation-models-pytorch 0.5.x: there `UnetDecoder.forward` takes ONE LIST of
feature maps, `decoder(features)`. Version 0.4.0 and older used `decoder(*features)`.
"""
import segmentation_models_pytorch as smp
import torch
from torch import nn

if not smp.__version__.startswith("0.5."):
    raise ImportError(
        f"segmentation-models-pytorch 0.5.0 is required, found {smp.__version__}. "
        "Run: pip install segmentation-models-pytorch==0.5.0")

ENCODER = "resnet18"
MODEL_NAMES = ("early_fusion", "siamese_diff")


def _unet(in_channels: int, pretrained: bool) -> nn.Module:
    return smp.Unet(
        encoder_name=ENCODER,
        encoder_weights="imagenet" if pretrained else None,
        in_channels=in_channels,
        classes=1,
    )


class EarlyFusionUNet(nn.Module):
    """Baseline: the two images are stacked into 6 channels."""

    def __init__(self, pretrained: bool = True):
        super().__init__()
        self.net = _unet(6, pretrained)

    def forward(self, img_a, img_b):
        return self.net(torch.cat([img_a, img_b], dim=1))


class SiameseDiffUNet(nn.Module):
    """Shared encoder for both dates; the decoder sees |features_a - features_b|."""

    def __init__(self, pretrained: bool = True):
        super().__init__()
        self.net = _unet(3, pretrained)

    def forward(self, img_a, img_b):
        # One pass over both dates, so BatchNorm uses the same statistics for both.
        features = self.net.encoder(torch.cat([img_a, img_b], dim=0))
        n = img_a.shape[0]
        diffs = [torch.abs(f[:n] - f[n:]) for f in features]
        return self.net.segmentation_head(self.net.decoder(diffs))


def build_change_model(name: str, pretrained: bool = True) -> nn.Module:
    """forward(img_a, img_b) -> logits (B, 1, H, W). H and W must be divisible by 32."""
    if name == "early_fusion":
        return EarlyFusionUNet(pretrained)
    if name == "siamese_diff":
        return SiameseDiffUNet(pretrained)
    raise ValueError(f"unknown model {name!r}; choose from {MODEL_NAMES}")



===== change/train.py =====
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



===== change/visualize.py =====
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



===== common/__init__.py =====



===== common/checkpoint.py =====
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



===== common/make_tables.py =====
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



===== common/seed.py =====
"""One place to fix all random number generators (NFR-01)."""
import os
import random

import numpy as np
import torch


def set_seed(seed: int = 42) -> None:
    os.environ["PYTHONHASHSEED"] = str(seed)
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)          # seeds CPU and all GPUs
    torch.cuda.manual_seed_all(seed)
    # Prefer repeatable GPU kernels over the fastest ones.
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False



===== configs/change.yaml =====
seed: 42
img_size: 256
batch_size: 16          # use --batch-size 8 if out of memory
learning_rate: 3.0e-4
weight_decay: 0.01
max_epochs: 50
patience: 10            # early stopping on validation F1 (threshold 0.5)
num_workers: 2
pretrained: true
focal_gamma: 2.0
focal_alpha: 0.75

runs:
  C1: {model: early_fusion, loss: focal}
  C2: {model: siamese_diff, loss: focal}
  C3: {model: siamese_diff, loss: bce_dice}



===== configs/lulc.yaml =====
# Relative paths are relative to the repository root.
data_root: /kaggle/working/data
split_csv: splits/eurosat_split.csv
runs:
  L1: resnet50
  L2: efficientnet_b3
seed: 42
img_size: 224
batch_size: 64
epochs: 20
freeze_epochs: 3
lr: 0.0001
weight_decay: 0.01
patience: 5
num_workers: 2
pretrained: true
smoke_images: 500



===== docs/FYP_Plan_FINAL.md =====
# Two-Week Implementation Plan (Final Version)

5–6 hours a day, 4 AI assistants in parallel (a 5th is optional). Use this together with `FYP_SRS_FINAL.md`.

**Dates:** write your Day 1 here: ________. Day 14 is 13 days later. If Day 1 is 23 December, Day 14 is 5 January. Confirm your exact submission date with your supervisor; if it is one month after 16 December (about 16 January), that leaves roughly 10 days of buffer. The plan is a target, not a guarantee: free GPUs and real bugs will cost time.

---

## 1. The lanes

| Lane | Job | Owns these files only |
|---|---|---|
| **AI-1** | LULC pipeline | `common/`, `lulc/` |
| **AI-2** | Change detection pipeline | `change/` |
| **AI-3** | Inference module, web app, `requirements.txt`, clean-install test | `app/`, `requirements.txt` |
| **AI-4** | Report, literature, dataset licences and provenance, README, model cards, diagrams, slides | `report/`, `README.md` |
| **AI-5** (optional) | Code reviewer: finds bugs, data leakage, metric errors | writes no files |
| **You** | Run code, commit, merge, verify, understand | everything |

Give your strongest coding model to AI-2, because change detection is the hardest part.

**Rules for every lane:** do not edit another lane's files, do not change the contract yourself, do not invent results, and always return a smoke test with exact run instructions.

## 2. Interface contract (paste into every coding chat)

```
Repo layout
  common/seed.py, common/checkpoint.py
  configs/lulc.yaml, configs/change.yaml      (train.py reads these)
  lulc/data.py, model.py, train.py, evaluate.py
  change/data.py, model.py, train.py, evaluate.py
  notebooks/   thin Kaggle notebooks that clone the repo and call the scripts
  app/inference.py, app/streamlit_app.py, app/examples/
  splits/  weights/  results/<run_id>/  report/  requirements.txt  README.md

Common (written by AI-1)
  set_seed(seed=42)
  save_checkpoint(path, model, meta: dict)
  load_checkpoint(path) -> dict

Models
  lulc.model.build_lulc_model(name, num_classes=10, pretrained=True)
      name: "resnet50" | "efficientnet_b3"; returns logits (B,10)
  change.model.build_change_model(name, pretrained=True)
      name: "early_fusion" | "siamese_diff"
      forward(img_a, img_b) -> logits (B,1,H,W)

Checkpoint keys
  model_name, state_dict, class_names, mean, std, img_size, threshold, val_metrics
  ("threshold" is None for LULC)

App functions (app/inference.py)
  predict_lulc(image: PIL.Image) -> list[tuple[str, float]]   # top 3
  predict_change(before: PIL.Image, after: PIL.Image)
      -> (prob_map: np.ndarray HxW, mask: np.ndarray HxW, changed_percent: float)

Outputs of every run (results/<run_id>/)
  config.json (copy of the yaml used), history.csv, metrics.json, figures as PNG,
  predictions (CSV for LULC, mask PNGs for change)
  plus one row added to results/experiment_log.csv (see section 6)

Preprocessing
  RGB, ImageNet mean/std. LULC resized to 224. Change tiles of 256.

Run ids: L1, L2, C1, C2, C3
```

## 3. Starting prompts

Attach the SRS file and paste the contract with each one.

**AI-1 (LULC)**
> You own `common/` and `lulc/` only. Implement the LULC requirements (FR-01 to FR-03, FR-10 to FR-14, FR-30) in PyTorch for a Kaggle T4 notebook, following the contract exactly. Include mixed precision, checkpoint resume, and a `--smoke` flag that runs 1 epoch on 500 images. Start with a data audit (FR-04, FR-05) and show me the checks. Give complete files, then the exact notebook cells to run them. Explain the important choices simply so I can defend them in my viva.

**AI-2 (Change detection)**
> You own `change/` only. Implement FR-02, FR-03, FR-20 to FR-25, FR-31 and FR-32 on LEVIR-CD 256×256 tiles using PyTorch and segmentation-models-pytorch, following the contract. Pin library versions. Compute F1 and IoU from pixel counts over the whole split. Start with a ResNet-18 encoder and keep the model simple; no attention modules. Include mixed precision, checkpoint resume, a `--smoke` flag and an `--overfit8` flag. Do the data audit first, including 20 before/after/mask overlays. Import seed and checkpoint functions from `common/`.

**AI-3 (App)**
> You own `app/` only. Build `inference.py` and a Streamlit app for FR-40 to FR-45 and NFR-03/04, following the contract. Until real checkpoints exist, use randomly initialised models from the build functions, or stubs. Use CPU-only PyTorch and cache model loading. Also write `requirements.txt` with pinned versions and a clean-install test.

**AI-4 (Report)**
> You own `report/` only. Using the SRS, prepare the report outline in university FYP style, then draft Introduction, Literature Review and Methodology. For every paper give title, authors, year and DOI or link so I can verify it. Also verify dataset licences and sources, and prepare the README and short model cards. Never invent results or citations; write [RESULT PENDING] where numbers are missing.

**AI-5 (Reviewer, optional)**
> Review this code against the SRS and contract. Look for data leakage, mask value errors, wrong metric computation, augmentation applied to validation/test, and threshold tuning on test data. List problems by severity.

## 4. Day-by-day plan

| Day | Date | AI-1 (LULC) | AI-2 (Change) | AI-3 (App) | AI-4 (Report) | Done when |
|---|---|---|---|---|---|---|
| 1 | Day 1 | `common/`, EuroSAT download and audit | LEVIR-CD download and audit | App skeleton | Outline, licences | Accounts ready, GPU tested, repo pushed, both downloads started, supervisor messaged |
| 2 | Day 2 | Models, training loop | Both models, loss | Upload and display UI | Introduction | **Both datasets verified**, 20 overlays checked, both smoke tests run |
| 3 | Day 3 | **Run L1** | Overfit 8 pairs | LULC inference | Literature review | L1 done; overfit F1 above 0.9 |
| 4 | Day 4 | **Run L2** | **Run C1** | Change inference, tiling | Literature review (verify papers) | L2 and C1 saved |
| 5 | Day 5 | Evaluation, confusion matrices | **Run C2** | Overlay, changed % | Methodology | C2 saved |
| 6 | Day 6 | Comparison table (size, speed) | **Run C3** | Input validation | Methodology, diagrams | C3 saved |
| 7 | Day 7 | **Checkpoint day:** review all 5 runs, fix failures | | Connect real weights | Requirements and design chapters | All minimum targets checked; progress message sent to supervisor |
| 8 | Day 8 | Grad-CAM (optional) | 10+ qualitative scenes | Example images, limitations text | Experiment setup | Test results and figures complete |
| 9 | Day 9 | One improvement only if needed | One improvement only if needed | Local end-to-end testing | Results tables | Final models frozen |
| 10 | Day 10 | Pakistan patch check | Failure analysis | **Deploy** to Streamlit Cloud | Results chapter | Public app link works |
| 11 | Day 11 | Fresh notebook rerun (LULC eval) | Fresh notebook rerun (change eval) | Bug fixes | Discussion, limitations | Metrics reproduce |
| 12 | Day 12 | Docstrings, notebook cleanup | Docstrings, notebook cleanup | README, screenshots | Abstract, conclusion | Repo is presentable |
| 13 | Day 13 | Viva questions on LULC | Viva questions on change detection | Demo video | Slides | Full report draft |
| 14 | Day 14 | Final review | Final review | Final review | Proofread, format | Full report draft sent to supervisor; checkpoints backed up in two places |

## 5. Your daily routine (5–6 hours)

1. **30 min:** check yesterday's runs, pick one measurable goal for today.
2. **2.5 h:** protected deep work: get code from the AI chats, run it, send errors (pasted in full) back to the same chat.
3. **1 h:** merge, run the smoke tests, commit.
4. **1 h:** report writing, using only real logs and numbers.
5. **30 min:** update the experiment log, back up checkpoints, and explain today's code in your own words. Write it down; this is your viva preparation.

Start long training runs first, with Kaggle **Save & Run All**, and work on other lanes while they run. Stop idle GPU sessions, since they use your quota.

## 6. Merging rules

- Each AI edits only its own folder and returns **complete files**, not fragments.
- If an AI wants to change the contract, you decide, then tell every chat.
- Never merge code you have not run yourself in your Kaggle or Colab environment.
- Never ask an AI to estimate or invent results. Paste the real logs and ask it to interpret them.
- Keep `results/experiment_log.csv` with one row per run: run id, date, model, split, image size, batch size, learning rate, epochs, best validation score, test score, checkpoint path.
- Commit after every working step: `git commit -m "change: add siamese model"`.
- Integrate early: Day 2 (imports work), Day 7 (real weights in app), Day 10 (deployed).
- Integration test: fresh clone, install `requirements.txt`, run one LULC and one change example.
- When a chat gets long or confused, start a new one with the SRS, contract, current file and error.

## 7. Day 1 checklist

1. Send your supervisor this message:
   > Sir, I plan to focus Project 2 on training and evaluating the LULC and change detection models, with a web application instead of the Android app and TFLite export. I have also corrected the change detection input (LEVIR-CD is RGB) and the IoU target. May I proceed with this revised scope?
2. Create a Kaggle account and verify your phone (needed for GPU). In the notebook settings, turn on a T4 GPU and turn Internet on. Run `torch.cuda.is_available()` and note the GPU model.
3. Create a public GitHub repository with the folder layout.
4. Start downloading EuroSAT and LEVIR-CD now; downloads and checks are on the critical path.
5. Start the four chats with the prompts above.

**First milestone:** by the end of Day 2, both datasets are downloaded and checked, you understand their structure, and the GPU works. Then build the smallest working training pipeline for each task.

Do not wait for the reply to start the data loaders; both datasets are needed either way.

## 8. If you fall behind

Cut in this order: Grad-CAM, Pakistan patch check, C3, public deployment (run the demo locally or use an inference notebook), then L1. Never cut proper test evaluation or the report.

If change detection is still not working on Day 8, stop experimenting: keep the simple Siamese model with BCE loss and report its honest results and failure cases.

## 9. After Day 14 (your buffer)

| Days | Use |
|---|---|
| 15–18 | Fix only high-impact bugs; one controlled improvement per task; final metrics and figures |
| 19–22 | Report revisions from supervisor feedback; model cards; check every number against the logs |
| 23 to submission | Proofread, final clean-run check, backups, submission package. No new architecture experiments |



===== docs/FYP_SRS_FINAL.md =====
# Software Requirements Specification (Final Revised Scope)

**Project:** Artificial Intelligence and Deep Learning for the Analysis of Satellite Remote Sensing Images
**Student:** Muhammad Shoaib Khalid (S23BSEEN1E02056), BS Software Engineering, IUB
**Supervisor:** Mr. Muhammad Nabeel Sarwar
**Revision date:** 22 December 2026 (final version; revises the June 2026 proposal)

---

## 1. Introduction

Satellites produce far more imagery than people can interpret by hand. This project trains and evaluates two deep learning pipelines and shows them in a web application:

1. **Land Use / Land Cover (LULC) classification:** one Sentinel-2 image patch in, one of 10 land cover classes out.
2. **Building change detection:** two images of the same place at different times in, a pixel mask of building changes out.

### 1.1 Problem statement
- Manual interpretation of satellite imagery does not scale.
- Hand-crafted methods (index thresholds, SVM, Random Forest) are sensitive to season, sensor and region.
- Change detection has severe class imbalance: unchanged pixels dominate, so pixel accuracy alone is misleading.
- Benchmark results are often hard to reproduce or try without ML expertise.

### 1.2 Contribution
A reproducible, seed-fixed comparison of lightweight architectures (both tasks) and loss functions (change detection), with a usable web demo and an honest note on how the LULC model behaves on imagery from Punjab, Pakistan.

## 2. Changes from the Approved Proposal

**These changes need the supervisor's written approval (email or message).**

| Item in proposal | Revised decision | Reason |
|---|---|---|
| Android app (Kotlin/Compose) | Streamlit web app | Time; focus on model quality |
| TFLite INT8 export | Removed | Only needed for mobile |
| TensorFlow + PyTorch | PyTorch only | One framework for both tasks |
| Landsat, BigEarthNet, UC Merced, DOTA, ViT | Removed | Not needed for the two core tasks |
| Raw Sentinel-2 pipeline (6 bands, cloud masking) | Removed | EuroSAT and LEVIR-CD are ready-made datasets |
| Change detection on 6-channel Sentinel-2 | 3-channel RGB | LEVIR-CD is 0.5 m RGB Google Earth imagery of buildings, not Sentinel-2 |
| Copernicus Open Access Hub, sentinelsat | Copernicus Data Space Ecosystem browser | The old hub has been shut down |
| IoU ≥ 0.75 with F1 ≥ 0.80 | IoU ≥ 0.67 minimum, ≥ 0.74 expected | IoU = F1 / (2 − F1), so F1 0.80 equals IoU 0.67 |
| Mobile deployment as research gap | Contribution in 1.2 | The mobile work is removed |
| MLflow | CSV and JSON logs | Simpler |

### 2.1 Status of the original objectives (copy this table into the report)

| Objective | Status |
|---|---|
| O1 Satellite preprocessing pipeline | Replaced by dataset preparation for EuroSAT and LEVIR-CD (FR-01 to FR-05) |
| O2 LULC classification | Planned in full |
| O3 Change detection | Planned in full (RGB, buildings) |
| O4 TFLite INT8 export | Deferred, described as future work |
| O5 Android application | Replaced by a web application |
| O6 Documentation and reproducibility | Planned in full |

Update the status column with what you actually completed. Never mark an objective complete without results to show.

## 3. Scope

**In scope:** data preparation, training, evaluation, five experiments, inference module, Streamlit app, report, slides, public GitHub repository.

**Out of scope:** mobile app, live satellite feeds, SAR, hyperspectral, 13-band input, server API, user accounts, change detection for anything other than buildings.

## 4. Datasets

| | EuroSAT (RGB) | LEVIR-CD |
|---|---|---|
| Task | Classification | Change detection |
| Content | 27,000 patches, 64×64, 10 classes | 637 image pairs, 1024×1024, 0.5 m |
| Source | `torchvision.datasets.EuroSAT` or Zenodo | Official LEVIR page, or Hugging Face `ericyu/LEVIRCD_Cropped256` |
| Split | 70/15/15, stratified, seed 42, saved to CSV | Official 445/64/128 pairs = 7120/1024/2048 tiles of 256×256 |

Classes: AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River, SeaLake.

The Hugging Face copy is third-party: confirm the tile counts before using it.

## 5. Functional Requirements

Priority: **M** = must, **S** = should (only if on schedule).

### 5.1 Data
| ID | Requirement | P |
|---|---|---|
| FR-01 | Load both datasets and show sample images with labels/masks | M |
| FR-02 | Save split files so every run uses identical data | M |
| FR-03 | Augment training data only; for change detection apply the same geometry to both images and the mask | M |
| FR-04 | Data audit before training: class counts, corrupted files, sample montage (EuroSAT); matching filenames for before/after/mask, masks containing only 0/1, and 20 random before/after/mask overlays checked by eye (LEVIR-CD) | M |
| FR-05 | Confirm that tiles of one source image never appear in two splits (use the official split, never re-split after cropping) | M |

### 5.2 LULC classification
| ID | Requirement | P |
|---|---|---|
| FR-10 | Train ResNet-50 (baseline), ImageNet pretrained | M |
| FR-11 | Train EfficientNet-B3 (main), ImageNet pretrained | M |
| FR-12 | Resize 64×64 to 224×224, ImageNet normalisation | M |
| FR-13 | Freeze backbone for 3 epochs, then fine-tune all layers | M |
| FR-14 | AdamW (lr 1e-4), cosine schedule, batch 64, up to 20 epochs, early stopping (patience 5) on validation macro-F1, cross-entropy; mixed precision on GPU | M |
| FR-15 | If compute is short, fall back to EfficientNet-B0 and report the model actually used | M |

### 5.3 Change detection
| ID | Requirement | P |
|---|---|---|
| FR-20 | Baseline: early-fusion U-Net (two images stacked into 6 channels) | M |
| FR-21 | Main: Siamese U-Net with a shared ResNet-18 encoder (ImageNet pretrained) and absolute feature difference at every scale | M |
| FR-21b | Upgrade only if FR-21 already works and time allows: EfficientNet-B0 encoder | S |
| FR-22 | Focal loss (γ=2, α=0.75) | M |
| FR-23 | Ablation: the Siamese model with BCE + Dice loss. The better of FR-22 and FR-23 on validation F1 becomes the final model | S |
| FR-24 | AdamW (lr 3e-4), batch 16 (reduce to 8 if out of memory), up to 50 epochs, early stopping (patience 10) on validation F1; mixed precision | M |
| FR-25 | Choose the probability threshold on validation data only | M |

### 5.4 Evaluation
| ID | Requirement | P |
|---|---|---|
| FR-30 | LULC: overall accuracy, macro-F1, per-class precision/recall/F1, Cohen's kappa, confusion matrix | M |
| FR-31 | Change: precision, recall, F1, IoU of the changed class, from pixel counts summed over the whole test set | M |
| FR-32 | Qualitative results for at least 10 change detection test scenes, including failures | M |
| FR-33 | Comparison table of all runs with parameters, model size and CPU inference time | M |
| FR-34 | Qualitative LULC check on 20–40 Sentinel-2 patches from the Bahawalpur area | S |
| FR-35 | Grad-CAM heatmaps for LULC | S |
| FR-36 | Save test predictions (CSV for LULC, mask PNGs for change detection) for error analysis | M |
| FR-37 | Training and validation curves for every run | M |
| FR-38 | For change detection, show true positives, false positives and false negatives in different colours, with hard examples | M |

### 5.5 Web application
| ID | Requirement | P |
|---|---|---|
| FR-40 | LULC tab: upload an image, show top-3 classes with probabilities | M |
| FR-41 | Change tab: upload before and after images, show mask overlay and changed-area percentage | M |
| FR-42 | Tile and stitch images larger than 256×256 for change detection | M |
| FR-43 | Include example images | M |
| FR-44 | Show limitations (training regions, buildings only, aligned images required) | M |
| FR-45 | Reject wrong file types and mismatched image sizes with a clear message | M |
| FR-46 | Show a note that predictions are research demonstrations, not authoritative land-use or building-change decisions | M |
| FR-47 | Fallback: if hosting or the app threatens the deadline, deliver the same functions as an inference notebook with saved example outputs | M |

## 6. Non-Functional Requirements

- **NFR-01 Reproducibility:** fixed seed, pinned `requirements.txt`, saved splits and configs.
- **NFR-02 Cost:** free tiers only.
- **NFR-03 Performance:** under 5 seconds per 256×256 input on CPU.
- **NFR-04 Resources:** app runs within the free host's memory, using CPU-only PyTorch.
- **NFR-05 Reliability:** training saves a checkpoint each epoch and can resume.
- **NFR-06 Maintainability:** shared folder structure and function signatures (see the plan file); data loading, models, training, evaluation and inference in separate files, with thin notebooks that call them.
- **NFR-07 Data integrity:** no test-set tuning, no augmentation on validation or test data, paired images and masks stay aligned. Test data is evaluated once, after model selection on validation data.
- **NFR-08 Experiment log:** one table row per run: run id, date, model, split, image size, batch size, learning rate, epochs, best validation score, test score, checkpoint path.
- **NFR-09 Honest reporting:** targets are goals, not pass conditions. Report the actual test results even if a target is missed, and never estimate or invent a number.

## 7. Tools and Tech Stack

| Purpose | Choice |
|---|---|
| Training | Kaggle Notebooks (free T4 GPUs, weekly quota; turn Internet on in the notebook settings to download datasets and pretrained weights); Google Colab as backup (its free GPU is not guaranteed) |
| Editor | VS Code (writing code, running the app locally) |
| Language | Python 3 |
| Deep learning | PyTorch, torchvision, timm, segmentation-models-pytorch |
| Data | albumentations, Pillow, NumPy, pandas, Hugging Face `datasets` |
| Evaluation and plots | scikit-learn, matplotlib, seaborn |
| Web app | Streamlit |
| Hosting | Streamlit Community Cloud (free); if it causes trouble, run the app locally (FR-47) |
| Code and weights | GitHub (files above 100 MB go in a GitHub Release) |
| Report | Google Docs or Word; diagrams in draw.io |

Hugging Face Spaces is not used: Gradio apps on its free CPU hardware now require a paid plan.

## 8. System Architecture

```
Datasets -> Preprocessing -> Training (Kaggle) -> Best checkpoint (.pt)
                                   |                     |
                                   v                     v
                           Metrics and figures    Inference module -> Streamlit app -> User
```

## 9. Performance Targets

| Metric | Minimum (must) | Expected |
|---|---|---|
| LULC overall accuracy | 85% | 95% or more |
| LULC macro-F1 | 0.83 | 0.95 or more |
| LULC Cohen's kappa | 0.80 | 0.94 or more |
| Change F1 | 0.80 | 0.85 or more |
| Change IoU | 0.67 | 0.74 or more |

## 10. Experiments

| Run | Task | Model | Loss |
|---|---|---|---|
| L1 | LULC | ResNet-50 | Cross-entropy |
| L2 | LULC | EfficientNet-B3 | Cross-entropy |
| C1 | Change | Early-fusion U-Net | Focal |
| C2 | Change | Siamese U-Net (difference) | Focal |
| C3 | Change | Siamese U-Net (difference) | BCE + Dice |

## 11. Deliverables

1. Trained checkpoints for both tasks
2. Training notebooks and source code on GitHub with README
3. Metrics, figures and comparison tables
4. Deployed Streamlit app
5. Short model cards (intended use, data, metrics, limitations) for both models
6. Final report in the IUB format, with the objective status table (section 2.1), and presentation slides

## 12. Risks

| Risk | Mitigation |
|---|---|
| GPU quota runs out | Smoke-test on small data first; stop idle sessions; use Colab |
| Session disconnects | Resume from checkpoint; use Kaggle "Save & Run All" |
| Change F1 stays low | Check mask values (0/1), pair alignment, and that 8 pairs can be overfitted |
| App runs out of memory | Load one model at a time and cache it |
| Code from different AI assistants does not fit | Fixed interface contract; integrate early; require a smoke test with every piece of code |
| The Siamese model takes too long to get working | Start with ResNet-18 encoder and plain BCE; no attention or transformer additions |
| LEVIR-CD download or preparation is slow | Start the download on Day 1; use the 256×256 tiled copy if it passes the audit (FR-04, FR-05) |

## 13. Limitations and Ethics

- EuroSAT covers Europe and LEVIR-CD covers Texas, so no claim of global accuracy.
- EuroSAT has no official split. A random split puts patches from the same region in both train and test sets, which can make accuracy look better than it would be on a new region. State this in the report.
- The change model detects building changes in very high resolution imagery. It should not be expected to work on 10 m Sentinel-2.
- Cite every dataset and follow its licence; LEVIR-CD is for academic use.
- The tool is for civilian and educational use, not surveillance.
- Cite only papers you have opened and checked. Report only results your own runs produced.



===== lulc/__init__.py =====



===== lulc/analyze.py =====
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



===== lulc/data.py =====
"""EuroSAT loading from the fixed split file."""
from pathlib import Path

import pandas as pd
import torch
from PIL import Image
from torch.utils.data import DataLoader, Dataset
from torchvision import transforms as T
from torchvision.datasets import EuroSAT

CLASS_NAMES = ["AnnualCrop", "Forest", "HerbaceousVegetation", "Highway", "Industrial",
               "Pasture", "PermanentCrop", "Residential", "River", "SeaLake"]
IMAGENET_MEAN = [0.485, 0.456, 0.406]
IMAGENET_STD = [0.229, 0.224, 0.225]


class RandomRot90:
    """Rotate by 0, 90, 180 or 270 degrees (no empty corners, no blur)."""
    _OPS = [None, Image.Transpose.ROTATE_90,
            Image.Transpose.ROTATE_180, Image.Transpose.ROTATE_270]

    def __call__(self, img):
        op = self._OPS[int(torch.randint(0, 4, (1,)))]
        return img if op is None else img.transpose(op)


def eval_transform(img_size=224, mean=IMAGENET_MEAN, std=IMAGENET_STD):
    """No randomness. Used for validation, test and (if wanted) the app."""
    return T.Compose([T.Resize((img_size, img_size), antialias=True),
                      T.ToTensor(),
                      T.Normalize(mean, std)])


def train_transform(img_size=224):
    return T.Compose([T.RandomHorizontalFlip(),
                      T.RandomVerticalFlip(),
                      RandomRot90(),
                      T.ColorJitter(brightness=0.1, contrast=0.1, saturation=0.1),
                      eval_transform(img_size)])


def load_split(split_csv, data_root) -> pd.DataFrame:
    """Read the split CSV, check it, and add an integer column `target`."""
    df = pd.read_csv(split_csv)
    if not {"path", "label", "split"} <= set(df.columns):
        raise ValueError("Split file needs columns: path,label,split")

    # `label` may hold the class name or the class index; accept both.
    if pd.api.types.is_integer_dtype(df["label"]):
        target = df["label"]
    else:
        target = df["label"].map({name: i for i, name in enumerate(CLASS_NAMES)})
    if target.isna().any() or not target.between(0, len(CLASS_NAMES) - 1).all():
        raise ValueError("Unknown label in split file")
    df["target"] = target.astype(int)

    # The folder name is the true class, so it must agree with the label.
    folder = df["path"].map(lambda p: Path(p).parent.name)
    if not (folder == df["target"].map(lambda i: CLASS_NAMES[i])).all():
        raise ValueError("Labels do not match the image folder names")
    if df["path"].duplicated().any():
        raise ValueError("The same image appears twice in the split file")

    if not (Path(data_root) / df["path"].iloc[0]).exists():
        EuroSAT(root=str(data_root), download=True)
    absent = [p for p in df["path"] if not (Path(data_root) / p).exists()]
    if absent:
        raise FileNotFoundError(f"{len(absent)} images not found, e.g. {absent[0]}")
    return df


class EuroSATSplit(Dataset):
    def __init__(self, df, data_root, transform):
        self.paths = df["path"].tolist()
        self.targets = df["target"].tolist()
        self.root = Path(data_root)
        self.transform = transform

    def __len__(self):
        return len(self.paths)

    def __getitem__(self, i):
        with Image.open(self.root / self.paths[i]) as img:
            x = self.transform(img.convert("RGB"))
        return x, self.targets[i]


def make_loader(df, data_root, split, transform, batch_size, num_workers,
                shuffle=False, limit=None, seed=42) -> DataLoader:
    part = df[df["split"] == split]
    if part.empty:
        raise ValueError(f"No rows for split '{split}'")
    if limit:
        part = part.sample(min(limit, len(part)), random_state=seed)
    return DataLoader(EuroSATSplit(part, data_root, transform),
                      batch_size=batch_size, shuffle=shuffle,
                      num_workers=num_workers, pin_memory=torch.cuda.is_available(),
                      generator=torch.Generator().manual_seed(seed))



===== lulc/evaluate.py =====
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



===== lulc/gradcam.py =====
"""Grad-CAM for the LULC model, written with PyTorch hooks (no extra library).

python -m lulc.gradcam --run L2 --ckpt weights/L2_best.pt
"""
import argparse

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
import yaml
from PIL import Image

from common.checkpoint import load_checkpoint
from common.seed import set_seed
from lulc.data import CLASS_NAMES, eval_transform, load_split
from lulc.evaluate import ROOT
from lulc.model import build_lulc_model


def pick_samples(preds: pd.DataFrame) -> pd.DataFrame:
    """6 classes with the most errors; for each, one confident error and one random correct."""
    correct = preds["true_label"] == preds["pred_label"]
    counts = preds[~correct]["true_label"].value_counts()
    order = sorted(CLASS_NAMES, key=lambda n: (-counts.get(n, 0), n))[:6]
    picks = []
    for name in order:
        mine = preds["true_label"] == name
        errors = preds[mine & ~correct].sort_values("confidence", ascending=False)
        good = preds[mine & correct]
        first = errors.head(1)
        picks.append(pd.concat([first, good.sample(2 - len(first), random_state=42)]))
    return pd.concat(picks)


def grad_cam(model, layer, x):
    """Return (heatmap in [0,1], predicted index, probability)."""
    store = {}
    hook = layer.register_forward_hook(lambda m, i, o: store.update(acts=o))
    try:
        logits = model(x)
    finally:
        hook.remove()
    index = int(logits.argmax(1))
    grads = torch.autograd.grad(logits[0, index], store["acts"])[0]
    weights = grads.mean(dim=(2, 3), keepdim=True)  # importance of each feature map
    cam = torch.relu((weights * store["acts"]).sum(1, keepdim=True))
    cam = torch.nn.functional.interpolate(cam, size=x.shape[-2:], mode="bilinear",
                                          align_corners=False)[0, 0]
    cam = cam - cam.min()
    cam = cam / cam.max().clamp(min=1e-8)
    prob = float(logits.detach().softmax(1)[0, index])
    return cam.detach().cpu().numpy(), index, prob


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default="L2")
    ap.add_argument("--ckpt", default="weights/L2_best.pt")
    ap.add_argument("--config", default="configs/lulc.yaml")
    args = ap.parse_args()

    cfg = yaml.safe_load((ROOT / args.config).read_text())
    set_seed(cfg["seed"])
    ckpt = load_checkpoint(ROOT / args.ckpt)
    if not ckpt["model_name"].startswith("efficientnet"):
        raise SystemExit("This script targets the last block of an EfficientNet")
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = build_lulc_model(ckpt["model_name"], len(ckpt["class_names"]), pretrained=False)
    model.load_state_dict(ckpt["state_dict"])
    model.to(device).eval()
    layer = model.features[-1]  # last convolutional block, before global pooling

    data_root = ROOT / cfg["data_root"]
    load_split(ROOT / cfg["split_csv"], data_root)  # downloads and checks the data
    preds = pd.read_csv(ROOT / "results" / args.run / "predictions.csv")
    samples = pick_samples(preds)
    transform = eval_transform(ckpt["img_size"], ckpt["mean"], ckpt["std"])
    size = ckpt["img_size"]

    fig, axes = plt.subplots(6, 4, figsize=(12, 19))
    records = []
    for n, row in enumerate(samples.itertuples()):
        with Image.open(data_root / row.path) as img:
            rgb = img.convert("RGB")
        cam, index, prob = grad_cam(model, layer, transform(rgb).unsqueeze(0).to(device))
        shown = np.asarray(rgb.resize((size, size), Image.Resampling.BILINEAR))
        left, right = axes.flat[2 * n], axes.flat[2 * n + 1]
        left.imshow(shown)
        left.set_title(f"True: {row.true_label}", fontsize=10)
        right.imshow(shown)
        right.imshow(cam, cmap="jet", alpha=0.4, vmin=0, vmax=1)
        right.set_title(f"Predicted: {CLASS_NAMES[index]} ({prob:.3f})", fontsize=10,
                        color="black" if CLASS_NAMES[index] == row.true_label else "red")
        left.axis("off")
        right.axis("off")
        records.append({"path": row.path, "true_class": row.true_label,
                        "predicted_class": CLASS_NAMES[index], "confidence": prob})

    fig.suptitle(f"Grad-CAM for the predicted class, {args.run} {ckpt['model_name']} "
                 "(test images; red title = error)")
    fig.tight_layout(rect=(0, 0, 1, 0.98))
    out = ROOT / "results" / args.run
    (out / "figures").mkdir(parents=True, exist_ok=True)
    (out / "tables").mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "figures" / "gradcam.png", dpi=200)
    pd.DataFrame(records).to_csv(out / "tables" / "gradcam_samples.csv", index=False)
    print(f"Saved {out / 'figures' / 'gradcam.png'}")


if __name__ == "__main__":
    main()



===== lulc/model.py =====
"""LULC classifiers: torchvision backbones with a new 10-class head."""
import torch.nn as nn
from torchvision import models

_MODELS = {
    "resnet50": (models.resnet50, models.ResNet50_Weights.IMAGENET1K_V2),
    "efficientnet_b3": (models.efficientnet_b3, models.EfficientNet_B3_Weights.IMAGENET1K_V1),
    # Fallback allowed by FR-15 if compute is short.
    "efficientnet_b0": (models.efficientnet_b0, models.EfficientNet_B0_Weights.IMAGENET1K_V1),
}


def get_head(model) -> nn.Module:
    return model.fc if hasattr(model, "fc") else model.classifier


def build_lulc_model(name, num_classes=10, pretrained=True) -> nn.Module:
    """Return a model whose forward gives logits of shape (B, num_classes)."""
    if name not in _MODELS:
        raise ValueError(f"Unknown model '{name}'. Choose from {list(_MODELS)}")
    builder, weights = _MODELS[name]
    model = builder(weights=weights if pretrained else None)
    if name == "resnet50":
        model.fc = nn.Linear(model.fc.in_features, num_classes)
    else:
        in_features = model.classifier[1].in_features
        model.classifier[1] = nn.Linear(in_features, num_classes)
    return model


def set_backbone_frozen(model, frozen: bool) -> None:
    for p in model.parameters():
        p.requires_grad = not frozen
    for p in get_head(model).parameters():
        p.requires_grad = True


def set_train_mode(model, frozen: bool) -> None:
    """While frozen, keep the backbone in eval mode so BatchNorm statistics stay fixed."""
    if frozen:
        model.eval()
        get_head(model).train()
    else:
        model.train()



===== lulc/train.py =====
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



===== make_digest.py =====
import pathlib, subprocess

root = pathlib.Path(".")
skip = {".git", "__pycache__", ".ipynb_checkpoints", "data", "venv", ".venv"}
text_ext = {".py", ".md", ".yaml", ".yml", ".json", ".csv", ".txt", ".toml"}
MAX = 40_000  # bytes per file; longer files are cut

files = [p for p in sorted(root.rglob("*"))
         if p.is_file() and not any(s in skip for s in p.parts) and p.name != "project_digest.md"]

out = ["# GIT LOG (latest 60 commits)\n"]
try:
    out.append(subprocess.run(["git", "log", "--date=short", "--pretty=%ad %s", "-n", "60"],
                              capture_output=True, text=True).stdout)
except Exception as e:
    out.append(f"(git log failed: {e})")

out.append("\n# FILE TREE\n")
out += [f"{p.as_posix()}  ({p.stat().st_size/1024:.1f} KB)" for p in files]

out.append("\n# FILE CONTENTS\n")
for p in files:
    if p.suffix.lower() not in text_ext:
        continue
    data = p.read_bytes()
    text = data[:MAX].decode("utf-8", errors="ignore")
    note = "\n[... cut ...]" if len(data) > MAX else ""
    out.append(f"\n\n===== {p.as_posix()} =====\n{text}{note}")

pathlib.Path("project_digest.md").write_text("\n".join(out), encoding="utf-8")
print("Wrote project_digest.md")


===== README.md =====
# satellite-image-analysis


===== requirements.txt =====



===== results/C1/config.json =====
{
  "seed": 42,
  "img_size": 256,
  "batch_size": 16,
  "learning_rate": 0.0003,
  "weight_decay": 0.01,
  "max_epochs": 50,
  "patience": 10,
  "num_workers": 2,
  "pretrained": true,
  "focal_gamma": 2.0,
  "focal_alpha": 0.75,
  "model": "early_fusion",
  "loss": "focal",
  "run_id": "C1",
  "versions": {
    "torch": "2.11.0+cu130",
    "segmentation_models_pytorch": "0.5.0",
    "datasets": "4.8.5"
  }
}


===== results/C1/history.csv =====
epoch,train_loss,val_loss,val_precision,val_recall,val_f1,val_iou,seconds
1,0.016019477261448496,0.009581992801031447,0.6734020981654424,0.6571743172169694,0.6651892502501047,0.49833974619603705,53.1
2,0.008369000437711407,0.0067363629643750755,0.6775624098562125,0.8480570741136852,0.7532829789730385,0.6042132787699768,48.7
3,0.006808770031810881,0.007028681935025816,0.6045761681388371,0.8686048344830819,0.7129304294910505,0.5539175549066352,48.9
4,0.005884266700983669,0.004994612945552035,0.7299846233595778,0.8910568880518474,0.8025184083659127,0.6701718122203395,49.4
5,0.005519340660366406,0.004800709475375697,0.7213459968198032,0.8999622905206465,0.8008152436212527,0.667799719235528,49.3
6,0.0051528961929442315,0.004490288070655879,0.7942426409305198,0.8814704424436879,0.835586257641371,0.7176025387237467,49.2
7,0.004857159528549895,0.0048080638113958685,0.833408615171546,0.841871228164365,0.837618547382653,0.7206055684186787,49.4
8,0.004506012136410284,0.004532860686140339,0.7860052894789605,0.8755675951294408,0.8283726431059426,0.7070273993105872,49.4
9,0.004311056006888582,0.00416926344331614,0.7996852643832943,0.8978619932478017,0.8459346297693637,0.7330040841623264,49.4
10,0.0043930211914640326,0.004064927762016168,0.7929918938125804,0.9061545279071452,0.8458049123802476,0.7328093157323301,49.5
11,0.005529065585751842,0.004589656877953985,0.7744768184765906,0.887976925491466,0.8273523959755591,0.7055422218372732,49.5
12,0.004557060873160047,0.004384537501366026,0.8416950390668576,0.8599962787632427,0.8507472464206938,0.7402612208420404,49.6
13,0.004250936341253822,0.004112510336028663,0.8105440896911029,0.8871907787185026,0.8471372715486143,0.7348119170150937,49.6
14,0.003997258777359946,0.004222579167482365,0.7783612667014087,0.9100753195363509,0.8390808210172883,0.7227728133086376,49.5
15,0.0037981009827654072,0.004234949109054753,0.7575174283455531,0.9131961162787064,0.8281036277037765,0.7066355415719766,49.5
16,0.0039551094405642535,0.003980407743597425,0.8142009893542167,0.8920223501456538,0.8513369418889255,0.7411546283110308,49.4
17,0.003733738304298321,0.0036285744337334336,0.8220128454101204,0.899993892626696,0.8592376837888817,0.7532135937332842,49.4
18,0.003720128827734624,0.004073582979422952,0.7947256606594384,0.9082821663279205,0.8477179414695675,0.7356861414215785,49.5
19,0.0037632181157351697,0.0051531504989270616,0.7760444359926787,0.8810209113621289,0.8252074999301571,0.7024283010668672,49.4
20,0.003976171650752837,0.003946610629569136,0.7438403763655863,0.9299317394509329,0.8265411623613325,0.7043631492218065,49.5
21,0.0036930596848702276,0.003322680823742985,0.8215253602115974,0.9138430717531144,0.8652286682994313,0.7624696219658629,49.5
22,0.0034267628665851967,0.0037290011786978994,0.8305936675026943,0.8948647642908985,0.8615322082476278,0.7567471073744872,49.5
23,0.0034590856594805446,0.0037586243876432945,0.8066798687615842,0.9077704962737921,0.8542448352357763,0.7455736282118919,49.6
24,0.0033731668772488447,0.004125729123892086,0.7209313415688298,0.9340389479978468,0.813764399400714,0.6860057133587968,49.6
25,0.003328709384224059,0.003924181339744592,0.7490929297084805,0.9310317768053324,0.8302113749472022,0.7097105897313124,49.6
26,0.003229324723990332,0.0032716994099786234,0.8252389569205687,0.915901114524612,0.8682096205681111,0.7671116810552108,49.4
27,0.0037576518252781417,0.0033147678213225618,0.8300818877018514,0.9121560874178167,0.8691857917636188,0.7686371336978527,49.3
28,0.0032041912859353985,0.003850920463214891,0.8064226326425353,0.9010534508789646,0.8511157526855123,0.7408194121165748,49.3
29,0.0030804002065754807,0.0034164065817634537,0.7987994983530079,0.9204919418180372,0.8553389892862882,0.7472421802442389,49.3
30,0.0033685830358818575,0.0033919666821020655,0.8060848568984045,0.9253288394428372,0.8616006292458472,0.7568526928076785,49.5
31,0.0031478679045428616,0.004283244465788982,0.7469286994817756,0.920189058711742,0.824555570262407,0.7014840935070672,49.4
32,0.0031823766873237,0.0036029725089221643,0.8145316824453525,0.9141796874445188,0.8614836829805631,0.7566722321871261,49.4
33,0.003025701611411867,0.003310993573958143,0.7970354813562066,0.930088684741651,0.858437044768929,0.7519839714798447,49.5
34,0.0029976797866454632,0.003516702197948973,0.7958927576639684,0.9319031427406766,0.8585446486797347,0.7521491293432532,49.6
35,0.003047467895960729,0.003496973527060021,0.8344228196439557,0.9102194819527119,0.8706746430838614,0.7709688246630912,49.4
36,0.00305730785698911,0.0034672747290684924,0.77413128544839,0.9377889462224476,0.8481373711086112,0.7363181596792508,49.5
37,0.0030806367874181167,0.0032973027649916276,0.8229103697536695,0.9174361246869971,0.8676061956664451,0.7661700305549229,49.5
38,0.002911798376616233,0.0036494275897887007,0.8322113910698419,0.9099034608922162,0.8693250322451951,0.7688549380123135,49.4
39,0.003047991682710294,0.0033607438908873632,0.8224472436784994,0.9242405197232649,0.8703777330665821,0.7705033430594403,49.3
40,0.0030030814249347474,0.003418928296412105,0.8418832836503877,0.9067421850477299,0.8731098818326757,0.7747959341879982,49.4
41,0.0028954641285209772,0.0035939571933596426,0.8364901920671015,0.9059681109894371,0.869843987473178,0.7696671767717858,49.0
42,0.002776382750239504,0.0032751026327275667,0.8240141153022795,0.921345908841062,0.8699661083777536,0.7698584217937512,48.9
43,0.0030459208682185744,0.004140862277154156,0.7373559930677548,0.9309170860159616,0.822907593521857,0.6991019473008021,49.0
44,0.003081312168416827,0.0035929153274629755,0.7874186142618561,0.9356872286302298,0.8551738640894095,0.746990164938196,48.7
45,0.0027833335647760127,0.003110365754075417,0.8191405588404956,0.9307896123522336,0.8714033688618132,0.7721123250057952,48.9
46,0.0027846471687856442,0.003340784304590727,0.840989342117212,0.9042985255664588,0.8714956840936922,0.7722572894138995,48.8
47,0.00277325177425204,0.0034063631679259743,0.8484527785827722,0.9137915851758427,0.8799108970726133,0.7855722323991363,48.9
48,0.002644750363886176,0.0032331727202645766,0.8176415569826252,0.9262555978337289,0.8685662076860223,0.7676686109132859,48.8
49,0.0026373921164368104,0.0034402318524513475,0.8153782344263957,0.92561290331744,0.8670056940638055,0.7652339376475485,48.8
50,0.00272830284902247,0.0034497244923130665,0.8374594726712669,0.9185500101552835,0.8761324066298485,0.7795690629379058,48.9



===== results/C1/metrics.json =====
{
  "val": {
    "precision": 0.8983193628819444,
    "recall": 0.8769438846018915,
    "f1": 0.8875029354833319,
    "iou": 0.7977575526178252,
    "tp": 2469709,
    "fp": 279546,
    "fn": 346559,
    "threshold": 0.56
  },
  "threshold": 0.56,
  "test": {
    "precision": 0.8950875410819255,
    "recall": 0.8696149883786303,
    "f1": 0.8821674232809712,
    "iou": 0.789176699314165,
    "tp": 5945909,
    "fp": 696915,
    "fn": 891495,
    "threshold": 0.56
  },
  "parameters": 14337617,
  "checkpoint_mb": 57.46,
  "cpu_ms_per_tile": 104.3
}


===== results/C2/config.json =====
{
  "seed": 42,
  "img_size": 256,
  "batch_size": 16,
  "learning_rate": 0.0003,
  "weight_decay": 0.01,
  "max_epochs": 50,
  "patience": 10,
  "num_workers": 2,
  "pretrained": true,
  "focal_gamma": 2.0,
  "focal_alpha": 0.75,
  "model": "siamese_diff",
  "loss": "focal",
  "run_id": "C2",
  "versions": {
    "torch": "2.11.0+cu130",
    "segmentation_models_pytorch": "0.5.0",
    "datasets": "4.8.5"
  }
}


===== results/C2/history.csv =====
epoch,train_loss,val_loss,val_precision,val_recall,val_f1,val_iou,seconds
1,0.013194837137062505,0.0065019022899832635,0.7442866070976133,0.8448968635087286,0.7914069476803648,0.6548167277326548,73.0
2,0.005890270317527088,0.00416647380222912,0.7648609074958661,0.9036650631260945,0.8284894480812784,0.7071975977718367,65.6
3,0.004768782533623429,0.003945614752296933,0.8355813832913956,0.8812758586895849,0.8578205375019917,0.751038313739149,65.7
4,0.004395715588691166,0.003834483264654409,0.8281207553696688,0.8908399342676194,0.8583361373258994,0.7518291201014567,65.8
5,0.003731336761612093,0.003146065884749305,0.8123513211899932,0.9227530902598758,0.8640398664866362,0.7606251672004397,65.8
6,0.004061899606771935,0.0034281615111808605,0.8119259445685343,0.9164145599779566,0.8610117685365459,0.7559443941139375,65.8
7,0.0035555058778767045,0.0032734637869111793,0.8462340783945562,0.9025778086460522,0.8734982941721443,0.7754078752417143,66.1
8,0.003662328544410516,0.0033877165759861327,0.748180251395236,0.9512294284492812,0.8375744605348417,0.7205403117004956,65.9
9,0.0033716767372695628,0.0029335016352547427,0.8079397657359603,0.9394507198888742,0.8687463973183818,0.7679501707300932,66.0
10,0.0033808523300837994,0.0031284881449025193,0.8173313782072371,0.9262623443507507,0.8683941318382298,0.7673998131954608,65.8
11,0.003148698626974438,0.0029392660023290773,0.8357200565155628,0.930007371457546,0.8803463102190958,0.7862666092685888,65.8
12,0.0036077732256999625,0.003290499572386807,0.8487788921714577,0.9010989010989011,0.8741567324907189,0.7764462050074058,66.2
13,0.003451902168013181,0.0032429306080530296,0.8280887412657185,0.913577827110204,0.8687351834575382,0.7679326456140435,66.0
14,0.003161205526421409,0.002798539381529963,0.8198825139657885,0.9401317630282345,0.8758992508255607,0.7791999529124393,65.9
15,0.002972488128737471,0.0029733507706168893,0.8051395786212437,0.9362347617485268,0.8657525772485019,0.7632837067844758,66.3
16,0.0030361370218661824,0.0027656439972076896,0.8662977801129647,0.9179840128851373,0.8913922853019121,0.8040646600990584,66.1
17,0.0028576915415091993,0.00279213674925316,0.8505294736577171,0.9239443831339915,0.88571823909176,0.7948781629251651,66.0
18,0.0037255352869029956,0.0029634745697819653,0.8208564776818102,0.9304537068205156,0.8722257875108679,0.7734046211127328,66.2
19,0.0031300321212699134,0.0027807534225132713,0.8357844697017908,0.9326775718788126,0.881576659817675,0.7882316365768623,66.3
20,0.002760049994764346,0.0028600305569312923,0.8414942352768636,0.929038358565307,0.8831019838920575,0.7906737868238009,66.2
21,0.002780648328438359,0.002817792887320536,0.8639832779969624,0.9196518229088992,0.8909488226254064,0.8033432909151308,66.2
22,0.0028627781233611844,0.002776321699755613,0.8105858167166796,0.9460193419092217,0.8730816451559467,0.7747514639396982,66.2
23,0.002720559481203636,0.0027834953609833235,0.8534658402349165,0.9250007456676709,0.887794625861387,0.798229038003859,66.1
24,0.0026097712459657255,0.002698822416894231,0.8164092790171652,0.9454554751181351,0.8762064409000063,0.7796862989691175,66.1
25,0.002607653969109608,0.0026199442588747957,0.815827393975549,0.9478742790103782,0.8769077159770428,0.7807975608521924,66.2
26,0.0028411850122407683,0.003102979212677326,0.8108161823977045,0.934337570146023,0.868205475411329,0.7671052090721693,66.2



===== results/C2/metrics.json =====
{
  "val": {
    "precision": 0.895985605777594,
    "recall": 0.8950575726457851,
    "f1": 0.8955213487804414,
    "iou": 0.810809106895468,
    "tp": 2520722,
    "fp": 292629,
    "fn": 295546,
    "threshold": 0.54
  },
  "threshold": 0.54,
  "test": {
    "precision": 0.8916164474955409,
    "recall": 0.8881487769334677,
    "f1": 0.8898792340332246,
    "iou": 0.8016057903918694,
    "tp": 6072632,
    "fp": 738180,
    "fn": 764772,
    "threshold": 0.54
  },
  "parameters": 14328209,
  "checkpoint_mb": 57.43,
  "cpu_ms_per_tile": 120.2
}


===== results/C3/config.json =====
{
  "seed": 42,
  "img_size": 256,
  "batch_size": 16,
  "learning_rate": 0.0003,
  "weight_decay": 0.01,
  "max_epochs": 50,
  "patience": 10,
  "num_workers": 2,
  "pretrained": true,
  "focal_gamma": 2.0,
  "focal_alpha": 0.75,
  "model": "siamese_diff",
  "loss": "bce_dice",
  "run_id": "C3",
  "versions": {
    "torch": "2.11.0+cu130",
    "segmentation_models_pytorch": "0.5.0",
    "datasets": "4.8.5"
  }
}


===== results/C3/history.csv =====
epoch,train_loss,val_loss,val_precision,val_recall,val_f1,val_iou,seconds
1,0.6481470078364149,0.5715202335268259,0.8810897950353471,0.7172840084821474,0.7907932657865913,0.6539768952750695,68.5
2,0.27617662376514424,0.4421013768296689,0.8425769943598486,0.8368386815459324,0.839698034473495,0.7236892286849389,66.6
3,0.23671161979101263,0.41410389519296587,0.9111911150466601,0.8118797642837968,0.8586734725492335,0.7523468980144897,66.0
4,0.2087115183606878,0.4081131592974998,0.8840455118758783,0.827780239664691,0.854988196125131,0.7467068839218423,65.9
5,0.1954872291870751,0.3837992793414742,0.8930443510221232,0.8543039937960449,0.8732447173200474,0.7750083187922241,66.0
6,0.1909566272956294,0.35590056379442103,0.8881260392684979,0.8828208110875811,0.8854654787379626,0.7944711104464582,66.0
7,0.1842066233994456,0.35333883004204836,0.8854796959695626,0.8779601231132833,0.8817038772460962,0.7884350659061768,66.0
8,0.17128806725681364,0.35387310753867496,0.9009868318076939,0.8686705242540838,0.8845336085559077,0.7929719939036288,66.0
9,0.16950103863738142,0.34235319423896726,0.8972565571516918,0.8830107788037218,0.890076670301953,0.801926265072829,65.7
10,0.1740974981404908,0.3569433771481272,0.9032903852177334,0.8632360272530881,0.8828091084136533,0.7902043554616842,65.9
11,0.1694611175120011,0.32492145284777507,0.9015003796909935,0.8932285563731861,0.8973454058050242,0.8138046225256573,65.9
12,0.17846950403674766,0.34547233185730875,0.9040067988139154,0.8657034770838571,0.8844406225122248,0.7928225429864371,65.8
13,0.1572348399440179,0.34940773391281255,0.9223980405116442,0.8676997359626285,0.8942132063654932,0.8086669252274099,66.2
14,0.15669058087944715,0.3673097628634423,0.8691237642613042,0.8963646215488015,0.8825340345398882,0.7897636812379415,66.0
15,0.16329618123871786,0.3298300688620657,0.8893437723910077,0.8929178615103393,0.8911272332700314,0.8036334374934088,66.2
16,0.1586679520572091,0.3430783580406569,0.9103021187374876,0.8737900654341135,0.8916724762916571,0.8045207370725744,65.9
17,0.15054172822819636,0.34930309368064627,0.9192480614762774,0.8727919359947278,0.8954178437618961,0.8106394247861449,65.7
18,0.14979394023549986,0.3073583104123827,0.9071911085575998,0.8880955221591127,0.897541760148825,0.8141276718744355,66.1
19,0.15708025803302858,0.32006091604125686,0.8951496379960896,0.8944471903952322,0.8947982763342656,0.8096243945099882,65.9
20,0.15823299592142706,0.35591605195077136,0.9195840528167538,0.8566109475376633,0.8869811779300172,0.7969148053403241,66.1
21,0.1600935073686881,0.3423617303487845,0.9144071872487206,0.8641169803442001,0.8885510715547987,0.7994529022559651,66.1
22,0.14971859066805862,0.3142767833196558,0.9086926983874342,0.8838579993097248,0.8961033140271731,0.8117637505519527,66.0
23,0.144266672214275,0.3090479045640677,0.9061049731700933,0.8838576442298816,0.894843053397848,0.8096977141111746,66.1
24,0.138922285422817,0.31873495496984106,0.9036713838652198,0.8933844364243744,0.8984984671841345,0.815703328970613,66.0
25,0.14679430881599048,0.34114374802447855,0.9059436120457067,0.8764520990189855,0.890953872298094,0.8033515018390364,66.0
26,0.15212909289140691,0.32525926594098564,0.8790840984852712,0.9005194107947113,0.8896726605436358,0.8012706063594139,66.1
27,0.14315220932602077,0.3063226970843971,0.9161997544315148,0.8881320953829678,0.9019476187557021,0.8214067326493362,65.8
28,0.1459704509995005,0.3142940631369129,0.9111650759791206,0.8930353929384561,0.9020091455213843,0.82150879658256,65.8
29,0.13463301040433548,0.3057852193887811,0.915177801084095,0.8945242427212183,0.9047331656305402,0.8260390411176752,66.0
30,0.15348603286117585,0.3225563953164965,0.8997819342358248,0.894168097638435,0.896966232202694,0.8131811177402876,65.8
31,0.15084847579668234,0.3031422620260855,0.9062089895606502,0.8895641323908094,0.8978094211447518,0.8145682229267739,66.1
32,0.1385894113782424,0.312657646369189,0.9165358966495266,0.8722788456212264,0.8938598894651295,0.808089211259961,65.9
33,0.13438241889381464,0.3010772612178698,0.9005993147955774,0.9028771409539149,0.901736789405175,0.8210570842273682,65.8
34,0.13760580379213835,0.2951985361723928,0.9041517093588579,0.8964864139350375,0.9003027461104791,0.8186823627377418,66.1
35,0.13414710255020912,0.3224404170177877,0.9421151268361934,0.8450175906554348,0.8909286331197043,0.8033104629017657,65.9
36,0.1389965113957186,0.31081875288509764,0.8969782034757765,0.8942916654238872,0.895632919821319,0.8109920477495672,65.9
37,0.14033954219708034,0.29795876423304435,0.9050474320186467,0.8966035902833112,0.9008057241716003,0.819514569881393,65.9
38,0.1317269980471145,0.28784677031217143,0.9048497087312274,0.9024329360700047,0.9036397064967305,0.8242178340929087,65.6
39,0.1278002813777274,0.3023975560790859,0.9181527138533139,0.8809616130283056,0.8991727581920967,0.8168155038708648,66.1



===== results/C3/metrics.json =====
{
  "val": {
    "precision": 0.908509800693582,
    "recall": 0.9013875810114662,
    "f1": 0.904934677347197,
    "iou": 0.8263750651467866,
    "tp": 2538549,
    "fp": 255641,
    "fn": 277719,
    "threshold": 0.39
  },
  "threshold": 0.39,
  "test": {
    "precision": 0.9049952996315702,
    "recall": 0.8899773949294206,
    "f1": 0.8974235225193371,
    "iou": 0.8139331292192167,
    "tp": 6085135,
    "fp": 638806,
    "fn": 752269,
    "threshold": 0.39
  },
  "parameters": 14328209,
  "checkpoint_mb": 57.43,
  "cpu_ms_per_tile": 111.9
}


===== results/C3/tables/false_alarm_rate.csv =====
min_predicted_pixels,tiles_without_change,tiles_flagged,false_alarm_rate
1,1113,38,0.0341
100,1113,27,0.0243



===== results/C3/tables/recall_by_change_size.csv =====
gt_pixels_per_tile,tiles,gt_pixels,tp_pixels,pooled_recall
1-500,104,24187,8420,0.3481
501-2000,173,199012,136918,0.688
2001-10000,368,1975687,1708723,0.8649
over 10000,290,4638518,4231074,0.9122



===== results/C3/tables/scenes.csv =====
scene,category,tile_index,gt_pixels,pred_pixels,tile_f1
1,best,570,44248,44803,0.9919
2,best,40,13553,13370,0.9879
3,best,44,2123,2102,0.9875
4,best,46,20826,20661,0.9855
5,median,886,8722,8634,0.9094
6,median,1020,3579,3429,0.9095
7,median,789,8632,8787,0.9096
8,median,644,22331,20758,0.9097
9,worst,10,1131,0,0.0
10,worst,25,1722,0,0.0
11,worst,58,3712,0,0.0
12,worst,115,880,0,0.0
13,false_alarm,874,0,4176,0.0
14,false_alarm,274,0,1785,0.0



===== results/C3/tables/test_verification.csv =====
split,tiles,precision,recall,f1,iou,tp,fp,fn
test,2048,0.9049952996315702,0.8899773949294206,0.8974235225193371,0.8139331292192167,6085135,638806,752269



===== results/C3/tables/threshold_curve_val.csv =====
threshold,precision,recall,f1,iou
0.05,0.8568235376951533,0.9376703495548009,0.895425759659317,0.8106524006780581
0.06,0.862307499810022,0.934787101227582,0.8970856933728523,0.8133775108206316
0.07,0.8666146084644525,0.9323658117764361,0.8982886348591652,0.8153575094910039
0.08,0.8702531960932689,0.930239948754877,0.8992472877266606,0.8169385164352511
0.09,0.8733333578294727,0.9283459528709626,0.8999997762454223,0.8181814483396161
0.1,0.8760619851203754,0.9266749471286113,0.9006579709109596,0.8192700243228955
0.11,0.8784354976559774,0.9251562706390158,0.9011907498076465,0.8201521325470161
0.12,0.8806770305958328,0.9237157117149363,0.90168308820178,0.8209680453026065
0.13,0.8826159607555601,0.9223944596181898,0.9020668944425712,0.8216046040296646
0.14,0.8843653921478057,0.9211701443186515,0.9023926469035736,0.822145227396538
0.15,0.8859793456280257,0.9200328235807104,0.9026850348959428,0.8226307519740624
0.16,0.8875298881842388,0.9189182279527375,0.9029513605399453,0.8230732239769787
0.17,0.8889509047553216,0.9178611552593716,0.9031747379425261,0.8234445076951551
0.18,0.8902839592877108,0.9168960482454085,0.9033940622234538,0.8238092017403766
0.19,0.8915069983555645,0.9159217091555207,0.9035494570431665,0.8240676817091408
0.2,0.8926998987372118,0.9149775518523096,0.9037014514055072,0.824320576328497
0.21,0.8938346437938475,0.9141122222743006,0.9038597183567381,0.8245839820809528
0.22,0.8948932126731469,0.9132625162093948,0.9039845562966744,0.8247918051612502
0.23,0.8959334138975338,0.9124245277793165,0.9041037764228743,0.8249903202255596
0.24,0.8969162312279843,0.9116206270141904,0.9042086517230067,0.82516498523626
0.25,0.8978553487473433,0.9108309294427945,0.904296595452754,0.8253114772664387
0.26,0.898724150324792,0.9100710585782319,0.9043620138201685,0.8254204629883395
0.27,0.8996030872010289,0.9093307171050482,0.9044407467505234,0.8255516477706821
0.28,0.9004480047408058,0.9085829189551563,0.9044971711630602,0.8256456737070553
0.29,0.9012490068643562,0.9078752448275519,0.9045499909609389,0.8257337016724464
0.3,0.9020210393715021,0.907189230570386,0.9045977532418239,0.8258133082335418
0.31,0.9028204297622601,0.9065159991875773,0.9046644403748788,0.8259244689221086
0.32,0.9035833357831686,0.9058456084435146,0.9047130578888135,0.8260055179193151
0.33,0.9043343890478136,0.9051936818513011,0.9047638314228462,0.8260901688429861
0.34,0.9050697672105125,0.9045485017761093,0.9048090594173521,0.8261655807123355
0.35,0.9057905858902571,0.903916459655118,0.9048525523534272,0.8262381054696502
0.36,0.9064666707050695,0.9032872581728727,0.9048741716106511,0.8262741578668548
0.37,0.9071607890017932,0.9026534406526652,0.9049015020442133,0.826319736291655
0.38,0.9078299627580286,0.9020015140604516,0.904906353332603,0.826327826927337
0.39,0.908509800693582,0.9013875810114662,0.904934677347197,0.8263750651467866
0.4,0.9091623613657257,0.9007356544192527,0.9049293909335936,0.8263662483874751
0.41,0.9097759094493149,0.9001043224579479,0.9049142745765937,0.8263410375719359
0.42,0.9103948191220971,0.8994918097283355,0.9049104738008519,0.826334698809172
0.43,0.9110441635542171,0.8988672242840525,0.904914731181681,0.8263417990803158
0.44,0.9116709420406327,0.898249030276948,0.9049102193961304,0.8263342745259956
0.45,0.9122679131480668,0.8976390031062385,0.9048943376809324,0.8263077882043536
0.46,0.9128503288285033,0.8970105117836796,0.9048611056388023,0.8262523688071678
0.47,0.9134376541175134,0.8963937380959482,0.9048354413728921,0.8262095721095911
0.48,0.9140258476423111,0.895795428560066,0.9048188201453814,0.8261818562892881
0.49,0.914599893338751,0.89515415436315,0.9047725519850671,0.826104708775278
0.5,0.915177801084095,0.8945242427212183,0.9047331656305402,0.8260390411176752
0.51,0.9157614330083441,0.8938925556800702,0.9046948564331511,0.8259751739017882
0.52,0.9163126529592365,0.8932615787986087,0.9046402990170792,0.8258842261636067
0.53,0.9168914571823306,0.8926508414682125,0.9046087857677472,0.8258316974011674
0.54,0.9174427819633995,0.892014183309259,0.9045498064804649,0.825733394207789
0.55,0.9180189560044718,0.8913445027248827,0.9044851059460014,0.8256255673520938
0.56,0.9186210841610791,0.8906805034179985,0.9044350541755297,0.8255421621717687
0.57,0.9191719280180392,0.8900239607878228,0.9043631428541018,0.8254223440510583
0.58,0.9197247302162236,0.8893610267204684,0.9042880662002036,0.8252972686573213
0.59,0.9203033352834474,0.8886810488206378,0.9042158024353265,0.8251768956377558
0.6,0.9208743031766565,0.8879957447231585,0.904136218735228,0.8250443478401439
0.61,0.9214772765405721,0.8872958823521057,0.9040636070208241,0.8249234287796868
0.62,0.9220635057795976,0.8866073825360371,0.9039879136359341,0.8247973949218417
0.63,0.9226537745813006,0.8859018388874922,0.9039043858765631,0.8246583365808174
0.64,0.9232418462933286,0.8851561712166598,0.9037979580371763,0.8244811845258609
0.65,0.923845912181798,0.8844087281466111,0.9036972669377566,0.8243136130961817
0.66,0.9244554567625147,0.8836424658448698,0.9035883390644825,0.8241323685790539
0.67,0.9250573699985416,0.8828648409881446,0.9034687697353456,0.8239334592570501
0.68,0.925657180375174,0.8820719476981594,0.9033391334071524,0.8237178520044075
0.69,0.9262730322133765,0.8812925474422179,0.9032231299092248,0.8235249616765434
0.7,0.9269005115629678,0.8804502980540204,0.9030785028889703,0.8232845333667129
0.71,0.9275212656258074,0.8795931353124063,0.9029216276259748,0.8230238152194137
0.72,0.9281604442499138,0.8787178634987863,0.9027626919397393,0.8227597487873237
0.73,0.9288116705653212,0.8778024676628787,0.9025869544184144,0.8224678557015687
0.74,0.9294846773328415,0.876815700778477,0.9023823153606472,0.8221280760952255
0.75,0.9301522132116211,0.8758775798326012,0.9021993684948958,0.821824421122772
0.76,0.9308244078302895,0.8748794503932155,0.901985275853971,0.8214691989267101
0.77,0.93150356188443,0.8738166964223575,0.9017384715052487,0.8210598733629029
0.78,0.932245059891198,0.8727482611740076,0.9015160837580846,0.8206912003248182
0.79,0.9329564899440437,0.8715747222920546,0.9012216448458542,0.820203310902883
0.8,0.9337269036468868,0.8703781032202901,0.9009402980740852,0.8197373595768646
0.81,0.934517730255459,0.8691140189783074,0.9006300323709142,0.8192237907983092
0.82,0.9353408598993914,0.8677320482283646,0.9002689092533039,0.8186264049714542
0.83,0.9362101860478681,0.8663095983762908,0.8999045417191048,0.8180240495905454
0.84,0.937122379890736,0.8647731678945327,0.8994953011111501,0.8173479877181319
0.85,0.9380439555859805,0.863156134288356,0.8990432534928885,0.8166017932540833
0.86,0.9390288132490084,0.8614165981362569,0.8985498818745328,0.8157880843517037
0.87,0.9401070328671681,0.8595385808452889,0.8980193197108313,0.8149138508264806
0.88,0.9412489432597217,0.857495451427208,0.8974223240277067,0.8139311574908561
0.89,0.9424553635535897,0.8552580933348672,0.8967419965595496,0.8128125912190151
0.9,0.9437628233770287,0.8527469686833782,0.895949346168403,0.8115110869768698
0.91,0.9452263719668715,0.849885735306441,0.8950242237409114,0.8099944297159426
0.92,0.9468299588791134,0.8466143847105461,0.8939222072066245,0.8081910811616997
0.93,0.9486741142608411,0.8427564422135961,0.8925841065567528,0.8060062275081443
0.94,0.9507992880179905,0.8381656149201709,0.8909367295002845,0.8033236274237548
0.95,0.9533321892154144,0.8323781685549813,0.8887588048427156,0.7997892885143817



===== results/C3/tables/tile_stats.csv =====
index,gt_pixels,pred_pixels,tp,fp,fn,f1
0,0,0,0,0,0,0.0
1,447,371,371,0,76,0.9070904645476773
2,16089,15604,14995,609,1094,0.946265736913514
3,20416,20334,19375,959,1041,0.950920245398773
4,7219,7283,6812,471,407,0.9394566266721831
5,18886,18260,17356,904,1530,0.9344747752113283
6,18843,18288,17422,866,1421,0.9384072607794026
7,15523,15150,14483,667,1040,0.9443484497766765
8,0,0,0,0,0,0.0
9,0,0,0,0,0,0.0
10,1131,0,0,0,1131,0.0
11,0,0,0,0,0,0.0
12,2134,1908,1845,63,289,0.912914398812469
13,11766,11599,10986,613,780,0.9403809116199444
14,219,0,0,0,219,0.0
15,6170,6018,5563,455,607,0.9128651132261241
16,0,0,0,0,0,0.0
17,211,0,0,0,211,0.0
18,1154,1033,994,39,160,0.909007773205304
19,5610,5012,4764,248,846,0.8970062135191113
20,0,0,0,0,0,0.0
21,486,100,0,100,486,0.0
22,7075,6493,6369,124,706,0.9388266509433962
23,3487,3414,3223,191,264,0.9340675264454427
24,1686,1050,1050,0,636,0.7675438596491229
25,1722,0,0,0,1722,0.0
26,11686,11292,11081,211,605,0.9644877709113064
27,0,0,0,0,0,0.0
28,7895,7203,7159,44,736,0.9483375281494237
29,8364,7003,6592,411,1772,0.8579423439838615
30,0,0,0,0,0,0.0
31,0,222,0,222,0,0.0
32,0,0,0,0,0,0.0
33,2364,2477,2259,218,105,0.9332782482958066
34,0,0,0,0,0,0.0
35,0,0,0,0,0,0.0
36,16166,15586,15430,156,736,0.971907281431091
37,2852,2701,2701,0,151,0.9728074914460652
38,0,0,0,0,0,0.0
39,0,0,0,0,0,0.0
40,13553,13370,13298,72,255,0.9878542510121457
41,11983,11578,11173,405,810,0.9484317304019354
42,2443,2344,2340,4,103,0.9776477961144767
43,18579,18667,18292,375,287,0.9822262793320088
44,2123,2102,2086,16,37,0.9874556213017751
45,0,0,0,0,0,0.0
46,20826,20661,20443,218,383,0.985513534360161
47,14601,13265,13199,66,1402,0.9473193138591832
48,3312,2608,2397,211,915,0.8097972972972973
49,5097,1706,1444,262,3653,0.4245185947376158
50,0,0,0,0,0,0.0
51,0,453,0,453,0,0.0
52,4869,4578,4520,58,349,0.9569175399597756
53,0,0,0,0,0,0.0
54,0,0,0,0,0,0.0
55,0,323,0,323,0,0.0
56,0,0,0,0,0,0.0
57,0,0,0,0,0,0.0
58,3712,0,0,0,3712,0.0
59,1218,240,228,12,990,0.31275720164609055
60,0,0,0,0,0,0.0
61,0,0,0,0,0,0.0
62,0,0,0,0,0,0.0
63,0,0,0,0,0,0.0
64,0,0,0,0,0,0.0
65,0,0,0,0,0,0.0
66,0,0,0,0,0,0.0
67,0,0,0,0,0,0.0
68,0,0,0,0,0,0.0
69,0,0,0,0,0,0.0
70,0,0,0,0,0,0.0
71,0,0,0,0,0,0.0
72,18143,18232,17667,565,476,0.971381443298969
73,906,260,31,229,875,0.05317324185248713
74,0,0,0,0,0,0.0
75,0,0,0,0,0,0.0
76,0,0,0,0,0,0.0
77,0,0,0,0,0,0.0
78,0,0,0,0,0,0.0
79,0,0,0,0,0,0.0
80,0,0,0,0,0,0.0
81,2515,3223,2304,919,211,0.8030672708260718
82,1544,1588,1380,208,164,0.8812260536398467
83,1168,1194,1123,71,45,0.9508890770533446
84,0,0,0,0,0,0.0
85,13007,12757,11646,1111,1361,0.904052165812762
86,2101,2454,1574,880,527,0.6911086717892426
87,6874,6863,6314,549,560,0.9192691271747835
88,8831,8672,8054,618,777,0.9202993772496143
89,13660,13840,12720,1120,940,0.9250909090909091
90,0,0,0,0,0,0.0
91,0,0,0,0,0,0.0
92,0,0,0,0,0,0.0
93,3150,2886,2742,144,408,0.9085487077534792
94,0,0,0,0,0,0.0
95,35,0,0,0,35,0.0
96,707,466,411,55,296,0.7007672634271099
97,0,0,0,0,0,0.0
98,0,0,0,0,0,0.0
99,0,411,0,411,0,0.0
100,17528,18177,16587,1590,941,0.9291135695280773
101,0,0,0,0,0,0.0
102,787,107,57,50,730,0.12751677852348994
103,1586,3280,1437,1843,149,0.5906288532675709
104,0,0,0,0,0,0.0
105,0,0,0,0,0,0.0
106,0,0,0,0,0,0.0
107,0,0,0,0,0,0.0
108,0,0,0,0,0,0.0
109,0,0,0,0,0,0.0
110,3572,3842,3321,521,251,0.8958726733207445
111,0,0,0,0,0,0.0
112,315,0,0,0,315,0.0
113,0,0,0,0,0,0.0
114,772,818,750,68,22,0.9433962264150944
115,880,0,0,0,880,0.0
116,331,2,2,0,329,0.012012012012012012
117,0,0,0,0,0,0.0
118,0,0,0,0,0,0.0
119,0,0,0,0,0,0.0
120,0,0,0,0,0,0.0
121,0,0,0,0,0,0.0
122,0,0,0,0,0,0.0
123,0,0,0,0,0,0.0
124,0,0,0,0,0,0.0
125,0,0,0,0,0,0.0
126,0,0,0,0,0,0.0
127,0,67,0,67,0,0.0
128,0,0,0,0,0,0.0
129,0,0,0,0,0,0.0
130,0,0,0,0,0,0.0
131,0,0,0,0,0,0.0
132,0,0,0,0,0,0.0
133,0,0,0,0,0,0.0
134,0,0,0,0,0,0.0
135,0,0,0,0,0,0.0
136,0,0,0,0,0,0.0
137,0,0,0,0,0,0.0
138,0,0,0,0,0,0.0
139,0,0,0,0,0,0.0
140,0,0,0,0,0,0.0
141,0,0,0,0,0,0.0
142,0,0,0,0,0,0.0
143,0,0,0,0,0,0.0
144,0,0,0,0,0,0.0
145,0,0,0,0,0,0.0
146,3922,4130,3836,294,86,0.9528067560854446
147,0,0,0,0,0,0.0
148,0,0,0,0,0,0.0
149,0,0,0,0,0,0.0
150,0,0,0,0,0,0.0
151,0,0,0,0,0,0.0
152,0,0,0,0,0,0.0
153,769,15,15,0,754,0.03826530612244898
154,0,0,0,0,0,0.0
155,0,0,0,0,0,0.0
156,0,0,0,0,0,0.0
157,0,0,0,0,0,0.0
158,0,0,0,0,0,0.0
159,0,0,0,0,0,0.0
160,0,0,0,0,0,0.0
161,1202,1184,1135,49,67,0.9513830678960603
162,11879,13122,11426,1696,453,0.9140434382624695
163,9790,10556,9380,1176,410,0.9220485599134965
164,0,0,0,0,0,0.0
165,0,0,0,0,0,0.0
166,7261,7845,6998,847,263,0.9265192638686615
167,19708,21035,18473,2562,1235,0.9068060771175417
168,7398,7572,6845,727,553,0.9144956579826319
169,16909,18507,16191,2316,718,0.9143325050824486
170,0,0,0,0,0,0.0
171,3006,5995,2913,3082,93,0.6472614153982891
172,14743,15666,14008,1658,735,0.9213061922457167
173,9834,10862,9205,1657,629,0.889543873212215
174,0,194,0,194,0,0.0
175,0,0,0,0,0,0.0
176,0,0,0,0,0,0.0
177,0,0,0,0,0,0.0
178,0,0,0,0,0,0.0
179,0,0,0,0,0,0.0
180,0,0,0,0,0,0.0
181,2733,2718,2500,218,233,0.91726288754357
182,62,0,0,0,62,0.0
183,159,39,39,0,120,0.3939393939393939
184,5833,4735,3932,803,1901,0.7441332323996972
185,0,0,0,0,0,0.0
186,0,0,0,0,0,0.0
187,0,0,0,0,0,0.0
188,0,0,0,0,0,0.0
189,0,0,0,0,0,0.0
190,0,0,0,0,0,0.0
191,0,0,0,0,0,0.0
192,0,0,0,0,0,0.0
193,0,0,0,0,0,0.0
194,0,0,0,0,0,0.0
195,0,0,0,0,0,0.0
196,12,104,0,104,12,0.0
197,1782,875,803,72,979,0.6044410989838164
198,3186,21,21,0,3165,0.013096351730589336
199,0,0,0,0,0,0.0
200,0,0,0,0,0,0.0
201,15429,14795,13261,1534,2168,0.8775145579671784
202,0,0,0,0,0,0.0
203,625,97,97,0,528,0.26869806094182824
204,0,0,0,0,0,0.0
205,2540,2378,2061,317,479,0.8381455876372509
206,4859,4710,4363,347,496,0.9119030201692967
207,2653,2427,2329,98,324,0.9169291338582677
208,0,0,0,0,0,0.0
209,1577,980,919,61,658,0.7188111067657411
210,4000,5118,3761,1357,239,0.8249616143891204
211,0,177,0,177,0,0.0
212,0,0,0,0,0,0.0
213,0,0,0,0,0,0.0
214,3018,2372,2371,1,647,0.8797773654916512
215,0,0,0,0,0,0.0
216,0,0,0,0,0,0.0
217,0,0,0,0,0,0.0
218,0,0,0,0,0,0.0
219,0,0,0,0,0,0.0
220,350,277,257,20,93,0.8197767145135566
221,0,0,0,0,0,0.0
222,0,0,0,0,0,0.0
223,0,0,0,0,0,0.0
224,0,0,0,0,0,0.0
225,0,0,0,0,0,0.0
226,0,0,0,0,0,0.0
227,0,0,0,0,0,0.0
228,0,0,0,0,0,0.0
229,10131,9487,7914,1573,2217,0.8068100723825059
230,18350,18455,16447,2008,1903,0.8937372639587012
231,21846,8748,8436,312,13410,0.5514806824867621
232,0,0,0,0,0,0.0
233,272,0,0,0,272,0.0
234,80,0,0,0,80,0.0
235,1471,0,0,0,1471,0.0
236,0,0,0,0,0,0.0
237,0,0,0,0,0,0.0
238,2497,1293,1263,30,1234,0.666490765171504
239,1373,1217,1201,16,172,0.9274131274131274
240,0,0,0,0,0,0.0
241,3058,3230,2186,1044,872,0.69529262086514
242,0,0,0,0,0,0.0
243,1955,1786,1740,46,215,0.9302325581395349
244,1158,313,277,36,881,0.37661454792658056
245,568,615,548,67,20,0.926458157227388
246,1076,370,366,4,710,0.5062240663900415
247,1345,942,823,119,522,0.719720157411456
248,172,81,76,5,96,0.6007905138339921
249,0,0,0,0,0,0.0
250,185,0,0,0,185,0.0
251,16983,18219,15842,2377,1141,0.9000624964490654
252,1483,1569,1458,111,25,0.9554390563564875
253,2113,2136,1735,401,378,0.8166627441751
254,948,1165,924,241,24,0.8745858968291529
255,3746,4533,3554,979,192,0.8585577968353666
256,10008,9426,9157,269,851,0.942369043943604
257,0,0,0,0,0,0.0
258,6225,5684,5536,148,689,0.9297170207406164
259,0,0,0,0,0,0.0
260,24121,22338,21752,586,2369,0.936395531543942
261,22989,21173,20350,823,2639,0.9216068112857208
262,10385,9573,9370,203,1015,0.9389718408658182
263,1682,1503,1419,84,263,0.8910518053375196
264,4434,4729,4269,460,165,0.9317908981774528
265,8398,8382,7961,421,437,0.9488676996424315
266,23348,22373,21463,910,1885,0.9388683537105488
267,14167,13250,12819,431,1348,0.9351132509027246
268,626,463,463,0,163,0.8503213957759412
269,1527,1717,1499,218,28,0.9241676942046856
270,25287,23092,22439,653,2848,0.9276338907377167
271,27622,25353,24625,728,2997,0.929683813119396
272,0,293,0,293,0,0.0
273,10105,9931,9858,73,247,0.9840287482531443
274,0,1785,0,1785,0,0.0
275,0,0,0,0,0,0.0
276,325,0,0,0,325,0.0
277,0,0,0,0,0,0.0
278,0,0,0,0,0,0.0
279,0,0,0,0,0,0.0
280,2239,16,16,0,2223,0.014190687361419069
281,0,0,0,0,0,0.0
282,0,106,0,106,0,0.0
283,0,0,0,0,0,0.0
284,67,1354,0,1354,67,0.0
285,0,0,0,0,0,0.0
286,0,0,0,0,0,0.0
287,0,17,0,17,0,0.0
288,0,0,0,0,0,0.0
289,0,0,0,0,0,0.0
290,0,0,0,0,0,0.0
291,0,0,0,0,0,0.0
292,0,0,0,0,0,0.0
293,0,0,0,0,0,0.0
294,0,0,0,0,0,0.0
295,0,0,0,0,0,0.0
296,0,0,0,0,0,0.0
297,0,0,0,0,0,0.0
298,0,0,0,0,0,0.0
299,0,0,0,0,0,0.0
300,0,0,0,0,0,0.0
301,0,0,0,0,0,0.0
302,0,0,0,0,0,0.0
303,0,0,0,0,0,0.0
304,7608,7137,6803,334,805,0.9227534757544931
305,9573,9443,8962,481,611,0.9425746739587716
306,11830,12046,11245,801,585,0.9419500753895125
307,14747,14610,13831,779,916,0.942262492761522
308,122,174,0,174,122,0.0
309,265,0,0,0,265,0.0
310,674,667,580,87,94,0.8650260999254288
311,14724,14380,13798,582,926,0.9481858163826278
312,12924,12710,11932,778,992,0.9309510805960833
313,4428,4424,4234,190,194,0.956619972887483
314,18569,18655,17560,1095,1009,0.9434773264560499
315,15679,15243,14393,850,1286,0.9309229674665287
316,17190,17423,16321,1102,869,0.943056077196429
317,6697,8241,6525,1716,172,0.8736109251573169
318,12830,12859,11453,1406,1377,0.8916656934874849
319,1625,1366,1347,19,278,0.9007021063189569
320,0,0,0,0,0,0.0
321,813,922,758,164,55,0.8737752161383285
322,10181,9490,8926,564,1255,0.9075288495755173
323,521,0,0,0,521,0.0
324,0,0,0,0,0,0.0
325,7426,7151,6867,284,559,0.9421691706112368
326,10006,9751,9344,407,662,0.9458925950296098
327,641,752,641,111,0,0.9203158650394831
328,5962,3878,3506,372,2456,0.7126016260162602
329,14938,16172,14362,1810,576,0.9233044037287046
330,762,507,507,0,255,0.7990543735224587
331,3262,2866,2783,83,479,0.908289817232376
332,2543,2145,2048,97,495,0.8737201365187713
333,10174,10709,9596,1113,578,0.9190250442944021
334,0,0,0,0,0,0.0
335,11308,10794,10350,444,958,0.9365668265315356
336,0,0,0,0,0,0.0
337,0,0,0,0,0,0.0
338,1979,2127,1905,222,74,0.9279103750608865
339,689,760,671,89,18,0.9261559696342305
340,0,0,0,0,0,0.0
341,0,0,0,0,0,0.0
342,1114,1206,1036,170,78,0.8931034482758621
343,2293,3019,2126,893,167,0.8004518072289156
344,0,0,0,0,0,0.0
345,0,0,0,0,0,0.0
346,0,0,0,0,0,0.0
347,0,0,0,0,0,0.0
348,0,0,0,0,0,0.0
349,5160,5368,4815,553,345,0.9147036474164134
350,0,0,0,0,0,0.0
351,0,0,0,0,0,0.0
352,0,0,0,0,0,0.0
353,0,0,0,0,0,0.0
354,17317,17670,16412,1258,905,0.9381770371852403
355,12634,13122,12009,1113,625,0.9325205777294611
356,7753,7625,7112,513,641,0.9249577318246847
357,17299,17287,16283,1004,1016,0.941594864974267
358,18573,18936,17679,1257,894,0.9426537630968568
359,5732,6716,5406,1310,326,0.868573264781491
360,0,0,0,0,0,0.0
361,0,0,0,0,0,0.0
362,0,0,0,0,0,0.0
363,0,0,0,0,0,0.0
364,3105,3160,2924,236,181,0.933439744612929
365,12343,12796,11894,902,449,0.9462588010660726
366,19243,19209,18190,1019,1053,0.9461146364298346
367,13058,13166,12264,902,794,0.9353264185478951
368,0,0,0,0,0,0.0
369,0,0,0,0,0,0.0
370,0,0,0,0,0,0.0
371,29,0,0,0,29,0.0
372,0,0,0,0,0,0.0
373,0,0,0,0,0,0.0
374,0,0,0,0,0,0.0
375,0,0,0,0,0,0.0
376,0,0,0,0,0,0.0
377,13175,12663,11550,1113,1625,0.8940320458239802
378,0,0,0,0,0,0.0
379,0,0,0,0,0,0.0
380,0,0,0,0,0,0.0
381,12829,11928,11121,807,1708,0.8984125701821707
382,0,0,0,0,0,0.0
383,0,0,0,0,0,0.0
384,0,0,0,0,0,0.0
385,0,0,0,0,0,0.0
386,0,0,0,0,0,0.0
387,0,0,0,0,0,0.0
388,0,0,0,0,0,0.0
389,0,0,0,0,0,0.0
390,0,0,0,0,0,0.0
391,0,0,0,0,0,0.0
392,0,0,0,0,0,0.0
393,0,0,0,0,0,0.0
394,0,0,0,0,0,0.0
395,0,0,0,0,0,0.0
396,0,0,0,0,0,0.0
397,0,0,0,0,0,0.0
398,0,0,0,0,0,0.0
399,0,0,0,0,0,0.0
400,0,0,0,0,0,0.0
401,0,0,0,0,0,0.0
402,0,0,0,0,0,0.0
403,0,0,0,0,0,0.0
404,53,0,0,0,53,0.0
405,3832,3953,3657,296,175,0.9394990366088632
406,0,0,0,0,0,0.0
407,0,0,0,0,0,0.0
408,0,0,0,0,0,0.0
409,0,0,0,0,0,0.0
410,0,0,0,0,0,0.0
411,0,0,0,0,0,0.0
412,0,0,0,0,0,0.0
413,0,0,0,0,0,0.0
414,0,0,0,0,0,0.0
415,0,0,0,0,0,0.0
416,11949,11886,11089,797,860,0.9304803859869939
417,536,532,493,39,43,0.9232209737827716
418,0,0,0,0,0,0.0
419,0,0,0,0,0,0.0
420,0,0,0,0,0,0.0
421,0,0,0,0,0,0.0
422,0,0,0,0,0,0.0
423,0,0,0,0,0,0.0
424,0,0,0,0,0,0.0
425,0,0,0,0,0,0.0
426,9079,9134,8521,613,558,0.9357052654697194
427,0,0,0,0,0,0.0
428,0,0,0,0,0,0.0
429,0,0,0,0,0,0.0
430,78,33,33,0,45,0.5945945945945946
431,0,0,0,0,0,0.0
432,0,0,0,0,0,0.0
433,0,0,0,0,0,0.0
434,0,0,0,0,0,0.0
435,0,0,0,0,0,0.0
436,0,0,0,0,0,0.0
437,0,0,0,0,0,0.0
438,0,0,0,0,0,0.0
439,0,0,0,0,0,0.0
440,0,0,0,0,0,0.0
441,0,0,0,0,0,0.0
442,0,0,0,0,0,0.0
443,0,0,0,0,0,0.0
444,0,0,0,0,0,0.0
445,0,0,0,0,0,0.0
446,0,0,0,0,0,0.0
447,0,0,0,0,0,0.0
448,0,0,0,0,0,0.0
449,866,788,774,14,92,0.9359129383313181
450,0,0,0,0,0,0.0
451,0,0,0,0,0,0.0
452,10865,9284,8744,540,2121,0.8679338925008685
453,16049,15365,14254,1111,1795,0.907493474247151
454,2847,2424,2287,137,560,0.867767027129577
455,0,0,0,0,0,0.0
456,679,663,625,38,54,0.9314456035767511
457,0,0,0,0,0,0.0
458,4315,4199,3908,291,407,0.9180173831336622
459,0,0,0,0,0,0.0
460,0,0,0,0,0,0.0
461,1016,930,918,12,98,0.9434737923946557
462,8948,8687,8194,493,754,0.929288347037142
463,1058,1063,1017,46,41,0.958981612446959
464,0,0,0,0,0,0.0
465,0,0,0,0,0,0.0
466,0,0,0,0,0,0.0
467,0,0,0,0,0,0.0
468,7813,6839,6601,238,1212,0.901037401037401
469,2,0,0,0,2,0.0
470,0,0,0,0,0,0.0
471,0,0,0,0,0,0.0
472,0,0,0,0,0,0.0
473,0,0,0,0,0,0.0
474,5965,5625,5422,203,543,0.9356341673856773
475,0,0,0,0,0,0.0
476,0,0,0,0,0,0.0
477,0,0,0,0,0,0.0
478,10363,9937,9325,612,1038,0.9187192118226601
479,589,697,547,150,42,0.8506998444790047
480,0,0,0,0,0,0.0
481,0,0,0,0,0,0.0
482,0,0,0,0,0,0.0
483,230,0,0,0,230,0.0
484,0,0,0,0,0,0.0
485,0,0,0,0,0,0.0
486,0,0,0,0,0,0.0
487,0,0,0,0,0,0.0
488,301,0,0,0,301,0.0
489,0,0,0,0,0,0.0
490,0,0,0,0,0,0.0
491,0,0,0,0,0,0.0
492,0,885,0,885,0,0.0
493,0,0,0,0,0,0.0
494,0,0,0,0,0,0.0
495,0,0,0,0,0,0.0
496,0,0,0,0,0,0.0
497,9925,10077,8683,1394,1242,0.8682131786821318
498,12465,12807,11510,1297,955,0.9108895220006331
499,14239,15206,13280,1926,959,0.9020207165902531
500,0,0,0,0,0,0.0
501,0,0,0,0,0,0.0
502,14944,14900,13271,1629,1673,0.889357994906849
503,10519,11706,9457,2249,1062,0.8510236220472441
504,7348,7122,6606,516,742,0.9130615065653075
505,8492,8321,7635,686,857,0.9082257776720395
506,0,0,0,0,0,0.0
507,3169,3698,3075,623,94,0.8955875928352992
508,10730,10851,9551,1300,1179,0.8851304388119179
509,13221,13097,11819,1278,1402,0.8981685538414773
510,0,0,0,0,0,0.0
511,0,0,0,0,0,0.0
512,3020,3028,2761,267,259,0.9130291005291006
513,0,0,0,0,0,0.0
514,15743,15224,13855,1369,1888,0.8948235218135434
515,1601,1444,1362,82,239,0.8945812807881773
516,4969,4572,3964,608,1005,0.8309401530237921
517,14568,15479,13684,1795,884,0.9108396844942923
518,8114,8380,7494,886,620,0.9086940705711167
519,1924,1040,883,157,1041,0.5958164642375169
520,262,270,234,36,28,0.8796992481203008
521,686,645,631,14,55,0.9481592787377912
522,13985,14238,12929,1309,1056,0.9162030967650497
523,9933,10062,9261,801,672,0.9263315828957239
524,29,0,0,0,29,0.0
525,0,0,0,0,0,0.0
526,11709,11889,10650,1239,1059,0.9026188660055937
527,16215,15859,14769,1090,1446,0.9209328428010226
528,15045,14681,13604,1077,1441,0.9152930094866447
529,17689,17617,15968,1649,1721,0.9045488019033592
530,455,476,413,63,42,0.8872180451127819
531,0,0,0,0,0,0.0
532,0,0,0,0,0,0.0
533,0,0,0,0,0,0.0
534,0,172,0,172,0,0.0
535,0,0,0,0,0,0.0
536,16431,16475,15004,1471,1427,0.9119309548410625
537,10819,11288,10224,1064,595,0.9249558963224318
538,8960,9310,8333,977,627,0.9122058018609743
539,18993,19596,17672,1924,1321,0.9159086786389904
540,11567,11791,10881,910,686,0.931672232211662
541,3828,3412,3210,202,618,0.8867403314917127
542,1789,1835,1725,110,64,0.9519867549668874
543,7916,8074,7370,704,546,0.9218261413383365
544,0,0,0,0,0,0.0
545,0,0,0,0,0,0.0
546,0,0,0,0,0,0.0
547,742,696,664,32,78,0.9235048678720446
548,6012,5499,5117,382,895,0.8890626357397272
549,0,0,0,0,0,0.0
550,4145,4111,3831,280,314,0.9280523255813954
551,114,10,10,0,104,0.16129032258064516
552,0,104,0,104,0,0.0
553,1725,1231,1220,11,505,0.8254397834912043
554,141,0,0,0,141,0.0
555,0,0,0,0,0,0.0
556,0,0,0,0,0,0.0
557,0,0,0,0,0,0.0
558,0,0,0,0,0,0.0
559,0,0,0,0,0,0.0
560,5405,4953,4951,2,454,0.9559760571538907
561,3737,3626,3407,219,330,0.9254380008148853
562,0,0,0,0,0,0.0
563,0,0,0,0,0,0.0
564,0,0,0,0,0,0.0
565,0,0,0,0,0,0.0
566,0,0,0,0,0,0.0
567,0,0,0,0,0,0.0
568,549,201,201,0,348,0.536
569,1836,1405,1325,80,511,0.8176488738043813
570,44248,44803,44166,637,82,0.9919259750030881
571,1435,1228,1110,118,325,0.8336462636124672
572,1478,1571,1423,148,55,0.9334207937028534
573,0,0,0,0,0,0.0
574,1063,1269,1063,206,0,0.9116638078902229
575,0,0,0,0,0,0.0
576,0,0,0,0,0,0.0
577,0,0,0,0,0,0.0
578,4991,5048,4746,302,245,0.945512501245144
579,8598,8719,7950,769,648,0.9181728936882831
580,0,0,0,0,0,0.0
581,0,0,0,0,0,0.0
582,0,0,0,0,0,0.0
583,1596,2463,1516,947,80,0.7469820152746982
584,6406,6189,5714,475,692,0.9073441842000795
585,4977,4871,4550,321,427,0.9240454914703493
586,0,0,0,0,0,0.0
587,0,0,0,0,0,0.0
588,4182,4032,3647,385,535,0.8879961042123204
589,5363,5260,4876,384,487,0.9180080956415325
590,0,0,0,0,0,0.0
591,0,0,0,0,0,0.0
592,0,10,0,10,0,0.0
593,0,0,0,0,0,0.0
594,0,0,0,0,0,0.0
595,4050,2989,2829,160,1221,0.8038073589998579
596,13289,16144,12739,3405,550,0.8656270172935141
597,16321,19471,15595,3876,726,0.8714237818506929
598,9675,11156,9248,1908,427,0.887907445633911
599,1023,528,477,51,546,0.6150870406189555
600,98,0,0,0,98,0.0
601,5727,4003,3641,362,2086,0.7484069886947585
602,0,0,0,0,0,0.0
603,0,0,0,0,0,0.0
604,3331,179,179,0,3152,0.101994301994302
605,640,0,0,0,640,0.0
606,12617,15228,12022,3206,595,0.8634943436882744
607,2668,2488,2129,359,539,0.825833979829325
608,1478,0,0,0,1478,0.0
609,1364,4,4,0,1360,0.005847953216374269
610,29,0,0,0,29,0.0
611,15623,15642,14411,1231,1212,0.9218615064768911
612,0,57,0,57,0,0.0
613,66,0,0,0,66,0.0
614,1468,901,863,38,605,0.7285774588433939
615,4920,4550,4213,337,707,0.8897571277719113
616,3969,2683,2482,201,1487,0.746241731809982
617,4899,4769,4511,258,388,0.9331816301199835
618,0,0,0,0,0,0.0
619,0,0,0,0,0,0.0
620,7176,7309,6513,796,663,0.899275112185019
621,14172,13641,12622,1019,1550,0.9076331212023154
622,0,23,0,23,0,0.0
623,0,0,0,0,0,0.0
624,0,0,0,0,0,0.0
625,0,0,0,0,0,0.0
626,0,0,0,0,0,0.0
627,0,0,0,0,0,0.0
628,13189,12384,11560,824,1629,0.9040785203143941
629,0,0,0,0,0,0.0
630,0,0,0,0,0,0.0
631,0,0,0,0,0,0.0
632,0,0,0,0,0,0.0
633,0,0,0,0,0,0.0
634,0,0,0,0,0,0.0
635,0,0,0,0,0,0.0
636,0,0,0,0,0,0.0
637,0,0,0,0,0,0.0
638,0,0,0,0,0,0.0
639,0,0,0,0,0,0.0
640,7582,7793,6740,1053,842,0.8767479674796748
641,20419,19244,18169,1075,2250,0.916168721478456
642,0,0,0,0,0,0.0
643,5031,5076,4603,473,428,0.9108538636588503
644,22331,20758,19598,1160,2733,0.9096521153890784
645,4770,3565,3245,320,1525,0.7786442711457708
646,0,0,0,0,0,0.0
647,0,0,0,0,0,0.0
648,22555,23120,21137,1983,1418,0.9255391351943076
649,24170,24710,22789,1921,1381,0.9324468085106383
650,20919,21654,19563,2091,1356,0.9190331900500317
651,20381,20733,18787,1946,1594,0.9138979423067568
652,19967,19462,17962,1500,2005,0.9111060387024779
653,21123,20717,19465,1252,1658,0.9304493307839388
654,15986,16233,14681,1552,1305,0.9113256153201527
655,10635,11189,9506,1683,1129,0.8711510263929618
656,6675,6103,5540,563,1135,0.8671153545155736
657,8754,8311,7394,917,1360,0.8665690008789921
658,17412,17905,16296,1609,1116,0.9228416909703542
659,7830,6310,6137,173,1693,0.868033946251768
660,11052,10507,10097,410,955,0.9366853750173941
661,18468,18049,16782,1267,1686,0.9191335542350139
662,706,719,640,79,66,0.8982456140350877
663,4582,1562,1545,17,3037,0.5029296875
664,2240,2292,2103,189,137,0.9280670785525155
665,2487,319,313,6,2174,0.22309337134711332
666,9755,8806,7940,866,1815,0.8555573514358062
667,10786,10225,9190,1035,1596,0.8747798772071772
668,18657,18464,16169,2295,2488,0.8711511004552679
669,6319,5188,4577,611,1742,0.7955157730077345
670,14213,14420,13291,1129,922,0.9283693640205357
671,17700,17651,16369,1282,1331,0.9260841277474471
672,0,0,0,0,0,0.0
673,0,0,0,0,0,0.0
674,1467,796,756,40,711,0.6681396376491383
675,9457,7478,6886,592,2571,0.8132270445822262
676,0,0,0,0,0,0.0
677,6,0,0,0,6,0.0
678,9408,8073,7696,377,1712,0.8804988272982095
679,7635,7242,6621,621,1014,0.8900988102440008
680,2976,3235,2926,309,50,0.9421993237803896
681,7245,6533,5481,1052,1764,0.7956161997387139
682,0,0,0,0,0,0.0
683,0,0,0,0,0,0.0
684,0,0,0,0,0,0.0
685,12545,11906,9856,2050,2689,0.8061837961637561
686,0,0,0,0,0,0.0
687,0,0,0,0,0,0.0
688,4344,4347,4064,283,280,0.9352203428834427
689,8355,7625,7049,576,1306,0.8822277847309137
690,3555,3440,3334,106,221,0.95325232308792
691,0,0,0,0,0,0.0
692,0,0,0,0,0,0.0
693,0,0,0,0,0,0.0
694,0,0,0,0,0,0.0
695,0,0,0,0,0,0.0
696,10186,9104,7814,1290,2372,0.8101607050285122
697,7106,6025,5712,313,1394,0.8700022846698652
698,6603,6096,5645,451,958,0.8890463816048507
699,10728,10609,9587,1022,1141,0.8986267985190045
700,9935,8666,7661,1005,2274,0.823719154884146
701,3320,2253,2153,100,1167,0.7726538668580657
702,0,0,0,0,0,0.0
703,554,388,376,12,178,0.7983014861995754
704,493,246,0,246,493,0.0
705,2232,2274,2129,145,103,0.9449622725255216
706,3111,3313,2935,378,176,0.913760896637609
707,10095,10631,8847,1784,1248,0.8537103155456914
708,680,819,623,196,57,0.8312208138759173
709,3455,3891,3128,763,327,0.8516199292131772
710,6553,6147,5797,350,756,0.9129133858267716
711,3214,3478,3021,457,193,0.9028690974297668
712,7097,7484,6457,1027,640,0.8856731362732323
713,577,676,534,142,43,0.8523543495610535
714,0,0,0,0,0,0.0
715,2879,3870,2839,1031,40,0.8413098236775819
716,4138,4028,3430,598,708,0.840068577026696
717,9375,9231,8327,904,1048,0.8950876061485542
718,2717,2995,2486,509,231,0.8704481792717087
719,2054,2052,1925,127,129,0.9376522162688748
720,1046,2278,885,1393,161,0.5324909747292419
721,5537,5405,4922,483,615,0.899652714311826
722,5002,5125,4498,627,504,0.8883183568677792
723,3899,3741,3495,246,404,0.9149214659685864
724,1575,20,20,0,1555,0.025078369905956112
725,979,630,542,88,437,0.6737103791174642
726,3572,3786,3109,677,463,0.845066594183202
727,0,0,0,0,0,0.0
728,6276,5873,5420,453,856,0.8922545065437485
729,2647,2379,2218,161,429,0.8826104257859132
730,470,0,0,0,470,0.0
731,1844,1737,1659,78,185,0.9265568277017593
732,4050,4229,3772,457,278,0.911221161976084
733,6125,6265,5687,578,438,0.9179983857949959
734,0,0,0,0,0,0.0
735,994,826,712,114,282,0.7824175824175824
736,1596,1489,1396,93,200,0.9050243111831442
737,1504,726,619,107,885,0.5551569506726457
738,249,567,0,567,249,0.0
739,3022,3119,2913,206,109,0.9487054225696141
740,3643,3667,2866,801,777,0.7841313269493844
741,3901,4065,3712,353,189,0.9319608335425559
742,5166,4764,4119,645,1047,0.829607250755287
743,8175,7811,6463,1348,1712,0.808582509695984
744,739,18,12,6,727,0.031704095112285335
745,1527,861,854,7,673,0.7152428810720268
746,1065,966,756,210,309,0.7444608567208272
747,0,0,0,0,0,0.0
748,0,0,0,0,0,0.0
749,0,0,0,0,0,0.0
750,2089,1842,1679,163,410,0.854235563469855
751,0,0,0,0,0,0.0
752,1832,1873,1785,88,47,0.9635627530364372
753,4967,4784,4469,315,498,0.9166239360065634
754,2540,2698,2386,312,154,0.9110347460862924
755,0,0,0,0,0,0.0
756,4354,3391,3241,150,1113,0.83692704970949
757,0,267,0,267,0,0.0
758,0,0,0,0,0,0.0
759,0,0,0,0,0,0.0
760,13916,14740,12968,1772,948,0.9050809603573423
761,19933,21378,17786,3592,2147,0.8610781632010844
762,3521,2926,2759,167,762,0.8559019699084846
763,1049,1107,1028,79,21,0.9536178107606679
764,6614,7513,5486,2027,1128,0.7766687902597862
765,8743,9453,7785,1668,958,0.8556825675972741
766,150,0,0,0,150,0.0
767,0,0,0,0,0,0.0
768,0,0,0,0,0,0.0
769,3825,3447,3288,159,537,0.9042904290429042
770,5781,6883,5488,1395,293,0.866708780795957
771,15985,15632,13948,1684,2037,0.8823101496030616
772,4005,3785,3575,210,430,0.9178433889602053
773,0,0,0,0,0,0.0
774,0,0,0,0,0,0.0
775,12243,12801,11452,1349,791,0.9145503913112921
776,15778,16786,14433,2353,1345,0.8864390124063383
777,15646,15645,14254,1391,1392,0.9110606883768496
778,0,0,0,0,0,0.0
779,0,0,0,0,0,0.0
780,11503,11112,9234,1878,2269,0.8166261330975016
781,18035,19177,16945,2232,1090,0.9107277222401375
782,0,0,0,0,0,0.0
783,0,0,0,0,0,0.0
784,0,0,0,0,0,0.0
785,1327,1309,1240,69,87,0.9408194233687405
786,13273,14443,12703,1740,570,0.9166546399191803
787,3831,3841,3599,242,232,0.9382168925964547
788,3282,3852,2511,1341,771,0.7039529015979815
789,8632,8787,7922,865,710,0.9095814914748264
790,7435,6369,6161,208,1274,0.8926398145465082
791,3106,3509,2810,699,296,0.8495842781557067
792,16601,17770,16083,1687,518,0.9358470803875361
793,10771,10598,9661,937,1110,0.9042070288736019
794,0,0,0,0,0,0.0
795,20913,21468,19881,1587,1032,0.9382034402208537
796,16306,16547,15038,1509,1268,0.9154719508111893
797,16034,16325,14714,1611,1320,0.9094224172564047
798,2697,2583,2437,146,260,0.9231060606060606
799,18862,19387,17738,1649,1124,0.9275013725849042
800,16502,17306,15536,1770,966,0.9190724088973025
801,0,0,0,0,0,0.0
802,0,0,0,0,0,0.0
803,0,0,0,0,0,0.0
804,2553,2750,2405,345,148,0.907033754478597
805,0,0,0,0,0,0.0
806,0,0,0,0,0,0.0
807,1758,1862,1684,178,74,0.9303867403314917
808,0,0,0,0,0,0.0
809,0,0,0,0,0,0.0
810,17506,17710,16460,1250,1046,0.9348023625624716
811,0,0,0,0,0,0.0
812,0,0,0,0,0,0.0
813,0,0,0,0,0,0.0
814,12002,12538,11323,1215,679,0.9228198859005705
815,0,0,0,0,0,0.0
816,0,0,0,0,0,0.0
817,4098,3583,3259,324,839,0.8485874235125634
818,5509,5506,4679,827,830,0.8495687698592828
819,12837,13569,11521,2048,1316,0.8726047110505188
820,0,0,0,0,0,0.0
821,0,0,0,0,0,0.0
822,4452,4492,3880,612,572,0.8676207513416816
823,13957,13679,12592,1087,1365,0.9112751483572152
824,1618,1648,1240,408,378,0.7593386405388854
825,4302,3847,3381,466,921,0.8297950668793717
826,351,385,346,39,5,0.9402173913043478
827,877,738,738,0,139,0.9139318885448916
828,3873,3566,3237,329,636,0.8702782632074203
829,11314,10480,9866,614,1448,0.9053868037074424
830,0,0,0,0,0,0.0
831,0,0,0,0,0,0.0
832,7238,6672,6186,486,1052,0.889432063263839
833,18150,14871,13850,1021,4300,0.8388601193180097
834,4248,3998,3615,383,633,0.8767887460586952
835,2540,2372,2249,123,291,0.9157166123778502
836,9041,8693,8121,572,920,0.9158678245178753
837,3794,5455,3629,1826,165,0.7847334847010488
838,397,483,363,120,34,0.825
839,4046,3705,3578,127,468,0.9232357115210941
840,1069,600,0,600,1069,0.0
841,10606,10490,9538,952,1068,0.9042472506636329
842,5902,5838,5255,583,647,0.8952299829642248
843,3443,3279,2978,301,465,0.8860458196965189
844,4864,4708,4330,378,534,0.9047221061429168
845,4574,3087,2846,241,1728,0.7429839446547448
846,0,0,0,0,0,0.0
847,640,609,567,42,73,0.9079263410728583
848,0,0,0,0,0,0.0
849,1498,965,859,106,639,0.6975233455136013
850,240,165,121,44,119,0.5975308641975309
851,356,366,324,42,32,0.8975069252077562
852,1425,1264,1218,46,207,0.9059129788025289
853,0,139,0,139,0,0.0
854,3390,4146,2944,1202,446,0.7813163481953291
855,6305,6722,6114,608,191,0.9386658478544562
856,667,0,0,0,667,0.0
857,0,0,0,0,0,0.0
858,0,0,0,0,0,0.0
859,0,0,0,0,0,0.0
860,1573,1680,1552,128,21,0.9541961266523209
861,0,0,0,0,0,0.0
862,465,596,455,141,10,0.8576814326107446
863,0,0,0,0,0,0.0
864,2608,5300,2121,3179,487,0.5364188163884673
865,0,0,0,0,0,0.0
866,12551,12515,11561,954,990,0.9224447458709009
867,0,0,0,0,0,0.0
868,0,0,0,0,0,0.0
869,7255,5898,4825,1073,2430,0.7336729263285943
870,18475,18094,16819,1275,1656,0.9198501462987777
871,3710,3097,3041,56,669,0.8934919935360658
872,0,2,0,2,0,0.0
873,4385,4423,3350,1073,1035,0.7606721162579473
874,0,4176,0,4176,0,0.0
875,0,929,0,929,0,0.0
876,1437,1311,1159,152,278,0.8435225618631732
877,10819,9225,8264,961,2555,0.8245859109958092
878,0,0,0,0,0,0.0
879,10728,11171,9484,1687,1244,0.8661582720672176
880,16863,15918,13815,2103,3048,0.8428662944998627
881,7758,4754,4544,210,3214,0.7263427109974424
882,12596,12528,11348,1180,1248,0.903359337685082
883,10384,10509,9802,707,582,0.9383046953525104
884,0,0,0,0,0,0.0
885,5034,5644,4734,910,300,0.886682899419367
886,8722,8634,7892,742,830,0.9094261350541599
887,17685,18507,16704,1803,981,0.9230769230769231
888,6049,6521,5225,1296,824,0.8313444709626094
889,3624,3598,3418,180,206,0.9465522016062032
890,12709,12906,11797,1109,912,0.9211009174311927
891,11442,10855,9608,1247,1834,0.8618199757814953
892,17653,17228,15970,1258,1683,0.9156847567443593
893,7689,8178,6688,1490,1001,0.8430074998424403
894,1235,0,0,0,1235,0.0
895,514,499,428,71,86,0.8450148075024679
896,0,0,0,0,0,0.0
897,0,0,0,0,0,0.0
898,17543,18196,16717,1479,826,0.9355046307954895
899,14894,15771,14227,1544,667,0.9278982553399642
900,11394,11907,10842,1065,552,0.9306038367452041
901,16856,18442,16349,2093,507,0.9263414357753981
902,11021,11895,10665,1230,356,0.9307907139116774
903,8990,9597,8312,1285,678,0.8943885511378921
904,0,0,0,0,0,0.0
905,0,0,0,0,0,0.0
906,0,0,0,0,0,0.0
907,0,0,0,0,0,0.0
908,7247,7324,6786,538,461,0.9314391599752934
909,9039,9616,8594,1022,445,0.9213615652640043
910,0,0,0,0,0,0.0
911,4957,5461,4843,618,114,0.9297369936648109
912,0,0,0,0,0,0.0
913,0,0,0,0,0,0.0
914,0,0,0,0,0,0.0
915,3747,3937,3495,442,252,0.9096824570536179
916,0,0,0,0,0,0.0
917,0,0,0,0,0,0.0
918,252,276,249,27,3,0.9431818181818182
919,12566,13782,12182,1600,384,0.9247001669955974
920,0,0,0,0,0,0.0
921,0,0,0,0,0,0.0
922,0,0,0,0,0,0.0
923,0,0,0,0,0,0.0
924,0,0,0,0,0,0.0
925,0,256,0,256,0,0.0
926,0,0,0,0,0,0.0
927,0,0,0,0,0,0.0
928,16654,19302,16027,3275,627,0.8914784736900656
929,16655,18904,15651,3253,1004,0.8802834725385978
930,312,0,0,0,312,0.0
931,0,0,0,0,0,0.0
932,0,0,0,0,0,0.0
933,0,0,0,0,0,0.0
934,0,0,0,0,0,0.0
935,0,0,0,0,0,0.0
936,4401,4205,3521,684,880,0.8182663258191959
937,0,0,0,0,0,0.0
938,6378,6812,5845,967,533,0.8862774829416225
939,13360,14581,11780,2801,1580,0.843205325507319
940,0,0,0,0,0,0.0
941,0,0,0,0,0,0.0
942,4934,4388,3435,953,1499,0.7369663162411499
943,5392,4486,3934,552,1458,0.7965175136667342
944,4267,4471,4106,365,161,0.9398031586175326
945,13802,15402,13292,2110,510,0.910286262155869
946,12726,13477,12143,1334,583,0.9268404381177727
947,9988,10333,9385,948,603,0.9236750159933074
948,15803,16825,15146,1679,657,0.9284050508765478
949,7334,7962,7071,891,263,0.924555439330544
950,15318,16301,14769,1532,549,0.9341851418450932
951,15280,15834,14427,1407,853,0.9273638876390049
952,1045,1089,948,141,97,0.8884723523898782
953,0,0,0,0,0,0.0
954,8405,7986,7320,666,1085,0.8931730827893356
955,11389,11541,10353,1188,1036,0.9030091583078936
956,2190,2115,1951,164,239,0.9063879210220673
957,0,0,0,0,0,0.0
958,9625,10122,9147,975,478,0.9264192029168987
959,10840,12783,10262,2521,578,0.8688142911569233
960,0,0,0,0,0,0.0
961,0,0,0,0,0,0.0
962,1397,1161,1056,105,341,0.8256450351837373
963,12967,11689,10875,814,2092,0.8821382219338092
964,308,0,0,0,308,0.0
965,0,0,0,0,0,0.0
966,0,0,0,0,0,0.0
967,0,0,0,0,0,0.0
968,0,0,0,0,0,0.0
969,13571,12900,11315,1585,2256,0.8548978127006913
970,0,0,0,0,0,0.0
971,0,0,0,0,0,0.0
972,4280,4067,3688,379,592,0.8836707799209297
973,19891,22491,18220,4271,1671,0.8597989712613846
974,0,0,0,0,0,0.0
975,0,0,0,0,0,0.0
976,382,347,344,3,38,0.943758573388203
977,460,0,0,0,460,0.0
978,0,0,0,0,0,0.0
979,2040,2021,1917,104,123,0.9441024378231962
980,0,0,0,0,0,0.0
981,0,0,0,0,0,0.0
982,448,475,418,57,30,0.905742145178765
983,1592,1583,1404,179,188,0.8844094488188976
984,0,183,0,183,0,0.0
985,641,660,626,34,15,0.962336664104535
986,0,0,0,0,0,0.0
987,0,0,0,0,0,0.0
988,0,0,0,0,0,0.0
989,1733,1601,1515,86,218,0.9088182363527294
990,0,0,0,0,0,0.0
991,0,0,0,0,0,0.0
992,130,341,0,341,130,0.0
993,569,741,544,197,25,0.8305343511450382
994,0,0,0,0,0,0.0
995,0,0,0,0,0,0.0
996,64,0,0,0,64,0.0
997,0,0,0,0,0,0.0
998,0,0,0,0,0,0.0
999,0,0,0,0,0,0.0
1000,0,0,0,0,0,0.0
1001,0,0,0,0,0,0.0
1002,14422,14230,13371,859,1051,0.9333379868770069
1003,0,0,0,0,0,0.0
1004,0,0,0,0,0,0.0
1005,0,0,0,0,0,0.0
1006,9784,10124,9384,740,400,0.9427365883062085
1007,0,0,0,0,0,0.0
1008,0,0,0,0,0,0.0
1009,0,0,0,0,0,0.0
1010,17564,18164,16461,1703,1103,0.921462158531124
1011,21477,22093,20445,1648,1032,0.9384897865503787
1012,5900,6423,5463,960,437,0.886634748032135
1013,13897,14370,13345,1025,552,0.944210563554675
1014,21048,20880,19431,1449,1617,0.9268746422438466
1015,20915,21152,19694,1458,1221,0.9363158770532721
1016,0,0,0,0,0,0.0
1017,8085,8981,7598,1383,487,0.8904254072424704
1018,0,0,0,0,0,0.0
1019,0,0,0,0,0,0.0
1020,3579,3429,3187,242,392,0.9095319634703196
1021,15816,16768,14858,1910,958,0.911981340535232
1022,6707,6685,6238,447,469,0.9316009557945042
1023,1803,2088,1758,330,45,0.9036237471087124
1024,979,639,592,47,387,0.7317676143386898
1025,2801,2941,2651,290,150,0.9233716475095786
1026,11078,12019,10689,1330,389,0.9255747499675282
1027,695,649,621,28,74,0.9241071428571429
1028,0,0,0,0,0,0.0
1029,6978,7377,6619,758,359,0.9221873911529084
1030,16363,17320,15556,1764,807,0.9236706944155806
1031,1788,1566,1528,38,260,0.9111508646392368
1032,8005,8824,7774,1050,231,0.9238813952106483
1033,0,0,0,0,0,0.0
1034,0,0,0,0,0,0.0
1035,1467,1610,1429,181,38,0.9288267793305167
1036,4430,4625,4238,387,192,0.9360574268360022
1037,0,0,0,0,0,0.0
1038,0,0,0,0,0,0.0
1039,0,0,0,0,0,0.0
1040,2355,2642,2235,407,120,0.8945367220332199
1041,0,0,0,0,0,0.0
1042,0,0,0,0,0,0.0
1043,10219,11052,9527,1525,692,0.8957735884537633
1044,2396,2308,2055,253,341,0.8737244897959183
1045,1873,1986,1848,138,25,0.9577610779994817
1046,587,674,563,111,24,0.8929421094369548
1047,6217,5123,4438,685,1779,0.782716049382716
1048,0,0,0,0,0,0.0
1049,0,0,0,0,0,0.0
1050,2407,2318,2130,188,277,0.9015873015873016
1051,0,0,0,0,0,0.0
1052,0,0,0,0,0,0.0
1053,5278,5383,4632,751,646,0.8689616358690554
1054,2093,940,921,19,1172,0.6073194856577646
1055,0,0,0,0,0,0.0
1056,0,0,0,0,0,0.0
1057,0,0,0,0,0,0.0
1058,2661,3009,2351,658,310,0.8292768959435626
1059,0,0,0,0,0,0.0
1060,592,657,580,77,12,0.9287429943955164
1061,2082,2128,1969,159,113,0.9353919239904989
1062,15775,16609,15036,1573,739,0.928606719367589
1063,9575,9669,8712,957,863,0.9054250675535231
1064,0,0,0,0,0,0.0
1065,0,0,0,0,0,0.0
1066,0,0,0,0,0,0.0
1067,0,0,0,0,0,0.0
1068,0,0,0,0,0,0.0
1069,0,0,0,0,0,0.0
1070,0,0,0,0,0,0.0
1071,0,0,0,0,0,0.0
1072,16321,16901,15125,1776,1196,0.9105412076334959
1073,18564,20229,17617,2612,947,0.9082566442399402
1074,19256,20914,18329,2585,927,0.912571570823998
1075,14561,14125,12808,1317,1753,0.8929791535940877
1076,20579,21594,18982,2612,1597,0.9001968083845114
1077,18138,19580,17030,2550,1108,0.9030171271011188
1078,20669,21250,19108,2142,1561,0.9116629690593764
1079,20747,20404,18653,1751,2094,0.9065636315034872
1080,6064,6542,5491,1051,573,0.8711724575598921
1081,8484,9246,8059,1187,425,0.9090806542583192
1082,19406,20301,17451,2850,1955,0.8789885914322412
1083,20420,21546,19186,2360,1234,0.9143592431968737
1084,10417,10754,9731,1023,686,0.9192763686174484
1085,11158,11072,9607,1465,1551,0.8643274853801169
1086,17784,19524,16890,2634,894,0.9054358314570602
1087,20955,23930,20215,3715,740,0.9007463517879024
1088,19583,20823,18719,2104,864,0.9265455625402168
1089,21340,21656,20074,1582,1266,0.9337612801190809
1090,1423,1514,1223,291,200,0.832822608103507
1091,0,0,0,0,0,0.0
1092,0,0,0,0,0,0.0
1093,0,0,0,0,0,0.0
1094,0,0,0,0,0,0.0
1095,0,0,0,0,0,0.0
1096,6472,6464,5937,527,535,0.9179035250463822
1097,3458,3529,3304,225,154,0.9457564047516817
1098,20695,20800,18896,1904,1799,0.9107603325701892
1099,19159,17381,15795,1586,3364,0.8645320197044335
1100,7906,8220,7416,804,490,0.9197569142998884
1101,961,18,17,1,944,0.03472931562819203
1102,9062,9352,8565,787,497,0.9302704463994786
1103,9948,10152,9302,850,646,0.9255721393034826
1104,0,0,0,0,0,0.0
1105,0,0,0,0,0,0.0
1106,8890,8580,7859,721,1031,0.8997137950772753
1107,356,310,274,36,82,0.8228228228228228
1108,5545,6468,5403,1065,142,0.8995255140264713
1109,16207,17745,15553,2192,654,0.9161757775683318
1110,15307,15724,14392,1332,915,0.9275885404917663
1111,5310,4668,4102,566,1208,0.82220885949088
1112,512,457,414,43,98,0.8544891640866873
1113,0,0,0,0,0,0.0
1114,5418,6144,5250,894,168,0.9081473793461339
1115,5131,5188,4829,359,302,0.9359434053687373
1116,0,0,0,0,0,0.0
1117,0,0,0,0,0,0.0
1118,0,0,0,0,0,0.0
1119,15624,16271,14892,1379,732,0.9338140774416053
1120,0,0,0,0,0,0.0
1121,0,0,0,0,0,0.0
1122,0,0,0,0,0,0.0
1123,0,0,0,0,0,0.0
1124,4550,5328,4320,1008,230,0.8746709860295606
1125,0,47,0,47,0,0.0
1126,0,0,0,0,0,0.0
1127,893,976,886,90,7,0.9481005885500268
1128,0,0,0,0,0,0.0
1129,0,0,0,0,0,0.0
1130,2353,2171,2116,55,237,0.9354553492484527
1131,0,0,0,0,0,0.0
1132,0,0,0,0,0,0.0
1133,0,0,0,0,0,0.0
1134,586,0,0,0,586,0.0
1135,0,0,0,0,0,0.0
1136,0,0,0,0,0,0.0
1137,251,1,1,0,250,0.007936507936507936
1138,8409,8397,7889,508,520,0.9388313697488992
1139,11959,11236,10911,325,1048,0.9408062082345333
1140,13969,13298,12500,798,1469,0.9168592071001577
1141,12533,13084,11871,1213,662,0.9268064176133036
1142,8418,8531,8097,434,321,0.9554545990913919
1143,18367,19099,17326,1773,1041,0.9248919019911387
1144,1771,1652,1629,23,142,0.9517966695880806
1145,0,0,0,0,0,0.0
1146,7140,7366,6670,696,470,0.9196194678064249
1147,9766,9760,9224,536,542,0.9447915599713202
1148,6420,6383,6024,359,396,0.9410294462235413
1149,0,0,0,0,0,0.0
1150,12343,11843,11111,732,1232,0.918795997684611
1151,15220,15413,14303,1110,917,0.9338295302451605
1152,342,344,317,27,25,0.924198250728863
1153,0,0,0,0,0,0.0
1154,0,0,0,0,0,0.0
1155,3651,3700,3422,278,229,0.9310297918650524
1156,0,0,0,0,0,0.0
1157,0,0,0,0,0,0.0
1158,0,0,0,0,0,0.0
1159,5723,5503,5198,305,525,0.9260644931409229
1160,0,0,0,0,0,0.0
1161,0,0,0,0,0,0.0
1162,470,246,207,39,263,0.5782122905027933
1163,0,0,0,0,0,0.0
1164,0,0,0,0,0,0.0
1165,1594,1509,1438,71,156,0.926844988720593
1166,417,417,362,55,55,0.86810551558753
1167,0,0,0,0,0,0.0
1168,0,0,0,0,0,0.0
1169,0,0,0,0,0,0.0
1170,1099,1142,1069,73,30,0.9540383757251227
1171,15293,15795,14431,1364,862,0.9283968090581575
1172,0,0,0,0,0,0.0
1173,166,110,95,15,71,0.6884057971014492
1174,4286,4609,3802,807,484,0.8548622821810006
1175,3851,3997,3704,293,147,0.9439347604485219
1176,4473,4358,3848,510,625,0.871475484090137
1177,14705,15225,14064,1161,641,0.9397928499832944
1178,0,0,0,0,0,0.0
1179,0,0,0,0,0,0.0
1180,1170,1228,1089,139,81,0.908256880733945
1181,18690,19217,17561,1656,1129,0.9265307199198037
1182,0,0,0,0,0,0.0
1183,0,0,0,0,0,0.0
1184,6892,7934,6465,1469,427,0.8721165520032376
1185,47,0,0,0,47,0.0
1186,0,0,0,0,0,0.0
1187,0,0,0,0,0,0.0
1188,0,0,0,0,0,0.0
1189,0,0,0,0,0,0.0
1190,0,0,0,0,0,0.0
1191,0,0,0,0,0,0.0
1192,0,0,0,0,0,0.0
1193,0,0,0,0,0,0.0
1194,0,0,0,0,0,0.0
1195,0,0,0,0,0,0.0
1196,0,0,0,0,0,0.0
1197,0,0,0,0,0,0.0
1198,0,0,0,0,0,0.0
1199,0,0,0,0,0,0.0
1200,0,0,0,0,0,0.0
1201,0,0,0,0,0,0.0
1202,0,0,0,0,0,0.0
1203,82,0,0,0,82,0.0
1204,0,0,0,0,0,0.0
1205,0,0,0,0,0,0.0
1206,0,0,0,0,0,0.0
1207,0,0,0,0,0,0.0
1208,10313,9843,9168,675,1145,0.909704306410002
1209,21137,20927,19860,1067,1277,0.9442753898820845
1210,0,0,0,0,0,0.0
1211,0,0,0,0,0,0.0
1212,2561,2520,2408,112,153,0.9478449124188152
1213,8120,7581,7288,293,832,0.9283485128335774
1214,0,0,0,0,0,0.0
1215,0,0,0,0,0,0.0
1216,0,0,
[... cut ...]


===== results/comparison_table.csv =====
run,task,model,loss_or_fusion,parameters_M,checkpoint_MB,cpu_ms,cpu_input,best_val_score,val_metric,threshold,test_accuracy,test_macro_f1,test_kappa,test_precision,test_recall,test_f1,test_iou
C1,Change detection,early_fusion,early fusion + focal,14.34,57.46,104.3,1 tile pair 256px,0.8875,F1 (changed class),0.56,n/a,n/a,n/a,0.8951,0.8696,0.8822,0.7892
C2,Change detection,siamese_diff,Siamese difference + focal,14.33,57.43,120.2,1 tile pair 256px,0.8955,F1 (changed class),0.54,n/a,n/a,n/a,0.8916,0.8881,0.8899,0.8016
C3,Change detection,siamese_diff,Siamese difference + bce_dice,14.33,57.43,111.9,1 tile pair 256px,0.9049,F1 (changed class),0.39,n/a,n/a,n/a,0.9050,0.8900,0.8974,0.8139
L1,LULC classification,resnet50,cross-entropy,23.53,94.33,70.9,1 image 224px,0.9893,macro-F1,n/a,0.9899,0.9896,0.9887,n/a,n/a,n/a,n/a
L2,LULC classification,efficientnet_b3,cross-entropy,10.71,43.20,70.6,1 image 224px,0.9877,macro-F1,n/a,0.9899,0.9895,0.9887,n/a,n/a,n/a,n/a



===== results/comparison_table.md =====
| run | task | model | loss_or_fusion | parameters_M | checkpoint_MB | cpu_ms | cpu_input | best_val_score | val_metric | threshold | test_accuracy | test_macro_f1 | test_kappa | test_precision | test_recall | test_f1 | test_iou |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | Change detection | early_fusion | early fusion + focal | 14.34 | 57.46 | 104.3 | 1 tile pair 256px | 0.8875 | F1 (changed class) | 0.56 | n/a | n/a | n/a | 0.8951 | 0.8696 | 0.8822 | 0.7892 |
| C2 | Change detection | siamese_diff | Siamese difference + focal | 14.33 | 57.43 | 120.2 | 1 tile pair 256px | 0.8955 | F1 (changed class) | 0.54 | n/a | n/a | n/a | 0.8916 | 0.8881 | 0.8899 | 0.8016 |
| C3 | Change detection | siamese_diff | Siamese difference + bce_dice | 14.33 | 57.43 | 111.9 | 1 tile pair 256px | 0.9049 | F1 (changed class) | 0.39 | n/a | n/a | n/a | 0.9050 | 0.8900 | 0.8974 | 0.8139 |
| L1 | LULC classification | resnet50 | cross-entropy | 23.53 | 94.33 | 70.9 | 1 image 224px | 0.9893 | macro-F1 | n/a | 0.9899 | 0.9896 | 0.9887 | n/a | n/a | n/a | n/a |
| L2 | LULC classification | efficientnet_b3 | cross-entropy | 10.71 | 43.20 | 70.6 | 1 image 224px | 0.9877 | macro-F1 | n/a | 0.9899 | 0.9895 | 0.9887 | n/a | n/a | n/a | n/a |

- best_val_score: LULC = validation macro-F1; change = validation F1 at the chosen threshold.
- checkpoint_MB: LULC = size of the model weights; change = size of the saved file.
- cpu_ms: inputs differ between tasks, so do not compare times across tasks.



===== results/experiment_log.csv =====
run_id,date,model,split,image_size,batch_size,learning_rate,epochs,best_val_score,test_score,checkpoint_path
C1,2026-12-28,early_fusion,levir_official_train7115,256,16,0.0003,50,0.8799,0.8822,weights/C1_best.pt
C2,2026-12-28,siamese_diff,levir_official_train7115,256,16,0.0003,26,0.8914,0.8899,weights/C2_best.pt
C3,2026-12-28,siamese_diff,levir_official_train7115,256,16,0.0003,39,0.9047,0.8974,weights/C3_best.pt
L1,2026-12-28,resnet50,eurosat_split.csv,224,64,0.0001,20,0.9893,0.9896,weights/L1/best.pt
L2,2026-12-28,efficientnet_b3,eurosat_split.csv,224,64,0.0001,20,0.9877,0.9895,weights/L2/best.pt



===== results/experiment_log_backup.csv =====
run_id,date,model,split,image_size,batch_size,learning_rate,epochs,best_val_score,test_score,checkpoint_path
C1,2026-12-28,early_fusion,levir_official_train7115,256,16,0.0003,50,0.8799,0.8822,weights/C1_best.pt
C2,2026-12-28,siamese_diff,levir_official_train7115,256,16,0.0003,26,0.8914,0.8899,weights/C2_best.pt
C3,2026-12-28,siamese_diff,levir_official_train7115,256,16,0.0003,39,0.9047,0.8974,weights/C3_best.pt
L1,28-12-26,resnet50,eurosat_split.csv,224,64,0.0001,20,0.9893,0.9896,weights/L1/best.pt
L2,28-12-26,efficientnet_b3,eurosat_split.csv,224,64,0.0001,20,0.9877,0.9895,weights/L2/best.pt



===== results/L1/config.json =====
{
  "data_root": "/kaggle/working/data",
  "split_csv": "splits/eurosat_split.csv",
  "runs": {
    "L1": "resnet50",
    "L2": "efficientnet_b3"
  },
  "seed": 42,
  "img_size": 224,
  "batch_size": 64,
  "epochs": 20,
  "freeze_epochs": 3,
  "lr": 0.0001,
  "weight_decay": 0.01,
  "patience": 5,
  "num_workers": 2,
  "pretrained": true,
  "smoke_images": 500,
  "model": "resnet50",
  "run_id": "L1",
  "smoke": false,
  "torch": "2.11.0+cu130",
  "torchvision": "0.26.0+cu130",
  "device": "cuda",
  "git_commit": "4576bad08d229705546fca5ea6c2d53c73ac2027"
}


===== results/L1/confusion_matrix_test.csv =====
,AnnualCrop,Forest,HerbaceousVegetation,Highway,Industrial,Pasture,PermanentCrop,Residential,River,SeaLake
AnnualCrop,442,0,1,0,0,1,6,0,0,0
Forest,0,448,2,0,0,0,0,0,0,0
HerbaceousVegetation,1,0,442,1,0,3,3,0,0,0
Highway,1,0,0,370,1,0,1,0,2,0
Industrial,0,0,0,3,370,0,0,2,0,0
Pasture,2,0,0,0,0,298,0,0,0,0
PermanentCrop,1,0,2,1,1,0,370,0,0,0
Residential,0,0,0,0,2,0,0,448,0,0
River,0,0,0,3,0,0,0,0,372,0
SeaLake,1,0,0,0,0,0,0,0,0,449



===== results/L1/confusion_matrix_val.csv =====
,AnnualCrop,Forest,HerbaceousVegetation,Highway,Industrial,Pasture,PermanentCrop,Residential,River,SeaLake
AnnualCrop,442,0,1,0,0,1,6,0,0,0
Forest,0,450,0,0,0,0,0,0,0,0
HerbaceousVegetation,0,0,442,0,1,1,6,0,0,0
Highway,1,0,0,371,1,0,0,0,2,0
Industrial,0,0,0,0,375,0,0,0,0,0
Pasture,2,1,5,0,0,292,0,0,0,0
PermanentCrop,4,0,4,0,0,0,367,0,0,0
Residential,0,0,0,0,1,0,0,449,0,0
River,0,0,0,3,0,1,0,0,371,0
SeaLake,1,0,0,0,0,0,0,0,0,449



===== results/L1/history.csv =====
epoch,frozen,lr,train_loss,train_accuracy,val_loss,val_accuracy,val_macro_f1,val_kappa,seconds
1,True,0.0001,1.4961520401762907,0.7198412698412698,0.9874338898835359,0.8582716049382716,0.8528120700086721,0.8421221521018291,40.3
2,True,9.938441702975689e-05,0.7594747133608217,0.8795238095238095,0.6254294240033185,0.8916049382716049,0.8874956881011247,0.8792905916319143,39.1
3,True,9.755282581475769e-05,0.5242916232315952,0.903968253968254,0.4798627338880374,0.9044444444444445,0.9009305765385787,0.8936060808162061,36.6
4,False,9.45503262094184e-05,0.2300822776335257,0.9266666666666666,0.07693329300179526,0.9748148148148148,0.9744210983305204,0.971966184337098,86.8
5,False,9.045084971874738e-05,0.08282883671698747,0.9722222222222222,0.06868345398593832,0.9787654320987654,0.9783738564198247,0.9763684566729596,86.2
6,False,8.535533905932738e-05,0.06246441350727485,0.9777777777777777,0.05418976884013341,0.9837037037037037,0.9831797323167549,0.98186287232256,85.9
7,False,7.938926261462366e-05,0.048660895773973416,0.982910052910053,0.05229036471128096,0.9819753086419754,0.981385464611272,0.9799372976934508,85.5
8,False,7.269952498697734e-05,0.03550347241617385,0.988042328042328,0.05809956150365143,0.9824691358024691,0.9818187676555045,0.9804865635179153,85.9
9,False,6.545084971874738e-05,0.030265186868962787,0.9899470899470899,0.060582086468391395,0.9812345679012345,0.9808541739493197,0.9791130156855959,85.8
10,False,5.782172325201156e-05,0.02338610999148201,0.9917989417989418,0.05402239303529999,0.9834567901234568,0.9829244988340229,0.9815860057715504,86.3
11,False,5.000000000000001e-05,0.021334863471448737,0.9926984126984127,0.05056242176228099,0.985679012345679,0.9854037659446467,0.9840605820025039,86.5
12,False,4.217827674798848e-05,0.01586604742224885,0.994973544973545,0.05453804133873847,0.9846913580246913,0.9841157590915207,0.9829610516512206,85.8
13,False,3.454915028125264e-05,0.013144411687694845,0.9959259259259259,0.04425435545221891,0.9879012345679012,0.9875062878970512,0.9865345567243248,86.3
14,False,2.730047501302267e-05,0.008484544369672973,0.9976719576719577,0.04575545865203035,0.988641975308642,0.9882152821941812,0.9873589072884754,85.6
15,False,2.0610737385376356e-05,0.008280209933442098,0.9976190476190476,0.049966485246004146,0.9866666666666667,0.9860948600094126,0.9851578883075106,85.9
16,False,1.464466094067263e-05,0.009102646207040245,0.9971957671957672,0.04070538406392536,0.9893827160493828,0.9890238391072455,0.9881827249964376,86.3
17,False,9.549150281252635e-06,0.006732770740670502,0.9980952380952381,0.042023302776348075,0.988641975308642,0.9882737410494427,0.9873587786259542,86.2
18,False,5.4496737905816115e-06,0.00509410812743698,0.9985185185185185,0.044413392164652454,0.9893827160493828,0.9889205296131138,0.9881823039926712,85.7
19,False,2.4471741852423237e-06,0.005287884841204951,0.9987301587301587,0.04498812030966359,0.9896296296296296,0.9892568153693386,0.9884576628293994,85.7
20,False,6.155829702431171e-07,0.004118364115970002,0.9992592592592593,0.04371668528052576,0.9896296296296296,0.9891468890028786,0.9884574866024398,85.9



===== results/L1/metrics.json =====
{
  "val": {
    "accuracy": 0.9896296296296296,
    "macro_f1": 0.9892568153693386,
    "kappa": 0.9884576628293994,
    "loss": 0.04498812030966359,
    "n_images": 4050,
    "per_class": {
      "AnnualCrop": {
        "precision": 0.9822222222222222,
        "recall": 0.9822222222222222,
        "f1-score": 0.9822222222222222,
        "support": 450.0
      },
      "Forest": {
        "precision": 0.9977827050997783,
        "recall": 1.0,
        "f1-score": 0.9988901220865705,
        "support": 450.0
      },
      "HerbaceousVegetation": {
        "precision": 0.9778761061946902,
        "recall": 0.9822222222222222,
        "f1-score": 0.9800443458980045,
        "support": 450.0
      },
      "Highway": {
        "precision": 0.9919786096256684,
        "recall": 0.9893333333333333,
        "f1-score": 0.9906542056074766,
        "support": 375.0
      },
      "Industrial": {
        "precision": 0.9920634920634921,
        "recall": 1.0,
        "f1-score": 0.9960159362549801,
        "support": 375.0
      },
      "Pasture": {
        "precision": 0.9898305084745763,
        "recall": 0.9733333333333334,
        "f1-score": 0.9815126050420168,
        "support": 300.0
      },
      "PermanentCrop": {
        "precision": 0.9683377308707124,
        "recall": 0.9786666666666667,
        "f1-score": 0.9734748010610079,
        "support": 375.0
      },
      "Residential": {
        "precision": 1.0,
        "recall": 0.9977777777777778,
        "f1-score": 0.9988876529477196,
        "support": 450.0
      },
      "River": {
        "precision": 0.9946380697050938,
        "recall": 0.9893333333333333,
        "f1-score": 0.9919786096256684,
        "support": 375.0
      },
      "SeaLake": {
        "precision": 1.0,
        "recall": 0.9977777777777778,
        "f1-score": 0.9988876529477196,
        "support": 450.0
      }
    }
  },
  "model": {
    "name": "resnet50",
    "parameters": 23528522,
    "weights_mb": 94.326992,
    "cpu_ms_per_image": 70.94259650000367
  },
  "test": {
    "accuracy": 0.9898765432098765,
    "macro_f1": 0.9896342890851468,
    "kappa": 0.988733397791461,
    "loss": 0.032259003542547605,
    "n_images": 4050,
    "per_class": {
      "AnnualCrop": {
        "precision": 0.9866071428571429,
        "recall": 0.9822222222222222,
        "f1-score": 0.9844097995545658,
        "support": 450.0
      },
      "Forest": {
        "precision": 1.0,
        "recall": 0.9955555555555555,
        "f1-score": 0.9977728285077951,
        "support": 450.0
      },
      "HerbaceousVegetation": {
        "precision": 0.9888143176733781,
        "recall": 0.9822222222222222,
        "f1-score": 0.9855072463768116,
        "support": 450.0
      },
      "Highway": {
        "precision": 0.9788359788359788,
        "recall": 0.9866666666666667,
        "f1-score": 0.9827357237715804,
        "support": 375.0
      },
      "Industrial": {
        "precision": 0.9893048128342246,
        "recall": 0.9866666666666667,
        "f1-score": 0.9879839786381842,
        "support": 375.0
      },
      "Pasture": {
        "precision": 0.9867549668874173,
        "recall": 0.9933333333333333,
        "f1-score": 0.9900332225913622,
        "support": 300.0
      },
      "PermanentCrop": {
        "precision": 0.9736842105263158,
        "recall": 0.9866666666666667,
        "f1-score": 0.9801324503311258,
        "support": 375.0
      },
      "Residential": {
        "precision": 0.9955555555555555,
        "recall": 0.9955555555555555,
        "f1-score": 0.9955555555555555,
        "support": 450.0
      },
      "River": {
        "precision": 0.9946524064171123,
        "recall": 0.992,
        "f1-score": 0.9933244325767691,
        "support": 375.0
      },
      "SeaLake": {
        "precision": 1.0,
        "recall": 0.9977777777777778,
        "f1-score": 0.9988876529477196,
        "support": 450.0
      }
    }
  }
}


===== results/L1/per_class_test.csv =====
class,precision,recall,f1-score,support
AnnualCrop,0.9866071428571429,0.9822222222222222,0.9844097995545658,450.0
Forest,1.0,0.9955555555555555,0.9977728285077951,450.0
HerbaceousVegetation,0.9888143176733781,0.9822222222222222,0.9855072463768116,450.0
Highway,0.9788359788359788,0.9866666666666667,0.9827357237715804,375.0
Industrial,0.9893048128342246,0.9866666666666667,0.9879839786381842,375.0
Pasture,0.9867549668874173,0.9933333333333333,0.9900332225913622,300.0
PermanentCrop,0.9736842105263158,0.9866666666666667,0.9801324503311258,375.0
Residential,0.9955555555555555,0.9955555555555555,0.9955555555555555,450.0
River,0.9946524064171123,0.992,0.9933244325767691,375.0
SeaLake,1.0,0.9977777777777778,0.9988876529477196,450.0



===== results/L1/per_class_val.csv =====
class,precision,recall,f1-score,support
AnnualCrop,0.9822222222222222,0.9822222222222222,0.9822222222222222,450.0
Forest,0.9977827050997783,1.0,0.9988901220865705,450.0
HerbaceousVegetation,0.9778761061946902,0.9822222222222222,0.9800443458980045,450.0
Highway,0.9919786096256684,0.9893333333333333,0.9906542056074766,375.0
Industrial,0.9920634920634921,1.0,0.9960159362549801,375.0
Pasture,0.9898305084745763,0.9733333333333334,0.9815126050420168,300.0
PermanentCrop,0.9683377308707124,0.9786666666666667,0.9734748010610079,375.0
Residential,1.0,0.9977777777777778,0.9988876529477196,450.0
River,0.9946380697050938,0.9893333333333333,0.9919786096256684,375.0
SeaLake,1.0,0.9977777777777778,0.9988876529477196,450.0



===== results/L1/predictions.csv =====
path,true_label,pred_label,confidence,correct
eurosat/2750/AnnualCrop/AnnualCrop_1002.jpg,AnnualCrop,AnnualCrop,0.9974921,True
eurosat/2750/AnnualCrop/AnnualCrop_1006.jpg,AnnualCrop,AnnualCrop,0.9999944,True
eurosat/2750/AnnualCrop/AnnualCrop_1008.jpg,AnnualCrop,AnnualCrop,0.9999988,True
eurosat/2750/AnnualCrop/AnnualCrop_1012.jpg,AnnualCrop,AnnualCrop,0.99952555,True
eurosat/2750/AnnualCrop/AnnualCrop_1015.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_1017.jpg,AnnualCrop,AnnualCrop,0.99999964,True
eurosat/2750/AnnualCrop/AnnualCrop_1030.jpg,AnnualCrop,AnnualCrop,0.99995995,True
eurosat/2750/AnnualCrop/AnnualCrop_1034.jpg,AnnualCrop,AnnualCrop,0.999997,True
eurosat/2750/AnnualCrop/AnnualCrop_1036.jpg,AnnualCrop,AnnualCrop,0.99889416,True
eurosat/2750/AnnualCrop/AnnualCrop_104.jpg,AnnualCrop,AnnualCrop,0.9995814,True
eurosat/2750/AnnualCrop/AnnualCrop_1056.jpg,AnnualCrop,AnnualCrop,0.99999964,True
eurosat/2750/AnnualCrop/AnnualCrop_1058.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_106.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_1065.jpg,AnnualCrop,AnnualCrop,0.9999794,True
eurosat/2750/AnnualCrop/AnnualCrop_1081.jpg,AnnualCrop,AnnualCrop,0.99999714,True
eurosat/2750/AnnualCrop/AnnualCrop_1084.jpg,AnnualCrop,AnnualCrop,0.83489937,True
eurosat/2750/AnnualCrop/AnnualCrop_1091.jpg,AnnualCrop,AnnualCrop,0.99999094,True
eurosat/2750/AnnualCrop/AnnualCrop_1094.jpg,AnnualCrop,AnnualCrop,0.9997589,True
eurosat/2750/AnnualCrop/AnnualCrop_11.jpg,AnnualCrop,AnnualCrop,0.9597855,True
eurosat/2750/AnnualCrop/AnnualCrop_1108.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_1110.jpg,AnnualCrop,AnnualCrop,0.9862833,True
eurosat/2750/AnnualCrop/AnnualCrop_1115.jpg,AnnualCrop,AnnualCrop,0.999979,True
eurosat/2750/AnnualCrop/AnnualCrop_1118.jpg,AnnualCrop,AnnualCrop,0.99999833,True
eurosat/2750/AnnualCrop/AnnualCrop_1122.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_1127.jpg,AnnualCrop,AnnualCrop,0.9999237,True
eurosat/2750/AnnualCrop/AnnualCrop_1136.jpg,AnnualCrop,AnnualCrop,0.98973185,True
eurosat/2750/AnnualCrop/AnnualCrop_1143.jpg,AnnualCrop,AnnualCrop,0.99999595,True
eurosat/2750/AnnualCrop/AnnualCrop_1153.jpg,AnnualCrop,AnnualCrop,0.9999938,True
eurosat/2750/AnnualCrop/AnnualCrop_1172.jpg,AnnualCrop,AnnualCrop,0.99996805,True
eurosat/2750/AnnualCrop/AnnualCrop_1179.jpg,AnnualCrop,AnnualCrop,0.99654406,True
eurosat/2750/AnnualCrop/AnnualCrop_118.jpg,AnnualCrop,AnnualCrop,0.9981456,True
eurosat/2750/AnnualCrop/AnnualCrop_1180.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_1182.jpg,AnnualCrop,AnnualCrop,0.9823054,True
eurosat/2750/AnnualCrop/AnnualCrop_1184.jpg,AnnualCrop,AnnualCrop,0.99996996,True
eurosat/2750/AnnualCrop/AnnualCrop_1193.jpg,AnnualCrop,AnnualCrop,0.99999225,True
eurosat/2750/AnnualCrop/AnnualCrop_1200.jpg,AnnualCrop,AnnualCrop,0.9995135,True
eurosat/2750/AnnualCrop/AnnualCrop_1203.jpg,AnnualCrop,AnnualCrop,0.9999988,True
eurosat/2750/AnnualCrop/AnnualCrop_1226.jpg,AnnualCrop,AnnualCrop,0.99997497,True
eurosat/2750/AnnualCrop/AnnualCrop_1228.jpg,AnnualCrop,AnnualCrop,0.999845,True
eurosat/2750/AnnualCrop/AnnualCrop_1232.jpg,AnnualCrop,AnnualCrop,0.99999845,True
eurosat/2750/AnnualCrop/AnnualCrop_124.jpg,AnnualCrop,AnnualCrop,0.99999404,True
eurosat/2750/AnnualCrop/AnnualCrop_1250.jpg,AnnualCrop,AnnualCrop,0.9994906,True
eurosat/2750/AnnualCrop/AnnualCrop_1262.jpg,AnnualCrop,AnnualCrop,0.99999905,True
eurosat/2750/AnnualCrop/AnnualCrop_1270.jpg,AnnualCrop,AnnualCrop,0.99999917,True
eurosat/2750/AnnualCrop/AnnualCrop_1287.jpg,AnnualCrop,AnnualCrop,0.99955183,True
eurosat/2750/AnnualCrop/AnnualCrop_1296.jpg,AnnualCrop,AnnualCrop,0.9999285,True
eurosat/2750/AnnualCrop/AnnualCrop_1299.jpg,AnnualCrop,AnnualCrop,0.9999337,True
eurosat/2750/AnnualCrop/AnnualCrop_1300.jpg,AnnualCrop,AnnualCrop,0.9998729,True
eurosat/2750/AnnualCrop/AnnualCrop_1319.jpg,AnnualCrop,AnnualCrop,0.9999931,True
eurosat/2750/AnnualCrop/AnnualCrop_1321.jpg,AnnualCrop,AnnualCrop,0.99999416,True
eurosat/2750/AnnualCrop/AnnualCrop_1339.jpg,AnnualCrop,AnnualCrop,0.9960472,True
eurosat/2750/AnnualCrop/AnnualCrop_1349.jpg,AnnualCrop,AnnualCrop,0.99988115,True
eurosat/2750/AnnualCrop/AnnualCrop_1351.jpg,AnnualCrop,AnnualCrop,0.9999957,True
eurosat/2750/AnnualCrop/AnnualCrop_1354.jpg,AnnualCrop,AnnualCrop,0.9999925,True
eurosat/2750/AnnualCrop/AnnualCrop_1355.jpg,AnnualCrop,AnnualCrop,0.7516242,True
eurosat/2750/AnnualCrop/AnnualCrop_137.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_1374.jpg,AnnualCrop,AnnualCrop,0.99520963,True
eurosat/2750/AnnualCrop/AnnualCrop_1375.jpg,AnnualCrop,AnnualCrop,0.9990125,True
eurosat/2750/AnnualCrop/AnnualCrop_1392.jpg,AnnualCrop,AnnualCrop,0.99993694,True
eurosat/2750/AnnualCrop/AnnualCrop_1401.jpg,AnnualCrop,AnnualCrop,0.9999895,True
eurosat/2750/AnnualCrop/AnnualCrop_1405.jpg,AnnualCrop,AnnualCrop,0.9999298,True
eurosat/2750/AnnualCrop/AnnualCrop_1411.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_1418.jpg,AnnualCrop,AnnualCrop,0.99999225,True
eurosat/2750/AnnualCrop/AnnualCrop_1419.jpg,AnnualCrop,AnnualCrop,0.99826163,True
eurosat/2750/AnnualCrop/AnnualCrop_1420.jpg,AnnualCrop,AnnualCrop,0.9999877,True
eurosat/2750/AnnualCrop/AnnualCrop_1421.jpg,AnnualCrop,AnnualCrop,0.9999876,True
eurosat/2750/AnnualCrop/AnnualCrop_1424.jpg,AnnualCrop,AnnualCrop,0.99993885,True
eurosat/2750/AnnualCrop/AnnualCrop_1426.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_1434.jpg,AnnualCrop,AnnualCrop,0.99999714,True
eurosat/2750/AnnualCrop/AnnualCrop_1441.jpg,AnnualCrop,PermanentCrop,0.5879364,False
eurosat/2750/AnnualCrop/AnnualCrop_1462.jpg,AnnualCrop,AnnualCrop,0.9999844,True
eurosat/2750/AnnualCrop/AnnualCrop_1464.jpg,AnnualCrop,AnnualCrop,0.9998385,True
eurosat/2750/AnnualCrop/AnnualCrop_147.jpg,AnnualCrop,AnnualCrop,0.9999696,True
eurosat/2750/AnnualCrop/AnnualCrop_1481.jpg,AnnualCrop,AnnualCrop,0.9999777,True
eurosat/2750/AnnualCrop/AnnualCrop_1482.jpg,AnnualCrop,AnnualCrop,0.999995,True
eurosat/2750/AnnualCrop/AnnualCrop_1484.jpg,AnnualCrop,AnnualCrop,0.9999896,True
eurosat/2750/AnnualCrop/AnnualCrop_1486.jpg,AnnualCrop,AnnualCrop,0.9999356,True
eurosat/2750/AnnualCrop/AnnualCrop_1501.jpg,AnnualCrop,AnnualCrop,0.79404354,True
eurosat/2750/AnnualCrop/AnnualCrop_1518.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_1520.jpg,AnnualCrop,AnnualCrop,0.99996126,True
eurosat/2750/AnnualCrop/AnnualCrop_1534.jpg,AnnualCrop,AnnualCrop,0.59735775,True
eurosat/2750/AnnualCrop/AnnualCrop_1541.jpg,AnnualCrop,AnnualCrop,0.9999958,True
eurosat/2750/AnnualCrop/AnnualCrop_1544.jpg,AnnualCrop,AnnualCrop,0.99998486,True
eurosat/2750/AnnualCrop/AnnualCrop_1559.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_156.jpg,AnnualCrop,AnnualCrop,0.99999034,True
eurosat/2750/AnnualCrop/AnnualCrop_1560.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_1561.jpg,AnnualCrop,AnnualCrop,0.9999738,True
eurosat/2750/AnnualCrop/AnnualCrop_1569.jpg,AnnualCrop,AnnualCrop,0.9999981,True
eurosat/2750/AnnualCrop/AnnualCrop_1570.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_1573.jpg,AnnualCrop,AnnualCrop,0.99996305,True
eurosat/2750/AnnualCrop/AnnualCrop_1576.jpg,AnnualCrop,AnnualCrop,0.9980414,True
eurosat/2750/AnnualCrop/AnnualCrop_158.jpg,AnnualCrop,AnnualCrop,0.6542106,True
eurosat/2750/AnnualCrop/AnnualCrop_1580.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_1582.jpg,AnnualCrop,AnnualCrop,0.99998,True
eurosat/2750/AnnualCrop/AnnualCrop_1586.jpg,AnnualCrop,AnnualCrop,0.99999833,True
eurosat/2750/AnnualCrop/AnnualCrop_1587.jpg,AnnualCrop,AnnualCrop,0.93403006,True
eurosat/2750/AnnualCrop/AnnualCrop_1592.jpg,AnnualCrop,AnnualCrop,0.61434644,True
eurosat/2750/AnnualCrop/AnnualCrop_16.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_1602.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_1604.jpg,AnnualCrop,AnnualCrop,0.99998784,True
eurosat/2750/AnnualCrop/AnnualCrop_1606.jpg,AnnualCrop,AnnualCrop,0.9999964,True
eurosat/2750/AnnualCrop/AnnualCrop_1611.jpg,AnnualCrop,AnnualCrop,0.9998155,True
eurosat/2750/AnnualCrop/AnnualCrop_1614.jpg,AnnualCrop,AnnualCrop,0.9999831,True
eurosat/2750/AnnualCrop/AnnualCrop_1618.jpg,AnnualCrop,AnnualCrop,0.9986029,True
eurosat/2750/AnnualCrop/AnnualCrop_1619.jpg,AnnualCrop,AnnualCrop,0.998454,True
eurosat/2750/AnnualCrop/AnnualCrop_1627.jpg,AnnualCrop,AnnualCrop,0.9999813,True
eurosat/2750/AnnualCrop/AnnualCrop_1630.jpg,AnnualCrop,AnnualCrop,0.9999099,True
eurosat/2750/AnnualCrop/AnnualCrop_1631.jpg,AnnualCrop,AnnualCrop,0.9999771,True
eurosat/2750/AnnualCrop/AnnualCrop_1636.jpg,AnnualCrop,AnnualCrop,0.9994394,True
eurosat/2750/AnnualCrop/AnnualCrop_1644.jpg,AnnualCrop,AnnualCrop,0.99999535,True
eurosat/2750/AnnualCrop/AnnualCrop_1658.jpg,AnnualCrop,AnnualCrop,0.99999905,True
eurosat/2750/AnnualCrop/AnnualCrop_1664.jpg,AnnualCrop,AnnualCrop,0.99998987,True
eurosat/2750/AnnualCrop/AnnualCrop_1665.jpg,AnnualCrop,AnnualCrop,0.4909659,True
eurosat/2750/AnnualCrop/AnnualCrop_1674.jpg,AnnualCrop,AnnualCrop,0.99999845,True
eurosat/2750/AnnualCrop/AnnualCrop_1677.jpg,AnnualCrop,AnnualCrop,0.9999989,True
eurosat/2750/AnnualCrop/AnnualCrop_1683.jpg,AnnualCrop,AnnualCrop,0.9999975,True
eurosat/2750/AnnualCrop/AnnualCrop_1685.jpg,AnnualCrop,AnnualCrop,0.9999833,True
eurosat/2750/AnnualCrop/AnnualCrop_1689.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_1692.jpg,AnnualCrop,AnnualCrop,0.9999963,True
eurosat/2750/AnnualCrop/AnnualCrop_170.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_1704.jpg,AnnualCrop,AnnualCrop,0.8955112,True
eurosat/2750/AnnualCrop/AnnualCrop_1714.jpg,AnnualCrop,AnnualCrop,0.99999106,True
eurosat/2750/AnnualCrop/AnnualCrop_1722.jpg,AnnualCrop,AnnualCrop,0.9997435,True
eurosat/2750/AnnualCrop/AnnualCrop_1731.jpg,AnnualCrop,AnnualCrop,0.9999368,True
eurosat/2750/AnnualCrop/AnnualCrop_1732.jpg,AnnualCrop,AnnualCrop,0.9897698,True
eurosat/2750/AnnualCrop/AnnualCrop_174.jpg,AnnualCrop,AnnualCrop,0.99990904,True
eurosat/2750/AnnualCrop/AnnualCrop_1764.jpg,AnnualCrop,AnnualCrop,0.9998791,True
eurosat/2750/AnnualCrop/AnnualCrop_1767.jpg,AnnualCrop,AnnualCrop,0.9999949,True
eurosat/2750/AnnualCrop/AnnualCrop_1768.jpg,AnnualCrop,AnnualCrop,0.9999757,True
eurosat/2750/AnnualCrop/AnnualCrop_1776.jpg,AnnualCrop,AnnualCrop,0.99922574,True
eurosat/2750/AnnualCrop/AnnualCrop_1780.jpg,AnnualCrop,AnnualCrop,0.9999982,True
eurosat/2750/AnnualCrop/AnnualCrop_1782.jpg,AnnualCrop,AnnualCrop,0.9986731,True
eurosat/2750/AnnualCrop/AnnualCrop_1788.jpg,AnnualCrop,AnnualCrop,0.99110717,True
eurosat/2750/AnnualCrop/AnnualCrop_179.jpg,AnnualCrop,AnnualCrop,0.9999739,True
eurosat/2750/AnnualCrop/AnnualCrop_1791.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_1793.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_1795.jpg,AnnualCrop,AnnualCrop,0.9989698,True
eurosat/2750/AnnualCrop/AnnualCrop_1803.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_1804.jpg,AnnualCrop,AnnualCrop,0.9999862,True
eurosat/2750/AnnualCrop/AnnualCrop_1808.jpg,AnnualCrop,AnnualCrop,0.9999863,True
eurosat/2750/AnnualCrop/AnnualCrop_1825.jpg,AnnualCrop,AnnualCrop,0.9999827,True
eurosat/2750/AnnualCrop/AnnualCrop_1826.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_1827.jpg,AnnualCrop,AnnualCrop,0.9999969,True
eurosat/2750/AnnualCrop/AnnualCrop_1830.jpg,AnnualCrop,AnnualCrop,0.9987625,True
eurosat/2750/AnnualCrop/AnnualCrop_1834.jpg,AnnualCrop,AnnualCrop,0.99999785,True
eurosat/2750/AnnualCrop/AnnualCrop_1857.jpg,AnnualCrop,AnnualCrop,0.9999957,True
eurosat/2750/AnnualCrop/AnnualCrop_187.jpg,AnnualCrop,AnnualCrop,0.7448313,True
eurosat/2750/AnnualCrop/AnnualCrop_1873.jpg,AnnualCrop,AnnualCrop,0.7788793,True
eurosat/2750/AnnualCrop/AnnualCrop_1874.jpg,AnnualCrop,AnnualCrop,0.99994373,True
eurosat/2750/AnnualCrop/AnnualCrop_1877.jpg,AnnualCrop,AnnualCrop,0.99999654,True
eurosat/2750/AnnualCrop/AnnualCrop_1879.jpg,AnnualCrop,AnnualCrop,0.99998724,True
eurosat/2750/AnnualCrop/AnnualCrop_1881.jpg,AnnualCrop,AnnualCrop,0.9999938,True
eurosat/2750/AnnualCrop/AnnualCrop_1906.jpg,AnnualCrop,AnnualCrop,0.99997497,True
eurosat/2750/AnnualCrop/AnnualCrop_1912.jpg,AnnualCrop,AnnualCrop,0.99999857,True
eurosat/2750/AnnualCrop/AnnualCrop_1916.jpg,AnnualCrop,AnnualCrop,0.9998294,True
eurosat/2750/AnnualCrop/AnnualCrop_1918.jpg,AnnualCrop,AnnualCrop,0.99997616,True
eurosat/2750/AnnualCrop/AnnualCrop_1926.jpg,AnnualCrop,AnnualCrop,0.99999356,True
eurosat/2750/AnnualCrop/AnnualCrop_1927.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_1943.jpg,AnnualCrop,AnnualCrop,0.9999989,True
eurosat/2750/AnnualCrop/AnnualCrop_1956.jpg,AnnualCrop,AnnualCrop,0.9979292,True
eurosat/2750/AnnualCrop/AnnualCrop_1959.jpg,AnnualCrop,AnnualCrop,0.99997735,True
eurosat/2750/AnnualCrop/AnnualCrop_1961.jpg,AnnualCrop,PermanentCrop,0.83113694,False
eurosat/2750/AnnualCrop/AnnualCrop_1968.jpg,AnnualCrop,HerbaceousVegetation,0.9366227,False
eurosat/2750/AnnualCrop/AnnualCrop_1969.jpg,AnnualCrop,AnnualCrop,0.99925464,True
eurosat/2750/AnnualCrop/AnnualCrop_1970.jpg,AnnualCrop,AnnualCrop,0.9998671,True
eurosat/2750/AnnualCrop/AnnualCrop_1990.jpg,AnnualCrop,AnnualCrop,0.99973303,True
eurosat/2750/AnnualCrop/AnnualCrop_2004.jpg,AnnualCrop,AnnualCrop,0.99990845,True
eurosat/2750/AnnualCrop/AnnualCrop_2005.jpg,AnnualCrop,AnnualCrop,0.999739,True
eurosat/2750/AnnualCrop/AnnualCrop_2011.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_2014.jpg,AnnualCrop,AnnualCrop,0.9999366,True
eurosat/2750/AnnualCrop/AnnualCrop_2020.jpg,AnnualCrop,AnnualCrop,0.9999362,True
eurosat/2750/AnnualCrop/AnnualCrop_2023.jpg,AnnualCrop,AnnualCrop,0.99958664,True
eurosat/2750/AnnualCrop/AnnualCrop_2024.jpg,AnnualCrop,AnnualCrop,0.99999964,True
eurosat/2750/AnnualCrop/AnnualCrop_2029.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_2031.jpg,AnnualCrop,AnnualCrop,0.9999883,True
eurosat/2750/AnnualCrop/AnnualCrop_2033.jpg,AnnualCrop,AnnualCrop,0.9999944,True
eurosat/2750/AnnualCrop/AnnualCrop_2036.jpg,AnnualCrop,AnnualCrop,0.9999273,True
eurosat/2750/AnnualCrop/AnnualCrop_2039.jpg,AnnualCrop,AnnualCrop,0.9999546,True
eurosat/2750/AnnualCrop/AnnualCrop_2040.jpg,AnnualCrop,AnnualCrop,0.99999547,True
eurosat/2750/AnnualCrop/AnnualCrop_2042.jpg,AnnualCrop,AnnualCrop,0.9977889,True
eurosat/2750/AnnualCrop/AnnualCrop_2048.jpg,AnnualCrop,AnnualCrop,0.99999523,True
eurosat/2750/AnnualCrop/AnnualCrop_2049.jpg,AnnualCrop,AnnualCrop,0.99973434,True
eurosat/2750/AnnualCrop/AnnualCrop_2053.jpg,AnnualCrop,AnnualCrop,0.9999987,True
eurosat/2750/AnnualCrop/AnnualCrop_2060.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_2064.jpg,AnnualCrop,AnnualCrop,0.99996805,True
eurosat/2750/AnnualCrop/AnnualCrop_2076.jpg,AnnualCrop,AnnualCrop,0.99999607,True
eurosat/2750/AnnualCrop/AnnualCrop_2083.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2087.jpg,AnnualCrop,AnnualCrop,0.9995882,True
eurosat/2750/AnnualCrop/AnnualCrop_2091.jpg,AnnualCrop,AnnualCrop,0.9999901,True
eurosat/2750/AnnualCrop/AnnualCrop_2095.jpg,AnnualCrop,AnnualCrop,0.9997116,True
eurosat/2750/AnnualCrop/AnnualCrop_2096.jpg,AnnualCrop,AnnualCrop,0.9999951,True
eurosat/2750/AnnualCrop/AnnualCrop_2112.jpg,AnnualCrop,AnnualCrop,0.9999685,True
eurosat/2750/AnnualCrop/AnnualCrop_2114.jpg,AnnualCrop,AnnualCrop,0.99999607,True
eurosat/2750/AnnualCrop/AnnualCrop_2127.jpg,AnnualCrop,AnnualCrop,0.9999989,True
eurosat/2750/AnnualCrop/AnnualCrop_213.jpg,AnnualCrop,AnnualCrop,0.99999666,True
eurosat/2750/AnnualCrop/AnnualCrop_2134.jpg,AnnualCrop,AnnualCrop,0.9997726,True
eurosat/2750/AnnualCrop/AnnualCrop_2150.jpg,AnnualCrop,AnnualCrop,0.83751845,True
eurosat/2750/AnnualCrop/AnnualCrop_2160.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2166.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_2173.jpg,AnnualCrop,AnnualCrop,0.99999654,True
eurosat/2750/AnnualCrop/AnnualCrop_218.jpg,AnnualCrop,AnnualCrop,0.99009085,True
eurosat/2750/AnnualCrop/AnnualCrop_2186.jpg,AnnualCrop,AnnualCrop,0.9999982,True
eurosat/2750/AnnualCrop/AnnualCrop_2193.jpg,AnnualCrop,AnnualCrop,0.9999672,True
eurosat/2750/AnnualCrop/AnnualCrop_2195.jpg,AnnualCrop,AnnualCrop,0.99999464,True
eurosat/2750/AnnualCrop/AnnualCrop_2197.jpg,AnnualCrop,AnnualCrop,0.9998323,True
eurosat/2750/AnnualCrop/AnnualCrop_2206.jpg,AnnualCrop,AnnualCrop,0.9998636,True
eurosat/2750/AnnualCrop/AnnualCrop_221.jpg,AnnualCrop,AnnualCrop,0.9999845,True
eurosat/2750/AnnualCrop/AnnualCrop_2211.jpg,AnnualCrop,AnnualCrop,0.99961215,True
eurosat/2750/AnnualCrop/AnnualCrop_2216.jpg,AnnualCrop,AnnualCrop,0.9999913,True
eurosat/2750/AnnualCrop/AnnualCrop_2220.jpg,AnnualCrop,AnnualCrop,0.99999714,True
eurosat/2750/AnnualCrop/AnnualCrop_2227.jpg,AnnualCrop,AnnualCrop,0.99999917,True
eurosat/2750/AnnualCrop/AnnualCrop_2229.jpg,AnnualCrop,AnnualCrop,0.99999917,True
eurosat/2750/AnnualCrop/AnnualCrop_2230.jpg,AnnualCrop,PermanentCrop,0.88894325,False
eurosat/2750/AnnualCrop/AnnualCrop_2232.jpg,AnnualCrop,AnnualCrop,0.9998209,True
eurosat/2750/AnnualCrop/AnnualCrop_2233.jpg,AnnualCrop,AnnualCrop,0.99140584,True
eurosat/2750/AnnualCrop/AnnualCrop_2244.jpg,AnnualCrop,AnnualCrop,0.99993396,True
eurosat/2750/AnnualCrop/AnnualCrop_2259.jpg,AnnualCrop,AnnualCrop,0.99996245,True
eurosat/2750/AnnualCrop/AnnualCrop_2267.jpg,AnnualCrop,AnnualCrop,0.99993205,True
eurosat/2750/AnnualCrop/AnnualCrop_2272.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_2289.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_229.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2293.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2294.jpg,AnnualCrop,AnnualCrop,0.9999609,True
eurosat/2750/AnnualCrop/AnnualCrop_2310.jpg,AnnualCrop,AnnualCrop,0.99999726,True
eurosat/2750/AnnualCrop/AnnualCrop_2320.jpg,AnnualCrop,AnnualCrop,0.99999416,True
eurosat/2750/AnnualCrop/AnnualCrop_2321.jpg,AnnualCrop,AnnualCrop,0.9999875,True
eurosat/2750/AnnualCrop/AnnualCrop_2334.jpg,AnnualCrop,AnnualCrop,0.99999285,True
eurosat/2750/AnnualCrop/AnnualCrop_2339.jpg,AnnualCrop,AnnualCrop,0.99999404,True
eurosat/2750/AnnualCrop/AnnualCrop_2341.jpg,AnnualCrop,AnnualCrop,0.9999548,True
eurosat/2750/AnnualCrop/AnnualCrop_2345.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_2349.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_2352.jpg,AnnualCrop,AnnualCrop,0.9997178,True
eurosat/2750/AnnualCrop/AnnualCrop_2363.jpg,AnnualCrop,AnnualCrop,0.999567,True
eurosat/2750/AnnualCrop/AnnualCrop_2366.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_2372.jpg,AnnualCrop,AnnualCrop,0.9999881,True
eurosat/2750/AnnualCrop/AnnualCrop_2374.jpg,AnnualCrop,AnnualCrop,0.99998415,True
eurosat/2750/AnnualCrop/AnnualCrop_2377.jpg,AnnualCrop,AnnualCrop,0.99022746,True
eurosat/2750/AnnualCrop/AnnualCrop_238.jpg,AnnualCrop,PermanentCrop,0.9555142,False
eurosat/2750/AnnualCrop/AnnualCrop_2385.jpg,AnnualCrop,AnnualCrop,0.9999819,True
eurosat/2750/AnnualCrop/AnnualCrop_2386.jpg,AnnualCrop,AnnualCrop,0.99999845,True
eurosat/2750/AnnualCrop/AnnualCrop_2387.jpg,AnnualCrop,AnnualCrop,0.99938345,True
eurosat/2750/AnnualCrop/AnnualCrop_2392.jpg,AnnualCrop,AnnualCrop,0.9999598,True
eurosat/2750/AnnualCrop/AnnualCrop_2411.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_2414.jpg,AnnualCrop,AnnualCrop,0.9999957,True
eurosat/2750/AnnualCrop/AnnualCrop_2415.jpg,AnnualCrop,AnnualCrop,0.99951804,True
eurosat/2750/AnnualCrop/AnnualCrop_2421.jpg,AnnualCrop,AnnualCrop,0.785573,True
eurosat/2750/AnnualCrop/AnnualCrop_2441.jpg,AnnualCrop,AnnualCrop,0.9992705,True
eurosat/2750/AnnualCrop/AnnualCrop_2443.jpg,AnnualCrop,AnnualCrop,0.9999788,True
eurosat/2750/AnnualCrop/AnnualCrop_2454.jpg,AnnualCrop,AnnualCrop,0.99999964,True
eurosat/2750/AnnualCrop/AnnualCrop_2465.jpg,AnnualCrop,AnnualCrop,0.9999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2466.jpg,AnnualCrop,AnnualCrop,0.9999969,True
eurosat/2750/AnnualCrop/AnnualCrop_2467.jpg,AnnualCrop,AnnualCrop,0.6205692,True
eurosat/2750/AnnualCrop/AnnualCrop_247.jpg,AnnualCrop,AnnualCrop,0.9998573,True
eurosat/2750/AnnualCrop/AnnualCrop_2471.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2478.jpg,AnnualCrop,AnnualCrop,0.9999938,True
eurosat/2750/AnnualCrop/AnnualCrop_2480.jpg,AnnualCrop,AnnualCrop,0.99909806,True
eurosat/2750/AnnualCrop/AnnualCrop_2488.jpg,AnnualCrop,AnnualCrop,0.9996716,True
eurosat/2750/AnnualCrop/AnnualCrop_2494.jpg,AnnualCrop,AnnualCrop,0.99999845,True
eurosat/2750/AnnualCrop/AnnualCrop_2509.jpg,AnnualCrop,AnnualCrop,0.99996495,True
eurosat/2750/AnnualCrop/AnnualCrop_251.jpg,AnnualCrop,AnnualCrop,0.9999975,True
eurosat/2750/AnnualCrop/AnnualCrop_2516.jpg,AnnualCrop,AnnualCrop,0.9999628,True
eurosat/2750/AnnualCrop/AnnualCrop_2517.jpg,AnnualCrop,AnnualCrop,0.9999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2522.jpg,AnnualCrop,AnnualCrop,0.9996873,True
eurosat/2750/AnnualCrop/AnnualCrop_2524.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_2525.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_2527.jpg,AnnualCrop,AnnualCrop,0.9999733,True
eurosat/2750/AnnualCrop/AnnualCrop_2533.jpg,AnnualCrop,AnnualCrop,0.99989426,True
eurosat/2750/AnnualCrop/AnnualCrop_2535.jpg,AnnualCrop,AnnualCrop,0.9999058,True
eurosat/2750/AnnualCrop/AnnualCrop_2549.jpg,AnnualCrop,AnnualCrop,0.999995,True
eurosat/2750/AnnualCrop/AnnualCrop_256.jpg,AnnualCrop,AnnualCrop,0.9999821,True
eurosat/2750/AnnualCrop/AnnualCrop_2575.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_2577.jpg,AnnualCrop,AnnualCrop,0.99999845,True
eurosat/2750/AnnualCrop/AnnualCrop_2579.jpg,AnnualCrop,AnnualCrop,0.9999939,True
eurosat/2750/AnnualCrop/AnnualCrop_2581.jpg,AnnualCrop,AnnualCrop,0.99921834,True
eurosat/2750/AnnualCrop/AnnualCrop_2582.jpg,AnnualCrop,AnnualCrop,0.984212,True
eurosat/2750/AnnualCrop/AnnualCrop_2584.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2590.jpg,AnnualCrop,AnnualCrop,0.9999547,True
eurosat/2750/AnnualCrop/AnnualCrop_2602.jpg,AnnualCrop,AnnualCrop,0.99999964,True
eurosat/2750/AnnualCrop/AnnualCrop_2607.jpg,AnnualCrop,AnnualCrop,0.99796,True
eurosat/2750/AnnualCrop/AnnualCrop_2618.jpg,AnnualCrop,AnnualCrop,0.9999716,True
eurosat/2750/AnnualCrop/AnnualCrop_2633.jpg,AnnualCrop,AnnualCrop,0.99999166,True
eurosat/2750/AnnualCrop/AnnualCrop_2638.jpg,AnnualCrop,AnnualCrop,0.9999882,True
eurosat/2750/AnnualCrop/AnnualCrop_264.jpg,AnnualCrop,AnnualCrop,0.9999062,True
eurosat/2750/AnnualCrop/AnnualCrop_2643.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_2644.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2651.jpg,AnnualCrop,AnnualCrop,0.9999974,True
eurosat/2750/AnnualCrop/AnnualCrop_2656.jpg,AnnualCrop,AnnualCrop,0.9997185,True
eurosat/2750/AnnualCrop/AnnualCrop_2665.jpg,AnnualCrop,AnnualCrop,0.99999845,True
eurosat/2750/AnnualCrop/AnnualCrop_2667.jpg,AnnualCrop,AnnualCrop,0.999969,True
eurosat/2750/AnnualCrop/AnnualCrop_2669.jpg,AnnualCrop,AnnualCrop,0.9999969,True
eurosat/2750/AnnualCrop/AnnualCrop_267.jpg,AnnualCrop,AnnualCrop,0.99999297,True
eurosat/2750/AnnualCrop/AnnualCrop_2692.jpg,AnnualCrop,AnnualCrop,0.9817368,True
eurosat/2750/AnnualCrop/AnnualCrop_2695.jpg,AnnualCrop,AnnualCrop,0.9999933,True
eurosat/2750/AnnualCrop/AnnualCrop_2711.jpg,AnnualCrop,AnnualCrop,0.9999931,True
eurosat/2750/AnnualCrop/AnnualCrop_2714.jpg,AnnualCrop,AnnualCrop,0.99966216,True
eurosat/2750/AnnualCrop/AnnualCrop_2716.jpg,AnnualCrop,AnnualCrop,0.999949,True
eurosat/2750/AnnualCrop/AnnualCrop_2726.jpg,AnnualCrop,AnnualCrop,0.9999945,True
eurosat/2750/AnnualCrop/AnnualCrop_273.jpg,AnnualCrop,AnnualCrop,0.99994147,True
eurosat/2750/AnnualCrop/AnnualCrop_2736.jpg,AnnualCrop,AnnualCrop,0.9999906,True
eurosat/2750/AnnualCrop/AnnualCrop_2737.jpg,AnnualCrop,AnnualCrop,0.9999945,True
eurosat/2750/AnnualCrop/AnnualCrop_2747.jpg,AnnualCrop,AnnualCrop,0.99997056,True
eurosat/2750/AnnualCrop/AnnualCrop_2748.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_2749.jpg,AnnualCrop,AnnualCrop,0.99999654,True
eurosat/2750/AnnualCrop/AnnualCrop_2750.jpg,AnnualCrop,AnnualCrop,0.9982039,True
eurosat/2750/AnnualCrop/AnnualCrop_2761.jpg,AnnualCrop,AnnualCrop,0.99875486,True
eurosat/2750/AnnualCrop/AnnualCrop_2770.jpg,AnnualCrop,AnnualCrop,0.99999654,True
eurosat/2750/AnnualCrop/AnnualCrop_2787.jpg,AnnualCrop,AnnualCrop,0.99887806,True
eurosat/2750/AnnualCrop/AnnualCrop_2804.jpg,AnnualCrop,AnnualCrop,0.9955472,True
eurosat/2750/AnnualCrop/AnnualCrop_2818.jpg,AnnualCrop,AnnualCrop,0.99999654,True
eurosat/2750/AnnualCrop/AnnualCrop_2836.jpg,AnnualCrop,AnnualCrop,0.99999666,True
eurosat/2750/AnnualCrop/AnnualCrop_2842.jpg,AnnualCrop,AnnualCrop,0.9982266,True
eurosat/2750/AnnualCrop/AnnualCrop_2849.jpg,AnnualCrop,AnnualCrop,0.9998547,True
eurosat/2750/AnnualCrop/AnnualCrop_285.jpg,AnnualCrop,AnnualCrop,0.99999654,True
eurosat/2750/AnnualCrop/AnnualCrop_2853.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2855.jpg,AnnualCrop,AnnualCrop,0.9999987,True
eurosat/2750/AnnualCrop/AnnualCrop_2858.jpg,AnnualCrop,AnnualCrop,0.9999025,True
eurosat/2750/AnnualCrop/AnnualCrop_2860.jpg,AnnualCrop,AnnualCrop,0.99886924,True
eurosat/2750/AnnualCrop/AnnualCrop_2864.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_2866.jpg,AnnualCrop,AnnualCrop,0.99988663,True
eurosat/2750/AnnualCrop/AnnualCrop_2872.jpg,AnnualCrop,AnnualCrop,0.9997962,True
eurosat/2750/AnnualCrop/AnnualCrop_2879.jpg,AnnualCrop,AnnualCrop,0.99927694,True
eurosat/2750/AnnualCrop/AnnualCrop_2884.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_289.jpg,AnnualCrop,AnnualCrop,0.9984686,True
eurosat/2750/AnnualCrop/AnnualCrop_2894.jpg,AnnualCrop,AnnualCrop,0.99991024,True
eurosat/2750/AnnualCrop/AnnualCrop_2911.jpg,AnnualCrop,AnnualCrop,0.9761806,True
eurosat/2750/AnnualCrop/AnnualCrop_2920.jpg,AnnualCrop,AnnualCrop,0.99995124,True
eurosat/2750/AnnualCrop/AnnualCrop_2922.jpg,AnnualCrop,AnnualCrop,0.9996792,True
eurosat/2750/AnnualCrop/AnnualCrop_2924.jpg,AnnualCrop,AnnualCrop,0.99988043,True
eurosat/2750/AnnualCrop/AnnualCrop_2927.jpg,AnnualCrop,AnnualCrop,0.9999987,True
eurosat/2750/AnnualCrop/AnnualCrop_2928.jpg,AnnualCrop,AnnualCrop,0.99999654,True
eurosat/2750/AnnualCrop/AnnualCrop_293.jpg,AnnualCrop,AnnualCrop,0.999995,True
eurosat/2750/AnnualCrop/AnnualCrop_2930.jpg,AnnualCrop,AnnualCrop,0.99999416,True
eurosat/2750/AnnualCrop/AnnualCrop_2936.jpg,AnnualCrop,AnnualCrop,0.9999988,True
eurosat/2750/AnnualCrop/AnnualCrop_2953.jpg,AnnualCrop,AnnualCrop,0.7789824,True
eurosat/2750/AnnualCrop/AnnualCrop_2963.jpg,AnnualCrop,AnnualCrop,0.99998355,True
eurosat/2750/AnnualCrop/AnnualCrop_2973.jpg,AnnualCrop,AnnualCrop,0.9998123,True
eurosat/2750/AnnualCrop/AnnualCrop_2977.jpg,AnnualCrop,AnnualCrop,0.9999877,True
eurosat/2750/AnnualCrop/AnnualCrop_2978.jpg,AnnualCrop,AnnualCrop,0.9999753,True
eurosat/2750/AnnualCrop/AnnualCrop_2979.jpg,AnnualCrop,AnnualCrop,0.99999917,True
eurosat/2750/AnnualCrop/AnnualCrop_2980.jpg,AnnualCrop,AnnualCrop,0.9999962,True
eurosat/2750/AnnualCrop/AnnualCrop_2984.jpg,AnnualCrop,AnnualCrop,0.9999846,True
eurosat/2750/AnnualCrop/AnnualCrop_2998.jpg,AnnualCrop,AnnualCrop,0.8712827,True
eurosat/2750/AnnualCrop/AnnualCrop_306.jpg,AnnualCrop,AnnualCrop,0.99998426,True
eurosat/2750/AnnualCrop/AnnualCrop_31.jpg,AnnualCrop,AnnualCrop,0.9999496,True
eurosat/2750/AnnualCrop/AnnualCrop_324.jpg,AnnualCrop,AnnualCrop,0.9999974,True
eurosat/2750/AnnualCrop/AnnualCrop_337.jpg,AnnualCrop,AnnualCrop,0.99998224,True
eurosat/2750/AnnualCrop/AnnualCrop_339.jpg,AnnualCrop,AnnualCrop,0.9927322,True
eurosat/2750/AnnualCrop/AnnualCrop_37.jpg,AnnualCrop,AnnualCrop,0.9995276,True
eurosat/2750/AnnualCrop/AnnualCrop_373.jpg,AnnualCrop,PermanentCrop,0.9542985,False
eurosat/2750/AnnualCrop/AnnualCrop_379.jpg,AnnualCrop,AnnualCrop,0.9999989,True
eurosat/2750/AnnualCrop/AnnualCrop_384.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_389.jpg,AnnualCrop,AnnualCrop,0.9999964,True
eurosat/2750/AnnualCrop/AnnualCrop_393.jpg,AnnualCrop,AnnualCrop,0.99999535,True
eurosat/2750/AnnualCrop/AnnualCrop_397.jpg,AnnualCrop,AnnualCrop,0.98619044,True
eurosat/2750/AnnualCrop/AnnualCrop_407.jpg,AnnualCrop,AnnualCrop,0.99873704,True
eurosat/2750/AnnualCrop/AnnualCrop_415.jpg,AnnualCrop,AnnualCrop,0.99999404,True
eurosat/2750/AnnualCrop/AnnualCrop_423.jpg,AnnualCrop,AnnualCrop,0.99974686,True
eurosat/2750/AnnualCrop/AnnualCrop_43.jpg,AnnualCrop,AnnualCrop,0.9999962,True
eurosat/2750/AnnualCrop/AnnualCrop_44.jpg,AnnualCrop,AnnualCrop,0.9975356,True
eurosat/2750/AnnualCrop/AnnualCrop_446.jpg,AnnualCrop,AnnualCrop,0.9999912,True
eurosat/2750/AnnualCrop/AnnualCrop_448.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_457.jpg,AnnualCrop,AnnualCrop,0.9999969,True
eurosat/2750/AnnualCrop/AnnualCrop_463.jpg,AnnualCrop,AnnualCrop,0.9999435,True
eurosat/2750/AnnualCrop/AnnualCrop_480.jpg,AnnualCrop,AnnualCrop,0.99997985,True
eurosat/2750/AnnualCrop/AnnualCrop_484.jpg,AnnualCrop,AnnualCrop,0.9999975,True
eurosat/2750/AnnualCrop/AnnualCrop_490.jpg,AnnualCrop,AnnualCrop,0.99996114,True
eurosat/2750/AnnualCrop/AnnualCrop_495.jpg,AnnualCrop,AnnualCrop,0.99670947,True
eurosat/2750/AnnualCrop/AnnualCrop_499.jpg,AnnualCrop,AnnualCrop,0.9996933,True
eurosat/2750/AnnualCrop/AnnualCrop_503.jpg,AnnualCrop,AnnualCrop,0.9999882,True
eurosat/2750/AnnualCrop/AnnualCrop_514.jpg,AnnualCrop,AnnualCrop,0.9999974,True
eurosat/2750/AnnualCrop/AnnualCrop_525.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_53.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_534.jpg,AnnualCrop,AnnualCrop,0.99999666,True
eurosat/2750/AnnualCrop/AnnualCrop_537.jpg,AnnualCrop,AnnualCrop,0.9999975,True
eurosat/2750/AnnualCrop/AnnualCrop_538.jpg,AnnualCrop,AnnualCrop,0.99999857,True
eurosat/2750/AnnualCrop/AnnualCrop_540.jpg,AnnualCrop,AnnualCrop,0.9999943,True
eurosat/2750/AnnualCrop/AnnualCrop_56.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_560.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_565.jpg,AnnualCrop,AnnualCrop,0.9998361,True
eurosat/2750/AnnualCrop/AnnualCrop_568.jpg,AnnualCrop,AnnualCrop,0.9999877,True
eurosat/2750/AnnualCrop/AnnualCrop_581.jpg,AnnualCrop,AnnualCrop,0.99999917,True
eurosat/2750/AnnualCrop/AnnualCrop_589.jpg,AnnualCrop,AnnualCrop,0.9996401,True
eurosat/2750/AnnualCrop/AnnualCrop_592.jpg,AnnualCrop,AnnualCrop,0.7262564,True
eurosat/2750/AnnualCrop/AnnualCrop_594.jpg,AnnualCrop,AnnualCrop,0.99992144,True
eurosat/2750/AnnualCrop/AnnualCrop_6.jpg,AnnualCrop,AnnualCrop,0.99203074,True
eurosat/2750/AnnualCrop/AnnualCrop_60.jpg,AnnualCrop,AnnualCrop,0.99999833,True
eurosat/2750/AnnualCrop/AnnualCrop_600.jpg,AnnualCrop,AnnualCrop,0.99999547,True
eurosat/2750/AnnualCrop/AnnualCrop_607.jpg,AnnualCrop,AnnualCrop,0.99996436,True
eurosat/2750/AnnualCrop/AnnualCrop_61.jpg,AnnualCrop,AnnualCrop,0.999998,True
eurosat/2750/AnnualCrop/AnnualCrop_613.jpg,AnnualCrop,AnnualCrop,0.996543,True
eurosat/2750/AnnualCrop/AnnualCrop_615.jpg,AnnualCrop,AnnualCrop,0.9990466,True
eurosat/2750/AnnualCrop/AnnualCrop_624.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_625.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_645.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_647.jpg,AnnualCrop,AnnualCrop,0.99999106,True
eurosat/2750/AnnualCrop/AnnualCrop_650.jpg,AnnualCrop,AnnualCrop,0.9999981,True
eurosat/2750/AnnualCrop/AnnualCrop_651.jpg,AnnualCrop,AnnualCrop,0.9999987,True
eurosat/2750/AnnualCrop/AnnualCrop_664.jpg,AnnualCrop,AnnualCrop,0.99989915,True
eurosat/2750/AnnualCrop/AnnualCrop_670.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_693.jpg,AnnualCrop,AnnualCrop,0.99404234,True
eurosat/2750/AnnualCrop/AnnualCrop_698.jpg,AnnualCrop,AnnualCrop,0.99994254,True
eurosat/2750/AnnualCrop/AnnualCrop_705.jpg,AnnualCrop,AnnualCrop,0.9998989,True
eurosat/2750/AnnualCrop/AnnualCrop_706.jpg,AnnualCrop,AnnualCrop,0.99999917,True
eurosat/2750/AnnualCrop/AnnualCrop_707.jpg,AnnualCrop,AnnualCrop,0.99996984,True
eurosat/2750/AnnualCrop/AnnualCrop_72.jpg,AnnualCrop,AnnualCrop,0.99988365,True
eurosat/2750/AnnualCrop/AnnualCrop_722.jpg,AnnualCrop,PermanentCrop,0.9497045,False
eurosat/2750/AnnualCrop/AnnualCrop_724.jpg,AnnualCrop,AnnualCrop,0.99998486,True
eurosat/2750/AnnualCrop/AnnualCrop_732.jpg,AnnualCrop,Pasture,0.9858235,False
eurosat/2750/AnnualCrop/AnnualCrop_735.jpg,AnnualCrop,AnnualCrop,0.9965299,True
eurosat/2750/AnnualCrop/AnnualCrop_740.jpg,AnnualCrop,AnnualCrop,0.9999949,True
eurosat/2750/AnnualCrop/AnnualCrop_760.jpg,AnnualCrop,AnnualCrop,0.9999616,True
eurosat/2750/AnnualCrop/AnnualCrop_761.jpg,AnnualCrop,AnnualCrop,0.9999838,True
eurosat/2750/AnnualCrop/AnnualCrop_764.jpg,AnnualCrop,AnnualCrop,0.9999938,True
eurosat/2750/AnnualCrop/AnnualCrop_766.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_775.jpg,AnnualCrop,AnnualCrop,0.9999914,True
eurosat/2750/AnnualCrop/AnnualCrop_79.jpg,AnnualCrop,AnnualCrop,0.99999154,True
eurosat/2750/AnnualCrop/AnnualCrop_8.jpg,AnnualCrop,AnnualCrop,0.99987483,True
eurosat/2750/AnnualCrop/AnnualCrop_800.jpg,AnnualCrop,AnnualCrop,0.9999881,True
eurosat/2750/AnnualCrop/AnnualCrop_802.jpg,AnnualCrop,AnnualCrop,0.99999774,True
eurosat/2750/AnnualCrop/AnnualCrop_804.jpg,AnnualCrop,AnnualCrop,0.9999989,True
eurosat/2750/AnnualCrop/AnnualCrop_81.jpg,AnnualCrop,AnnualCrop,0.99985397,True
eurosat/2750/AnnualCrop/AnnualCrop_815.jpg,AnnualCrop,AnnualCrop,0.99949324,True
eurosat/2750/AnnualCrop/AnnualCrop_823.jpg,AnnualCrop,AnnualCrop,0.99990976,True
eurosat/2750/AnnualCrop/AnnualCrop_831.jpg,AnnualCrop,AnnualCrop,0.99369687,True
eurosat/2750/AnnualCrop/AnnualCrop_843.jpg,AnnualCrop,AnnualCrop,0.9999609,True
eurosat/2750/AnnualCrop/AnnualCrop_844.jpg,AnnualCrop,AnnualCrop,0.5548232,True
eurosat/2750/AnnualCrop/AnnualCrop_845.jpg,AnnualCrop,AnnualCrop,0.9999589,True
eurosat/2750/AnnualCrop/AnnualCrop_857.jpg,AnnualCrop,AnnualCrop,0.9999963,True
eurosat/2750/AnnualCrop/AnnualCrop_859.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_87.jpg,AnnualCrop,AnnualCrop,0.99999845,True
eurosat/2750/AnnualCrop/AnnualCrop_879.jpg,AnnualCrop,AnnualCrop,0.99993,True
eurosat/2750/AnnualCrop/AnnualCrop_886.jpg,AnnualCrop,AnnualCrop,0.84880686,True
eurosat/2750/AnnualCrop/AnnualCrop_888.jpg,AnnualCrop,AnnualCrop,0.9998846,True
eurosat/2750/AnnualCrop/AnnualCrop_893.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_907.jpg,AnnualCrop,AnnualCrop,0.9987888,True
eurosat/2750/AnnualCrop/AnnualCrop_912.jpg,AnnualCrop,AnnualCrop,0.99999595,True
eurosat/2750/AnnualCrop/AnnualCrop_922.jpg,AnnualCrop,AnnualCrop,0.9999745,True
eurosat/2750/AnnualCrop/AnnualCrop_926.jpg,AnnualCrop,AnnualCrop,0.9999981,True
eurosat/2750/AnnualCrop/AnnualCrop_927.jpg,AnnualCrop,AnnualCrop,0.99931943,True
eurosat/2750/AnnualCrop/AnnualCrop_930.jpg,AnnualCrop,AnnualCrop,0.9994324,True
eurosat/2750/AnnualCrop/AnnualCrop_937.jpg,AnnualCrop,AnnualCrop,0.9999739,True
eurosat/2750/AnnualCrop/AnnualCrop_939.jpg,AnnualCrop,AnnualCrop,0.99999523,True
eurosat/2750/AnnualCrop/AnnualCrop_944.jpg,AnnualCrop,AnnualCrop,0.9999938,True
eurosat/2750/AnnualCrop/AnnualCrop_947.jpg,AnnualCrop,AnnualCrop,0.9999883,True
eurosat/2750/AnnualCrop/AnnualCrop_958.jpg,AnnualCrop,AnnualCrop,0.99995613,True
eurosat/2750/AnnualCrop/AnnualCrop_959.jpg,AnnualCrop,AnnualCrop,0.9999443,True
eurosat/2750/AnnualCrop/AnnualCrop_965.jpg,AnnualCrop,AnnualCrop,0.9970993,True
eurosat/2750/AnnualCrop/AnnualCrop_981.jpg,AnnualCrop,AnnualCrop,0.9999949,True
eurosat/2750/AnnualCrop/AnnualCrop_982.jpg,AnnualCrop,AnnualCrop,0.979007,True
eurosat/2750/AnnualCrop/AnnualCrop_985.jpg,AnnualCrop,AnnualCrop,0.9999974,True
eurosat/2750/Forest/Forest_1.jpg,Forest,Forest,0.999926,True
eurosat/2750/Forest/Forest_1003.jpg,Forest,Forest,0.99999857,True
eurosat/2750/Forest/Forest_1004.jpg,Forest,Forest,0.9999875,True
eurosat/2750/Forest/Forest_1017.jpg,Forest,Forest,0.9999964,True
eurosat/2750/Forest/Forest_1020.jpg,Forest,Forest,0.9999436,True
eurosat/2750/Forest/Forest_1034.jpg,Forest,Forest,0.99999774,True
eurosat/2750/Forest/Forest_1041.jpg,Forest,Forest,0.99983895,True
eurosat/2750/Forest/Forest_1045.jpg,Forest,Forest,0.999941,True
eurosat/2750/Forest/Forest_1067.jpg,Forest,Forest,0.99999535,True
eurosat/2750/Forest/Forest_1099.jpg,Forest,Forest,0.99997556,True
eurosat/2750/Forest/Forest_11.jpg,Forest,Forest,0.9999863,True
eurosat/2750/Forest/Forest_1103.jpg,Forest,Forest,0.9999417,True
eurosat/2750/Forest/Forest_1104.jpg,Forest,Forest,0.99999845,True
eurosat/2750/Forest/Forest_1109.jpg,Forest,Forest,0.977433,True
eurosat/2750/Forest/Forest_1110.jpg,Forest,Forest,0.9998056,True
eurosat/2750/Forest/Forest_1125.jpg,Forest,Forest,0.99999285,True
eurosat/2750/Forest/Forest_1143.jpg,Forest,Forest,0.99999046,True
eurosat/2750/Forest/Forest_1154.jpg,Forest,Forest,0.99275666,True
eurosat/2750/Forest/Forest_1159.jpg,Forest,Forest,0.9999045,True
eurosat/2750/Forest/Forest_1162.jpg,Forest,Forest,0.99999833,True
eurosat/2750/Forest/Forest_1172.jpg,Forest,Forest,0.99998784,True
eurosat/2750/Forest/Forest_1176.jpg,Forest,Forest,0.9992105,True
eurosat/2750/Forest/Forest_118.jpg,Forest,Forest,0.999972,True
eurosat/2750/Forest/Forest_1189.jpg,Forest,Forest,0.9999765,True
eurosat/2750/Forest/Forest_119.jpg,Forest,Forest,0.9996551,True
eurosat/2750/Forest/Forest_1192.jpg,Forest,Forest,0.9991768,True
eurosat/2750/Forest/Forest_1197.jpg,Forest,Forest,0.9999943,True
eurosat/2750/Forest/Forest_1199.jpg,Forest,Forest,0.9999747,True
eurosat/2750/Forest/Forest_1201.jpg,Forest,Forest,0.9999987,True
eurosat/2750/Forest/Forest_1207.jpg,Forest,Forest,0.9999988,True
eurosat/2750/Forest/Forest_1218.jpg,Forest,Forest,0.99998343,True
eurosat/2750/Forest/Forest_1229.jpg,Forest,Forest,0.9973942,True
eurosat/2750/Forest/Forest_1233.jpg,Forest,Forest,0.9999684,True
eurosat/2750/Forest/Forest_1239.jpg,Forest,Forest,0.9999833,True
eurosat/2750/Forest/Forest_1240.jpg,Forest,Forest,0.9999566,True
eurosat/2750/Forest/Forest_1252.jpg,Forest,Forest,0.9997992,True
eurosat/2750/Forest/Forest_1259.jpg,Forest,Forest,0.99999166,True
eurosat/2750/Forest/Forest_1277.jpg,Forest,Forest,0.9999864,True
eurosat/2750/Forest/Forest_1294.jpg,Forest,Forest,0.99955004,True
eurosat/2750/Forest/Forest_1304.jpg,Forest,Forest,0.9999099,True
eurosat/2750/Forest/Forest_1306.jpg,Forest,Forest,0.9999473,True
eurosat/2750/Forest/Forest_132.jpg,Forest,Forest,0.9996828,True
eurosat/2750/Forest/Forest_1321.jpg,Forest,Forest,0.99996936,True
eurosat/2750/Forest/Forest_1326.jpg,Forest,Forest,0.9923751,True
eurosat/2750/Forest/Forest_1355.jpg,Forest,Forest,0.99995196,True
eurosat/2750/Forest/Forest_1356.jpg,Forest,Forest,0.9998977,True
eurosat/2750/Forest/Forest_1363.jpg,Forest,Forest,0.99999535,True
eurosat/2750/Forest/Forest_1376.jpg,Forest,Forest,0.99985003,True
eurosat/2750/Forest/Forest_138.jpg,Forest,Forest,0.99994934,True
eurosat/2750/Forest/Forest_1383.jpg,Forest,Forest,0.9999305,True
eurosat/2750/Forest/Forest_1386.jpg,Forest,Forest,0.999997,True
eurosat/2750/Forest/Forest_1402.jpg,Forest,Forest,0.99999356,True
eurosat/2750/Forest/Forest_1409.jpg,Forest,Forest,0.99998295,True
eurosat/2750/Forest/Forest_1412.jpg,Forest,Forest,0.9998336,True
eurosat/2750/Forest/Forest_1421.jpg
[... cut ...]


===== results/L1/predictions_val.csv =====
path,true_label,pred_label,confidence,correct
eurosat/2750/AnnualCrop/AnnualCrop_10.jpg,AnnualCrop,AnnualCrop,0.999992,True
eurosat/2750/AnnualCrop/AnnualCrop_1000.jpg,AnnualCrop,AnnualCrop,0.99999475,True
eurosat/2750/AnnualCrop/AnnualCrop_1001.jpg,AnnualCrop,AnnualCrop,0.9999956,True
eurosat/2750/AnnualCrop/AnnualCrop_1022.jpg,AnnualCrop,AnnualCrop,0.99999344,True
eurosat/2750/AnnualCrop/AnnualCrop_1029.jpg,AnnualCrop,PermanentCrop,0.8947878,False
eurosat/2750/AnnualCrop/AnnualCrop_103.jpg,AnnualCrop,AnnualCrop,0.9998753,True
eurosat/2750/AnnualCrop/AnnualCrop_1032.jpg,AnnualCrop,AnnualCrop,0.99999726,True
eurosat/2750/AnnualCrop/AnnualCrop_1040.jpg,AnnualCrop,AnnualCrop,0.99999464,True
eurosat/2750/AnnualCrop/AnnualCrop_1043.jpg,AnnualCrop,AnnualCrop,0.9997321,True
eurosat/2750/AnnualCrop/AnnualCrop_1048.jpg,AnnualCrop,AnnualCrop,0.9999608,True
eurosat/2750/AnnualCrop/AnnualCrop_1052.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_1054.jpg,AnnualCrop,AnnualCrop,0.9988851,True
eurosat/2750/AnnualCrop/AnnualCrop_1066.jpg,AnnualCrop,AnnualCrop,0.9956033,True
eurosat/2750/AnnualCrop/AnnualCrop_107.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_1072.jpg,AnnualCrop,AnnualCrop,0.99991715,True
eurosat/2750/AnnualCrop/AnnualCrop_1079.jpg,AnnualCrop,AnnualCrop,0.97808266,True
eurosat/2750/AnnualCrop/AnnualCrop_108.jpg,AnnualCrop,AnnualCrop,0.99998736,True
eurosat/2750/AnnualCrop/AnnualCrop_1087.jpg,AnnualCrop,AnnualCrop,0.99998486,True
eurosat/2750/AnnualCrop/AnnualCrop_1098.jpg,AnnualCrop,AnnualCrop,0.9999869,True
eurosat/2750/AnnualCrop/AnnualCrop_1100.jpg,AnnualCrop,AnnualCrop,0.9999852,True
eurosat/2750/AnnualCrop/AnnualCrop_1102.jpg,AnnualCrop,AnnualCrop,0.99999964,True
eurosat/2750/AnnualCrop/AnnualCrop_1103.jpg,AnnualCrop,AnnualCrop,0.9999683,True
eurosat/2750/AnnualCrop/AnnualCrop_1105.jpg,AnnualCrop,AnnualCrop,0.9999938,True
eurosat/2750/AnnualCrop/AnnualCrop_1112.jpg,AnnualCrop,AnnualCrop,0.99997926,True
eurosat/2750/AnnualCrop/AnnualCrop_1121.jpg,AnnualCrop,AnnualCrop,0.65567654,True
eurosat/2750/AnnualCrop/AnnualCrop_113.jpg,AnnualCrop,AnnualCrop,0.9994696,True
eurosat/2750/AnnualCrop/AnnualCrop_1137.jpg,AnnualCrop,AnnualCrop,0.99999964,True
eurosat/2750/AnnualCrop/AnnualCrop_1142.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_1147.jpg,AnnualCrop,AnnualCrop,0.9827656,True
eurosat/2750/AnnualCrop/AnnualCrop_1160.jpg,AnnualCrop,AnnualCrop,0.99984336,True
eurosat/2750/AnnualCrop/AnnualCrop_1166.jpg,AnnualCrop,AnnualCrop,0.9999622,True
eurosat/2750/AnnualCrop/AnnualCrop_1169.jpg,AnnualCrop,AnnualCrop,0.99998426,True
eurosat/2750/AnnualCrop/AnnualCrop_117.jpg,AnnualCrop,AnnualCrop,0.9999944,True
eurosat/2750/AnnualCrop/AnnualCrop_1176.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_12.jpg,AnnualCrop,AnnualCrop,0.9998834,True
eurosat/2750/AnnualCrop/AnnualCrop_120.jpg,AnnualCrop,AnnualCrop,0.99924904,True
eurosat/2750/AnnualCrop/AnnualCrop_1207.jpg,AnnualCrop,AnnualCrop,0.9999819,True
eurosat/2750/AnnualCrop/AnnualCrop_1209.jpg,AnnualCrop,AnnualCrop,0.99999714,True
eurosat/2750/AnnualCrop/AnnualCrop_121.jpg,AnnualCrop,AnnualCrop,0.99999416,True
eurosat/2750/AnnualCrop/AnnualCrop_1215.jpg,AnnualCrop,AnnualCrop,0.99994934,True
eurosat/2750/AnnualCrop/AnnualCrop_1216.jpg,AnnualCrop,AnnualCrop,0.9999075,True
eurosat/2750/AnnualCrop/AnnualCrop_1219.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_1221.jpg,AnnualCrop,AnnualCrop,0.99997437,True
eurosat/2750/AnnualCrop/AnnualCrop_1222.jpg,AnnualCrop,AnnualCrop,0.99996686,True
eurosat/2750/AnnualCrop/AnnualCrop_1234.jpg,AnnualCrop,AnnualCrop,0.5263388,True
eurosat/2750/AnnualCrop/AnnualCrop_1236.jpg,AnnualCrop,AnnualCrop,0.99999905,True
eurosat/2750/AnnualCrop/AnnualCrop_1239.jpg,AnnualCrop,PermanentCrop,0.9624083,False
eurosat/2750/AnnualCrop/AnnualCrop_1254.jpg,AnnualCrop,AnnualCrop,0.99999535,True
eurosat/2750/AnnualCrop/AnnualCrop_127.jpg,AnnualCrop,AnnualCrop,0.9910063,True
eurosat/2750/AnnualCrop/AnnualCrop_1284.jpg,AnnualCrop,AnnualCrop,0.99503726,True
eurosat/2750/AnnualCrop/AnnualCrop_1286.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_130.jpg,AnnualCrop,AnnualCrop,0.99513197,True
eurosat/2750/AnnualCrop/AnnualCrop_1301.jpg,AnnualCrop,AnnualCrop,0.9999968,True
eurosat/2750/AnnualCrop/AnnualCrop_132.jpg,AnnualCrop,AnnualCrop,0.99999666,True
eurosat/2750/AnnualCrop/AnnualCrop_1326.jpg,AnnualCrop,AnnualCrop,0.9999608,True
eurosat/2750/AnnualCrop/AnnualCrop_1330.jpg,AnnualCrop,AnnualCrop,0.9999989,True
eurosat/2750/AnnualCrop/AnnualCrop_1333.jpg,AnnualCrop,AnnualCrop,0.99953127,True
eurosat/2750/AnnualCrop/AnnualCrop_1334.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_1336.jpg,AnnualCrop,AnnualCrop,0.9999862,True
eurosat/2750/AnnualCrop/AnnualCrop_134.jpg,AnnualCrop,AnnualCrop,0.9999728,True
eurosat/2750/AnnualCrop/AnnualCrop_1344.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_1348.jpg,AnnualCrop,AnnualCrop,0.99343973,True
eurosat/2750/AnnualCrop/AnnualCrop_1350.jpg,AnnualCrop,AnnualCrop,0.9982332,True
eurosat/2750/AnnualCrop/AnnualCrop_1356.jpg,AnnualCrop,AnnualCrop,0.9999721,True
eurosat/2750/AnnualCrop/AnnualCrop_1358.jpg,AnnualCrop,AnnualCrop,0.99999475,True
eurosat/2750/AnnualCrop/AnnualCrop_1359.jpg,AnnualCrop,AnnualCrop,0.99999714,True
eurosat/2750/AnnualCrop/AnnualCrop_1361.jpg,AnnualCrop,AnnualCrop,0.99999714,True
eurosat/2750/AnnualCrop/AnnualCrop_1362.jpg,AnnualCrop,AnnualCrop,0.9999517,True
eurosat/2750/AnnualCrop/AnnualCrop_139.jpg,AnnualCrop,AnnualCrop,0.99999785,True
eurosat/2750/AnnualCrop/AnnualCrop_140.jpg,AnnualCrop,AnnualCrop,0.9993685,True
eurosat/2750/AnnualCrop/AnnualCrop_1408.jpg,AnnualCrop,AnnualCrop,0.9999827,True
eurosat/2750/AnnualCrop/AnnualCrop_1425.jpg,AnnualCrop,AnnualCrop,0.999987,True
eurosat/2750/AnnualCrop/AnnualCrop_1437.jpg,AnnualCrop,AnnualCrop,0.9999944,True
eurosat/2750/AnnualCrop/AnnualCrop_1438.jpg,AnnualCrop,AnnualCrop,0.9999944,True
eurosat/2750/AnnualCrop/AnnualCrop_1445.jpg,AnnualCrop,AnnualCrop,0.99939394,True
eurosat/2750/AnnualCrop/AnnualCrop_1448.jpg,AnnualCrop,AnnualCrop,0.99999046,True
eurosat/2750/AnnualCrop/AnnualCrop_1450.jpg,AnnualCrop,AnnualCrop,0.99991155,True
eurosat/2750/AnnualCrop/AnnualCrop_1452.jpg,AnnualCrop,AnnualCrop,0.99991643,True
eurosat/2750/AnnualCrop/AnnualCrop_1458.jpg,AnnualCrop,AnnualCrop,0.9993173,True
eurosat/2750/AnnualCrop/AnnualCrop_146.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_1470.jpg,AnnualCrop,AnnualCrop,0.9992567,True
eurosat/2750/AnnualCrop/AnnualCrop_1471.jpg,AnnualCrop,AnnualCrop,0.9999975,True
eurosat/2750/AnnualCrop/AnnualCrop_1477.jpg,AnnualCrop,AnnualCrop,0.9999598,True
eurosat/2750/AnnualCrop/AnnualCrop_1485.jpg,AnnualCrop,AnnualCrop,0.9972199,True
eurosat/2750/AnnualCrop/AnnualCrop_1490.jpg,AnnualCrop,AnnualCrop,0.9999883,True
eurosat/2750/AnnualCrop/AnnualCrop_1494.jpg,AnnualCrop,AnnualCrop,0.9999964,True
eurosat/2750/AnnualCrop/AnnualCrop_1500.jpg,AnnualCrop,AnnualCrop,0.9999703,True
eurosat/2750/AnnualCrop/AnnualCrop_1504.jpg,AnnualCrop,AnnualCrop,0.99995255,True
eurosat/2750/AnnualCrop/AnnualCrop_1505.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_1510.jpg,AnnualCrop,AnnualCrop,0.99977154,True
eurosat/2750/AnnualCrop/AnnualCrop_1515.jpg,AnnualCrop,AnnualCrop,0.570281,True
eurosat/2750/AnnualCrop/AnnualCrop_1526.jpg,AnnualCrop,AnnualCrop,0.98372847,True
eurosat/2750/AnnualCrop/AnnualCrop_1539.jpg,AnnualCrop,AnnualCrop,0.999663,True
eurosat/2750/AnnualCrop/AnnualCrop_1546.jpg,AnnualCrop,AnnualCrop,0.9767958,True
eurosat/2750/AnnualCrop/AnnualCrop_1553.jpg,AnnualCrop,AnnualCrop,0.99991775,True
eurosat/2750/AnnualCrop/AnnualCrop_1563.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_1574.jpg,AnnualCrop,AnnualCrop,0.9983834,True
eurosat/2750/AnnualCrop/AnnualCrop_1575.jpg,AnnualCrop,AnnualCrop,0.9972199,True
eurosat/2750/AnnualCrop/AnnualCrop_159.jpg,AnnualCrop,AnnualCrop,0.51361,True
eurosat/2750/AnnualCrop/AnnualCrop_1591.jpg,AnnualCrop,AnnualCrop,0.99997485,True
eurosat/2750/AnnualCrop/AnnualCrop_1596.jpg,AnnualCrop,AnnualCrop,0.9999939,True
eurosat/2750/AnnualCrop/AnnualCrop_1599.jpg,AnnualCrop,AnnualCrop,0.99999917,True
eurosat/2750/AnnualCrop/AnnualCrop_1613.jpg,AnnualCrop,AnnualCrop,0.99995255,True
eurosat/2750/AnnualCrop/AnnualCrop_1628.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_1637.jpg,AnnualCrop,AnnualCrop,0.99872345,True
eurosat/2750/AnnualCrop/AnnualCrop_1640.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_1643.jpg,AnnualCrop,AnnualCrop,0.99999607,True
eurosat/2750/AnnualCrop/AnnualCrop_165.jpg,AnnualCrop,AnnualCrop,0.9999894,True
eurosat/2750/AnnualCrop/AnnualCrop_1651.jpg,AnnualCrop,AnnualCrop,0.9998425,True
eurosat/2750/AnnualCrop/AnnualCrop_1654.jpg,AnnualCrop,AnnualCrop,0.9999403,True
eurosat/2750/AnnualCrop/AnnualCrop_1671.jpg,AnnualCrop,AnnualCrop,0.9998919,True
eurosat/2750/AnnualCrop/AnnualCrop_1681.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_1686.jpg,AnnualCrop,AnnualCrop,0.99999595,True
eurosat/2750/AnnualCrop/AnnualCrop_1691.jpg,AnnualCrop,AnnualCrop,0.99999034,True
eurosat/2750/AnnualCrop/AnnualCrop_1695.jpg,AnnualCrop,AnnualCrop,0.9999968,True
eurosat/2750/AnnualCrop/AnnualCrop_1697.jpg,AnnualCrop,AnnualCrop,0.99985504,True
eurosat/2750/AnnualCrop/AnnualCrop_1710.jpg,AnnualCrop,AnnualCrop,0.99999535,True
eurosat/2750/AnnualCrop/AnnualCrop_1715.jpg,AnnualCrop,AnnualCrop,0.99985766,True
eurosat/2750/AnnualCrop/AnnualCrop_1716.jpg,AnnualCrop,AnnualCrop,0.9999635,True
eurosat/2750/AnnualCrop/AnnualCrop_1741.jpg,AnnualCrop,AnnualCrop,0.99999845,True
eurosat/2750/AnnualCrop/AnnualCrop_1744.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_1746.jpg,AnnualCrop,AnnualCrop,0.9994141,True
eurosat/2750/AnnualCrop/AnnualCrop_1749.jpg,AnnualCrop,AnnualCrop,0.99981326,True
eurosat/2750/AnnualCrop/AnnualCrop_1750.jpg,AnnualCrop,AnnualCrop,0.9999702,True
eurosat/2750/AnnualCrop/AnnualCrop_1752.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_1760.jpg,AnnualCrop,AnnualCrop,0.9999691,True
eurosat/2750/AnnualCrop/AnnualCrop_1765.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_1766.jpg,AnnualCrop,AnnualCrop,0.99731535,True
eurosat/2750/AnnualCrop/AnnualCrop_1773.jpg,AnnualCrop,PermanentCrop,0.9529792,False
eurosat/2750/AnnualCrop/AnnualCrop_1784.jpg,AnnualCrop,AnnualCrop,0.99414057,True
eurosat/2750/AnnualCrop/AnnualCrop_1789.jpg,AnnualCrop,AnnualCrop,0.9993773,True
eurosat/2750/AnnualCrop/AnnualCrop_1805.jpg,AnnualCrop,AnnualCrop,0.9999746,True
eurosat/2750/AnnualCrop/AnnualCrop_181.jpg,AnnualCrop,PermanentCrop,0.9877752,False
eurosat/2750/AnnualCrop/AnnualCrop_1839.jpg,AnnualCrop,AnnualCrop,0.9999815,True
eurosat/2750/AnnualCrop/AnnualCrop_1850.jpg,AnnualCrop,Pasture,0.87658024,False
eurosat/2750/AnnualCrop/AnnualCrop_1858.jpg,AnnualCrop,AnnualCrop,0.9999987,True
eurosat/2750/AnnualCrop/AnnualCrop_1859.jpg,AnnualCrop,AnnualCrop,0.99661475,True
eurosat/2750/AnnualCrop/AnnualCrop_186.jpg,AnnualCrop,AnnualCrop,0.9999491,True
eurosat/2750/AnnualCrop/AnnualCrop_1860.jpg,AnnualCrop,AnnualCrop,0.99998045,True
eurosat/2750/AnnualCrop/AnnualCrop_1862.jpg,AnnualCrop,AnnualCrop,0.99999166,True
eurosat/2750/AnnualCrop/AnnualCrop_1863.jpg,AnnualCrop,AnnualCrop,0.9999944,True
eurosat/2750/AnnualCrop/AnnualCrop_1891.jpg,AnnualCrop,AnnualCrop,0.9999981,True
eurosat/2750/AnnualCrop/AnnualCrop_1892.jpg,AnnualCrop,AnnualCrop,0.99959916,True
eurosat/2750/AnnualCrop/AnnualCrop_1895.jpg,AnnualCrop,AnnualCrop,0.99999654,True
eurosat/2750/AnnualCrop/AnnualCrop_1896.jpg,AnnualCrop,AnnualCrop,0.99998164,True
eurosat/2750/AnnualCrop/AnnualCrop_191.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_1913.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_1917.jpg,AnnualCrop,AnnualCrop,0.9997248,True
eurosat/2750/AnnualCrop/AnnualCrop_1922.jpg,AnnualCrop,AnnualCrop,0.92519957,True
eurosat/2750/AnnualCrop/AnnualCrop_1924.jpg,AnnualCrop,AnnualCrop,0.99994934,True
eurosat/2750/AnnualCrop/AnnualCrop_1930.jpg,AnnualCrop,AnnualCrop,0.99028355,True
eurosat/2750/AnnualCrop/AnnualCrop_1933.jpg,AnnualCrop,AnnualCrop,0.9999951,True
eurosat/2750/AnnualCrop/AnnualCrop_194.jpg,AnnualCrop,AnnualCrop,0.99999917,True
eurosat/2750/AnnualCrop/AnnualCrop_1945.jpg,AnnualCrop,AnnualCrop,0.99998045,True
eurosat/2750/AnnualCrop/AnnualCrop_1952.jpg,AnnualCrop,AnnualCrop,0.9999945,True
eurosat/2750/AnnualCrop/AnnualCrop_1953.jpg,AnnualCrop,AnnualCrop,0.99997866,True
eurosat/2750/AnnualCrop/AnnualCrop_1955.jpg,AnnualCrop,AnnualCrop,0.9991788,True
eurosat/2750/AnnualCrop/AnnualCrop_1958.jpg,AnnualCrop,AnnualCrop,0.99999166,True
eurosat/2750/AnnualCrop/AnnualCrop_1972.jpg,AnnualCrop,AnnualCrop,0.99999964,True
eurosat/2750/AnnualCrop/AnnualCrop_1973.jpg,AnnualCrop,PermanentCrop,0.51331425,False
eurosat/2750/AnnualCrop/AnnualCrop_1982.jpg,AnnualCrop,AnnualCrop,0.99998736,True
eurosat/2750/AnnualCrop/AnnualCrop_1985.jpg,AnnualCrop,AnnualCrop,0.9999306,True
eurosat/2750/AnnualCrop/AnnualCrop_2001.jpg,AnnualCrop,AnnualCrop,0.9987791,True
eurosat/2750/AnnualCrop/AnnualCrop_2008.jpg,AnnualCrop,AnnualCrop,0.99996245,True
eurosat/2750/AnnualCrop/AnnualCrop_2015.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_2025.jpg,AnnualCrop,PermanentCrop,0.9996264,False
eurosat/2750/AnnualCrop/AnnualCrop_2028.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_2030.jpg,AnnualCrop,AnnualCrop,0.99972993,True
eurosat/2750/AnnualCrop/AnnualCrop_2035.jpg,AnnualCrop,AnnualCrop,0.9999951,True
eurosat/2750/AnnualCrop/AnnualCrop_2037.jpg,AnnualCrop,AnnualCrop,0.9982527,True
eurosat/2750/AnnualCrop/AnnualCrop_2038.jpg,AnnualCrop,AnnualCrop,0.999982,True
eurosat/2750/AnnualCrop/AnnualCrop_2044.jpg,AnnualCrop,AnnualCrop,0.999972,True
eurosat/2750/AnnualCrop/AnnualCrop_205.jpg,AnnualCrop,AnnualCrop,0.99999726,True
eurosat/2750/AnnualCrop/AnnualCrop_2050.jpg,AnnualCrop,AnnualCrop,0.99996436,True
eurosat/2750/AnnualCrop/AnnualCrop_2063.jpg,AnnualCrop,AnnualCrop,0.9936215,True
eurosat/2750/AnnualCrop/AnnualCrop_2070.jpg,AnnualCrop,AnnualCrop,0.93437713,True
eurosat/2750/AnnualCrop/AnnualCrop_209.jpg,AnnualCrop,AnnualCrop,0.99993956,True
eurosat/2750/AnnualCrop/AnnualCrop_2092.jpg,AnnualCrop,AnnualCrop,0.99980396,True
eurosat/2750/AnnualCrop/AnnualCrop_2094.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_210.jpg,AnnualCrop,AnnualCrop,0.99999666,True
eurosat/2750/AnnualCrop/AnnualCrop_2102.jpg,AnnualCrop,AnnualCrop,0.9997243,True
eurosat/2750/AnnualCrop/AnnualCrop_2117.jpg,AnnualCrop,AnnualCrop,0.9968562,True
eurosat/2750/AnnualCrop/AnnualCrop_212.jpg,AnnualCrop,AnnualCrop,0.99999356,True
eurosat/2750/AnnualCrop/AnnualCrop_2123.jpg,AnnualCrop,AnnualCrop,0.99979967,True
eurosat/2750/AnnualCrop/AnnualCrop_2125.jpg,AnnualCrop,AnnualCrop,0.9960634,True
eurosat/2750/AnnualCrop/AnnualCrop_2129.jpg,AnnualCrop,AnnualCrop,0.99994147,True
eurosat/2750/AnnualCrop/AnnualCrop_2139.jpg,AnnualCrop,AnnualCrop,0.9913446,True
eurosat/2750/AnnualCrop/AnnualCrop_2146.jpg,AnnualCrop,AnnualCrop,0.999982,True
eurosat/2750/AnnualCrop/AnnualCrop_2147.jpg,AnnualCrop,AnnualCrop,0.9900613,True
eurosat/2750/AnnualCrop/AnnualCrop_2152.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_2163.jpg,AnnualCrop,AnnualCrop,0.99470717,True
eurosat/2750/AnnualCrop/AnnualCrop_2165.jpg,AnnualCrop,AnnualCrop,0.99997246,True
eurosat/2750/AnnualCrop/AnnualCrop_2169.jpg,AnnualCrop,AnnualCrop,0.9999938,True
eurosat/2750/AnnualCrop/AnnualCrop_2174.jpg,AnnualCrop,AnnualCrop,0.99999285,True
eurosat/2750/AnnualCrop/AnnualCrop_2190.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_220.jpg,AnnualCrop,AnnualCrop,0.99999523,True
eurosat/2750/AnnualCrop/AnnualCrop_2217.jpg,AnnualCrop,AnnualCrop,0.9999957,True
eurosat/2750/AnnualCrop/AnnualCrop_2225.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2248.jpg,AnnualCrop,AnnualCrop,0.9999906,True
eurosat/2750/AnnualCrop/AnnualCrop_225.jpg,AnnualCrop,AnnualCrop,0.9995196,True
eurosat/2750/AnnualCrop/AnnualCrop_2255.jpg,AnnualCrop,AnnualCrop,0.9992761,True
eurosat/2750/AnnualCrop/AnnualCrop_2266.jpg,AnnualCrop,AnnualCrop,0.9998914,True
eurosat/2750/AnnualCrop/AnnualCrop_2273.jpg,AnnualCrop,AnnualCrop,0.9997954,True
eurosat/2750/AnnualCrop/AnnualCrop_2284.jpg,AnnualCrop,AnnualCrop,0.9999577,True
eurosat/2750/AnnualCrop/AnnualCrop_2295.jpg,AnnualCrop,AnnualCrop,0.9787763,True
eurosat/2750/AnnualCrop/AnnualCrop_2298.jpg,AnnualCrop,AnnualCrop,0.99999905,True
eurosat/2750/AnnualCrop/AnnualCrop_23.jpg,AnnualCrop,AnnualCrop,0.99999726,True
eurosat/2750/AnnualCrop/AnnualCrop_2312.jpg,AnnualCrop,AnnualCrop,0.9998859,True
eurosat/2750/AnnualCrop/AnnualCrop_2316.jpg,AnnualCrop,AnnualCrop,0.99994814,True
eurosat/2750/AnnualCrop/AnnualCrop_2324.jpg,AnnualCrop,AnnualCrop,0.9999721,True
eurosat/2750/AnnualCrop/AnnualCrop_2329.jpg,AnnualCrop,AnnualCrop,0.9999558,True
eurosat/2750/AnnualCrop/AnnualCrop_233.jpg,AnnualCrop,AnnualCrop,0.99999404,True
eurosat/2750/AnnualCrop/AnnualCrop_2332.jpg,AnnualCrop,AnnualCrop,0.99998283,True
eurosat/2750/AnnualCrop/AnnualCrop_2335.jpg,AnnualCrop,AnnualCrop,0.99511826,True
eurosat/2750/AnnualCrop/AnnualCrop_2342.jpg,AnnualCrop,AnnualCrop,0.9999534,True
eurosat/2750/AnnualCrop/AnnualCrop_2344.jpg,AnnualCrop,AnnualCrop,0.9999244,True
eurosat/2750/AnnualCrop/AnnualCrop_2362.jpg,AnnualCrop,AnnualCrop,0.9999982,True
eurosat/2750/AnnualCrop/AnnualCrop_2367.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_2369.jpg,AnnualCrop,AnnualCrop,0.9998305,True
eurosat/2750/AnnualCrop/AnnualCrop_2373.jpg,AnnualCrop,AnnualCrop,0.99999356,True
eurosat/2750/AnnualCrop/AnnualCrop_2375.jpg,AnnualCrop,AnnualCrop,0.99999714,True
eurosat/2750/AnnualCrop/AnnualCrop_2393.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_2399.jpg,AnnualCrop,AnnualCrop,0.99997985,True
eurosat/2750/AnnualCrop/AnnualCrop_241.jpg,AnnualCrop,AnnualCrop,0.9997031,True
eurosat/2750/AnnualCrop/AnnualCrop_2412.jpg,AnnualCrop,AnnualCrop,0.9985141,True
eurosat/2750/AnnualCrop/AnnualCrop_242.jpg,AnnualCrop,AnnualCrop,0.999998,True
eurosat/2750/AnnualCrop/AnnualCrop_2425.jpg,AnnualCrop,AnnualCrop,0.9996834,True
eurosat/2750/AnnualCrop/AnnualCrop_2429.jpg,AnnualCrop,AnnualCrop,0.9999515,True
eurosat/2750/AnnualCrop/AnnualCrop_2434.jpg,AnnualCrop,AnnualCrop,0.9999914,True
eurosat/2750/AnnualCrop/AnnualCrop_2436.jpg,AnnualCrop,AnnualCrop,0.99999917,True
eurosat/2750/AnnualCrop/AnnualCrop_2442.jpg,AnnualCrop,AnnualCrop,0.99963605,True
eurosat/2750/AnnualCrop/AnnualCrop_2456.jpg,AnnualCrop,AnnualCrop,0.9999583,True
eurosat/2750/AnnualCrop/AnnualCrop_2461.jpg,AnnualCrop,AnnualCrop,0.9999969,True
eurosat/2750/AnnualCrop/AnnualCrop_2469.jpg,AnnualCrop,AnnualCrop,0.9013441,True
eurosat/2750/AnnualCrop/AnnualCrop_2470.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_2473.jpg,AnnualCrop,AnnualCrop,0.9987883,True
eurosat/2750/AnnualCrop/AnnualCrop_2482.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_2483.jpg,AnnualCrop,AnnualCrop,0.99997926,True
eurosat/2750/AnnualCrop/AnnualCrop_2496.jpg,AnnualCrop,AnnualCrop,0.99998,True
eurosat/2750/AnnualCrop/AnnualCrop_2497.jpg,AnnualCrop,AnnualCrop,0.99998343,True
eurosat/2750/AnnualCrop/AnnualCrop_250.jpg,AnnualCrop,AnnualCrop,0.99983966,True
eurosat/2750/AnnualCrop/AnnualCrop_2504.jpg,AnnualCrop,AnnualCrop,0.99999535,True
eurosat/2750/AnnualCrop/AnnualCrop_2507.jpg,AnnualCrop,AnnualCrop,0.99970883,True
eurosat/2750/AnnualCrop/AnnualCrop_2510.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_2512.jpg,AnnualCrop,AnnualCrop,0.999998,True
eurosat/2750/AnnualCrop/AnnualCrop_2513.jpg,AnnualCrop,AnnualCrop,0.9999951,True
eurosat/2750/AnnualCrop/AnnualCrop_2515.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_2528.jpg,AnnualCrop,AnnualCrop,0.99976677,True
eurosat/2750/AnnualCrop/AnnualCrop_2532.jpg,AnnualCrop,AnnualCrop,0.99972445,True
eurosat/2750/AnnualCrop/AnnualCrop_2542.jpg,AnnualCrop,AnnualCrop,0.99999785,True
eurosat/2750/AnnualCrop/AnnualCrop_2546.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2559.jpg,AnnualCrop,AnnualCrop,0.99985456,True
eurosat/2750/AnnualCrop/AnnualCrop_2580.jpg,AnnualCrop,AnnualCrop,0.9999989,True
eurosat/2750/AnnualCrop/AnnualCrop_2595.jpg,AnnualCrop,AnnualCrop,0.9999105,True
eurosat/2750/AnnualCrop/AnnualCrop_2596.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_2601.jpg,AnnualCrop,AnnualCrop,0.99999905,True
eurosat/2750/AnnualCrop/AnnualCrop_2605.jpg,AnnualCrop,AnnualCrop,0.9998216,True
eurosat/2750/AnnualCrop/AnnualCrop_2613.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_2615.jpg,AnnualCrop,AnnualCrop,0.99998033,True
eurosat/2750/AnnualCrop/AnnualCrop_2620.jpg,AnnualCrop,AnnualCrop,0.99932194,True
eurosat/2750/AnnualCrop/AnnualCrop_2624.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_2628.jpg,AnnualCrop,AnnualCrop,0.9986389,True
eurosat/2750/AnnualCrop/AnnualCrop_2636.jpg,AnnualCrop,AnnualCrop,0.99999917,True
eurosat/2750/AnnualCrop/AnnualCrop_2640.jpg,AnnualCrop,AnnualCrop,0.99999905,True
eurosat/2750/AnnualCrop/AnnualCrop_2653.jpg,AnnualCrop,AnnualCrop,0.9886762,True
eurosat/2750/AnnualCrop/AnnualCrop_2658.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_2662.jpg,AnnualCrop,AnnualCrop,0.99980694,True
eurosat/2750/AnnualCrop/AnnualCrop_2666.jpg,AnnualCrop,AnnualCrop,0.99942684,True
eurosat/2750/AnnualCrop/AnnualCrop_2676.jpg,AnnualCrop,AnnualCrop,0.9988538,True
eurosat/2750/AnnualCrop/AnnualCrop_2682.jpg,AnnualCrop,AnnualCrop,0.99998987,True
eurosat/2750/AnnualCrop/AnnualCrop_2687.jpg,AnnualCrop,AnnualCrop,0.99999213,True
eurosat/2750/AnnualCrop/AnnualCrop_2698.jpg,AnnualCrop,AnnualCrop,0.999411,True
eurosat/2750/AnnualCrop/AnnualCrop_270.jpg,AnnualCrop,AnnualCrop,0.99999857,True
eurosat/2750/AnnualCrop/AnnualCrop_2701.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2702.jpg,AnnualCrop,AnnualCrop,0.9999931,True
eurosat/2750/AnnualCrop/AnnualCrop_2704.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_2708.jpg,AnnualCrop,AnnualCrop,0.96954423,True
eurosat/2750/AnnualCrop/AnnualCrop_271.jpg,AnnualCrop,AnnualCrop,0.9999924,True
eurosat/2750/AnnualCrop/AnnualCrop_2724.jpg,AnnualCrop,AnnualCrop,0.9999658,True
eurosat/2750/AnnualCrop/AnnualCrop_2740.jpg,AnnualCrop,AnnualCrop,0.9999106,True
eurosat/2750/AnnualCrop/AnnualCrop_2759.jpg,AnnualCrop,AnnualCrop,0.9999784,True
eurosat/2750/AnnualCrop/AnnualCrop_2762.jpg,AnnualCrop,AnnualCrop,0.9999943,True
eurosat/2750/AnnualCrop/AnnualCrop_2771.jpg,AnnualCrop,AnnualCrop,0.99061275,True
eurosat/2750/AnnualCrop/AnnualCrop_2776.jpg,AnnualCrop,AnnualCrop,0.99995816,True
eurosat/2750/AnnualCrop/AnnualCrop_2777.jpg,AnnualCrop,AnnualCrop,0.999998,True
eurosat/2750/AnnualCrop/AnnualCrop_2778.jpg,AnnualCrop,AnnualCrop,0.99997187,True
eurosat/2750/AnnualCrop/AnnualCrop_2782.jpg,AnnualCrop,AnnualCrop,0.6992457,True
eurosat/2750/AnnualCrop/AnnualCrop_2783.jpg,AnnualCrop,AnnualCrop,0.99704415,True
eurosat/2750/AnnualCrop/AnnualCrop_2785.jpg,AnnualCrop,AnnualCrop,0.99998474,True
eurosat/2750/AnnualCrop/AnnualCrop_279.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_2794.jpg,AnnualCrop,AnnualCrop,0.9999857,True
eurosat/2750/AnnualCrop/AnnualCrop_2796.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2798.jpg,AnnualCrop,AnnualCrop,0.99897003,True
eurosat/2750/AnnualCrop/AnnualCrop_28.jpg,AnnualCrop,AnnualCrop,0.9999988,True
eurosat/2750/AnnualCrop/AnnualCrop_2814.jpg,AnnualCrop,AnnualCrop,0.9998548,True
eurosat/2750/AnnualCrop/AnnualCrop_2822.jpg,AnnualCrop,AnnualCrop,0.9999362,True
eurosat/2750/AnnualCrop/AnnualCrop_2823.jpg,AnnualCrop,AnnualCrop,0.999998,True
eurosat/2750/AnnualCrop/AnnualCrop_2831.jpg,AnnualCrop,AnnualCrop,0.99998975,True
eurosat/2750/AnnualCrop/AnnualCrop_2833.jpg,AnnualCrop,AnnualCrop,0.99999845,True
eurosat/2750/AnnualCrop/AnnualCrop_2834.jpg,AnnualCrop,AnnualCrop,0.9999926,True
eurosat/2750/AnnualCrop/AnnualCrop_2841.jpg,AnnualCrop,AnnualCrop,0.9999931,True
eurosat/2750/AnnualCrop/AnnualCrop_2843.jpg,AnnualCrop,AnnualCrop,0.99999857,True
eurosat/2750/AnnualCrop/AnnualCrop_2854.jpg,AnnualCrop,AnnualCrop,0.9999913,True
eurosat/2750/AnnualCrop/AnnualCrop_2862.jpg,AnnualCrop,AnnualCrop,0.99999845,True
eurosat/2750/AnnualCrop/AnnualCrop_2867.jpg,AnnualCrop,AnnualCrop,0.99999845,True
eurosat/2750/AnnualCrop/AnnualCrop_2868.jpg,AnnualCrop,AnnualCrop,0.999967,True
eurosat/2750/AnnualCrop/AnnualCrop_2873.jpg,AnnualCrop,AnnualCrop,0.9999788,True
eurosat/2750/AnnualCrop/AnnualCrop_2876.jpg,AnnualCrop,AnnualCrop,0.99995124,True
eurosat/2750/AnnualCrop/AnnualCrop_2890.jpg,AnnualCrop,AnnualCrop,0.9999486,True
eurosat/2750/AnnualCrop/AnnualCrop_2898.jpg,AnnualCrop,AnnualCrop,0.99999225,True
eurosat/2750/AnnualCrop/AnnualCrop_2909.jpg,AnnualCrop,AnnualCrop,0.99939096,True
eurosat/2750/AnnualCrop/AnnualCrop_2914.jpg,AnnualCrop,AnnualCrop,0.99934727,True
eurosat/2750/AnnualCrop/AnnualCrop_2919.jpg,AnnualCrop,AnnualCrop,0.99999523,True
eurosat/2750/AnnualCrop/AnnualCrop_2926.jpg,AnnualCrop,AnnualCrop,0.9999964,True
eurosat/2750/AnnualCrop/AnnualCrop_2934.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_294.jpg,AnnualCrop,AnnualCrop,0.9998357,True
eurosat/2750/AnnualCrop/AnnualCrop_2941.jpg,AnnualCrop,AnnualCrop,0.99999654,True
eurosat/2750/AnnualCrop/AnnualCrop_2943.jpg,AnnualCrop,AnnualCrop,0.99999785,True
eurosat/2750/AnnualCrop/AnnualCrop_2948.jpg,AnnualCrop,AnnualCrop,0.9999422,True
eurosat/2750/AnnualCrop/AnnualCrop_2951.jpg,AnnualCrop,AnnualCrop,0.9999461,True
eurosat/2750/AnnualCrop/AnnualCrop_2955.jpg,AnnualCrop,AnnualCrop,0.99998724,True
eurosat/2750/AnnualCrop/AnnualCrop_2961.jpg,AnnualCrop,AnnualCrop,0.99999213,True
eurosat/2750/AnnualCrop/AnnualCrop_2971.jpg,AnnualCrop,AnnualCrop,0.99999166,True
eurosat/2750/AnnualCrop/AnnualCrop_2972.jpg,AnnualCrop,AnnualCrop,0.9999831,True
eurosat/2750/AnnualCrop/AnnualCrop_298.jpg,AnnualCrop,AnnualCrop,0.9928999,True
eurosat/2750/AnnualCrop/AnnualCrop_2986.jpg,AnnualCrop,AnnualCrop,0.9999894,True
eurosat/2750/AnnualCrop/AnnualCrop_2992.jpg,AnnualCrop,AnnualCrop,0.99999344,True
eurosat/2750/AnnualCrop/AnnualCrop_2995.jpg,AnnualCrop,AnnualCrop,0.9999933,True
eurosat/2750/AnnualCrop/AnnualCrop_3.jpg,AnnualCrop,AnnualCrop,0.99997747,True
eurosat/2750/AnnualCrop/AnnualCrop_300.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_311.jpg,AnnualCrop,AnnualCrop,0.9999807,True
eurosat/2750/AnnualCrop/AnnualCrop_313.jpg,AnnualCrop,AnnualCrop,0.99999607,True
eurosat/2750/AnnualCrop/AnnualCrop_326.jpg,AnnualCrop,AnnualCrop,0.99998224,True
eurosat/2750/AnnualCrop/AnnualCrop_328.jpg,AnnualCrop,AnnualCrop,0.99992454,True
eurosat/2750/AnnualCrop/AnnualCrop_333.jpg,AnnualCrop,AnnualCrop,0.9999044,True
eurosat/2750/AnnualCrop/AnnualCrop_336.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_348.jpg,AnnualCrop,AnnualCrop,0.9999827,True
eurosat/2750/AnnualCrop/AnnualCrop_349.jpg,AnnualCrop,AnnualCrop,0.9999732,True
eurosat/2750/AnnualCrop/AnnualCrop_35.jpg,AnnualCrop,AnnualCrop,0.99800915,True
eurosat/2750/AnnualCrop/AnnualCrop_358.jpg,AnnualCrop,AnnualCrop,0.9997805,True
eurosat/2750/AnnualCrop/AnnualCrop_363.jpg,AnnualCrop,AnnualCrop,0.99999356,True
eurosat/2750/AnnualCrop/AnnualCrop_365.jpg,AnnualCrop,AnnualCrop,0.99991095,True
eurosat/2750/AnnualCrop/AnnualCrop_369.jpg,AnnualCrop,AnnualCrop,0.9999943,True
eurosat/2750/AnnualCrop/AnnualCrop_38.jpg,AnnualCrop,AnnualCrop,0.7605346,True
eurosat/2750/AnnualCrop/AnnualCrop_380.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_390.jpg,AnnualCrop,AnnualCrop,0.9999223,True
eurosat/2750/AnnualCrop/AnnualCrop_392.jpg,AnnualCrop,AnnualCrop,0.99988616,True
eurosat/2750/AnnualCrop/AnnualCrop_395.jpg,AnnualCrop,AnnualCrop,0.99986076,True
eurosat/2750/AnnualCrop/AnnualCrop_400.jpg,AnnualCrop,AnnualCrop,0.9999982,True
eurosat/2750/AnnualCrop/AnnualCrop_414.jpg,AnnualCrop,AnnualCrop,0.99999726,True
eurosat/2750/AnnualCrop/AnnualCrop_417.jpg,AnnualCrop,AnnualCrop,0.9999521,True
eurosat/2750/AnnualCrop/AnnualCrop_425.jpg,AnnualCrop,AnnualCrop,0.9999932,True
eurosat/2750/AnnualCrop/AnnualCrop_445.jpg,AnnualCrop,AnnualCrop,0.98187155,True
eurosat/2750/AnnualCrop/AnnualCrop_450.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_452.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_454.jpg,AnnualCrop,AnnualCrop,0.997609,True
eurosat/2750/AnnualCrop/AnnualCrop_461.jpg,AnnualCrop,AnnualCrop,0.99936444,True
eurosat/2750/AnnualCrop/AnnualCrop_483.jpg,AnnualCrop,AnnualCrop,0.9999963,True
eurosat/2750/AnnualCrop/AnnualCrop_488.jpg,AnnualCrop,AnnualCrop,0.9998714,True
eurosat/2750/AnnualCrop/AnnualCrop_489.jpg,AnnualCrop,AnnualCrop,0.9999982,True
eurosat/2750/AnnualCrop/AnnualCrop_5.jpg,AnnualCrop,AnnualCrop,0.99469614,True
eurosat/2750/AnnualCrop/AnnualCrop_500.jpg,AnnualCrop,AnnualCrop,0.99999785,True
eurosat/2750/AnnualCrop/AnnualCrop_502.jpg,AnnualCrop,AnnualCrop,0.99999774,True
eurosat/2750/AnnualCrop/AnnualCrop_507.jpg,AnnualCrop,AnnualCrop,0.99991906,True
eurosat/2750/AnnualCrop/AnnualCrop_508.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_513.jpg,AnnualCrop,AnnualCrop,0.9999883,True
eurosat/2750/AnnualCrop/AnnualCrop_527.jpg,AnnualCrop,AnnualCrop,0.9999887,True
eurosat/2750/AnnualCrop/AnnualCrop_535.jpg,AnnualCrop,AnnualCrop,0.99999917,True
eurosat/2750/AnnualCrop/AnnualCrop_536.jpg,AnnualCrop,AnnualCrop,0.9995492,True
eurosat/2750/AnnualCrop/AnnualCrop_539.jpg,AnnualCrop,AnnualCrop,0.999126,True
eurosat/2750/AnnualCrop/AnnualCrop_549.jpg,AnnualCrop,AnnualCrop,0.99999475,True
eurosat/2750/AnnualCrop/AnnualCrop_558.jpg,AnnualCrop,AnnualCrop,0.9999982,True
eurosat/2750/AnnualCrop/AnnualCrop_559.jpg,AnnualCrop,AnnualCrop,0.9999336,True
eurosat/2750/AnnualCrop/AnnualCrop_567.jpg,AnnualCrop,AnnualCrop,0.99998116,True
eurosat/2750/AnnualCrop/AnnualCrop_570.jpg,AnnualCrop,AnnualCrop,0.99999404,True
eurosat/2750/AnnualCrop/AnnualCrop_572.jpg,AnnualCrop,AnnualCrop,0.9999181,True
eurosat/2750/AnnualCrop/AnnualCrop_578.jpg,AnnualCrop,AnnualCrop,0.99688053,True
eurosat/2750/AnnualCrop/AnnualCrop_582.jpg,AnnualCrop,AnnualCrop,0.9993049,True
eurosat/2750/AnnualCrop/AnnualCrop_59.jpg,AnnualCrop,AnnualCrop,0.9996964,True
eurosat/2750/AnnualCrop/AnnualCrop_593.jpg,AnnualCrop,AnnualCrop,0.999974,True
eurosat/2750/AnnualCrop/AnnualCrop_601.jpg,AnnualCrop,AnnualCrop,0.99999964,True
eurosat/2750/AnnualCrop/AnnualCrop_611.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_614.jpg,AnnualCrop,AnnualCrop,0.99979347,True
eurosat/2750/AnnualCrop/AnnualCrop_618.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_629.jpg,AnnualCrop,AnnualCrop,0.9814386,True
eurosat/2750/AnnualCrop/AnnualCrop_636.jpg,AnnualCrop,AnnualCrop,0.99999785,True
eurosat/2750/AnnualCrop/AnnualCrop_637.jpg,AnnualCrop,AnnualCrop,0.99999917,True
eurosat/2750/AnnualCrop/AnnualCrop_642.jpg,AnnualCrop,AnnualCrop,0.9999833,True
eurosat/2750/AnnualCrop/AnnualCrop_643.jpg,AnnualCrop,AnnualCrop,0.9999634,True
eurosat/2750/AnnualCrop/AnnualCrop_646.jpg,AnnualCrop,AnnualCrop,0.9988882,True
eurosat/2750/AnnualCrop/AnnualCrop_65.jpg,AnnualCrop,AnnualCrop,0.99999726,True
eurosat/2750/AnnualCrop/AnnualCrop_654.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_657.jpg,AnnualCrop,AnnualCrop,0.99999595,True
eurosat/2750/AnnualCrop/AnnualCrop_658.jpg,AnnualCrop,AnnualCrop,0.99999774,True
eurosat/2750/AnnualCrop/AnnualCrop_659.jpg,AnnualCrop,AnnualCrop,0.9999825,True
eurosat/2750/AnnualCrop/AnnualCrop_661.jpg,AnnualCrop,AnnualCrop,0.9999969,True
eurosat/2750/AnnualCrop/AnnualCrop_675.jpg,AnnualCrop,AnnualCrop,0.99999666,True
eurosat/2750/AnnualCrop/AnnualCrop_699.jpg,AnnualCrop,AnnualCrop,0.99999535,True
eurosat/2750/AnnualCrop/AnnualCrop_710.jpg,AnnualCrop,AnnualCrop,0.9999709,True
eurosat/2750/AnnualCrop/AnnualCrop_714.jpg,AnnualCrop,AnnualCrop,0.9990023,True
eurosat/2750/AnnualCrop/AnnualCrop_721.jpg,AnnualCrop,AnnualCrop,0.9992493,True
eurosat/2750/AnnualCrop/AnnualCrop_73.jpg,AnnualCrop,AnnualCrop,0.9995548,True
eurosat/2750/AnnualCrop/AnnualCrop_738.jpg,AnnualCrop,AnnualCrop,0.99999285,True
eurosat/2750/AnnualCrop/AnnualCrop_748.jpg,AnnualCrop,AnnualCrop,0.99998057,True
eurosat/2750/AnnualCrop/AnnualCrop_755.jpg,AnnualCrop,AnnualCrop,0.9990402,True
eurosat/2750/AnnualCrop/AnnualCrop_757.jpg,AnnualCrop,AnnualCrop,0.9999926,True
eurosat/2750/AnnualCrop/AnnualCrop_758.jpg,AnnualCrop,AnnualCrop,0.9999629,True
eurosat/2750/AnnualCrop/AnnualCrop_76.jpg,AnnualCrop,AnnualCrop,0.9999291,True
eurosat/2750/AnnualCrop/AnnualCrop_771.jpg,AnnualCrop,AnnualCrop,0.9999846,True
eurosat/2750/AnnualCrop/AnnualCrop_773.jpg,AnnualCrop,AnnualCrop,0.99995375,True
eurosat/2750/AnnualCrop/AnnualCrop_786.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_794.jpg,AnnualCrop,AnnualCrop,0.99999344,True
eurosat/2750/AnnualCrop/AnnualCrop_795.jpg,AnnualCrop,AnnualCrop,0.9994734,True
eurosat/2750/AnnualCrop/AnnualCrop_797.jpg,AnnualCrop,AnnualCrop,0.9988813,True
eurosat/2750/AnnualCrop/AnnualCrop_799.jpg,AnnualCrop,AnnualCrop,0.99970406,True
eurosat/2750/AnnualCrop/AnnualCrop_818.jpg,AnnualCrop,AnnualCrop,0.99838865,True
eurosat/2750/AnnualCrop/AnnualCrop_819.jpg,AnnualCrop,AnnualCrop,0.9991749,True
eurosat/2750/AnnualCrop/AnnualCrop_82.jpg,AnnualCrop,AnnualCrop,0.99998677,True
eurosat/2750/AnnualCrop/AnnualCrop_821.jpg,AnnualCrop,AnnualCrop,0.9999217,True
eurosat/2750/AnnualCrop/AnnualCrop_826.jpg,AnnualCrop,AnnualCrop,0.98819715,True
eurosat/2750/AnnualCrop/AnnualCrop_836.jpg,AnnualCrop,AnnualCrop,0.9976411,True
eurosat/2750/AnnualCrop/AnnualCrop_839.jpg,AnnualCrop,AnnualCrop,0.9954021,True
eurosat/2750/AnnualCrop/AnnualCrop_840.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_846.jpg,AnnualCrop,AnnualCrop,0.99999285,True
eurosat/2750/AnnualCrop/AnnualCrop_866.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_867.jpg,AnnualCrop,AnnualCrop,0.99999833,True
eurosat/2750/AnnualCrop/AnnualCrop_872.jpg,AnnualCrop,AnnualCrop,0.9998778,True
eurosat/2750/AnnualCrop/AnnualCrop_873.jpg,AnnualCrop,AnnualCrop,0.987651,True
eurosat/2750/AnnualCrop/AnnualCrop_877.jpg,AnnualCrop,AnnualCrop,0.9999987,True
eurosat/2750/AnnualCrop/AnnualCrop_881.jpg,AnnualCrop,AnnualCrop,0.9995747,True
eurosat/2750/AnnualCrop/AnnualCrop_89.jpg,AnnualCrop,AnnualCrop,0.9998784,True
eurosat/2750/AnnualCrop/AnnualCrop_890.jpg,AnnualCrop,AnnualCrop,0.9553082,True
eurosat/2750/AnnualCrop/AnnualCrop_899.jpg,AnnualCrop,AnnualCrop,0.9999864,True
eurosat/2750/AnnualCrop/AnnualCrop_911.jpg,AnnualCrop,AnnualCrop,0.99997854,True
eurosat/2750/AnnualCrop/AnnualCrop_918.jpg,AnnualCrop,AnnualCrop,0.9918824,True
eurosat/2750/AnnualCrop/AnnualCrop_919.jpg,AnnualCrop,AnnualCrop,0.99990773,True
eurosat/2750/AnnualCrop/AnnualCrop_920.jpg,AnnualCrop,AnnualCrop,0.9999863,True
eurosat/2750/AnnualCrop/AnnualCrop_925.jpg,AnnualCrop,AnnualCrop,0.9999796,True
eurosat/2750/AnnualCrop/AnnualCrop_928.jpg,AnnualCrop,AnnualCrop,0.99999714,True
eurosat/2750/AnnualCrop/AnnualCrop_934.jpg,AnnualCrop,AnnualCrop,0.9999976,True
eurosat/2750/AnnualCrop/AnnualCrop_938.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_941.jpg,AnnualCrop,AnnualCrop,0.99999595,True
eurosat/2750/AnnualCrop/AnnualCrop_945.jpg,AnnualCrop,AnnualCrop,0.9999976,True
eurosat/2750/AnnualCrop/AnnualCrop_949.jpg,AnnualCrop,AnnualCrop,0.99984646,True
eurosat/2750/AnnualCrop/AnnualCrop_967.jpg,AnnualCrop,AnnualCrop,0.995704,True
eurosat/2750/AnnualCrop/AnnualCrop_971.jpg,AnnualCrop,HerbaceousVegetation,0.6258097,False
eurosat/2750/AnnualCrop/AnnualCrop_976.jpg,AnnualCrop,AnnualCrop,0.99999213,True
eurosat/2750/AnnualCrop/AnnualCrop_978.jpg,AnnualCrop,AnnualCrop,0.99995756,True
eurosat/2750/AnnualCrop/AnnualCrop_979.jpg,AnnualCrop,AnnualCrop,0.9760636,True
eurosat/2750/AnnualCrop/AnnualCrop_992.jpg,AnnualCrop,AnnualCrop,0.99999416,True
eurosat/2750/Forest/Forest_1006.jpg,Forest,Forest,0.99995935,True
eurosat/2750/Forest/Forest_1014.jpg,Forest,Forest,0.99992216,True
eurosat/2750/Forest/Forest_1018.jpg,Forest,Forest,0.9999728,True
eurosat/2750/Forest/Forest_102.jpg,Forest,Forest,0.99995315,True
eurosat/2750/Forest/Forest_1027.jpg,Forest,Forest,0.99997556,True
eurosat/2750/Forest/Forest_1033.jpg,Forest,Forest,0.9999968,True
eurosat/2750/Forest/Forest_1049.jpg,Forest,Forest,0.9997042,True
eurosat/2750/Forest/Forest_1050.jpg,Forest,Forest,0.99433374,True
eurosat/2750/Forest/Forest_1059.jpg,Forest,Forest,0.9999616,True
eurosat/2750/Forest/Forest_1071.jpg,Forest,Forest,0.9998796,True
eurosat/2750/Forest/Forest_1072.jpg,Forest,Forest,0.99984133,True
eurosat/2750/Forest/Forest_1073.jpg,Forest,Forest,0.9999926,True
eurosat/2750/Forest/Forest_1075.jpg,Forest,Forest,0.9998115,True
eurosat/2750/Forest/Forest_1092.jpg,Forest,Forest,0.99967074,True
eurosat/2750/Forest/Forest_1101.jpg,Forest,Forest,0.9999976,True
eurosat/2750/Forest/Forest_1116.jpg,Forest,Forest,0.9998128,True
eurosat/2750/Forest/Forest_1120.jpg,Forest,Forest,0.99995935,True
eurosat/2750/Forest/Forest_1122.jpg,Forest,Forest,0.99996686,True
eurosat/2750/Forest/Forest_1124.jpg,Forest,Forest,0.99998796,True
eurosat/2750/Forest/Forest_1135.jpg,Forest,Forest,0.9999943,True
eurosat/2750/Forest/Forest_1136.jpg,Forest,Forest,0.9999677,True
eurosat/2750/Forest/Forest_1140.jpg,Forest,Forest,0.999997,True
eurosat/2750/Forest/Forest_1141.jpg,Forest,Forest,0.99985135,True
eurosat/2750/Forest/Forest_1144.jpg,Forest,Forest,0.9999627,True
eurosat/2750/Forest/Forest_1146.jpg,Forest,Forest,0.9998217,True
eurosat/2750/Forest/Forest_1151.jpg,Forest,Forest,0.9996263,True
eurosat/2750/Forest/Forest_1160.jpg,Forest,Forest,0.9999881,True
eurosat/2750/Forest/Forest_1166.jpg,Forest,Forest,0.9999808,True
eurosat/2750/Forest/Forest_1167.jpg,Forest,Forest,0.9988329,True
eurosat/2750/Forest/Forest_1173.jpg,Forest,Forest,0.9999666,True
eurosat/2750/Forest/Forest_1179.jpg,Forest,Forest,0.9999976,True
eurosat/2750/Forest/Forest_1183.jpg,Forest,Forest,0.99777406,True
eurosat/2750/Forest/Forest_1187.jpg,Forest,Forest,0.9999771,True
eurosat/2750/Forest/Forest_120.jpg,Forest,Forest,0.99998367,True
eurosat/2750/Forest/Forest_1209.jpg,Forest,Forest,0.99993646,True
eurosat/2750/Forest/Forest_1226.jpg,Forest,Forest,0.9998473,True
eurosat/2750/Forest/Forest_1236.jpg,Forest,Forest,0.99998176,True
eurosat/2750/Forest/Forest_1238.jpg,Forest,Forest,0.99999,True
eurosat/2750/Forest/Forest_1241.jpg,Forest,Forest,0.99994826,True
eurosat/2750/Forest/Forest_1242.jpg,Forest,Forest,0.99974126,True
eurosat/2750/Forest/Forest_1244.jpg,Forest,Forest,0.9999856,True
eurosat/2750/Forest/Forest_1247.jpg,Forest,Forest,0.9999677,True
eurosat/2750/Forest/Forest_1248.jpg,Forest,Forest,0.99984205,True
eurosat/2750/Forest/Forest_1249.jpg,Forest,Forest,0.99999905,True
eurosat/2750/Forest/Forest_1250.jpg,Forest,Forest,0.99996984,True
eurosat/2750/Forest/Forest_1255.jpg,Forest,Forest,0.99997604,True
eurosat/2750/Forest/Forest_1268.jpg,Forest,Forest,0.9995629,True
eurosat/2750/Forest/Forest_1273.jpg,Forest,Forest,0.9999912,True
eurosat/2750/Forest/Forest_1274.jpg,Forest,Forest,0.9997466,True
eurosat/2750/Forest/Forest_1281.jpg,Forest,Forest,0.9999963,True
eurosat/2750/Forest/Forest_1284.jpg,Forest,Forest,0.9999683,True
eurosat/2750/Forest/Forest_1292.jpg,Forest,Forest,0.99986386,True
eurosat/2750/Forest/Forest_1296.jpg,Forest,Forest,0.9999428,True
eurosat/2750/Forest/Forest_1297.jpg,Forest,Forest,0.9999628,True
eurosat/2750/Forest/Fores
[... cut ...]


===== results/L2/config.json =====
{
  "data_root": "/kaggle/working/data",
  "split_csv": "splits/eurosat_split.csv",
  "runs": {
    "L1": "resnet50",
    "L2": "efficientnet_b3"
  },
  "seed": 42,
  "img_size": 224,
  "batch_size": 64,
  "epochs": 20,
  "freeze_epochs": 3,
  "lr": 0.0001,
  "weight_decay": 0.01,
  "patience": 5,
  "num_workers": 2,
  "pretrained": true,
  "smoke_images": 500,
  "model": "efficientnet_b3",
  "run_id": "L2",
  "smoke": false,
  "torch": "2.11.0+cu130",
  "torchvision": "0.26.0+cu130",
  "device": "cuda",
  "git_commit": "4576bad08d229705546fca5ea6c2d53c73ac2027"
}


===== results/L2/confusion_matrix_test.csv =====
,AnnualCrop,Forest,HerbaceousVegetation,Highway,Industrial,Pasture,PermanentCrop,Residential,River,SeaLake
AnnualCrop,443,0,0,0,0,3,4,0,0,0
Forest,0,448,2,0,0,0,0,0,0,0
HerbaceousVegetation,1,1,442,1,0,2,3,0,0,0
Highway,0,0,0,374,0,0,0,1,0,0
Industrial,0,0,0,2,372,0,0,1,0,0
Pasture,3,1,1,0,0,294,0,0,0,1
PermanentCrop,4,0,3,0,1,0,367,0,0,0
Residential,0,0,0,0,2,0,0,448,0,0
River,0,0,0,3,0,0,0,0,372,0
SeaLake,0,0,0,0,0,1,0,0,0,449



===== results/L2/confusion_matrix_val.csv =====
,AnnualCrop,Forest,HerbaceousVegetation,Highway,Industrial,Pasture,PermanentCrop,Residential,River,SeaLake
AnnualCrop,446,0,0,0,0,1,3,0,0,0
Forest,0,449,1,0,0,0,0,0,0,0
HerbaceousVegetation,0,0,442,0,0,2,5,0,1,0
Highway,1,0,0,370,2,0,0,0,2,0
Industrial,0,0,0,0,372,0,1,1,1,0
Pasture,1,2,4,0,0,292,0,0,0,1
PermanentCrop,6,0,5,0,0,0,364,0,0,0
Residential,0,0,0,0,3,0,0,447,0,0
River,1,0,0,3,0,1,0,0,370,0
SeaLake,0,0,0,0,0,0,0,0,0,450



===== results/L2/history.csv =====
epoch,frozen,lr,train_loss,train_accuracy,val_loss,val_accuracy,val_macro_f1,val_kappa,seconds
1,True,0.0001,1.619945520496873,0.6479365079365079,1.1420235631495346,0.8125925925925926,0.801174622188738,0.7911403048354795,41.6
2,True,9.938441702975689e-05,0.9068039650891824,0.8356084656084656,0.7653868691715193,0.8572839506172839,0.8508092861360916,0.8410251969867522,38.1
3,True,9.755282581475769e-05,0.6547580113738933,0.8665608465608465,0.6033495701683892,0.8748148148148148,0.8692684224289507,0.8606015244321567,39.2
4,False,9.45503262094184e-05,0.3102711004144931,0.9114814814814814,0.09177752693494161,0.9681481481481482,0.9676769759922783,0.9645499791350725,118.5
5,False,9.045084971874738e-05,0.09662907672306847,0.968941798941799,0.06440512926490219,0.9772839506172839,0.9767723970626137,0.9747197443478173,115.5
6,False,8.535533905932738e-05,0.07306116782168232,0.9757142857142858,0.05829679330419979,0.9787654320987654,0.9781919812808744,0.9763683364204442,116.0
7,False,7.938926261462366e-05,0.05598605929859101,0.9828571428571429,0.046325097671353524,0.9841975308641975,0.9836246591121821,0.9824101548781792,115.7
8,False,7.269952498697734e-05,0.04592165578136999,0.9847089947089948,0.04957523691111509,0.9844444444444445,0.9838178176821671,0.9826846436914995,115.5
9,False,6.545084971874738e-05,0.03840925097150147,0.986984126984127,0.04409615342470783,0.9854320987654321,0.984980087360056,0.983785104282239,115.5
10,False,5.782172325201156e-05,0.03392276120554439,0.9878835978835979,0.040414323551511325,0.9864197530864197,0.9859661078198461,0.9848844961753195,115.3
11,False,5.000000000000001e-05,0.031046422764895453,0.9894179894179894,0.04358011815903915,0.9854320987654321,0.9849714299395652,0.9837837837837837,115.2
12,False,4.217827674798848e-05,0.02523311119388651,0.9915873015873016,0.03961782264189772,0.9864197530864197,0.9859907152206482,0.984884188453963,115.3
13,False,3.454915028125264e-05,0.02016350851409019,0.9933862433862434,0.041796610969590184,0.9866666666666667,0.9862006086751588,0.985159247987134,115.5
14,False,2.730047501302267e-05,0.017702511707074427,0.9950793650793651,0.04320472633811059,0.9861728395061728,0.9855646319508343,0.9846089638534594,115.4
15,False,2.0610737385376356e-05,0.017851795696076894,0.9944973544973545,0.041026115234780273,0.9869135802469136,0.9864310465036592,0.9854334095084921,115.6
16,False,1.464466094067263e-05,0.016353802359490483,0.9944444444444445,0.03949767569378938,0.9871604938271605,0.9867225139684173,0.9857091963967632,115.1
17,False,9.549150281252635e-06,0.014923233935540473,0.9953968253968254,0.03712900386835782,0.9871604938271605,0.9866521366850222,0.9857086872655649,115.1
18,False,5.4496737905816115e-06,0.013880984713594434,0.9952380952380953,0.03892287341682355,0.9879012345679012,0.9874265865321764,0.9865329804560261,115.4
19,False,2.4471741852423237e-06,0.01377528248645523,0.9957671957671957,0.03914451055366684,0.9876543209876543,0.9872142515278796,0.9862591923458612,114.8
20,False,6.155829702431171e-07,0.01366220669160602,0.9961375661375661,0.037591413472445656,0.9881481481481481,0.9876564147873609,0.9868084218454977,115.2



===== results/L2/metrics.json =====
{
  "val": {
    "accuracy": 0.9881481481481481,
    "macro_f1": 0.9876564147873609,
    "kappa": 0.9868084218454977,
    "loss": 0.037591413472445656,
    "n_images": 4050,
    "per_class": {
      "AnnualCrop": {
        "precision": 0.9802197802197802,
        "recall": 0.9911111111111112,
        "f1-score": 0.9856353591160221,
        "support": 450.0
      },
      "Forest": {
        "precision": 0.9955654101995566,
        "recall": 0.9977777777777778,
        "f1-score": 0.9966703662597114,
        "support": 450.0
      },
      "HerbaceousVegetation": {
        "precision": 0.9778761061946902,
        "recall": 0.9822222222222222,
        "f1-score": 0.9800443458980045,
        "support": 450.0
      },
      "Highway": {
        "precision": 0.9919571045576407,
        "recall": 0.9866666666666667,
        "f1-score": 0.9893048128342246,
        "support": 375.0
      },
      "Industrial": {
        "precision": 0.986737400530504,
        "recall": 0.992,
        "f1-score": 0.9893617021276596,
        "support": 375.0
      },
      "Pasture": {
        "precision": 0.9864864864864865,
        "recall": 0.9733333333333334,
        "f1-score": 0.9798657718120806,
        "support": 300.0
      },
      "PermanentCrop": {
        "precision": 0.9758713136729222,
        "recall": 0.9706666666666667,
        "f1-score": 0.9732620320855615,
        "support": 375.0
      },
      "Residential": {
        "precision": 0.9977678571428571,
        "recall": 0.9933333333333333,
        "f1-score": 0.9955456570155902,
        "support": 450.0
      },
      "River": {
        "precision": 0.9893048128342246,
        "recall": 0.9866666666666667,
        "f1-score": 0.9879839786381842,
        "support": 375.0
      },
      "SeaLake": {
        "precision": 0.9977827050997783,
        "recall": 1.0,
        "f1-score": 0.9988901220865705,
        "support": 450.0
      }
    }
  },
  "model": {
    "name": "efficientnet_b3",
    "parameters": 10711602,
    "weights_mb": 43.196216,
    "cpu_ms_per_image": 70.5635895000114
  },
  "test": {
    "accuracy": 0.9898765432098765,
    "macro_f1": 0.9895336230036482,
    "kappa": 0.988732881766505,
    "loss": 0.0298139644511343,
    "n_images": 4050,
    "per_class": {
      "AnnualCrop": {
        "precision": 0.9822616407982262,
        "recall": 0.9844444444444445,
        "f1-score": 0.9833518312985572,
        "support": 450.0
      },
      "Forest": {
        "precision": 0.9955555555555555,
        "recall": 0.9955555555555555,
        "f1-score": 0.9955555555555555,
        "support": 450.0
      },
      "HerbaceousVegetation": {
        "precision": 0.9866071428571429,
        "recall": 0.9822222222222222,
        "f1-score": 0.9844097995545658,
        "support": 450.0
      },
      "Highway": {
        "precision": 0.9842105263157894,
        "recall": 0.9973333333333333,
        "f1-score": 0.990728476821192,
        "support": 375.0
      },
      "Industrial": {
        "precision": 0.992,
        "recall": 0.992,
        "f1-score": 0.992,
        "support": 375.0
      },
      "Pasture": {
        "precision": 0.98,
        "recall": 0.98,
        "f1-score": 0.98,
        "support": 300.0
      },
      "PermanentCrop": {
        "precision": 0.9812834224598931,
        "recall": 0.9786666666666667,
        "f1-score": 0.9799732977303071,
        "support": 375.0
      },
      "Residential": {
        "precision": 0.9955555555555555,
        "recall": 0.9955555555555555,
        "f1-score": 0.9955555555555555,
        "support": 450.0
      },
      "River": {
        "precision": 1.0,
        "recall": 0.992,
        "f1-score": 0.9959839357429718,
        "support": 375.0
      },
      "SeaLake": {
        "precision": 0.9977777777777778,
        "recall": 0.9977777777777778,
        "f1-score": 0.9977777777777778,
        "support": 450.0
      }
    }
  }
}


===== results/L2/per_class_test.csv =====
class,precision,recall,f1-score,support
AnnualCrop,0.9822616407982262,0.9844444444444445,0.9833518312985572,450.0
Forest,0.9955555555555555,0.9955555555555555,0.9955555555555555,450.0
HerbaceousVegetation,0.9866071428571429,0.9822222222222222,0.9844097995545658,450.0
Highway,0.9842105263157894,0.9973333333333333,0.990728476821192,375.0
Industrial,0.992,0.992,0.992,375.0
Pasture,0.98,0.98,0.98,300.0
PermanentCrop,0.9812834224598931,0.9786666666666667,0.9799732977303071,375.0
Residential,0.9955555555555555,0.9955555555555555,0.9955555555555555,450.0
River,1.0,0.992,0.9959839357429718,375.0
SeaLake,0.9977777777777778,0.9977777777777778,0.9977777777777778,450.0



===== results/L2/per_class_val.csv =====
class,precision,recall,f1-score,support
AnnualCrop,0.9802197802197802,0.9911111111111112,0.9856353591160221,450.0
Forest,0.9955654101995566,0.9977777777777778,0.9966703662597114,450.0
HerbaceousVegetation,0.9778761061946902,0.9822222222222222,0.9800443458980045,450.0
Highway,0.9919571045576407,0.9866666666666667,0.9893048128342246,375.0
Industrial,0.986737400530504,0.992,0.9893617021276596,375.0
Pasture,0.9864864864864865,0.9733333333333334,0.9798657718120806,300.0
PermanentCrop,0.9758713136729222,0.9706666666666667,0.9732620320855615,375.0
Residential,0.9977678571428571,0.9933333333333333,0.9955456570155902,450.0
River,0.9893048128342246,0.9866666666666667,0.9879839786381842,375.0
SeaLake,0.9977827050997783,1.0,0.9988901220865705,450.0



===== results/L2/predictions.csv =====
path,true_label,pred_label,confidence,correct
eurosat/2750/AnnualCrop/AnnualCrop_1002.jpg,AnnualCrop,AnnualCrop,0.9996635,True
eurosat/2750/AnnualCrop/AnnualCrop_1006.jpg,AnnualCrop,AnnualCrop,0.99999404,True
eurosat/2750/AnnualCrop/AnnualCrop_1008.jpg,AnnualCrop,AnnualCrop,0.99996364,True
eurosat/2750/AnnualCrop/AnnualCrop_1012.jpg,AnnualCrop,AnnualCrop,0.99995637,True
eurosat/2750/AnnualCrop/AnnualCrop_1015.jpg,AnnualCrop,AnnualCrop,0.9999968,True
eurosat/2750/AnnualCrop/AnnualCrop_1017.jpg,AnnualCrop,AnnualCrop,0.9999968,True
eurosat/2750/AnnualCrop/AnnualCrop_1030.jpg,AnnualCrop,AnnualCrop,0.9997582,True
eurosat/2750/AnnualCrop/AnnualCrop_1034.jpg,AnnualCrop,AnnualCrop,0.9999901,True
eurosat/2750/AnnualCrop/AnnualCrop_1036.jpg,AnnualCrop,AnnualCrop,0.99938774,True
eurosat/2750/AnnualCrop/AnnualCrop_104.jpg,AnnualCrop,AnnualCrop,0.99523145,True
eurosat/2750/AnnualCrop/AnnualCrop_1056.jpg,AnnualCrop,AnnualCrop,0.9999981,True
eurosat/2750/AnnualCrop/AnnualCrop_1058.jpg,AnnualCrop,AnnualCrop,0.999997,True
eurosat/2750/AnnualCrop/AnnualCrop_106.jpg,AnnualCrop,AnnualCrop,0.99999344,True
eurosat/2750/AnnualCrop/AnnualCrop_1065.jpg,AnnualCrop,AnnualCrop,0.9998709,True
eurosat/2750/AnnualCrop/AnnualCrop_1081.jpg,AnnualCrop,AnnualCrop,0.9999982,True
eurosat/2750/AnnualCrop/AnnualCrop_1084.jpg,AnnualCrop,AnnualCrop,0.9907478,True
eurosat/2750/AnnualCrop/AnnualCrop_1091.jpg,AnnualCrop,AnnualCrop,0.99998295,True
eurosat/2750/AnnualCrop/AnnualCrop_1094.jpg,AnnualCrop,AnnualCrop,0.9981223,True
eurosat/2750/AnnualCrop/AnnualCrop_11.jpg,AnnualCrop,AnnualCrop,0.9999285,True
eurosat/2750/AnnualCrop/AnnualCrop_1108.jpg,AnnualCrop,AnnualCrop,0.99998105,True
eurosat/2750/AnnualCrop/AnnualCrop_1110.jpg,AnnualCrop,AnnualCrop,0.99994993,True
eurosat/2750/AnnualCrop/AnnualCrop_1115.jpg,AnnualCrop,AnnualCrop,0.9999671,True
eurosat/2750/AnnualCrop/AnnualCrop_1118.jpg,AnnualCrop,AnnualCrop,0.99997795,True
eurosat/2750/AnnualCrop/AnnualCrop_1122.jpg,AnnualCrop,AnnualCrop,0.9999857,True
eurosat/2750/AnnualCrop/AnnualCrop_1127.jpg,AnnualCrop,AnnualCrop,0.9999745,True
eurosat/2750/AnnualCrop/AnnualCrop_1136.jpg,AnnualCrop,AnnualCrop,0.9998673,True
eurosat/2750/AnnualCrop/AnnualCrop_1143.jpg,AnnualCrop,AnnualCrop,0.99999845,True
eurosat/2750/AnnualCrop/AnnualCrop_1153.jpg,AnnualCrop,AnnualCrop,0.99927896,True
eurosat/2750/AnnualCrop/AnnualCrop_1172.jpg,AnnualCrop,AnnualCrop,0.9997235,True
eurosat/2750/AnnualCrop/AnnualCrop_1179.jpg,AnnualCrop,AnnualCrop,0.99914134,True
eurosat/2750/AnnualCrop/AnnualCrop_118.jpg,AnnualCrop,AnnualCrop,0.99994886,True
eurosat/2750/AnnualCrop/AnnualCrop_1180.jpg,AnnualCrop,AnnualCrop,0.99999714,True
eurosat/2750/AnnualCrop/AnnualCrop_1182.jpg,AnnualCrop,AnnualCrop,0.99908316,True
eurosat/2750/AnnualCrop/AnnualCrop_1184.jpg,AnnualCrop,AnnualCrop,0.9999764,True
eurosat/2750/AnnualCrop/AnnualCrop_1193.jpg,AnnualCrop,AnnualCrop,0.9999485,True
eurosat/2750/AnnualCrop/AnnualCrop_1200.jpg,AnnualCrop,AnnualCrop,0.9988815,True
eurosat/2750/AnnualCrop/AnnualCrop_1203.jpg,AnnualCrop,AnnualCrop,0.9999943,True
eurosat/2750/AnnualCrop/AnnualCrop_1226.jpg,AnnualCrop,AnnualCrop,0.99999523,True
eurosat/2750/AnnualCrop/AnnualCrop_1228.jpg,AnnualCrop,AnnualCrop,0.9969181,True
eurosat/2750/AnnualCrop/AnnualCrop_1232.jpg,AnnualCrop,AnnualCrop,0.99998546,True
eurosat/2750/AnnualCrop/AnnualCrop_124.jpg,AnnualCrop,AnnualCrop,0.9999962,True
eurosat/2750/AnnualCrop/AnnualCrop_1250.jpg,AnnualCrop,AnnualCrop,0.9942713,True
eurosat/2750/AnnualCrop/AnnualCrop_1262.jpg,AnnualCrop,AnnualCrop,0.99941266,True
eurosat/2750/AnnualCrop/AnnualCrop_1270.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_1287.jpg,AnnualCrop,AnnualCrop,0.99993014,True
eurosat/2750/AnnualCrop/AnnualCrop_1296.jpg,AnnualCrop,AnnualCrop,0.99949646,True
eurosat/2750/AnnualCrop/AnnualCrop_1299.jpg,AnnualCrop,AnnualCrop,0.99876535,True
eurosat/2750/AnnualCrop/AnnualCrop_1300.jpg,AnnualCrop,AnnualCrop,0.9997745,True
eurosat/2750/AnnualCrop/AnnualCrop_1319.jpg,AnnualCrop,AnnualCrop,0.9999889,True
eurosat/2750/AnnualCrop/AnnualCrop_1321.jpg,AnnualCrop,AnnualCrop,0.9999901,True
eurosat/2750/AnnualCrop/AnnualCrop_1339.jpg,AnnualCrop,AnnualCrop,0.99945337,True
eurosat/2750/AnnualCrop/AnnualCrop_1349.jpg,AnnualCrop,AnnualCrop,0.999956,True
eurosat/2750/AnnualCrop/AnnualCrop_1351.jpg,AnnualCrop,AnnualCrop,0.99999285,True
eurosat/2750/AnnualCrop/AnnualCrop_1354.jpg,AnnualCrop,AnnualCrop,0.9999976,True
eurosat/2750/AnnualCrop/AnnualCrop_1355.jpg,AnnualCrop,PermanentCrop,0.73224187,False
eurosat/2750/AnnualCrop/AnnualCrop_137.jpg,AnnualCrop,AnnualCrop,0.9999459,True
eurosat/2750/AnnualCrop/AnnualCrop_1374.jpg,AnnualCrop,AnnualCrop,0.9993217,True
eurosat/2750/AnnualCrop/AnnualCrop_1375.jpg,AnnualCrop,AnnualCrop,0.9956879,True
eurosat/2750/AnnualCrop/AnnualCrop_1392.jpg,AnnualCrop,AnnualCrop,0.9998646,True
eurosat/2750/AnnualCrop/AnnualCrop_1401.jpg,AnnualCrop,AnnualCrop,0.99999714,True
eurosat/2750/AnnualCrop/AnnualCrop_1405.jpg,AnnualCrop,AnnualCrop,0.9937571,True
eurosat/2750/AnnualCrop/AnnualCrop_1411.jpg,AnnualCrop,AnnualCrop,0.99999297,True
eurosat/2750/AnnualCrop/AnnualCrop_1418.jpg,AnnualCrop,AnnualCrop,0.9996582,True
eurosat/2750/AnnualCrop/AnnualCrop_1419.jpg,AnnualCrop,AnnualCrop,0.9926616,True
eurosat/2750/AnnualCrop/AnnualCrop_1420.jpg,AnnualCrop,AnnualCrop,0.9999821,True
eurosat/2750/AnnualCrop/AnnualCrop_1421.jpg,AnnualCrop,AnnualCrop,0.9999974,True
eurosat/2750/AnnualCrop/AnnualCrop_1424.jpg,AnnualCrop,AnnualCrop,0.9999014,True
eurosat/2750/AnnualCrop/AnnualCrop_1426.jpg,AnnualCrop,AnnualCrop,0.9999944,True
eurosat/2750/AnnualCrop/AnnualCrop_1434.jpg,AnnualCrop,AnnualCrop,0.99993634,True
eurosat/2750/AnnualCrop/AnnualCrop_1441.jpg,AnnualCrop,PermanentCrop,0.8327567,False
eurosat/2750/AnnualCrop/AnnualCrop_1462.jpg,AnnualCrop,AnnualCrop,0.99998903,True
eurosat/2750/AnnualCrop/AnnualCrop_1464.jpg,AnnualCrop,AnnualCrop,0.9999988,True
eurosat/2750/AnnualCrop/AnnualCrop_147.jpg,AnnualCrop,AnnualCrop,0.9999577,True
eurosat/2750/AnnualCrop/AnnualCrop_1481.jpg,AnnualCrop,AnnualCrop,0.9999902,True
eurosat/2750/AnnualCrop/AnnualCrop_1482.jpg,AnnualCrop,AnnualCrop,0.999995,True
eurosat/2750/AnnualCrop/AnnualCrop_1484.jpg,AnnualCrop,AnnualCrop,0.999959,True
eurosat/2750/AnnualCrop/AnnualCrop_1486.jpg,AnnualCrop,AnnualCrop,0.9990613,True
eurosat/2750/AnnualCrop/AnnualCrop_1501.jpg,AnnualCrop,AnnualCrop,0.9355198,True
eurosat/2750/AnnualCrop/AnnualCrop_1518.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_1520.jpg,AnnualCrop,AnnualCrop,0.9998809,True
eurosat/2750/AnnualCrop/AnnualCrop_1534.jpg,AnnualCrop,AnnualCrop,0.93248844,True
eurosat/2750/AnnualCrop/AnnualCrop_1541.jpg,AnnualCrop,AnnualCrop,0.99995613,True
eurosat/2750/AnnualCrop/AnnualCrop_1544.jpg,AnnualCrop,AnnualCrop,0.9998449,True
eurosat/2750/AnnualCrop/AnnualCrop_1559.jpg,AnnualCrop,AnnualCrop,0.99999225,True
eurosat/2750/AnnualCrop/AnnualCrop_156.jpg,AnnualCrop,AnnualCrop,0.9999943,True
eurosat/2750/AnnualCrop/AnnualCrop_1560.jpg,AnnualCrop,AnnualCrop,0.9999951,True
eurosat/2750/AnnualCrop/AnnualCrop_1561.jpg,AnnualCrop,AnnualCrop,0.999984,True
eurosat/2750/AnnualCrop/AnnualCrop_1569.jpg,AnnualCrop,AnnualCrop,0.9999863,True
eurosat/2750/AnnualCrop/AnnualCrop_1570.jpg,AnnualCrop,AnnualCrop,0.99999416,True
eurosat/2750/AnnualCrop/AnnualCrop_1573.jpg,AnnualCrop,AnnualCrop,0.99991965,True
eurosat/2750/AnnualCrop/AnnualCrop_1576.jpg,AnnualCrop,AnnualCrop,0.9998122,True
eurosat/2750/AnnualCrop/AnnualCrop_158.jpg,AnnualCrop,AnnualCrop,0.6847377,True
eurosat/2750/AnnualCrop/AnnualCrop_1580.jpg,AnnualCrop,AnnualCrop,0.99999833,True
eurosat/2750/AnnualCrop/AnnualCrop_1582.jpg,AnnualCrop,AnnualCrop,0.9999794,True
eurosat/2750/AnnualCrop/AnnualCrop_1586.jpg,AnnualCrop,AnnualCrop,0.9999962,True
eurosat/2750/AnnualCrop/AnnualCrop_1587.jpg,AnnualCrop,AnnualCrop,0.98255944,True
eurosat/2750/AnnualCrop/AnnualCrop_1592.jpg,AnnualCrop,AnnualCrop,0.9899725,True
eurosat/2750/AnnualCrop/AnnualCrop_16.jpg,AnnualCrop,AnnualCrop,0.9999846,True
eurosat/2750/AnnualCrop/AnnualCrop_1602.jpg,AnnualCrop,AnnualCrop,0.999997,True
eurosat/2750/AnnualCrop/AnnualCrop_1604.jpg,AnnualCrop,AnnualCrop,0.99998057,True
eurosat/2750/AnnualCrop/AnnualCrop_1606.jpg,AnnualCrop,AnnualCrop,0.9999466,True
eurosat/2750/AnnualCrop/AnnualCrop_1611.jpg,AnnualCrop,AnnualCrop,0.99972826,True
eurosat/2750/AnnualCrop/AnnualCrop_1614.jpg,AnnualCrop,AnnualCrop,0.999887,True
eurosat/2750/AnnualCrop/AnnualCrop_1618.jpg,AnnualCrop,AnnualCrop,0.99968576,True
eurosat/2750/AnnualCrop/AnnualCrop_1619.jpg,AnnualCrop,AnnualCrop,0.9999846,True
eurosat/2750/AnnualCrop/AnnualCrop_1627.jpg,AnnualCrop,AnnualCrop,0.9991211,True
eurosat/2750/AnnualCrop/AnnualCrop_1630.jpg,AnnualCrop,AnnualCrop,0.9999474,True
eurosat/2750/AnnualCrop/AnnualCrop_1631.jpg,AnnualCrop,AnnualCrop,0.99999595,True
eurosat/2750/AnnualCrop/AnnualCrop_1636.jpg,AnnualCrop,AnnualCrop,0.98895735,True
eurosat/2750/AnnualCrop/AnnualCrop_1644.jpg,AnnualCrop,AnnualCrop,0.9999988,True
eurosat/2750/AnnualCrop/AnnualCrop_1658.jpg,AnnualCrop,AnnualCrop,0.99999833,True
eurosat/2750/AnnualCrop/AnnualCrop_1664.jpg,AnnualCrop,AnnualCrop,0.9999776,True
eurosat/2750/AnnualCrop/AnnualCrop_1665.jpg,AnnualCrop,AnnualCrop,0.9347381,True
eurosat/2750/AnnualCrop/AnnualCrop_1674.jpg,AnnualCrop,AnnualCrop,0.9999908,True
eurosat/2750/AnnualCrop/AnnualCrop_1677.jpg,AnnualCrop,AnnualCrop,0.99999213,True
eurosat/2750/AnnualCrop/AnnualCrop_1683.jpg,AnnualCrop,AnnualCrop,0.9999839,True
eurosat/2750/AnnualCrop/AnnualCrop_1685.jpg,AnnualCrop,AnnualCrop,0.9999821,True
eurosat/2750/AnnualCrop/AnnualCrop_1689.jpg,AnnualCrop,AnnualCrop,0.9999894,True
eurosat/2750/AnnualCrop/AnnualCrop_1692.jpg,AnnualCrop,AnnualCrop,0.9998981,True
eurosat/2750/AnnualCrop/AnnualCrop_170.jpg,AnnualCrop,AnnualCrop,0.9999987,True
eurosat/2750/AnnualCrop/AnnualCrop_1704.jpg,AnnualCrop,AnnualCrop,0.9704372,True
eurosat/2750/AnnualCrop/AnnualCrop_1714.jpg,AnnualCrop,AnnualCrop,0.9999547,True
eurosat/2750/AnnualCrop/AnnualCrop_1722.jpg,AnnualCrop,AnnualCrop,0.9999584,True
eurosat/2750/AnnualCrop/AnnualCrop_1731.jpg,AnnualCrop,AnnualCrop,0.99989927,True
eurosat/2750/AnnualCrop/AnnualCrop_1732.jpg,AnnualCrop,AnnualCrop,0.9964741,True
eurosat/2750/AnnualCrop/AnnualCrop_174.jpg,AnnualCrop,AnnualCrop,0.9999858,True
eurosat/2750/AnnualCrop/AnnualCrop_1764.jpg,AnnualCrop,AnnualCrop,0.9999975,True
eurosat/2750/AnnualCrop/AnnualCrop_1767.jpg,AnnualCrop,AnnualCrop,0.9998964,True
eurosat/2750/AnnualCrop/AnnualCrop_1768.jpg,AnnualCrop,AnnualCrop,0.9999553,True
eurosat/2750/AnnualCrop/AnnualCrop_1776.jpg,AnnualCrop,AnnualCrop,0.99955255,True
eurosat/2750/AnnualCrop/AnnualCrop_1780.jpg,AnnualCrop,AnnualCrop,0.99999833,True
eurosat/2750/AnnualCrop/AnnualCrop_1782.jpg,AnnualCrop,AnnualCrop,0.9998578,True
eurosat/2750/AnnualCrop/AnnualCrop_1788.jpg,AnnualCrop,AnnualCrop,0.99997914,True
eurosat/2750/AnnualCrop/AnnualCrop_179.jpg,AnnualCrop,AnnualCrop,0.9999976,True
eurosat/2750/AnnualCrop/AnnualCrop_1791.jpg,AnnualCrop,AnnualCrop,0.9999988,True
eurosat/2750/AnnualCrop/AnnualCrop_1793.jpg,AnnualCrop,AnnualCrop,0.99998903,True
eurosat/2750/AnnualCrop/AnnualCrop_1795.jpg,AnnualCrop,AnnualCrop,0.9999585,True
eurosat/2750/AnnualCrop/AnnualCrop_1803.jpg,AnnualCrop,AnnualCrop,0.99999416,True
eurosat/2750/AnnualCrop/AnnualCrop_1804.jpg,AnnualCrop,AnnualCrop,0.9998919,True
eurosat/2750/AnnualCrop/AnnualCrop_1808.jpg,AnnualCrop,AnnualCrop,0.99999964,True
eurosat/2750/AnnualCrop/AnnualCrop_1825.jpg,AnnualCrop,AnnualCrop,0.99998724,True
eurosat/2750/AnnualCrop/AnnualCrop_1826.jpg,AnnualCrop,AnnualCrop,0.999998,True
eurosat/2750/AnnualCrop/AnnualCrop_1827.jpg,AnnualCrop,AnnualCrop,0.9999913,True
eurosat/2750/AnnualCrop/AnnualCrop_1830.jpg,AnnualCrop,AnnualCrop,0.99959344,True
eurosat/2750/AnnualCrop/AnnualCrop_1834.jpg,AnnualCrop,AnnualCrop,0.9999709,True
eurosat/2750/AnnualCrop/AnnualCrop_1857.jpg,AnnualCrop,AnnualCrop,0.99999416,True
eurosat/2750/AnnualCrop/AnnualCrop_187.jpg,AnnualCrop,AnnualCrop,0.97007656,True
eurosat/2750/AnnualCrop/AnnualCrop_1873.jpg,AnnualCrop,AnnualCrop,0.9982936,True
eurosat/2750/AnnualCrop/AnnualCrop_1874.jpg,AnnualCrop,AnnualCrop,0.99994063,True
eurosat/2750/AnnualCrop/AnnualCrop_1877.jpg,AnnualCrop,AnnualCrop,0.9976616,True
eurosat/2750/AnnualCrop/AnnualCrop_1879.jpg,AnnualCrop,AnnualCrop,0.99989116,True
eurosat/2750/AnnualCrop/AnnualCrop_1881.jpg,AnnualCrop,AnnualCrop,0.9998437,True
eurosat/2750/AnnualCrop/AnnualCrop_1906.jpg,AnnualCrop,AnnualCrop,0.99999046,True
eurosat/2750/AnnualCrop/AnnualCrop_1912.jpg,AnnualCrop,AnnualCrop,0.9998361,True
eurosat/2750/AnnualCrop/AnnualCrop_1916.jpg,AnnualCrop,AnnualCrop,0.9999273,True
eurosat/2750/AnnualCrop/AnnualCrop_1918.jpg,AnnualCrop,AnnualCrop,0.99997604,True
eurosat/2750/AnnualCrop/AnnualCrop_1926.jpg,AnnualCrop,AnnualCrop,0.99995804,True
eurosat/2750/AnnualCrop/AnnualCrop_1927.jpg,AnnualCrop,AnnualCrop,0.99999905,True
eurosat/2750/AnnualCrop/AnnualCrop_1943.jpg,AnnualCrop,AnnualCrop,0.99999464,True
eurosat/2750/AnnualCrop/AnnualCrop_1956.jpg,AnnualCrop,AnnualCrop,0.99999404,True
eurosat/2750/AnnualCrop/AnnualCrop_1959.jpg,AnnualCrop,AnnualCrop,0.9986634,True
eurosat/2750/AnnualCrop/AnnualCrop_1961.jpg,AnnualCrop,AnnualCrop,0.9978461,True
eurosat/2750/AnnualCrop/AnnualCrop_1968.jpg,AnnualCrop,AnnualCrop,0.9951605,True
eurosat/2750/AnnualCrop/AnnualCrop_1969.jpg,AnnualCrop,AnnualCrop,0.9996152,True
eurosat/2750/AnnualCrop/AnnualCrop_1970.jpg,AnnualCrop,AnnualCrop,0.9999361,True
eurosat/2750/AnnualCrop/AnnualCrop_1990.jpg,AnnualCrop,AnnualCrop,0.99971277,True
eurosat/2750/AnnualCrop/AnnualCrop_2004.jpg,AnnualCrop,AnnualCrop,0.9992335,True
eurosat/2750/AnnualCrop/AnnualCrop_2005.jpg,AnnualCrop,AnnualCrop,0.9994771,True
eurosat/2750/AnnualCrop/AnnualCrop_2011.jpg,AnnualCrop,AnnualCrop,0.9999931,True
eurosat/2750/AnnualCrop/AnnualCrop_2014.jpg,AnnualCrop,AnnualCrop,0.9999912,True
eurosat/2750/AnnualCrop/AnnualCrop_2020.jpg,AnnualCrop,AnnualCrop,0.9996524,True
eurosat/2750/AnnualCrop/AnnualCrop_2023.jpg,AnnualCrop,AnnualCrop,0.99950635,True
eurosat/2750/AnnualCrop/AnnualCrop_2024.jpg,AnnualCrop,AnnualCrop,0.99983335,True
eurosat/2750/AnnualCrop/AnnualCrop_2029.jpg,AnnualCrop,AnnualCrop,0.9999957,True
eurosat/2750/AnnualCrop/AnnualCrop_2031.jpg,AnnualCrop,AnnualCrop,0.99999416,True
eurosat/2750/AnnualCrop/AnnualCrop_2033.jpg,AnnualCrop,AnnualCrop,0.9999962,True
eurosat/2750/AnnualCrop/AnnualCrop_2036.jpg,AnnualCrop,AnnualCrop,0.99999225,True
eurosat/2750/AnnualCrop/AnnualCrop_2039.jpg,AnnualCrop,AnnualCrop,0.9999707,True
eurosat/2750/AnnualCrop/AnnualCrop_2040.jpg,AnnualCrop,AnnualCrop,0.9999553,True
eurosat/2750/AnnualCrop/AnnualCrop_2042.jpg,AnnualCrop,AnnualCrop,0.99973756,True
eurosat/2750/AnnualCrop/AnnualCrop_2048.jpg,AnnualCrop,AnnualCrop,0.9998282,True
eurosat/2750/AnnualCrop/AnnualCrop_2049.jpg,AnnualCrop,AnnualCrop,0.99641526,True
eurosat/2750/AnnualCrop/AnnualCrop_2053.jpg,AnnualCrop,AnnualCrop,0.9999926,True
eurosat/2750/AnnualCrop/AnnualCrop_2060.jpg,AnnualCrop,AnnualCrop,0.99998116,True
eurosat/2750/AnnualCrop/AnnualCrop_2064.jpg,AnnualCrop,AnnualCrop,0.9999989,True
eurosat/2750/AnnualCrop/AnnualCrop_2076.jpg,AnnualCrop,AnnualCrop,0.99974626,True
eurosat/2750/AnnualCrop/AnnualCrop_2083.jpg,AnnualCrop,AnnualCrop,0.9999927,True
eurosat/2750/AnnualCrop/AnnualCrop_2087.jpg,AnnualCrop,AnnualCrop,0.99890435,True
eurosat/2750/AnnualCrop/AnnualCrop_2091.jpg,AnnualCrop,AnnualCrop,0.99999535,True
eurosat/2750/AnnualCrop/AnnualCrop_2095.jpg,AnnualCrop,AnnualCrop,0.999038,True
eurosat/2750/AnnualCrop/AnnualCrop_2096.jpg,AnnualCrop,AnnualCrop,0.9999951,True
eurosat/2750/AnnualCrop/AnnualCrop_2112.jpg,AnnualCrop,AnnualCrop,0.9273212,True
eurosat/2750/AnnualCrop/AnnualCrop_2114.jpg,AnnualCrop,AnnualCrop,0.99997807,True
eurosat/2750/AnnualCrop/AnnualCrop_2127.jpg,AnnualCrop,AnnualCrop,0.9999924,True
eurosat/2750/AnnualCrop/AnnualCrop_213.jpg,AnnualCrop,AnnualCrop,0.99999356,True
eurosat/2750/AnnualCrop/AnnualCrop_2134.jpg,AnnualCrop,AnnualCrop,0.99998546,True
eurosat/2750/AnnualCrop/AnnualCrop_2150.jpg,AnnualCrop,AnnualCrop,0.92031866,True
eurosat/2750/AnnualCrop/AnnualCrop_2160.jpg,AnnualCrop,AnnualCrop,0.9999949,True
eurosat/2750/AnnualCrop/AnnualCrop_2166.jpg,AnnualCrop,AnnualCrop,0.9999906,True
eurosat/2750/AnnualCrop/AnnualCrop_2173.jpg,AnnualCrop,AnnualCrop,0.99993646,True
eurosat/2750/AnnualCrop/AnnualCrop_218.jpg,AnnualCrop,AnnualCrop,0.9990312,True
eurosat/2750/AnnualCrop/AnnualCrop_2186.jpg,AnnualCrop,AnnualCrop,0.9999988,True
eurosat/2750/AnnualCrop/AnnualCrop_2193.jpg,AnnualCrop,AnnualCrop,0.99961424,True
eurosat/2750/AnnualCrop/AnnualCrop_2195.jpg,AnnualCrop,AnnualCrop,0.99996865,True
eurosat/2750/AnnualCrop/AnnualCrop_2197.jpg,AnnualCrop,AnnualCrop,0.9999201,True
eurosat/2750/AnnualCrop/AnnualCrop_2206.jpg,AnnualCrop,AnnualCrop,0.99981993,True
eurosat/2750/AnnualCrop/AnnualCrop_221.jpg,AnnualCrop,AnnualCrop,0.9999757,True
eurosat/2750/AnnualCrop/AnnualCrop_2211.jpg,AnnualCrop,AnnualCrop,0.9999168,True
eurosat/2750/AnnualCrop/AnnualCrop_2216.jpg,AnnualCrop,AnnualCrop,0.9997254,True
eurosat/2750/AnnualCrop/AnnualCrop_2220.jpg,AnnualCrop,AnnualCrop,0.9999989,True
eurosat/2750/AnnualCrop/AnnualCrop_2227.jpg,AnnualCrop,AnnualCrop,0.99952066,True
eurosat/2750/AnnualCrop/AnnualCrop_2229.jpg,AnnualCrop,AnnualCrop,0.99994075,True
eurosat/2750/AnnualCrop/AnnualCrop_2230.jpg,AnnualCrop,PermanentCrop,0.8586304,False
eurosat/2750/AnnualCrop/AnnualCrop_2232.jpg,AnnualCrop,AnnualCrop,0.99996185,True
eurosat/2750/AnnualCrop/AnnualCrop_2233.jpg,AnnualCrop,AnnualCrop,0.9452011,True
eurosat/2750/AnnualCrop/AnnualCrop_2244.jpg,AnnualCrop,AnnualCrop,0.9999882,True
eurosat/2750/AnnualCrop/AnnualCrop_2259.jpg,AnnualCrop,AnnualCrop,0.9999875,True
eurosat/2750/AnnualCrop/AnnualCrop_2267.jpg,AnnualCrop,AnnualCrop,0.99982846,True
eurosat/2750/AnnualCrop/AnnualCrop_2272.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_2289.jpg,AnnualCrop,AnnualCrop,0.99999595,True
eurosat/2750/AnnualCrop/AnnualCrop_229.jpg,AnnualCrop,AnnualCrop,0.9999949,True
eurosat/2750/AnnualCrop/AnnualCrop_2293.jpg,AnnualCrop,AnnualCrop,0.99999774,True
eurosat/2750/AnnualCrop/AnnualCrop_2294.jpg,AnnualCrop,AnnualCrop,0.9994973,True
eurosat/2750/AnnualCrop/AnnualCrop_2310.jpg,AnnualCrop,AnnualCrop,0.9999739,True
eurosat/2750/AnnualCrop/AnnualCrop_2320.jpg,AnnualCrop,AnnualCrop,0.99999595,True
eurosat/2750/AnnualCrop/AnnualCrop_2321.jpg,AnnualCrop,AnnualCrop,0.9999987,True
eurosat/2750/AnnualCrop/AnnualCrop_2334.jpg,AnnualCrop,AnnualCrop,0.99999547,True
eurosat/2750/AnnualCrop/AnnualCrop_2339.jpg,AnnualCrop,AnnualCrop,0.99999535,True
eurosat/2750/AnnualCrop/AnnualCrop_2341.jpg,AnnualCrop,AnnualCrop,0.99999774,True
eurosat/2750/AnnualCrop/AnnualCrop_2345.jpg,AnnualCrop,AnnualCrop,0.9999876,True
eurosat/2750/AnnualCrop/AnnualCrop_2349.jpg,AnnualCrop,AnnualCrop,0.99999845,True
eurosat/2750/AnnualCrop/AnnualCrop_2352.jpg,AnnualCrop,AnnualCrop,0.9994661,True
eurosat/2750/AnnualCrop/AnnualCrop_2363.jpg,AnnualCrop,AnnualCrop,0.9994506,True
eurosat/2750/AnnualCrop/AnnualCrop_2366.jpg,AnnualCrop,AnnualCrop,0.9999882,True
eurosat/2750/AnnualCrop/AnnualCrop_2372.jpg,AnnualCrop,AnnualCrop,0.9999778,True
eurosat/2750/AnnualCrop/AnnualCrop_2374.jpg,AnnualCrop,AnnualCrop,0.99999547,True
eurosat/2750/AnnualCrop/AnnualCrop_2377.jpg,AnnualCrop,AnnualCrop,0.9413226,True
eurosat/2750/AnnualCrop/AnnualCrop_238.jpg,AnnualCrop,PermanentCrop,0.47745502,False
eurosat/2750/AnnualCrop/AnnualCrop_2385.jpg,AnnualCrop,AnnualCrop,0.998938,True
eurosat/2750/AnnualCrop/AnnualCrop_2386.jpg,AnnualCrop,AnnualCrop,0.999997,True
eurosat/2750/AnnualCrop/AnnualCrop_2387.jpg,AnnualCrop,AnnualCrop,0.99997175,True
eurosat/2750/AnnualCrop/AnnualCrop_2392.jpg,AnnualCrop,AnnualCrop,0.999736,True
eurosat/2750/AnnualCrop/AnnualCrop_2411.jpg,AnnualCrop,AnnualCrop,0.9999981,True
eurosat/2750/AnnualCrop/AnnualCrop_2414.jpg,AnnualCrop,AnnualCrop,0.99999344,True
eurosat/2750/AnnualCrop/AnnualCrop_2415.jpg,AnnualCrop,AnnualCrop,0.99943906,True
eurosat/2750/AnnualCrop/AnnualCrop_2421.jpg,AnnualCrop,AnnualCrop,0.9937855,True
eurosat/2750/AnnualCrop/AnnualCrop_2441.jpg,AnnualCrop,AnnualCrop,0.99995637,True
eurosat/2750/AnnualCrop/AnnualCrop_2443.jpg,AnnualCrop,AnnualCrop,0.99716187,True
eurosat/2750/AnnualCrop/AnnualCrop_2454.jpg,AnnualCrop,AnnualCrop,0.9927248,True
eurosat/2750/AnnualCrop/AnnualCrop_2465.jpg,AnnualCrop,AnnualCrop,0.99991083,True
eurosat/2750/AnnualCrop/AnnualCrop_2466.jpg,AnnualCrop,AnnualCrop,0.99998486,True
eurosat/2750/AnnualCrop/AnnualCrop_2467.jpg,AnnualCrop,AnnualCrop,0.98093766,True
eurosat/2750/AnnualCrop/AnnualCrop_247.jpg,AnnualCrop,AnnualCrop,0.9999298,True
eurosat/2750/AnnualCrop/AnnualCrop_2471.jpg,AnnualCrop,AnnualCrop,0.99998176,True
eurosat/2750/AnnualCrop/AnnualCrop_2478.jpg,AnnualCrop,AnnualCrop,0.99998367,True
eurosat/2750/AnnualCrop/AnnualCrop_2480.jpg,AnnualCrop,AnnualCrop,0.9999871,True
eurosat/2750/AnnualCrop/AnnualCrop_2488.jpg,AnnualCrop,AnnualCrop,0.9997521,True
eurosat/2750/AnnualCrop/AnnualCrop_2494.jpg,AnnualCrop,AnnualCrop,0.9999441,True
eurosat/2750/AnnualCrop/AnnualCrop_2509.jpg,AnnualCrop,AnnualCrop,0.999926,True
eurosat/2750/AnnualCrop/AnnualCrop_251.jpg,AnnualCrop,AnnualCrop,0.9999902,True
eurosat/2750/AnnualCrop/AnnualCrop_2516.jpg,AnnualCrop,AnnualCrop,0.9999913,True
eurosat/2750/AnnualCrop/AnnualCrop_2517.jpg,AnnualCrop,AnnualCrop,0.9999243,True
eurosat/2750/AnnualCrop/AnnualCrop_2522.jpg,AnnualCrop,AnnualCrop,0.99988985,True
eurosat/2750/AnnualCrop/AnnualCrop_2524.jpg,AnnualCrop,AnnualCrop,0.99999285,True
eurosat/2750/AnnualCrop/AnnualCrop_2525.jpg,AnnualCrop,AnnualCrop,0.99998677,True
eurosat/2750/AnnualCrop/AnnualCrop_2527.jpg,AnnualCrop,AnnualCrop,0.99994326,True
eurosat/2750/AnnualCrop/AnnualCrop_2533.jpg,AnnualCrop,AnnualCrop,0.99987996,True
eurosat/2750/AnnualCrop/AnnualCrop_2535.jpg,AnnualCrop,AnnualCrop,0.9999721,True
eurosat/2750/AnnualCrop/AnnualCrop_2549.jpg,AnnualCrop,AnnualCrop,0.9999814,True
eurosat/2750/AnnualCrop/AnnualCrop_256.jpg,AnnualCrop,AnnualCrop,0.9999466,True
eurosat/2750/AnnualCrop/AnnualCrop_2575.jpg,AnnualCrop,AnnualCrop,0.99999297,True
eurosat/2750/AnnualCrop/AnnualCrop_2577.jpg,AnnualCrop,AnnualCrop,0.9999925,True
eurosat/2750/AnnualCrop/AnnualCrop_2579.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_2581.jpg,AnnualCrop,AnnualCrop,0.8902072,True
eurosat/2750/AnnualCrop/AnnualCrop_2582.jpg,AnnualCrop,AnnualCrop,0.9661373,True
eurosat/2750/AnnualCrop/AnnualCrop_2584.jpg,AnnualCrop,AnnualCrop,0.9999987,True
eurosat/2750/AnnualCrop/AnnualCrop_2590.jpg,AnnualCrop,AnnualCrop,0.9995301,True
eurosat/2750/AnnualCrop/AnnualCrop_2602.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_2607.jpg,AnnualCrop,AnnualCrop,0.999311,True
eurosat/2750/AnnualCrop/AnnualCrop_2618.jpg,AnnualCrop,AnnualCrop,0.9998896,True
eurosat/2750/AnnualCrop/AnnualCrop_2633.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2638.jpg,AnnualCrop,AnnualCrop,0.9999864,True
eurosat/2750/AnnualCrop/AnnualCrop_264.jpg,AnnualCrop,AnnualCrop,0.99999726,True
eurosat/2750/AnnualCrop/AnnualCrop_2643.jpg,AnnualCrop,AnnualCrop,1.0,True
eurosat/2750/AnnualCrop/AnnualCrop_2644.jpg,AnnualCrop,AnnualCrop,0.99999774,True
eurosat/2750/AnnualCrop/AnnualCrop_2651.jpg,AnnualCrop,AnnualCrop,0.9997812,True
eurosat/2750/AnnualCrop/AnnualCrop_2656.jpg,AnnualCrop,AnnualCrop,0.996977,True
eurosat/2750/AnnualCrop/AnnualCrop_2665.jpg,AnnualCrop,AnnualCrop,0.9999937,True
eurosat/2750/AnnualCrop/AnnualCrop_2667.jpg,AnnualCrop,AnnualCrop,0.9999715,True
eurosat/2750/AnnualCrop/AnnualCrop_2669.jpg,AnnualCrop,AnnualCrop,0.99998283,True
eurosat/2750/AnnualCrop/AnnualCrop_267.jpg,AnnualCrop,AnnualCrop,0.999998,True
eurosat/2750/AnnualCrop/AnnualCrop_2692.jpg,AnnualCrop,AnnualCrop,0.9872393,True
eurosat/2750/AnnualCrop/AnnualCrop_2695.jpg,AnnualCrop,AnnualCrop,0.99999595,True
eurosat/2750/AnnualCrop/AnnualCrop_2711.jpg,AnnualCrop,AnnualCrop,0.99995995,True
eurosat/2750/AnnualCrop/AnnualCrop_2714.jpg,AnnualCrop,AnnualCrop,0.9999951,True
eurosat/2750/AnnualCrop/AnnualCrop_2716.jpg,AnnualCrop,AnnualCrop,0.99964,True
eurosat/2750/AnnualCrop/AnnualCrop_2726.jpg,AnnualCrop,AnnualCrop,0.9999751,True
eurosat/2750/AnnualCrop/AnnualCrop_273.jpg,AnnualCrop,AnnualCrop,0.9999906,True
eurosat/2750/AnnualCrop/AnnualCrop_2736.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2737.jpg,AnnualCrop,AnnualCrop,0.9972875,True
eurosat/2750/AnnualCrop/AnnualCrop_2747.jpg,AnnualCrop,AnnualCrop,0.99987006,True
eurosat/2750/AnnualCrop/AnnualCrop_2748.jpg,AnnualCrop,AnnualCrop,0.9998481,True
eurosat/2750/AnnualCrop/AnnualCrop_2749.jpg,AnnualCrop,AnnualCrop,0.99205786,True
eurosat/2750/AnnualCrop/AnnualCrop_2750.jpg,AnnualCrop,AnnualCrop,0.98500824,True
eurosat/2750/AnnualCrop/AnnualCrop_2761.jpg,AnnualCrop,AnnualCrop,0.9995079,True
eurosat/2750/AnnualCrop/AnnualCrop_2770.jpg,AnnualCrop,AnnualCrop,0.99997795,True
eurosat/2750/AnnualCrop/AnnualCrop_2787.jpg,AnnualCrop,AnnualCrop,0.99668926,True
eurosat/2750/AnnualCrop/AnnualCrop_2804.jpg,AnnualCrop,AnnualCrop,0.99963534,True
eurosat/2750/AnnualCrop/AnnualCrop_2818.jpg,AnnualCrop,AnnualCrop,0.99999285,True
eurosat/2750/AnnualCrop/AnnualCrop_2836.jpg,AnnualCrop,AnnualCrop,0.9997993,True
eurosat/2750/AnnualCrop/AnnualCrop_2842.jpg,AnnualCrop,AnnualCrop,0.99998045,True
eurosat/2750/AnnualCrop/AnnualCrop_2849.jpg,AnnualCrop,AnnualCrop,0.9986499,True
eurosat/2750/AnnualCrop/AnnualCrop_285.jpg,AnnualCrop,AnnualCrop,0.99998057,True
eurosat/2750/AnnualCrop/AnnualCrop_2853.jpg,AnnualCrop,AnnualCrop,0.9999919,True
eurosat/2750/AnnualCrop/AnnualCrop_2855.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2858.jpg,AnnualCrop,AnnualCrop,0.9987864,True
eurosat/2750/AnnualCrop/AnnualCrop_2860.jpg,AnnualCrop,AnnualCrop,0.99887544,True
eurosat/2750/AnnualCrop/AnnualCrop_2864.jpg,AnnualCrop,AnnualCrop,0.9999969,True
eurosat/2750/AnnualCrop/AnnualCrop_2866.jpg,AnnualCrop,AnnualCrop,0.9999633,True
eurosat/2750/AnnualCrop/AnnualCrop_2872.jpg,AnnualCrop,AnnualCrop,0.99997103,True
eurosat/2750/AnnualCrop/AnnualCrop_2879.jpg,AnnualCrop,AnnualCrop,0.9941094,True
eurosat/2750/AnnualCrop/AnnualCrop_2884.jpg,AnnualCrop,AnnualCrop,0.99999213,True
eurosat/2750/AnnualCrop/AnnualCrop_289.jpg,AnnualCrop,AnnualCrop,0.9981218,True
eurosat/2750/AnnualCrop/AnnualCrop_2894.jpg,AnnualCrop,AnnualCrop,0.9996512,True
eurosat/2750/AnnualCrop/AnnualCrop_2911.jpg,AnnualCrop,AnnualCrop,0.97449005,True
eurosat/2750/AnnualCrop/AnnualCrop_2920.jpg,AnnualCrop,AnnualCrop,0.9999926,True
eurosat/2750/AnnualCrop/AnnualCrop_2922.jpg,AnnualCrop,AnnualCrop,0.9999589,True
eurosat/2750/AnnualCrop/AnnualCrop_2924.jpg,AnnualCrop,AnnualCrop,0.9999974,True
eurosat/2750/AnnualCrop/AnnualCrop_2927.jpg,AnnualCrop,AnnualCrop,0.9993155,True
eurosat/2750/AnnualCrop/AnnualCrop_2928.jpg,AnnualCrop,AnnualCrop,0.99999595,True
eurosat/2750/AnnualCrop/AnnualCrop_293.jpg,AnnualCrop,AnnualCrop,0.9999924,True
eurosat/2750/AnnualCrop/AnnualCrop_2930.jpg,AnnualCrop,AnnualCrop,0.9999752,True
eurosat/2750/AnnualCrop/AnnualCrop_2936.jpg,AnnualCrop,AnnualCrop,0.99999464,True
eurosat/2750/AnnualCrop/AnnualCrop_2953.jpg,AnnualCrop,Pasture,0.74299103,False
eurosat/2750/AnnualCrop/AnnualCrop_2963.jpg,AnnualCrop,AnnualCrop,0.9999516,True
eurosat/2750/AnnualCrop/AnnualCrop_2973.jpg,AnnualCrop,AnnualCrop,0.99990034,True
eurosat/2750/AnnualCrop/AnnualCrop_2977.jpg,AnnualCrop,AnnualCrop,0.9999844,True
eurosat/2750/AnnualCrop/AnnualCrop_2978.jpg,AnnualCrop,AnnualCrop,0.9999949,True
eurosat/2750/AnnualCrop/AnnualCrop_2979.jpg,AnnualCrop,AnnualCrop,0.9999988,True
eurosat/2750/AnnualCrop/AnnualCrop_2980.jpg,AnnualCrop,AnnualCrop,0.9999988,True
eurosat/2750/AnnualCrop/AnnualCrop_2984.jpg,AnnualCrop,AnnualCrop,0.9999733,True
eurosat/2750/AnnualCrop/AnnualCrop_2998.jpg,AnnualCrop,AnnualCrop,0.74375683,True
eurosat/2750/AnnualCrop/AnnualCrop_306.jpg,AnnualCrop,AnnualCrop,0.9999312,True
eurosat/2750/AnnualCrop/AnnualCrop_31.jpg,AnnualCrop,AnnualCrop,0.99729306,True
eurosat/2750/AnnualCrop/AnnualCrop_324.jpg,AnnualCrop,AnnualCrop,0.99968004,True
eurosat/2750/AnnualCrop/AnnualCrop_337.jpg,AnnualCrop,AnnualCrop,0.9999938,True
eurosat/2750/AnnualCrop/AnnualCrop_339.jpg,AnnualCrop,AnnualCrop,0.9982437,True
eurosat/2750/AnnualCrop/AnnualCrop_37.jpg,AnnualCrop,AnnualCrop,0.99539196,True
eurosat/2750/AnnualCrop/AnnualCrop_373.jpg,AnnualCrop,AnnualCrop,0.97230464,True
eurosat/2750/AnnualCrop/AnnualCrop_379.jpg,AnnualCrop,AnnualCrop,0.99995434,True
eurosat/2750/AnnualCrop/AnnualCrop_384.jpg,AnnualCrop,AnnualCrop,0.9999988,True
eurosat/2750/AnnualCrop/AnnualCrop_389.jpg,AnnualCrop,AnnualCrop,0.99999046,True
eurosat/2750/AnnualCrop/AnnualCrop_393.jpg,AnnualCrop,AnnualCrop,0.9999875,True
eurosat/2750/AnnualCrop/AnnualCrop_397.jpg,AnnualCrop,AnnualCrop,0.9976417,True
eurosat/2750/AnnualCrop/AnnualCrop_407.jpg,AnnualCrop,AnnualCrop,0.99361885,True
eurosat/2750/AnnualCrop/AnnualCrop_415.jpg,AnnualCrop,AnnualCrop,0.9999951,True
eurosat/2750/AnnualCrop/AnnualCrop_423.jpg,AnnualCrop,AnnualCrop,0.99990773,True
eurosat/2750/AnnualCrop/AnnualCrop_43.jpg,AnnualCrop,AnnualCrop,0.99997854,True
eurosat/2750/AnnualCrop/AnnualCrop_44.jpg,AnnualCrop,AnnualCrop,0.99998164,True
eurosat/2750/AnnualCrop/AnnualCrop_446.jpg,AnnualCrop,AnnualCrop,0.9999697,True
eurosat/2750/AnnualCrop/AnnualCrop_448.jpg,AnnualCrop,AnnualCrop,0.9999989,True
eurosat/2750/AnnualCrop/AnnualCrop_457.jpg,AnnualCrop,AnnualCrop,0.9999933,True
eurosat/2750/AnnualCrop/AnnualCrop_463.jpg,AnnualCrop,AnnualCrop,0.99999404,True
eurosat/2750/AnnualCrop/AnnualCrop_480.jpg,AnnualCrop,AnnualCrop,0.99998975,True
eurosat/2750/AnnualCrop/AnnualCrop_484.jpg,AnnualCrop,AnnualCrop,0.9999758,True
eurosat/2750/AnnualCrop/AnnualCrop_490.jpg,AnnualCrop,AnnualCrop,0.999961,True
eurosat/2750/AnnualCrop/AnnualCrop_495.jpg,AnnualCrop,AnnualCrop,0.98605853,True
eurosat/2750/AnnualCrop/AnnualCrop_499.jpg,AnnualCrop,AnnualCrop,0.9996306,True
eurosat/2750/AnnualCrop/AnnualCrop_503.jpg,AnnualCrop,AnnualCrop,0.99998975,True
eurosat/2750/AnnualCrop/AnnualCrop_514.jpg,AnnualCrop,AnnualCrop,0.999998,True
eurosat/2750/AnnualCrop/AnnualCrop_525.jpg,AnnualCrop,AnnualCrop,0.99999714,True
eurosat/2750/AnnualCrop/AnnualCrop_53.jpg,AnnualCrop,AnnualCrop,0.99998355,True
eurosat/2750/AnnualCrop/AnnualCrop_534.jpg,AnnualCrop,AnnualCrop,0.99999404,True
eurosat/2750/AnnualCrop/AnnualCrop_537.jpg,AnnualCrop,AnnualCrop,0.99986863,True
eurosat/2750/AnnualCrop/AnnualCrop_538.jpg,AnnualCrop,AnnualCrop,0.99994826,True
eurosat/2750/AnnualCrop/AnnualCrop_540.jpg,AnnualCrop,AnnualCrop,0.99961495,True
eurosat/2750/AnnualCrop/AnnualCrop_56.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_560.jpg,AnnualCrop,AnnualCrop,0.9989146,True
eurosat/2750/AnnualCrop/AnnualCrop_565.jpg,AnnualCrop,AnnualCrop,0.99998474,True
eurosat/2750/AnnualCrop/AnnualCrop_568.jpg,AnnualCrop,AnnualCrop,0.99994874,True
eurosat/2750/AnnualCrop/AnnualCrop_581.jpg,AnnualCrop,AnnualCrop,0.9999937,True
eurosat/2750/AnnualCrop/AnnualCrop_589.jpg,AnnualCrop,AnnualCrop,0.9968828,True
eurosat/2750/AnnualCrop/AnnualCrop_592.jpg,AnnualCrop,Pasture,0.5684888,False
eurosat/2750/AnnualCrop/AnnualCrop_594.jpg,AnnualCrop,AnnualCrop,0.99991083,True
eurosat/2750/AnnualCrop/AnnualCrop_6.jpg,AnnualCrop,AnnualCrop,0.9999583,True
eurosat/2750/AnnualCrop/AnnualCrop_60.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_600.jpg,AnnualCrop,AnnualCrop,0.9999926,True
eurosat/2750/AnnualCrop/AnnualCrop_607.jpg,AnnualCrop,AnnualCrop,0.9999491,True
eurosat/2750/AnnualCrop/AnnualCrop_61.jpg,AnnualCrop,AnnualCrop,0.9997956,True
eurosat/2750/AnnualCrop/AnnualCrop_613.jpg,AnnualCrop,AnnualCrop,0.9998779,True
eurosat/2750/AnnualCrop/AnnualCrop_615.jpg,AnnualCrop,AnnualCrop,0.9805381,True
eurosat/2750/AnnualCrop/AnnualCrop_624.jpg,AnnualCrop,AnnualCrop,0.99999905,True
eurosat/2750/AnnualCrop/AnnualCrop_625.jpg,AnnualCrop,AnnualCrop,0.99999905,True
eurosat/2750/AnnualCrop/AnnualCrop_645.jpg,AnnualCrop,AnnualCrop,0.99994123,True
eurosat/2750/AnnualCrop/AnnualCrop_647.jpg,AnnualCrop,AnnualCrop,0.9998903,True
eurosat/2750/AnnualCrop/AnnualCrop_650.jpg,AnnualCrop,AnnualCrop,0.9999263,True
eurosat/2750/AnnualCrop/AnnualCrop_651.jpg,AnnualCrop,AnnualCrop,0.9999939,True
eurosat/2750/AnnualCrop/AnnualCrop_664.jpg,AnnualCrop,AnnualCrop,0.9999852,True
eurosat/2750/AnnualCrop/AnnualCrop_670.jpg,AnnualCrop,AnnualCrop,0.9999969,True
eurosat/2750/AnnualCrop/AnnualCrop_693.jpg,AnnualCrop,AnnualCrop,0.9717334,True
eurosat/2750/AnnualCrop/AnnualCrop_698.jpg,AnnualCrop,AnnualCrop,0.99956137,True
eurosat/2750/AnnualCrop/AnnualCrop_705.jpg,AnnualCrop,AnnualCrop,0.999711,True
eurosat/2750/AnnualCrop/AnnualCrop_706.jpg,AnnualCrop,AnnualCrop,0.9999732,True
eurosat/2750/AnnualCrop/AnnualCrop_707.jpg,AnnualCrop,AnnualCrop,0.99999046,True
eurosat/2750/AnnualCrop/AnnualCrop_72.jpg,AnnualCrop,AnnualCrop,0.99542516,True
eurosat/2750/AnnualCrop/AnnualCrop_722.jpg,AnnualCrop,AnnualCrop,0.9900198,True
eurosat/2750/AnnualCrop/AnnualCrop_724.jpg,AnnualCrop,AnnualCrop,0.9992119,True
eurosat/2750/AnnualCrop/AnnualCrop_732.jpg,AnnualCrop,Pasture,0.9696951,False
eurosat/2750/AnnualCrop/AnnualCrop_735.jpg,AnnualCrop,AnnualCrop,0.9990095,True
eurosat/2750/AnnualCrop/AnnualCrop_740.jpg,AnnualCrop,AnnualCrop,0.9999136,True
eurosat/2750/AnnualCrop/AnnualCrop_760.jpg,AnnualCrop,AnnualCrop,0.9983169,True
eurosat/2750/AnnualCrop/AnnualCrop_761.jpg,AnnualCrop,AnnualCrop,0.99998724,True
eurosat/2750/AnnualCrop/AnnualCrop_764.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_766.jpg,AnnualCrop,AnnualCrop,0.9999715,True
eurosat/2750/AnnualCrop/AnnualCrop_775.jpg,AnnualCrop,AnnualCrop,0.9999819,True
eurosat/2750/AnnualCrop/AnnualCrop_79.jpg,AnnualCrop,AnnualCrop,0.9999666,True
eurosat/2750/AnnualCrop/AnnualCrop_8.jpg,AnnualCrop,AnnualCrop,0.9999974,True
eurosat/2750/AnnualCrop/AnnualCrop_800.jpg,AnnualCrop,AnnualCrop,0.9999713,True
eurosat/2750/AnnualCrop/AnnualCrop_802.jpg,AnnualCrop,AnnualCrop,0.9999616,True
eurosat/2750/AnnualCrop/AnnualCrop_804.jpg,AnnualCrop,AnnualCrop,0.9999722,True
eurosat/2750/AnnualCrop/AnnualCrop_81.jpg,AnnualCrop,AnnualCrop,0.999408,True
eurosat/2750/AnnualCrop/AnnualCrop_815.jpg,AnnualCrop,AnnualCrop,0.9979455,True
eurosat/2750/AnnualCrop/AnnualCrop_823.jpg,AnnualCrop,AnnualCrop,0.9998714,True
eurosat/2750/AnnualCrop/AnnualCrop_831.jpg,AnnualCrop,AnnualCrop,0.9996716,True
eurosat/2750/AnnualCrop/AnnualCrop_843.jpg,AnnualCrop,AnnualCrop,0.9999722,True
eurosat/2750/AnnualCrop/AnnualCrop_844.jpg,AnnualCrop,AnnualCrop,0.99897206,True
eurosat/2750/AnnualCrop/AnnualCrop_845.jpg,AnnualCrop,AnnualCrop,0.99995446,True
eurosat/2750/AnnualCrop/AnnualCrop_857.jpg,AnnualCrop,AnnualCrop,0.9999622,True
eurosat/2750/AnnualCrop/AnnualCrop_859.jpg,AnnualCrop,AnnualCrop,0.9999988,True
eurosat/2750/AnnualCrop/AnnualCrop_87.jpg,AnnualCrop,AnnualCrop,0.9999988,True
eurosat/2750/AnnualCrop/AnnualCrop_879.jpg,AnnualCrop,AnnualCrop,0.99997807,True
eurosat/2750/AnnualCrop/AnnualCrop_886.jpg,AnnualCrop,AnnualCrop,0.98686594,True
eurosat/2750/AnnualCrop/AnnualCrop_888.jpg,AnnualCrop,AnnualCrop,0.9998474,True
eurosat/2750/AnnualCrop/AnnualCrop_893.jpg,AnnualCrop,AnnualCrop,0.9999958,True
eurosat/2750/AnnualCrop/AnnualCrop_907.jpg,AnnualCrop,AnnualCrop,0.9998394,True
eurosat/2750/AnnualCrop/AnnualCrop_912.jpg,AnnualCrop,AnnualCrop,0.99995875,True
eurosat/2750/AnnualCrop/AnnualCrop_922.jpg,AnnualCrop,AnnualCrop,0.9999958,True
eurosat/2750/AnnualCrop/AnnualCrop_926.jpg,AnnualCrop,AnnualCrop,0.99997795,True
eurosat/2750/AnnualCrop/AnnualCrop_927.jpg,AnnualCrop,AnnualCrop,0.99784636,True
eurosat/2750/AnnualCrop/AnnualCrop_930.jpg,AnnualCrop,AnnualCrop,0.9921584,True
eurosat/2750/AnnualCrop/AnnualCrop_937.jpg,AnnualCrop,AnnualCrop,0.9999726,True
eurosat/2750/AnnualCrop/AnnualCrop_939.jpg,AnnualCrop,AnnualCrop,0.9999988,True
eurosat/2750/AnnualCrop/AnnualCrop_944.jpg,AnnualCrop,AnnualCrop,0.99995327,True
eurosat/2750/AnnualCrop/AnnualCrop_947.jpg,AnnualCrop,AnnualCrop,0.99989533,True
eurosat/2750/AnnualCrop/AnnualCrop_958.jpg,AnnualCrop,AnnualCrop,0.9999938,True
eurosat/2750/AnnualCrop/AnnualCrop_959.jpg,AnnualCrop,AnnualCrop,0.99997187,True
eurosat/2750/AnnualCrop/AnnualCrop_965.jpg,AnnualCrop,AnnualCrop,0.9839881,True
eurosat/2750/AnnualCrop/AnnualCrop_981.jpg,AnnualCrop,AnnualCrop,0.99998856,True
eurosat/2750/AnnualCrop/AnnualCrop_982.jpg,AnnualCrop,AnnualCrop,0.634259,True
eurosat/2750/AnnualCrop/AnnualCrop_985.jpg,AnnualCrop,AnnualCrop,0.99999833,True
eurosat/2750/Forest/Forest_1.jpg,Forest,Forest,0.9999676,True
eurosat/2750/Forest/Forest_1003.jpg,Forest,Forest,0.9999813,True
eurosat/2750/Forest/Forest_1004.jpg,Forest,Forest,0.9999927,True
eurosat/2750/Forest/Forest_1017.jpg,Forest,Forest,0.99999666,True
eurosat/2750/Forest/Forest_1020.jpg,Forest,Forest,0.9998841,True
eurosat/2750/Forest/Forest_1034.jpg,Forest,Forest,0.99997246,True
eurosat/2750/Forest/Forest_1041.jpg,Forest,Forest,0.9999633,True
eurosat/2750/Forest/Forest_1045.jpg,Forest,Forest,0.9997886,True
eurosat/2750/Forest/Forest_1067.jpg,Forest,Forest,0.99995935,True
eurosat/2750/Forest/Forest_1099.jpg,Forest,Forest,0.9999839,True
eurosat/2750/Forest/Forest_11.jpg,Forest,Forest,0.99999,True
eurosat/2750/Forest/Forest_1103.jpg,Forest,Forest,0.99687374,True
eurosat/2750/Forest/Forest_1104.jpg,Forest,Forest,0.9999937,True
eurosat/2750/Forest/Forest_1109.jpg,Forest,Forest,0.99981123,True
eurosat/2750/Forest/Forest_1110.jpg,Forest,Forest,0.9999448,True
eurosat/2750/Forest/Forest_1125.jpg,Forest,Forest,0.9999975,True
eurosat/2750/Forest/Forest_1143.jpg,Forest,Forest,0.9999945,True
eurosat/2750/Forest/Forest_1154.jpg,Forest,Forest,0.9996418,True
eurosat/2750/Forest/Forest_1159.jpg,Forest,Forest,0.999987,True
eurosat/2750/Forest/Forest_1162.jpg,Forest,Forest,0.99999547,True
eurosat/2750/Forest/Forest_1172.jpg,Forest,Forest,0.9999734,True
eurosat/2750/Forest/Forest_1176.jpg,Forest,Forest,0.99992645,True
eurosat/2750/Forest/Forest_118.jpg,Forest,Forest,0.99995375,True
eurosat/2750/Forest/Forest_1189.jpg,Forest,Forest,0.99998844,True
eurosat/2750/Forest/Forest_119.jpg,Forest,Forest,0.99997544,True
eurosat/2750/Forest/Forest_1192.jpg,Forest,Forest,0.9997811,True
eurosat/2750/Forest/Forest_1197.jpg,Forest,Forest,0.9999962,True
eurosat/2750/Forest/Forest_1199.jpg,Forest,Forest,0.99999475,True
eurosat/2750/Forest/Forest_1201.jpg,Forest,Forest,0.9999094,True
eurosat/2750/Forest/Forest_1207.jpg,Forest,Forest,0.99997246,True
eurosat/2750/Forest/Forest_1218.jpg,Forest,Forest,0.99998724,True
eurosat/2750/Forest/Forest_1229.jpg,Forest,Forest,0.9980665,True
eurosat/2750/Forest/Forest_1233.jpg,Forest,Forest,0.9999356,True
eurosat/2750/Forest/Forest_1239.jpg,Forest,Forest,0.9999913,True
eurosat/2750/Forest/Forest_1240.jpg,Forest,Forest,0.99996746,True
eurosat/2750/Forest/Forest_1252.jpg,Forest,Forest,0.99999547,True
eurosat/2750/Forest/Forest_1259.jpg,Forest,Forest,0.99998856,True
eurosat/2750/Forest/Forest_1277.jpg,Forest,Forest,0.99992895,True
eurosat/2750/Forest/Forest_1294.jpg,Forest,Forest,0.9998573,True
eurosat/2750/Forest/Forest_1304.jpg,Forest,Forest,0.99998605,True
eurosat/2750/Forest/Forest_1306.jpg,Forest,Forest,0.9998331,True
eurosat/2750/Forest/Forest_132.jpg,Forest,Forest,0.9977931,True
eurosat/2750/Forest/Forest_1321.jpg,Forest,Forest,0.99993706,True
eurosat/2750/Forest/Forest_1326.jpg,Forest,Forest,0.9995603,True
eurosat/2750/Forest/Forest_1355.jpg,Forest,Forest,0.99998057,True
eurosat/2750/Forest/Forest_1356.jpg,Forest,Forest,0.999951,True
eurosat/2750/Forest/Forest_1363.jpg,Forest,Forest,0.9999975,True
eurosat/2750/Forest/Forest_1376.jpg,Forest,Forest,0.9999856,True
eurosat/2750/Forest/Forest_138.jpg,Forest,Forest,0.99996674,True
eurosat/2750/Forest/Forest_1383.jpg,Forest,Forest,0.99986935,True
eurosat/2750/Forest/Forest_1386.jpg,Forest,Forest,0.99999225,True
eurosat/2750/Forest/Forest_1402.jpg,Forest,Forest,0.9999989,True
eurosat/2750/Forest/Forest_1409.jpg,Forest,Forest,0.9999987,True
eurosat/2750/Forest/Forest_1412.jpg,Forest,Fores
[... cut ...]


===== results/L2/predictions_val.csv =====
path,true_label,pred_label,confidence,correct
eurosat/2750/AnnualCrop/AnnualCrop_10.jpg,AnnualCrop,AnnualCrop,0.99939954,True
eurosat/2750/AnnualCrop/AnnualCrop_1000.jpg,AnnualCrop,AnnualCrop,0.9999949,True
eurosat/2750/AnnualCrop/AnnualCrop_1001.jpg,AnnualCrop,AnnualCrop,0.9999815,True
eurosat/2750/AnnualCrop/AnnualCrop_1022.jpg,AnnualCrop,AnnualCrop,0.99998176,True
eurosat/2750/AnnualCrop/AnnualCrop_1029.jpg,AnnualCrop,AnnualCrop,0.9905434,True
eurosat/2750/AnnualCrop/AnnualCrop_103.jpg,AnnualCrop,AnnualCrop,0.99960583,True
eurosat/2750/AnnualCrop/AnnualCrop_1032.jpg,AnnualCrop,AnnualCrop,0.9999186,True
eurosat/2750/AnnualCrop/AnnualCrop_1040.jpg,AnnualCrop,AnnualCrop,0.9999939,True
eurosat/2750/AnnualCrop/AnnualCrop_1043.jpg,AnnualCrop,AnnualCrop,0.9998023,True
eurosat/2750/AnnualCrop/AnnualCrop_1048.jpg,AnnualCrop,AnnualCrop,0.99999344,True
eurosat/2750/AnnualCrop/AnnualCrop_1052.jpg,AnnualCrop,AnnualCrop,0.9999738,True
eurosat/2750/AnnualCrop/AnnualCrop_1054.jpg,AnnualCrop,AnnualCrop,0.9893399,True
eurosat/2750/AnnualCrop/AnnualCrop_1066.jpg,AnnualCrop,AnnualCrop,0.99996555,True
eurosat/2750/AnnualCrop/AnnualCrop_107.jpg,AnnualCrop,AnnualCrop,0.9999924,True
eurosat/2750/AnnualCrop/AnnualCrop_1072.jpg,AnnualCrop,AnnualCrop,0.9999938,True
eurosat/2750/AnnualCrop/AnnualCrop_1079.jpg,AnnualCrop,AnnualCrop,0.98069096,True
eurosat/2750/AnnualCrop/AnnualCrop_108.jpg,AnnualCrop,AnnualCrop,0.9999826,True
eurosat/2750/AnnualCrop/AnnualCrop_1087.jpg,AnnualCrop,AnnualCrop,0.99978286,True
eurosat/2750/AnnualCrop/AnnualCrop_1098.jpg,AnnualCrop,AnnualCrop,0.999846,True
eurosat/2750/AnnualCrop/AnnualCrop_1100.jpg,AnnualCrop,AnnualCrop,0.999997,True
eurosat/2750/AnnualCrop/AnnualCrop_1102.jpg,AnnualCrop,AnnualCrop,0.99999833,True
eurosat/2750/AnnualCrop/AnnualCrop_1103.jpg,AnnualCrop,AnnualCrop,0.999928,True
eurosat/2750/AnnualCrop/AnnualCrop_1105.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_1112.jpg,AnnualCrop,AnnualCrop,0.99998283,True
eurosat/2750/AnnualCrop/AnnualCrop_1121.jpg,AnnualCrop,AnnualCrop,0.99581295,True
eurosat/2750/AnnualCrop/AnnualCrop_113.jpg,AnnualCrop,AnnualCrop,0.9996737,True
eurosat/2750/AnnualCrop/AnnualCrop_1137.jpg,AnnualCrop,AnnualCrop,0.9999962,True
eurosat/2750/AnnualCrop/AnnualCrop_1142.jpg,AnnualCrop,AnnualCrop,0.99999857,True
eurosat/2750/AnnualCrop/AnnualCrop_1147.jpg,AnnualCrop,AnnualCrop,0.9993425,True
eurosat/2750/AnnualCrop/AnnualCrop_1160.jpg,AnnualCrop,AnnualCrop,0.99942696,True
eurosat/2750/AnnualCrop/AnnualCrop_1166.jpg,AnnualCrop,AnnualCrop,0.9999777,True
eurosat/2750/AnnualCrop/AnnualCrop_1169.jpg,AnnualCrop,AnnualCrop,0.9999825,True
eurosat/2750/AnnualCrop/AnnualCrop_117.jpg,AnnualCrop,AnnualCrop,0.9998901,True
eurosat/2750/AnnualCrop/AnnualCrop_1176.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_12.jpg,AnnualCrop,AnnualCrop,0.9993261,True
eurosat/2750/AnnualCrop/AnnualCrop_120.jpg,AnnualCrop,AnnualCrop,0.99842095,True
eurosat/2750/AnnualCrop/AnnualCrop_1207.jpg,AnnualCrop,AnnualCrop,0.9999033,True
eurosat/2750/AnnualCrop/AnnualCrop_1209.jpg,AnnualCrop,AnnualCrop,0.9999943,True
eurosat/2750/AnnualCrop/AnnualCrop_121.jpg,AnnualCrop,AnnualCrop,0.99998975,True
eurosat/2750/AnnualCrop/AnnualCrop_1215.jpg,AnnualCrop,AnnualCrop,0.9999752,True
eurosat/2750/AnnualCrop/AnnualCrop_1216.jpg,AnnualCrop,AnnualCrop,0.99996185,True
eurosat/2750/AnnualCrop/AnnualCrop_1219.jpg,AnnualCrop,AnnualCrop,0.9999839,True
eurosat/2750/AnnualCrop/AnnualCrop_1221.jpg,AnnualCrop,AnnualCrop,0.99998665,True
eurosat/2750/AnnualCrop/AnnualCrop_1222.jpg,AnnualCrop,AnnualCrop,0.9997086,True
eurosat/2750/AnnualCrop/AnnualCrop_1234.jpg,AnnualCrop,AnnualCrop,0.8221412,True
eurosat/2750/AnnualCrop/AnnualCrop_1236.jpg,AnnualCrop,AnnualCrop,0.99999774,True
eurosat/2750/AnnualCrop/AnnualCrop_1239.jpg,AnnualCrop,AnnualCrop,0.994947,True
eurosat/2750/AnnualCrop/AnnualCrop_1254.jpg,AnnualCrop,AnnualCrop,0.9999676,True
eurosat/2750/AnnualCrop/AnnualCrop_127.jpg,AnnualCrop,AnnualCrop,0.9991271,True
eurosat/2750/AnnualCrop/AnnualCrop_1284.jpg,AnnualCrop,AnnualCrop,0.9129807,True
eurosat/2750/AnnualCrop/AnnualCrop_1286.jpg,AnnualCrop,AnnualCrop,0.9999913,True
eurosat/2750/AnnualCrop/AnnualCrop_130.jpg,AnnualCrop,AnnualCrop,0.9661117,True
eurosat/2750/AnnualCrop/AnnualCrop_1301.jpg,AnnualCrop,AnnualCrop,0.99999523,True
eurosat/2750/AnnualCrop/AnnualCrop_132.jpg,AnnualCrop,AnnualCrop,0.99992204,True
eurosat/2750/AnnualCrop/AnnualCrop_1326.jpg,AnnualCrop,AnnualCrop,0.9999943,True
eurosat/2750/AnnualCrop/AnnualCrop_1330.jpg,AnnualCrop,AnnualCrop,0.9997335,True
eurosat/2750/AnnualCrop/AnnualCrop_1333.jpg,AnnualCrop,AnnualCrop,0.9999391,True
eurosat/2750/AnnualCrop/AnnualCrop_1334.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_1336.jpg,AnnualCrop,AnnualCrop,0.9999852,True
eurosat/2750/AnnualCrop/AnnualCrop_134.jpg,AnnualCrop,AnnualCrop,0.9997725,True
eurosat/2750/AnnualCrop/AnnualCrop_1344.jpg,AnnualCrop,AnnualCrop,0.9999716,True
eurosat/2750/AnnualCrop/AnnualCrop_1348.jpg,AnnualCrop,AnnualCrop,0.99582505,True
eurosat/2750/AnnualCrop/AnnualCrop_1350.jpg,AnnualCrop,AnnualCrop,0.9994143,True
eurosat/2750/AnnualCrop/AnnualCrop_1356.jpg,AnnualCrop,AnnualCrop,0.9999292,True
eurosat/2750/AnnualCrop/AnnualCrop_1358.jpg,AnnualCrop,AnnualCrop,0.9997987,True
eurosat/2750/AnnualCrop/AnnualCrop_1359.jpg,AnnualCrop,AnnualCrop,0.99996996,True
eurosat/2750/AnnualCrop/AnnualCrop_1361.jpg,AnnualCrop,AnnualCrop,0.99997914,True
eurosat/2750/AnnualCrop/AnnualCrop_1362.jpg,AnnualCrop,AnnualCrop,0.99999046,True
eurosat/2750/AnnualCrop/AnnualCrop_139.jpg,AnnualCrop,AnnualCrop,0.9999006,True
eurosat/2750/AnnualCrop/AnnualCrop_140.jpg,AnnualCrop,AnnualCrop,0.9997844,True
eurosat/2750/AnnualCrop/AnnualCrop_1408.jpg,AnnualCrop,AnnualCrop,0.9999876,True
eurosat/2750/AnnualCrop/AnnualCrop_1425.jpg,AnnualCrop,AnnualCrop,0.99985576,True
eurosat/2750/AnnualCrop/AnnualCrop_1437.jpg,AnnualCrop,AnnualCrop,0.99998426,True
eurosat/2750/AnnualCrop/AnnualCrop_1438.jpg,AnnualCrop,AnnualCrop,0.99999607,True
eurosat/2750/AnnualCrop/AnnualCrop_1445.jpg,AnnualCrop,AnnualCrop,0.9998462,True
eurosat/2750/AnnualCrop/AnnualCrop_1448.jpg,AnnualCrop,AnnualCrop,0.9510543,True
eurosat/2750/AnnualCrop/AnnualCrop_1450.jpg,AnnualCrop,AnnualCrop,0.99998283,True
eurosat/2750/AnnualCrop/AnnualCrop_1452.jpg,AnnualCrop,AnnualCrop,0.999933,True
eurosat/2750/AnnualCrop/AnnualCrop_1458.jpg,AnnualCrop,AnnualCrop,0.9988128,True
eurosat/2750/AnnualCrop/AnnualCrop_146.jpg,AnnualCrop,AnnualCrop,0.99999833,True
eurosat/2750/AnnualCrop/AnnualCrop_1470.jpg,AnnualCrop,AnnualCrop,0.9995208,True
eurosat/2750/AnnualCrop/AnnualCrop_1471.jpg,AnnualCrop,AnnualCrop,0.9999857,True
eurosat/2750/AnnualCrop/AnnualCrop_1477.jpg,AnnualCrop,AnnualCrop,0.9996829,True
eurosat/2750/AnnualCrop/AnnualCrop_1485.jpg,AnnualCrop,AnnualCrop,0.99930894,True
eurosat/2750/AnnualCrop/AnnualCrop_1490.jpg,AnnualCrop,AnnualCrop,0.9999707,True
eurosat/2750/AnnualCrop/AnnualCrop_1494.jpg,AnnualCrop,AnnualCrop,0.99996936,True
eurosat/2750/AnnualCrop/AnnualCrop_1500.jpg,AnnualCrop,AnnualCrop,0.9997025,True
eurosat/2750/AnnualCrop/AnnualCrop_1504.jpg,AnnualCrop,AnnualCrop,0.9997472,True
eurosat/2750/AnnualCrop/AnnualCrop_1505.jpg,AnnualCrop,AnnualCrop,0.9999932,True
eurosat/2750/AnnualCrop/AnnualCrop_1510.jpg,AnnualCrop,AnnualCrop,0.9998683,True
eurosat/2750/AnnualCrop/AnnualCrop_1515.jpg,AnnualCrop,AnnualCrop,0.89500356,True
eurosat/2750/AnnualCrop/AnnualCrop_1526.jpg,AnnualCrop,AnnualCrop,0.9698108,True
eurosat/2750/AnnualCrop/AnnualCrop_1539.jpg,AnnualCrop,AnnualCrop,0.98774254,True
eurosat/2750/AnnualCrop/AnnualCrop_1546.jpg,AnnualCrop,AnnualCrop,0.9826864,True
eurosat/2750/AnnualCrop/AnnualCrop_1553.jpg,AnnualCrop,AnnualCrop,0.99914443,True
eurosat/2750/AnnualCrop/AnnualCrop_1563.jpg,AnnualCrop,AnnualCrop,0.9999982,True
eurosat/2750/AnnualCrop/AnnualCrop_1574.jpg,AnnualCrop,AnnualCrop,0.99479735,True
eurosat/2750/AnnualCrop/AnnualCrop_1575.jpg,AnnualCrop,AnnualCrop,0.999796,True
eurosat/2750/AnnualCrop/AnnualCrop_159.jpg,AnnualCrop,AnnualCrop,0.6705343,True
eurosat/2750/AnnualCrop/AnnualCrop_1591.jpg,AnnualCrop,AnnualCrop,0.9999101,True
eurosat/2750/AnnualCrop/AnnualCrop_1596.jpg,AnnualCrop,AnnualCrop,0.9998148,True
eurosat/2750/AnnualCrop/AnnualCrop_1599.jpg,AnnualCrop,AnnualCrop,0.99999404,True
eurosat/2750/AnnualCrop/AnnualCrop_1613.jpg,AnnualCrop,AnnualCrop,0.99519855,True
eurosat/2750/AnnualCrop/AnnualCrop_1628.jpg,AnnualCrop,AnnualCrop,0.9999685,True
eurosat/2750/AnnualCrop/AnnualCrop_1637.jpg,AnnualCrop,AnnualCrop,0.99927086,True
eurosat/2750/AnnualCrop/AnnualCrop_1640.jpg,AnnualCrop,AnnualCrop,0.99999774,True
eurosat/2750/AnnualCrop/AnnualCrop_1643.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_165.jpg,AnnualCrop,AnnualCrop,0.99997175,True
eurosat/2750/AnnualCrop/AnnualCrop_1651.jpg,AnnualCrop,AnnualCrop,0.9999857,True
eurosat/2750/AnnualCrop/AnnualCrop_1654.jpg,AnnualCrop,AnnualCrop,0.995906,True
eurosat/2750/AnnualCrop/AnnualCrop_1671.jpg,AnnualCrop,AnnualCrop,0.99964905,True
eurosat/2750/AnnualCrop/AnnualCrop_1681.jpg,AnnualCrop,AnnualCrop,0.9999901,True
eurosat/2750/AnnualCrop/AnnualCrop_1686.jpg,AnnualCrop,AnnualCrop,0.9999672,True
eurosat/2750/AnnualCrop/AnnualCrop_1691.jpg,AnnualCrop,AnnualCrop,0.99939406,True
eurosat/2750/AnnualCrop/AnnualCrop_1695.jpg,AnnualCrop,AnnualCrop,0.99997425,True
eurosat/2750/AnnualCrop/AnnualCrop_1697.jpg,AnnualCrop,AnnualCrop,0.9998093,True
eurosat/2750/AnnualCrop/AnnualCrop_1710.jpg,AnnualCrop,AnnualCrop,0.99983966,True
eurosat/2750/AnnualCrop/AnnualCrop_1715.jpg,AnnualCrop,AnnualCrop,0.99993575,True
eurosat/2750/AnnualCrop/AnnualCrop_1716.jpg,AnnualCrop,AnnualCrop,0.9999409,True
eurosat/2750/AnnualCrop/AnnualCrop_1741.jpg,AnnualCrop,AnnualCrop,0.99993145,True
eurosat/2750/AnnualCrop/AnnualCrop_1744.jpg,AnnualCrop,AnnualCrop,0.99998343,True
eurosat/2750/AnnualCrop/AnnualCrop_1746.jpg,AnnualCrop,AnnualCrop,0.9778373,True
eurosat/2750/AnnualCrop/AnnualCrop_1749.jpg,AnnualCrop,AnnualCrop,0.997127,True
eurosat/2750/AnnualCrop/AnnualCrop_1750.jpg,AnnualCrop,AnnualCrop,0.9992071,True
eurosat/2750/AnnualCrop/AnnualCrop_1752.jpg,AnnualCrop,AnnualCrop,0.9999989,True
eurosat/2750/AnnualCrop/AnnualCrop_1760.jpg,AnnualCrop,AnnualCrop,0.9988906,True
eurosat/2750/AnnualCrop/AnnualCrop_1765.jpg,AnnualCrop,AnnualCrop,0.99999714,True
eurosat/2750/AnnualCrop/AnnualCrop_1766.jpg,AnnualCrop,AnnualCrop,0.999608,True
eurosat/2750/AnnualCrop/AnnualCrop_1773.jpg,AnnualCrop,PermanentCrop,0.7466838,False
eurosat/2750/AnnualCrop/AnnualCrop_1784.jpg,AnnualCrop,AnnualCrop,0.99985623,True
eurosat/2750/AnnualCrop/AnnualCrop_1789.jpg,AnnualCrop,AnnualCrop,0.99997413,True
eurosat/2750/AnnualCrop/AnnualCrop_1805.jpg,AnnualCrop,AnnualCrop,0.99999964,True
eurosat/2750/AnnualCrop/AnnualCrop_181.jpg,AnnualCrop,PermanentCrop,0.9858343,False
eurosat/2750/AnnualCrop/AnnualCrop_1839.jpg,AnnualCrop,AnnualCrop,0.999984,True
eurosat/2750/AnnualCrop/AnnualCrop_1850.jpg,AnnualCrop,Pasture,0.9889525,False
eurosat/2750/AnnualCrop/AnnualCrop_1858.jpg,AnnualCrop,AnnualCrop,0.99999774,True
eurosat/2750/AnnualCrop/AnnualCrop_1859.jpg,AnnualCrop,AnnualCrop,0.99334186,True
eurosat/2750/AnnualCrop/AnnualCrop_186.jpg,AnnualCrop,AnnualCrop,0.99947625,True
eurosat/2750/AnnualCrop/AnnualCrop_1860.jpg,AnnualCrop,AnnualCrop,0.9999951,True
eurosat/2750/AnnualCrop/AnnualCrop_1862.jpg,AnnualCrop,AnnualCrop,0.9999548,True
eurosat/2750/AnnualCrop/AnnualCrop_1863.jpg,AnnualCrop,AnnualCrop,0.99999535,True
eurosat/2750/AnnualCrop/AnnualCrop_1891.jpg,AnnualCrop,AnnualCrop,0.9999963,True
eurosat/2750/AnnualCrop/AnnualCrop_1892.jpg,AnnualCrop,AnnualCrop,0.99992156,True
eurosat/2750/AnnualCrop/AnnualCrop_1895.jpg,AnnualCrop,AnnualCrop,0.9996604,True
eurosat/2750/AnnualCrop/AnnualCrop_1896.jpg,AnnualCrop,AnnualCrop,0.99968517,True
eurosat/2750/AnnualCrop/AnnualCrop_191.jpg,AnnualCrop,AnnualCrop,0.99997556,True
eurosat/2750/AnnualCrop/AnnualCrop_1913.jpg,AnnualCrop,AnnualCrop,0.99993575,True
eurosat/2750/AnnualCrop/AnnualCrop_1917.jpg,AnnualCrop,AnnualCrop,0.99997365,True
eurosat/2750/AnnualCrop/AnnualCrop_1922.jpg,AnnualCrop,AnnualCrop,0.99997115,True
eurosat/2750/AnnualCrop/AnnualCrop_1924.jpg,AnnualCrop,AnnualCrop,0.9998653,True
eurosat/2750/AnnualCrop/AnnualCrop_1930.jpg,AnnualCrop,AnnualCrop,0.83910894,True
eurosat/2750/AnnualCrop/AnnualCrop_1933.jpg,AnnualCrop,AnnualCrop,0.99726534,True
eurosat/2750/AnnualCrop/AnnualCrop_194.jpg,AnnualCrop,AnnualCrop,0.99999475,True
eurosat/2750/AnnualCrop/AnnualCrop_1945.jpg,AnnualCrop,AnnualCrop,0.9990658,True
eurosat/2750/AnnualCrop/AnnualCrop_1952.jpg,AnnualCrop,AnnualCrop,0.9999974,True
eurosat/2750/AnnualCrop/AnnualCrop_1953.jpg,AnnualCrop,AnnualCrop,0.9958859,True
eurosat/2750/AnnualCrop/AnnualCrop_1955.jpg,AnnualCrop,AnnualCrop,0.99398804,True
eurosat/2750/AnnualCrop/AnnualCrop_1958.jpg,AnnualCrop,AnnualCrop,0.9999907,True
eurosat/2750/AnnualCrop/AnnualCrop_1972.jpg,AnnualCrop,AnnualCrop,0.99999833,True
eurosat/2750/AnnualCrop/AnnualCrop_1973.jpg,AnnualCrop,AnnualCrop,0.9818264,True
eurosat/2750/AnnualCrop/AnnualCrop_1982.jpg,AnnualCrop,AnnualCrop,0.99998295,True
eurosat/2750/AnnualCrop/AnnualCrop_1985.jpg,AnnualCrop,AnnualCrop,0.9941612,True
eurosat/2750/AnnualCrop/AnnualCrop_2001.jpg,AnnualCrop,AnnualCrop,0.89660186,True
eurosat/2750/AnnualCrop/AnnualCrop_2008.jpg,AnnualCrop,AnnualCrop,0.99979633,True
eurosat/2750/AnnualCrop/AnnualCrop_2015.jpg,AnnualCrop,AnnualCrop,0.9999013,True
eurosat/2750/AnnualCrop/AnnualCrop_2025.jpg,AnnualCrop,PermanentCrop,0.99960107,False
eurosat/2750/AnnualCrop/AnnualCrop_2028.jpg,AnnualCrop,AnnualCrop,0.99998236,True
eurosat/2750/AnnualCrop/AnnualCrop_2030.jpg,AnnualCrop,AnnualCrop,0.9999927,True
eurosat/2750/AnnualCrop/AnnualCrop_2035.jpg,AnnualCrop,AnnualCrop,0.99998283,True
eurosat/2750/AnnualCrop/AnnualCrop_2037.jpg,AnnualCrop,AnnualCrop,0.95625997,True
eurosat/2750/AnnualCrop/AnnualCrop_2038.jpg,AnnualCrop,AnnualCrop,0.99996376,True
eurosat/2750/AnnualCrop/AnnualCrop_2044.jpg,AnnualCrop,AnnualCrop,0.99952435,True
eurosat/2750/AnnualCrop/AnnualCrop_205.jpg,AnnualCrop,AnnualCrop,0.9976332,True
eurosat/2750/AnnualCrop/AnnualCrop_2050.jpg,AnnualCrop,AnnualCrop,0.999992,True
eurosat/2750/AnnualCrop/AnnualCrop_2063.jpg,AnnualCrop,AnnualCrop,0.91210127,True
eurosat/2750/AnnualCrop/AnnualCrop_2070.jpg,AnnualCrop,AnnualCrop,0.98130566,True
eurosat/2750/AnnualCrop/AnnualCrop_209.jpg,AnnualCrop,AnnualCrop,0.9999678,True
eurosat/2750/AnnualCrop/AnnualCrop_2092.jpg,AnnualCrop,AnnualCrop,0.9999521,True
eurosat/2750/AnnualCrop/AnnualCrop_2094.jpg,AnnualCrop,AnnualCrop,0.9999982,True
eurosat/2750/AnnualCrop/AnnualCrop_210.jpg,AnnualCrop,AnnualCrop,0.9999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2102.jpg,AnnualCrop,AnnualCrop,0.9999373,True
eurosat/2750/AnnualCrop/AnnualCrop_2117.jpg,AnnualCrop,AnnualCrop,0.9997416,True
eurosat/2750/AnnualCrop/AnnualCrop_212.jpg,AnnualCrop,AnnualCrop,0.99997807,True
eurosat/2750/AnnualCrop/AnnualCrop_2123.jpg,AnnualCrop,AnnualCrop,0.9999279,True
eurosat/2750/AnnualCrop/AnnualCrop_2125.jpg,AnnualCrop,AnnualCrop,0.9864378,True
eurosat/2750/AnnualCrop/AnnualCrop_2129.jpg,AnnualCrop,AnnualCrop,0.9999486,True
eurosat/2750/AnnualCrop/AnnualCrop_2139.jpg,AnnualCrop,AnnualCrop,0.9999734,True
eurosat/2750/AnnualCrop/AnnualCrop_2146.jpg,AnnualCrop,AnnualCrop,0.99994457,True
eurosat/2750/AnnualCrop/AnnualCrop_2147.jpg,AnnualCrop,AnnualCrop,0.9937842,True
eurosat/2750/AnnualCrop/AnnualCrop_2152.jpg,AnnualCrop,AnnualCrop,0.9999621,True
eurosat/2750/AnnualCrop/AnnualCrop_2163.jpg,AnnualCrop,AnnualCrop,0.9964056,True
eurosat/2750/AnnualCrop/AnnualCrop_2165.jpg,AnnualCrop,AnnualCrop,0.9999658,True
eurosat/2750/AnnualCrop/AnnualCrop_2169.jpg,AnnualCrop,AnnualCrop,0.9999857,True
eurosat/2750/AnnualCrop/AnnualCrop_2174.jpg,AnnualCrop,AnnualCrop,0.99999595,True
eurosat/2750/AnnualCrop/AnnualCrop_2190.jpg,AnnualCrop,AnnualCrop,0.9999938,True
eurosat/2750/AnnualCrop/AnnualCrop_220.jpg,AnnualCrop,AnnualCrop,0.99986625,True
eurosat/2750/AnnualCrop/AnnualCrop_2217.jpg,AnnualCrop,AnnualCrop,0.9999974,True
eurosat/2750/AnnualCrop/AnnualCrop_2225.jpg,AnnualCrop,AnnualCrop,0.9999337,True
eurosat/2750/AnnualCrop/AnnualCrop_2248.jpg,AnnualCrop,AnnualCrop,0.99999607,True
eurosat/2750/AnnualCrop/AnnualCrop_225.jpg,AnnualCrop,AnnualCrop,0.9999715,True
eurosat/2750/AnnualCrop/AnnualCrop_2255.jpg,AnnualCrop,AnnualCrop,0.9999808,True
eurosat/2750/AnnualCrop/AnnualCrop_2266.jpg,AnnualCrop,AnnualCrop,0.99434483,True
eurosat/2750/AnnualCrop/AnnualCrop_2273.jpg,AnnualCrop,AnnualCrop,0.98976785,True
eurosat/2750/AnnualCrop/AnnualCrop_2284.jpg,AnnualCrop,AnnualCrop,0.9999871,True
eurosat/2750/AnnualCrop/AnnualCrop_2295.jpg,AnnualCrop,AnnualCrop,0.98255104,True
eurosat/2750/AnnualCrop/AnnualCrop_2298.jpg,AnnualCrop,AnnualCrop,0.99993503,True
eurosat/2750/AnnualCrop/AnnualCrop_23.jpg,AnnualCrop,AnnualCrop,0.9999943,True
eurosat/2750/AnnualCrop/AnnualCrop_2312.jpg,AnnualCrop,AnnualCrop,0.9999821,True
eurosat/2750/AnnualCrop/AnnualCrop_2316.jpg,AnnualCrop,AnnualCrop,0.99999547,True
eurosat/2750/AnnualCrop/AnnualCrop_2324.jpg,AnnualCrop,AnnualCrop,0.9999498,True
eurosat/2750/AnnualCrop/AnnualCrop_2329.jpg,AnnualCrop,AnnualCrop,0.99976546,True
eurosat/2750/AnnualCrop/AnnualCrop_233.jpg,AnnualCrop,AnnualCrop,0.99994135,True
eurosat/2750/AnnualCrop/AnnualCrop_2332.jpg,AnnualCrop,AnnualCrop,0.9999043,True
eurosat/2750/AnnualCrop/AnnualCrop_2335.jpg,AnnualCrop,AnnualCrop,0.9998435,True
eurosat/2750/AnnualCrop/AnnualCrop_2342.jpg,AnnualCrop,AnnualCrop,0.9995678,True
eurosat/2750/AnnualCrop/AnnualCrop_2344.jpg,AnnualCrop,AnnualCrop,0.99996936,True
eurosat/2750/AnnualCrop/AnnualCrop_2362.jpg,AnnualCrop,AnnualCrop,0.99998355,True
eurosat/2750/AnnualCrop/AnnualCrop_2367.jpg,AnnualCrop,AnnualCrop,0.9999999,True
eurosat/2750/AnnualCrop/AnnualCrop_2369.jpg,AnnualCrop,AnnualCrop,0.99964917,True
eurosat/2750/AnnualCrop/AnnualCrop_2373.jpg,AnnualCrop,AnnualCrop,0.99999475,True
eurosat/2750/AnnualCrop/AnnualCrop_2375.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_2393.jpg,AnnualCrop,AnnualCrop,0.999997,True
eurosat/2750/AnnualCrop/AnnualCrop_2399.jpg,AnnualCrop,AnnualCrop,0.9993894,True
eurosat/2750/AnnualCrop/AnnualCrop_241.jpg,AnnualCrop,AnnualCrop,0.99994683,True
eurosat/2750/AnnualCrop/AnnualCrop_2412.jpg,AnnualCrop,AnnualCrop,0.99969494,True
eurosat/2750/AnnualCrop/AnnualCrop_242.jpg,AnnualCrop,AnnualCrop,0.9998939,True
eurosat/2750/AnnualCrop/AnnualCrop_2425.jpg,AnnualCrop,AnnualCrop,0.999964,True
eurosat/2750/AnnualCrop/AnnualCrop_2429.jpg,AnnualCrop,AnnualCrop,0.99791056,True
eurosat/2750/AnnualCrop/AnnualCrop_2434.jpg,AnnualCrop,AnnualCrop,0.99997973,True
eurosat/2750/AnnualCrop/AnnualCrop_2436.jpg,AnnualCrop,AnnualCrop,0.9990723,True
eurosat/2750/AnnualCrop/AnnualCrop_2442.jpg,AnnualCrop,AnnualCrop,0.99991226,True
eurosat/2750/AnnualCrop/AnnualCrop_2456.jpg,AnnualCrop,AnnualCrop,0.9990269,True
eurosat/2750/AnnualCrop/AnnualCrop_2461.jpg,AnnualCrop,AnnualCrop,0.99998903,True
eurosat/2750/AnnualCrop/AnnualCrop_2469.jpg,AnnualCrop,AnnualCrop,0.9745063,True
eurosat/2750/AnnualCrop/AnnualCrop_2470.jpg,AnnualCrop,AnnualCrop,0.9999778,True
eurosat/2750/AnnualCrop/AnnualCrop_2473.jpg,AnnualCrop,AnnualCrop,0.99993145,True
eurosat/2750/AnnualCrop/AnnualCrop_2482.jpg,AnnualCrop,AnnualCrop,0.99999714,True
eurosat/2750/AnnualCrop/AnnualCrop_2483.jpg,AnnualCrop,AnnualCrop,0.99998415,True
eurosat/2750/AnnualCrop/AnnualCrop_2496.jpg,AnnualCrop,AnnualCrop,0.9999697,True
eurosat/2750/AnnualCrop/AnnualCrop_2497.jpg,AnnualCrop,AnnualCrop,0.99998045,True
eurosat/2750/AnnualCrop/AnnualCrop_250.jpg,AnnualCrop,AnnualCrop,0.982262,True
eurosat/2750/AnnualCrop/AnnualCrop_2504.jpg,AnnualCrop,AnnualCrop,0.99999654,True
eurosat/2750/AnnualCrop/AnnualCrop_2507.jpg,AnnualCrop,AnnualCrop,0.9999918,True
eurosat/2750/AnnualCrop/AnnualCrop_2510.jpg,AnnualCrop,AnnualCrop,0.99996734,True
eurosat/2750/AnnualCrop/AnnualCrop_2512.jpg,AnnualCrop,AnnualCrop,0.9999974,True
eurosat/2750/AnnualCrop/AnnualCrop_2513.jpg,AnnualCrop,AnnualCrop,0.99999964,True
eurosat/2750/AnnualCrop/AnnualCrop_2515.jpg,AnnualCrop,AnnualCrop,0.99999535,True
eurosat/2750/AnnualCrop/AnnualCrop_2528.jpg,AnnualCrop,AnnualCrop,0.99765694,True
eurosat/2750/AnnualCrop/AnnualCrop_2532.jpg,AnnualCrop,AnnualCrop,0.9999188,True
eurosat/2750/AnnualCrop/AnnualCrop_2542.jpg,AnnualCrop,AnnualCrop,0.99993515,True
eurosat/2750/AnnualCrop/AnnualCrop_2546.jpg,AnnualCrop,AnnualCrop,0.99999523,True
eurosat/2750/AnnualCrop/AnnualCrop_2559.jpg,AnnualCrop,AnnualCrop,0.999964,True
eurosat/2750/AnnualCrop/AnnualCrop_2580.jpg,AnnualCrop,AnnualCrop,0.99996006,True
eurosat/2750/AnnualCrop/AnnualCrop_2595.jpg,AnnualCrop,AnnualCrop,0.999655,True
eurosat/2750/AnnualCrop/AnnualCrop_2596.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_2601.jpg,AnnualCrop,AnnualCrop,0.99999654,True
eurosat/2750/AnnualCrop/AnnualCrop_2605.jpg,AnnualCrop,AnnualCrop,0.9998884,True
eurosat/2750/AnnualCrop/AnnualCrop_2613.jpg,AnnualCrop,AnnualCrop,0.9997509,True
eurosat/2750/AnnualCrop/AnnualCrop_2615.jpg,AnnualCrop,AnnualCrop,0.99994636,True
eurosat/2750/AnnualCrop/AnnualCrop_2620.jpg,AnnualCrop,AnnualCrop,0.9990434,True
eurosat/2750/AnnualCrop/AnnualCrop_2624.jpg,AnnualCrop,AnnualCrop,0.9999682,True
eurosat/2750/AnnualCrop/AnnualCrop_2628.jpg,AnnualCrop,AnnualCrop,0.9371898,True
eurosat/2750/AnnualCrop/AnnualCrop_2636.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_2640.jpg,AnnualCrop,AnnualCrop,0.99999416,True
eurosat/2750/AnnualCrop/AnnualCrop_2653.jpg,AnnualCrop,AnnualCrop,0.99746335,True
eurosat/2750/AnnualCrop/AnnualCrop_2658.jpg,AnnualCrop,AnnualCrop,0.99999857,True
eurosat/2750/AnnualCrop/AnnualCrop_2662.jpg,AnnualCrop,AnnualCrop,0.99997103,True
eurosat/2750/AnnualCrop/AnnualCrop_2666.jpg,AnnualCrop,AnnualCrop,0.99991167,True
eurosat/2750/AnnualCrop/AnnualCrop_2676.jpg,AnnualCrop,AnnualCrop,0.99991655,True
eurosat/2750/AnnualCrop/AnnualCrop_2682.jpg,AnnualCrop,AnnualCrop,0.99998474,True
eurosat/2750/AnnualCrop/AnnualCrop_2687.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_2698.jpg,AnnualCrop,AnnualCrop,0.9997708,True
eurosat/2750/AnnualCrop/AnnualCrop_270.jpg,AnnualCrop,AnnualCrop,0.9999931,True
eurosat/2750/AnnualCrop/AnnualCrop_2701.jpg,AnnualCrop,AnnualCrop,0.99998236,True
eurosat/2750/AnnualCrop/AnnualCrop_2702.jpg,AnnualCrop,AnnualCrop,0.99992764,True
eurosat/2750/AnnualCrop/AnnualCrop_2704.jpg,AnnualCrop,AnnualCrop,0.9999938,True
eurosat/2750/AnnualCrop/AnnualCrop_2708.jpg,AnnualCrop,AnnualCrop,0.99920624,True
eurosat/2750/AnnualCrop/AnnualCrop_271.jpg,AnnualCrop,AnnualCrop,0.9999701,True
eurosat/2750/AnnualCrop/AnnualCrop_2724.jpg,AnnualCrop,AnnualCrop,0.9999969,True
eurosat/2750/AnnualCrop/AnnualCrop_2740.jpg,AnnualCrop,AnnualCrop,0.9998759,True
eurosat/2750/AnnualCrop/AnnualCrop_2759.jpg,AnnualCrop,AnnualCrop,0.9999771,True
eurosat/2750/AnnualCrop/AnnualCrop_2762.jpg,AnnualCrop,AnnualCrop,0.9999815,True
eurosat/2750/AnnualCrop/AnnualCrop_2771.jpg,AnnualCrop,AnnualCrop,0.9916583,True
eurosat/2750/AnnualCrop/AnnualCrop_2776.jpg,AnnualCrop,AnnualCrop,0.99993694,True
eurosat/2750/AnnualCrop/AnnualCrop_2777.jpg,AnnualCrop,AnnualCrop,0.9998795,True
eurosat/2750/AnnualCrop/AnnualCrop_2778.jpg,AnnualCrop,AnnualCrop,0.9957425,True
eurosat/2750/AnnualCrop/AnnualCrop_2782.jpg,AnnualCrop,AnnualCrop,0.84262407,True
eurosat/2750/AnnualCrop/AnnualCrop_2783.jpg,AnnualCrop,AnnualCrop,0.9637303,True
eurosat/2750/AnnualCrop/AnnualCrop_2785.jpg,AnnualCrop,AnnualCrop,0.9998117,True
eurosat/2750/AnnualCrop/AnnualCrop_279.jpg,AnnualCrop,AnnualCrop,0.99999917,True
eurosat/2750/AnnualCrop/AnnualCrop_2794.jpg,AnnualCrop,AnnualCrop,0.999985,True
eurosat/2750/AnnualCrop/AnnualCrop_2796.jpg,AnnualCrop,AnnualCrop,0.99999857,True
eurosat/2750/AnnualCrop/AnnualCrop_2798.jpg,AnnualCrop,AnnualCrop,0.79945177,True
eurosat/2750/AnnualCrop/AnnualCrop_28.jpg,AnnualCrop,AnnualCrop,0.9999857,True
eurosat/2750/AnnualCrop/AnnualCrop_2814.jpg,AnnualCrop,AnnualCrop,0.999948,True
eurosat/2750/AnnualCrop/AnnualCrop_2822.jpg,AnnualCrop,AnnualCrop,0.9999813,True
eurosat/2750/AnnualCrop/AnnualCrop_2823.jpg,AnnualCrop,AnnualCrop,0.99993265,True
eurosat/2750/AnnualCrop/AnnualCrop_2831.jpg,AnnualCrop,AnnualCrop,0.9999846,True
eurosat/2750/AnnualCrop/AnnualCrop_2833.jpg,AnnualCrop,AnnualCrop,0.9993462,True
eurosat/2750/AnnualCrop/AnnualCrop_2834.jpg,AnnualCrop,AnnualCrop,0.9999746,True
eurosat/2750/AnnualCrop/AnnualCrop_2841.jpg,AnnualCrop,AnnualCrop,0.9999944,True
eurosat/2750/AnnualCrop/AnnualCrop_2843.jpg,AnnualCrop,AnnualCrop,0.9999696,True
eurosat/2750/AnnualCrop/AnnualCrop_2854.jpg,AnnualCrop,AnnualCrop,0.9999317,True
eurosat/2750/AnnualCrop/AnnualCrop_2862.jpg,AnnualCrop,AnnualCrop,0.99999034,True
eurosat/2750/AnnualCrop/AnnualCrop_2867.jpg,AnnualCrop,AnnualCrop,0.9999782,True
eurosat/2750/AnnualCrop/AnnualCrop_2868.jpg,AnnualCrop,AnnualCrop,0.9999157,True
eurosat/2750/AnnualCrop/AnnualCrop_2873.jpg,AnnualCrop,AnnualCrop,0.9999703,True
eurosat/2750/AnnualCrop/AnnualCrop_2876.jpg,AnnualCrop,AnnualCrop,0.99994195,True
eurosat/2750/AnnualCrop/AnnualCrop_2890.jpg,AnnualCrop,AnnualCrop,0.9999896,True
eurosat/2750/AnnualCrop/AnnualCrop_2898.jpg,AnnualCrop,AnnualCrop,0.99998415,True
eurosat/2750/AnnualCrop/AnnualCrop_2909.jpg,AnnualCrop,AnnualCrop,0.99969256,True
eurosat/2750/AnnualCrop/AnnualCrop_2914.jpg,AnnualCrop,AnnualCrop,0.9958727,True
eurosat/2750/AnnualCrop/AnnualCrop_2919.jpg,AnnualCrop,AnnualCrop,0.99999,True
eurosat/2750/AnnualCrop/AnnualCrop_2926.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_2934.jpg,AnnualCrop,AnnualCrop,0.999985,True
eurosat/2750/AnnualCrop/AnnualCrop_294.jpg,AnnualCrop,AnnualCrop,0.9999783,True
eurosat/2750/AnnualCrop/AnnualCrop_2941.jpg,AnnualCrop,AnnualCrop,0.9999784,True
eurosat/2750/AnnualCrop/AnnualCrop_2943.jpg,AnnualCrop,AnnualCrop,0.9999993,True
eurosat/2750/AnnualCrop/AnnualCrop_2948.jpg,AnnualCrop,AnnualCrop,0.999647,True
eurosat/2750/AnnualCrop/AnnualCrop_2951.jpg,AnnualCrop,AnnualCrop,0.9999968,True
eurosat/2750/AnnualCrop/AnnualCrop_2955.jpg,AnnualCrop,AnnualCrop,0.9999914,True
eurosat/2750/AnnualCrop/AnnualCrop_2961.jpg,AnnualCrop,AnnualCrop,0.9999846,True
eurosat/2750/AnnualCrop/AnnualCrop_2971.jpg,AnnualCrop,AnnualCrop,0.9999927,True
eurosat/2750/AnnualCrop/AnnualCrop_2972.jpg,AnnualCrop,AnnualCrop,0.9999994,True
eurosat/2750/AnnualCrop/AnnualCrop_298.jpg,AnnualCrop,AnnualCrop,0.66256297,True
eurosat/2750/AnnualCrop/AnnualCrop_2986.jpg,AnnualCrop,AnnualCrop,0.9999925,True
eurosat/2750/AnnualCrop/AnnualCrop_2992.jpg,AnnualCrop,AnnualCrop,0.9941578,True
eurosat/2750/AnnualCrop/AnnualCrop_2995.jpg,AnnualCrop,AnnualCrop,0.9999782,True
eurosat/2750/AnnualCrop/AnnualCrop_3.jpg,AnnualCrop,AnnualCrop,0.99995077,True
eurosat/2750/AnnualCrop/AnnualCrop_300.jpg,AnnualCrop,AnnualCrop,0.99999785,True
eurosat/2750/AnnualCrop/AnnualCrop_311.jpg,AnnualCrop,AnnualCrop,0.99985003,True
eurosat/2750/AnnualCrop/AnnualCrop_313.jpg,AnnualCrop,AnnualCrop,0.99999785,True
eurosat/2750/AnnualCrop/AnnualCrop_326.jpg,AnnualCrop,AnnualCrop,0.99997747,True
eurosat/2750/AnnualCrop/AnnualCrop_328.jpg,AnnualCrop,AnnualCrop,0.9999422,True
eurosat/2750/AnnualCrop/AnnualCrop_333.jpg,AnnualCrop,AnnualCrop,0.999728,True
eurosat/2750/AnnualCrop/AnnualCrop_336.jpg,AnnualCrop,AnnualCrop,0.99997926,True
eurosat/2750/AnnualCrop/AnnualCrop_348.jpg,AnnualCrop,AnnualCrop,0.9999758,True
eurosat/2750/AnnualCrop/AnnualCrop_349.jpg,AnnualCrop,AnnualCrop,0.9999852,True
eurosat/2750/AnnualCrop/AnnualCrop_35.jpg,AnnualCrop,AnnualCrop,0.99950874,True
eurosat/2750/AnnualCrop/AnnualCrop_358.jpg,AnnualCrop,AnnualCrop,0.99999094,True
eurosat/2750/AnnualCrop/AnnualCrop_363.jpg,AnnualCrop,AnnualCrop,0.99984443,True
eurosat/2750/AnnualCrop/AnnualCrop_365.jpg,AnnualCrop,AnnualCrop,0.99997044,True
eurosat/2750/AnnualCrop/AnnualCrop_369.jpg,AnnualCrop,AnnualCrop,0.9999982,True
eurosat/2750/AnnualCrop/AnnualCrop_38.jpg,AnnualCrop,AnnualCrop,0.7480902,True
eurosat/2750/AnnualCrop/AnnualCrop_380.jpg,AnnualCrop,AnnualCrop,0.9999883,True
eurosat/2750/AnnualCrop/AnnualCrop_390.jpg,AnnualCrop,AnnualCrop,0.99997735,True
eurosat/2750/AnnualCrop/AnnualCrop_392.jpg,AnnualCrop,AnnualCrop,0.99967194,True
eurosat/2750/AnnualCrop/AnnualCrop_395.jpg,AnnualCrop,AnnualCrop,0.99977225,True
eurosat/2750/AnnualCrop/AnnualCrop_400.jpg,AnnualCrop,AnnualCrop,0.9999832,True
eurosat/2750/AnnualCrop/AnnualCrop_414.jpg,AnnualCrop,AnnualCrop,0.9999974,True
eurosat/2750/AnnualCrop/AnnualCrop_417.jpg,AnnualCrop,AnnualCrop,0.9999373,True
eurosat/2750/AnnualCrop/AnnualCrop_425.jpg,AnnualCrop,AnnualCrop,0.99999,True
eurosat/2750/AnnualCrop/AnnualCrop_445.jpg,AnnualCrop,AnnualCrop,0.7245469,True
eurosat/2750/AnnualCrop/AnnualCrop_450.jpg,AnnualCrop,AnnualCrop,0.9999875,True
eurosat/2750/AnnualCrop/AnnualCrop_452.jpg,AnnualCrop,AnnualCrop,0.9999895,True
eurosat/2750/AnnualCrop/AnnualCrop_454.jpg,AnnualCrop,AnnualCrop,0.99983156,True
eurosat/2750/AnnualCrop/AnnualCrop_461.jpg,AnnualCrop,AnnualCrop,0.9985019,True
eurosat/2750/AnnualCrop/AnnualCrop_483.jpg,AnnualCrop,AnnualCrop,0.9999864,True
eurosat/2750/AnnualCrop/AnnualCrop_488.jpg,AnnualCrop,AnnualCrop,0.9999726,True
eurosat/2750/AnnualCrop/AnnualCrop_489.jpg,AnnualCrop,AnnualCrop,0.9999957,True
eurosat/2750/AnnualCrop/AnnualCrop_5.jpg,AnnualCrop,AnnualCrop,0.9938251,True
eurosat/2750/AnnualCrop/AnnualCrop_500.jpg,AnnualCrop,AnnualCrop,0.9999877,True
eurosat/2750/AnnualCrop/AnnualCrop_502.jpg,AnnualCrop,AnnualCrop,0.999995,True
eurosat/2750/AnnualCrop/AnnualCrop_507.jpg,AnnualCrop,AnnualCrop,0.9998652,True
eurosat/2750/AnnualCrop/AnnualCrop_508.jpg,AnnualCrop,AnnualCrop,0.99997103,True
eurosat/2750/AnnualCrop/AnnualCrop_513.jpg,AnnualCrop,AnnualCrop,0.9999378,True
eurosat/2750/AnnualCrop/AnnualCrop_527.jpg,AnnualCrop,AnnualCrop,0.9999808,True
eurosat/2750/AnnualCrop/AnnualCrop_535.jpg,AnnualCrop,AnnualCrop,0.9999685,True
eurosat/2750/AnnualCrop/AnnualCrop_536.jpg,AnnualCrop,AnnualCrop,0.8616942,True
eurosat/2750/AnnualCrop/AnnualCrop_539.jpg,AnnualCrop,AnnualCrop,0.9794744,True
eurosat/2750/AnnualCrop/AnnualCrop_549.jpg,AnnualCrop,AnnualCrop,0.9999789,True
eurosat/2750/AnnualCrop/AnnualCrop_558.jpg,AnnualCrop,AnnualCrop,0.99995935,True
eurosat/2750/AnnualCrop/AnnualCrop_559.jpg,AnnualCrop,AnnualCrop,0.9999869,True
eurosat/2750/AnnualCrop/AnnualCrop_567.jpg,AnnualCrop,AnnualCrop,0.99996305,True
eurosat/2750/AnnualCrop/AnnualCrop_570.jpg,AnnualCrop,AnnualCrop,0.99998844,True
eurosat/2750/AnnualCrop/AnnualCrop_572.jpg,AnnualCrop,AnnualCrop,0.99998987,True
eurosat/2750/AnnualCrop/AnnualCrop_578.jpg,AnnualCrop,AnnualCrop,0.99994075,True
eurosat/2750/AnnualCrop/AnnualCrop_582.jpg,AnnualCrop,AnnualCrop,0.998741,True
eurosat/2750/AnnualCrop/AnnualCrop_59.jpg,AnnualCrop,AnnualCrop,0.9996666,True
eurosat/2750/AnnualCrop/AnnualCrop_593.jpg,AnnualCrop,AnnualCrop,0.99996495,True
eurosat/2750/AnnualCrop/AnnualCrop_601.jpg,AnnualCrop,AnnualCrop,0.99998033,True
eurosat/2750/AnnualCrop/AnnualCrop_611.jpg,AnnualCrop,AnnualCrop,0.9999939,True
eurosat/2750/AnnualCrop/AnnualCrop_614.jpg,AnnualCrop,AnnualCrop,0.9998872,True
eurosat/2750/AnnualCrop/AnnualCrop_618.jpg,AnnualCrop,AnnualCrop,0.99998105,True
eurosat/2750/AnnualCrop/AnnualCrop_629.jpg,AnnualCrop,AnnualCrop,0.99983287,True
eurosat/2750/AnnualCrop/AnnualCrop_636.jpg,AnnualCrop,AnnualCrop,0.9999956,True
eurosat/2750/AnnualCrop/AnnualCrop_637.jpg,AnnualCrop,AnnualCrop,0.99998605,True
eurosat/2750/AnnualCrop/AnnualCrop_642.jpg,AnnualCrop,AnnualCrop,0.9993942,True
eurosat/2750/AnnualCrop/AnnualCrop_643.jpg,AnnualCrop,AnnualCrop,0.99994946,True
eurosat/2750/AnnualCrop/AnnualCrop_646.jpg,AnnualCrop,AnnualCrop,0.9999362,True
eurosat/2750/AnnualCrop/AnnualCrop_65.jpg,AnnualCrop,AnnualCrop,0.9999292,True
eurosat/2750/AnnualCrop/AnnualCrop_654.jpg,AnnualCrop,AnnualCrop,0.99999964,True
eurosat/2750/AnnualCrop/AnnualCrop_657.jpg,AnnualCrop,AnnualCrop,0.9998437,True
eurosat/2750/AnnualCrop/AnnualCrop_658.jpg,AnnualCrop,AnnualCrop,0.9964772,True
eurosat/2750/AnnualCrop/AnnualCrop_659.jpg,AnnualCrop,AnnualCrop,0.9999888,True
eurosat/2750/AnnualCrop/AnnualCrop_661.jpg,AnnualCrop,AnnualCrop,0.9999919,True
eurosat/2750/AnnualCrop/AnnualCrop_675.jpg,AnnualCrop,AnnualCrop,0.9999995,True
eurosat/2750/AnnualCrop/AnnualCrop_699.jpg,AnnualCrop,AnnualCrop,0.999907,True
eurosat/2750/AnnualCrop/AnnualCrop_710.jpg,AnnualCrop,AnnualCrop,0.9999536,True
eurosat/2750/AnnualCrop/AnnualCrop_714.jpg,AnnualCrop,AnnualCrop,0.99768364,True
eurosat/2750/AnnualCrop/AnnualCrop_721.jpg,AnnualCrop,AnnualCrop,0.99429387,True
eurosat/2750/AnnualCrop/AnnualCrop_73.jpg,AnnualCrop,AnnualCrop,0.9999912,True
eurosat/2750/AnnualCrop/AnnualCrop_738.jpg,AnnualCrop,AnnualCrop,0.9999558,True
eurosat/2750/AnnualCrop/AnnualCrop_748.jpg,AnnualCrop,AnnualCrop,0.9999925,True
eurosat/2750/AnnualCrop/AnnualCrop_755.jpg,AnnualCrop,AnnualCrop,0.9877693,True
eurosat/2750/AnnualCrop/AnnualCrop_757.jpg,AnnualCrop,AnnualCrop,0.99998975,True
eurosat/2750/AnnualCrop/AnnualCrop_758.jpg,AnnualCrop,AnnualCrop,0.99726886,True
eurosat/2750/AnnualCrop/AnnualCrop_76.jpg,AnnualCrop,AnnualCrop,0.9999684,True
eurosat/2750/AnnualCrop/AnnualCrop_771.jpg,AnnualCrop,AnnualCrop,0.9999932,True
eurosat/2750/AnnualCrop/AnnualCrop_773.jpg,AnnualCrop,AnnualCrop,0.9999454,True
eurosat/2750/AnnualCrop/AnnualCrop_786.jpg,AnnualCrop,AnnualCrop,0.99996495,True
eurosat/2750/AnnualCrop/AnnualCrop_794.jpg,AnnualCrop,AnnualCrop,0.99996424,True
eurosat/2750/AnnualCrop/AnnualCrop_795.jpg,AnnualCrop,AnnualCrop,0.99997234,True
eurosat/2750/AnnualCrop/AnnualCrop_797.jpg,AnnualCrop,AnnualCrop,0.99986863,True
eurosat/2750/AnnualCrop/AnnualCrop_799.jpg,AnnualCrop,AnnualCrop,0.9996898,True
eurosat/2750/AnnualCrop/AnnualCrop_818.jpg,AnnualCrop,AnnualCrop,0.99989724,True
eurosat/2750/AnnualCrop/AnnualCrop_819.jpg,AnnualCrop,AnnualCrop,0.9999629,True
eurosat/2750/AnnualCrop/AnnualCrop_82.jpg,AnnualCrop,AnnualCrop,0.99999166,True
eurosat/2750/AnnualCrop/AnnualCrop_821.jpg,AnnualCrop,AnnualCrop,0.9999511,True
eurosat/2750/AnnualCrop/AnnualCrop_826.jpg,AnnualCrop,AnnualCrop,0.9503858,True
eurosat/2750/AnnualCrop/AnnualCrop_836.jpg,AnnualCrop,AnnualCrop,0.9999589,True
eurosat/2750/AnnualCrop/AnnualCrop_839.jpg,AnnualCrop,AnnualCrop,0.9998933,True
eurosat/2750/AnnualCrop/AnnualCrop_840.jpg,AnnualCrop,AnnualCrop,0.9999964,True
eurosat/2750/AnnualCrop/AnnualCrop_846.jpg,AnnualCrop,AnnualCrop,0.9999869,True
eurosat/2750/AnnualCrop/AnnualCrop_866.jpg,AnnualCrop,AnnualCrop,0.9963476,True
eurosat/2750/AnnualCrop/AnnualCrop_867.jpg,AnnualCrop,AnnualCrop,0.9975163,True
eurosat/2750/AnnualCrop/AnnualCrop_872.jpg,AnnualCrop,AnnualCrop,0.9999697,True
eurosat/2750/AnnualCrop/AnnualCrop_873.jpg,AnnualCrop,AnnualCrop,0.9995529,True
eurosat/2750/AnnualCrop/AnnualCrop_877.jpg,AnnualCrop,AnnualCrop,0.9999926,True
eurosat/2750/AnnualCrop/AnnualCrop_881.jpg,AnnualCrop,AnnualCrop,0.99230605,True
eurosat/2750/AnnualCrop/AnnualCrop_89.jpg,AnnualCrop,AnnualCrop,0.9999907,True
eurosat/2750/AnnualCrop/AnnualCrop_890.jpg,AnnualCrop,AnnualCrop,0.5241746,True
eurosat/2750/AnnualCrop/AnnualCrop_899.jpg,AnnualCrop,AnnualCrop,0.99764806,True
eurosat/2750/AnnualCrop/AnnualCrop_911.jpg,AnnualCrop,AnnualCrop,0.9996761,True
eurosat/2750/AnnualCrop/AnnualCrop_918.jpg,AnnualCrop,AnnualCrop,0.95065075,True
eurosat/2750/AnnualCrop/AnnualCrop_919.jpg,AnnualCrop,AnnualCrop,0.99942774,True
eurosat/2750/AnnualCrop/AnnualCrop_920.jpg,AnnualCrop,AnnualCrop,0.9998018,True
eurosat/2750/AnnualCrop/AnnualCrop_925.jpg,AnnualCrop,AnnualCrop,0.9998801,True
eurosat/2750/AnnualCrop/AnnualCrop_928.jpg,AnnualCrop,AnnualCrop,0.99677557,True
eurosat/2750/AnnualCrop/AnnualCrop_934.jpg,AnnualCrop,AnnualCrop,0.999998,True
eurosat/2750/AnnualCrop/AnnualCrop_938.jpg,AnnualCrop,AnnualCrop,0.99999845,True
eurosat/2750/AnnualCrop/AnnualCrop_941.jpg,AnnualCrop,AnnualCrop,0.99999976,True
eurosat/2750/AnnualCrop/AnnualCrop_945.jpg,AnnualCrop,AnnualCrop,0.9999932,True
eurosat/2750/AnnualCrop/AnnualCrop_949.jpg,AnnualCrop,AnnualCrop,0.9994924,True
eurosat/2750/AnnualCrop/AnnualCrop_967.jpg,AnnualCrop,AnnualCrop,0.999961,True
eurosat/2750/AnnualCrop/AnnualCrop_971.jpg,AnnualCrop,AnnualCrop,0.5358701,True
eurosat/2750/AnnualCrop/AnnualCrop_976.jpg,AnnualCrop,AnnualCrop,0.9998079,True
eurosat/2750/AnnualCrop/AnnualCrop_978.jpg,AnnualCrop,AnnualCrop,0.9999956,True
eurosat/2750/AnnualCrop/AnnualCrop_979.jpg,AnnualCrop,AnnualCrop,0.9994487,True
eurosat/2750/AnnualCrop/AnnualCrop_992.jpg,AnnualCrop,AnnualCrop,0.9999906,True
eurosat/2750/Forest/Forest_1006.jpg,Forest,Forest,0.99997056,True
eurosat/2750/Forest/Forest_1014.jpg,Forest,Forest,0.9998766,True
eurosat/2750/Forest/Forest_1018.jpg,Forest,Forest,0.9999976,True
eurosat/2750/Forest/Forest_102.jpg,Forest,Forest,0.99994385,True
eurosat/2750/Forest/Forest_1027.jpg,Forest,Forest,0.99998045,True
eurosat/2750/Forest/Forest_1033.jpg,Forest,Forest,0.9999981,True
eurosat/2750/Forest/Forest_1049.jpg,Forest,Forest,0.99990153,True
eurosat/2750/Forest/Forest_1050.jpg,Forest,Forest,0.9769672,True
eurosat/2750/Forest/Forest_1059.jpg,Forest,Forest,0.9995784,True
eurosat/2750/Forest/Forest_1071.jpg,Forest,Forest,0.99999464,True
eurosat/2750/Forest/Forest_1072.jpg,Forest,Forest,0.99998605,True
eurosat/2750/Forest/Forest_1073.jpg,Forest,Forest,0.99999654,True
eurosat/2750/Forest/Forest_1075.jpg,Forest,Forest,0.9999064,True
eurosat/2750/Forest/Forest_1092.jpg,Forest,Forest,0.999933,True
eurosat/2750/Forest/Forest_1101.jpg,Forest,Forest,0.9993856,True
eurosat/2750/Forest/Forest_1116.jpg,Forest,Forest,0.99999285,True
eurosat/2750/Forest/Forest_1120.jpg,Forest,Forest,0.9999249,True
eurosat/2750/Forest/Forest_1122.jpg,Forest,Forest,0.9999994,True
eurosat/2750/Forest/Forest_1124.jpg,Forest,Forest,0.99998486,True
eurosat/2750/Forest/Forest_1135.jpg,Forest,Forest,0.9999864,True
eurosat/2750/Forest/Forest_1136.jpg,Forest,Forest,0.99999785,True
eurosat/2750/Forest/Forest_1140.jpg,Forest,Forest,0.9999982,True
eurosat/2750/Forest/Forest_1141.jpg,Forest,Forest,0.9992505,True
eurosat/2750/Forest/Forest_1144.jpg,Forest,Forest,0.9999956,True
eurosat/2750/Forest/Forest_1146.jpg,Forest,Forest,0.99995804,True
eurosat/2750/Forest/Forest_1151.jpg,Forest,Forest,0.9998522,True
eurosat/2750/Forest/Forest_1160.jpg,Forest,Forest,0.9999919,True
eurosat/2750/Forest/Forest_1166.jpg,Forest,Forest,0.999995,True
eurosat/2750/Forest/Forest_1167.jpg,Forest,Forest,0.9986278,True
eurosat/2750/Forest/Forest_1173.jpg,Forest,Forest,0.999995,True
eurosat/2750/Forest/Forest_1179.jpg,Forest,Forest,0.99990976,True
eurosat/2750/Forest/Forest_1183.jpg,Forest,Forest,0.97720486,True
eurosat/2750/Forest/Forest_1187.jpg,Forest,Forest,0.9999931,True
eurosat/2750/Forest/Forest_120.jpg,Forest,Forest,0.9999988,True
eurosat/2750/Forest/Forest_1209.jpg,Forest,Forest,0.99992144,True
eurosat/2750/Forest/Forest_1226.jpg,Forest,Forest,0.9987072,True
eurosat/2750/Forest/Forest_1236.jpg,Forest,Forest,0.9999037,True
eurosat/2750/Forest/Forest_1238.jpg,Forest,Forest,0.99998677,True
eurosat/2750/Forest/Forest_1241.jpg,Forest,Forest,0.99999714,True
eurosat/2750/Forest/Forest_1242.jpg,Forest,Forest,0.9790117,True
eurosat/2750/Forest/Forest_1244.jpg,Forest,Forest,0.9999738,True
eurosat/2750/Forest/Forest_1247.jpg,Forest,Forest,0.9996501,True
eurosat/2750/Forest/Forest_1248.jpg,Forest,Forest,0.99992263,True
eurosat/2750/Forest/Forest_1249.jpg,Forest,Forest,0.99999785,True
eurosat/2750/Forest/Forest_1250.jpg,Forest,Forest,0.999992,True
eurosat/2750/Forest/Forest_1255.jpg,Forest,Forest,0.999995,True
eurosat/2750/Forest/Forest_1268.jpg,Forest,Forest,0.9999659,True
eurosat/2750/Forest/Forest_1273.jpg,Forest,Forest,0.99997044,True
eurosat/2750/Forest/Forest_1274.jpg,Forest,Forest,0.9999795,True
eurosat/2750/Forest/Forest_1281.jpg,Forest,Forest,0.99999714,True
eurosat/2750/Forest/Forest_1284.jpg,Forest,Forest,0.99935836,True
eurosat/2750/Forest/Forest_1292.jpg,Forest,Forest,0.99993706,True
eurosat/2750/Forest/Forest_1296.jpg,Forest,Forest,0.99995136,True
eurosat/2750/Forest/Forest_1297.jpg,Forest,Forest,0.99999285,T
[... cut ...]


===== results/L2/tables/gradcam_samples.csv =====
path,true_class,predicted_class,confidence
eurosat/2750/HerbaceousVegetation/HerbaceousVegetation_2664.jpg,HerbaceousVegetation,Highway,0.9987794756889343
eurosat/2750/HerbaceousVegetation/HerbaceousVegetation_2715.jpg,HerbaceousVegetation,HerbaceousVegetation,0.6548402309417725
eurosat/2750/PermanentCrop/PermanentCrop_2393.jpg,PermanentCrop,HerbaceousVegetation,0.9970773458480835
eurosat/2750/PermanentCrop/PermanentCrop_2228.jpg,PermanentCrop,PermanentCrop,0.9998832941055298
eurosat/2750/AnnualCrop/AnnualCrop_732.jpg,AnnualCrop,Pasture,0.9700342416763306
eurosat/2750/AnnualCrop/AnnualCrop_2979.jpg,AnnualCrop,AnnualCrop,0.9999988079071045
eurosat/2750/Pasture/Pasture_127.jpg,Pasture,AnnualCrop,0.9773479700088501
eurosat/2750/Pasture/Pasture_1233.jpg,Pasture,Pasture,0.9999934434890747
eurosat/2750/Industrial/Industrial_176.jpg,Industrial,Highway,0.8996627330780029
eurosat/2750/Industrial/Industrial_723.jpg,Industrial,Industrial,0.9999971389770508
eurosat/2750/River/River_680.jpg,River,Highway,0.8784499168395996
eurosat/2750/River/River_698.jpg,River,River,0.9999979734420776



===== results/L2/tables/misclassified_test.csv =====
path,true_class,predicted_class,confidence
eurosat/2750/Forest/Forest_430.jpg,Forest,HerbaceousVegetation,0.99963236
eurosat/2750/HerbaceousVegetation/HerbaceousVegetation_2664.jpg,HerbaceousVegetation,Highway,0.99881375
eurosat/2750/PermanentCrop/PermanentCrop_2393.jpg,PermanentCrop,HerbaceousVegetation,0.9968887
eurosat/2750/Forest/Forest_2260.jpg,Forest,HerbaceousVegetation,0.9923487
eurosat/2750/PermanentCrop/PermanentCrop_2411.jpg,PermanentCrop,HerbaceousVegetation,0.98094213
eurosat/2750/PermanentCrop/PermanentCrop_827.jpg,PermanentCrop,AnnualCrop,0.9805511
eurosat/2750/Pasture/Pasture_127.jpg,Pasture,AnnualCrop,0.9762666
eurosat/2750/AnnualCrop/AnnualCrop_732.jpg,AnnualCrop,Pasture,0.9696951
eurosat/2750/Pasture/Pasture_1820.jpg,Pasture,AnnualCrop,0.9490113
eurosat/2750/HerbaceousVegetation/HerbaceousVegetation_1514.jpg,HerbaceousVegetation,PermanentCrop,0.92717904
eurosat/2750/PermanentCrop/PermanentCrop_918.jpg,PermanentCrop,HerbaceousVegetation,0.9199844
eurosat/2750/Industrial/Industrial_176.jpg,Industrial,Highway,0.8992025
eurosat/2750/River/River_680.jpg,River,Highway,0.88005644
eurosat/2750/AnnualCrop/AnnualCrop_2230.jpg,AnnualCrop,PermanentCrop,0.8586304
eurosat/2750/PermanentCrop/PermanentCrop_400.jpg,PermanentCrop,Industrial,0.83785635
eurosat/2750/Pasture/Pasture_789.jpg,Pasture,AnnualCrop,0.837348
eurosat/2750/Pasture/Pasture_1481.jpg,Pasture,HerbaceousVegetation,0.8329252
eurosat/2750/AnnualCrop/AnnualCrop_1441.jpg,AnnualCrop,PermanentCrop,0.8327567
eurosat/2750/SeaLake/SeaLake_2936.jpg,SeaLake,Pasture,0.82844484
eurosat/2750/HerbaceousVegetation/HerbaceousVegetation_2110.jpg,HerbaceousVegetation,Pasture,0.817301
eurosat/2750/Pasture/Pasture_1425.jpg,Pasture,Forest,0.8122761
eurosat/2750/HerbaceousVegetation/HerbaceousVegetation_1157.jpg,HerbaceousVegetation,PermanentCrop,0.7652508
eurosat/2750/PermanentCrop/PermanentCrop_679.jpg,PermanentCrop,AnnualCrop,0.7564936
eurosat/2750/AnnualCrop/AnnualCrop_2953.jpg,AnnualCrop,Pasture,0.74299103
eurosat/2750/AnnualCrop/AnnualCrop_1355.jpg,AnnualCrop,PermanentCrop,0.73224187
eurosat/2750/PermanentCrop/PermanentCrop_313.jpg,PermanentCrop,AnnualCrop,0.6909228
eurosat/2750/River/River_2320.jpg,River,Highway,0.6843987
eurosat/2750/Industrial/Industrial_2365.jpg,Industrial,Residential,0.67887455
eurosat/2750/HerbaceousVegetation/HerbaceousVegetation_189.jpg,HerbaceousVegetation,PermanentCrop,0.64456403
eurosat/2750/Highway/Highway_507.jpg,Highway,Residential,0.6369032
eurosat/2750/HerbaceousVegetation/HerbaceousVegetation_2703.jpg,HerbaceousVegetation,Forest,0.63180405
eurosat/2750/PermanentCrop/PermanentCrop_425.jpg,PermanentCrop,AnnualCrop,0.6264758
eurosat/2750/HerbaceousVegetation/HerbaceousVegetation_2543.jpg,HerbaceousVegetation,Pasture,0.61085606
eurosat/2750/Residential/Residential_2150.jpg,Residential,Industrial,0.58013624
eurosat/2750/Industrial/Industrial_1386.jpg,Industrial,Highway,0.5768922
eurosat/2750/AnnualCrop/AnnualCrop_592.jpg,AnnualCrop,Pasture,0.5684888
eurosat/2750/Residential/Residential_2002.jpg,Residential,Industrial,0.56098634
eurosat/2750/Pasture/Pasture_1062.jpg,Pasture,SeaLake,0.5563801
eurosat/2750/HerbaceousVegetation/HerbaceousVegetation_1447.jpg,HerbaceousVegetation,AnnualCrop,0.55585647
eurosat/2750/River/River_806.jpg,River,Highway,0.5076258
eurosat/2750/AnnualCrop/AnnualCrop_238.jpg,AnnualCrop,PermanentCrop,0.47745502



===== results/L2/tables/per_class_metrics.csv =====
class,precision,recall,f1,support
AnnualCrop,0.9822616407982262,0.9844444444444445,0.9833518312985572,450
Forest,0.9955555555555555,0.9955555555555555,0.9955555555555555,450
HerbaceousVegetation,0.9866071428571429,0.9822222222222222,0.9844097995545658,450
Highway,0.9842105263157894,0.9973333333333333,0.990728476821192,375
Industrial,0.992,0.992,0.992,375
Pasture,0.98,0.98,0.98,300
PermanentCrop,0.9812834224598931,0.9786666666666667,0.9799732977303071,375
Residential,0.9955555555555555,0.9955555555555555,0.9955555555555555,450
River,1.0,0.992,0.9959839357429718,375
SeaLake,0.9977777777777778,0.9977777777777778,0.9977777777777778,450



===== results/L2/tables/summary.json =====
{
  "run": "L2",
  "model": "efficientnet_b3",
  "n_images": 4050,
  "accuracy": 0.9898765432098765,
  "macro_f1": 0.9895336230036482,
  "kappa": 0.988732881766505,
  "errors": 41,
  "accuracy_95ci_wilson": [
    0.9862960097042166,
    0.9925286533340401
  ]
}


===== results/L2/tables/top_confused_pairs.csv =====
true_class,predicted_class,count
AnnualCrop,PermanentCrop,4
PermanentCrop,AnnualCrop,4
AnnualCrop,Pasture,3
HerbaceousVegetation,PermanentCrop,3
Pasture,AnnualCrop,3
PermanentCrop,HerbaceousVegetation,3
River,Highway,3
Forest,HerbaceousVegetation,2
HerbaceousVegetation,Pasture,2
Industrial,Highway,2



===== splits/eurosat_split.csv =====
path,label,split
eurosat/2750/AnnualCrop/AnnualCrop_1.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_10.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_100.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1000.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1001.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1002.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1003.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1004.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1005.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1006.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1007.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1008.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1009.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_101.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1010.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1011.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1012.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1013.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1014.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1015.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1016.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1017.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1018.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1019.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_102.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1020.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1021.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1022.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1023.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1024.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1025.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1026.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1027.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1028.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1029.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_103.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1030.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1031.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1032.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1033.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1034.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1035.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1036.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1037.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1038.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1039.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_104.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1040.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1041.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1042.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1043.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1044.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1045.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1046.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1047.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1048.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1049.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_105.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1050.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1051.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1052.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1053.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1054.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1055.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1056.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1057.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1058.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1059.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_106.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1060.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1061.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1062.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1063.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1064.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1065.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1066.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1067.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1068.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1069.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_107.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1070.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1071.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1072.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1073.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1074.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1075.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1076.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1077.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1078.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1079.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_108.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1080.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1081.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1082.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1083.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1084.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1085.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1086.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1087.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1088.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1089.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_109.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1090.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1091.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1092.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1093.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1094.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1095.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1096.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1097.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1098.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1099.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_11.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_110.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1100.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1101.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1102.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1103.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1104.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1105.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1106.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1107.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1108.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1109.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_111.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1110.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1111.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1112.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1113.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1114.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1115.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1116.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1117.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1118.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1119.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_112.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1120.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1121.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1122.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1123.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1124.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1125.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1126.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1127.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1128.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1129.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_113.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1130.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1131.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1132.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1133.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1134.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1135.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1136.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1137.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1138.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1139.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_114.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1140.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1141.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1142.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1143.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1144.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1145.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1146.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1147.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1148.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1149.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_115.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1150.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1151.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1152.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1153.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1154.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1155.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1156.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1157.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1158.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1159.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_116.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1160.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1161.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1162.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1163.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1164.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1165.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1166.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1167.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1168.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1169.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_117.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1170.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1171.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1172.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1173.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1174.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1175.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1176.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1177.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1178.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1179.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_118.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1180.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1181.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1182.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1183.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1184.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1185.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1186.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1187.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1188.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1189.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_119.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1190.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1191.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1192.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1193.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1194.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1195.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1196.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1197.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1198.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1199.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_12.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_120.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1200.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1201.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1202.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1203.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1204.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1205.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1206.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1207.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1208.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1209.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_121.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1210.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1211.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1212.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1213.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1214.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1215.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1216.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1217.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1218.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1219.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_122.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1220.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1221.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1222.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1223.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1224.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1225.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1226.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1227.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1228.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1229.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_123.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1230.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1231.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1232.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1233.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1234.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1235.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1236.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1237.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1238.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1239.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_124.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1240.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1241.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1242.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1243.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1244.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1245.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1246.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1247.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1248.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1249.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_125.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1250.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1251.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1252.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1253.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1254.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1255.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1256.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1257.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1258.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1259.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_126.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1260.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1261.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1262.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1263.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1264.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1265.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1266.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1267.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1268.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1269.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_127.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1270.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1271.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1272.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1273.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1274.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1275.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1276.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1277.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1278.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1279.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_128.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1280.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1281.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1282.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1283.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1284.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1285.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1286.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1287.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1288.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1289.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_129.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1290.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1291.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1292.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1293.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1294.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1295.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1296.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1297.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1298.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1299.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_13.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_130.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1300.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1301.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1302.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1303.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1304.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1305.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1306.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1307.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1308.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1309.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_131.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1310.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1311.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1312.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1313.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1314.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1315.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1316.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1317.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1318.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1319.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_132.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1320.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1321.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1322.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1323.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1324.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1325.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1326.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1327.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1328.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1329.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_133.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1330.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1331.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1332.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1333.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1334.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1335.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1336.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1337.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1338.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1339.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_134.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1340.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1341.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1342.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1343.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1344.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1345.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1346.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1347.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1348.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1349.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_135.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1350.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1351.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1352.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1353.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1354.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1355.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1356.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1357.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1358.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1359.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_136.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1360.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1361.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1362.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1363.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1364.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1365.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1366.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1367.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1368.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1369.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_137.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1370.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1371.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1372.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1373.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1374.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1375.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1376.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1377.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1378.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1379.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_138.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1380.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1381.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1382.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1383.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1384.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1385.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1386.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1387.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1388.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1389.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_139.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1390.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1391.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1392.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1393.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1394.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1395.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1396.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1397.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1398.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1399.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_14.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_140.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1400.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1401.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1402.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1403.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1404.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1405.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1406.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1407.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1408.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1409.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_141.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1410.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1411.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1412.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1413.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1414.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1415.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1416.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1417.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1418.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1419.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_142.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1420.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1421.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1422.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1423.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1424.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1425.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1426.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1427.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1428.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1429.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_143.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1430.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1431.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1432.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1433.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1434.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1435.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1436.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1437.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1438.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1439.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_144.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1440.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1441.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1442.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1443.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1444.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1445.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1446.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1447.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1448.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1449.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_145.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1450.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1451.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1452.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1453.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1454.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1455.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1456.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1457.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1458.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1459.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_146.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1460.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1461.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1462.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1463.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1464.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1465.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1466.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1467.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1468.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1469.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_147.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1470.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1471.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1472.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1473.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1474.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1475.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1476.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1477.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1478.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1479.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_148.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1480.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1481.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1482.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1483.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1484.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1485.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1486.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1487.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1488.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1489.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_149.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1490.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1491.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1492.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1493.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1494.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1495.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1496.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1497.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1498.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1499.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_15.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_150.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1500.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1501.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1502.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1503.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1504.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1505.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1506.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1507.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1508.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1509.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_151.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1510.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1511.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1512.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1513.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1514.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1515.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1516.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1517.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1518.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1519.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_152.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1520.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1521.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1522.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1523.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1524.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1525.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1526.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1527.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1528.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1529.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_153.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1530.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1531.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1532.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1533.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1534.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1535.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1536.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1537.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1538.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1539.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_154.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1540.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1541.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1542.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1543.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1544.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1545.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1546.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1547.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1548.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1549.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_155.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1550.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1551.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1552.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1553.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1554.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1555.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1556.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1557.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1558.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1559.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_156.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1560.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1561.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1562.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1563.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1564.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1565.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1566.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1567.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1568.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1569.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_157.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1570.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1571.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1572.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1573.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1574.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1575.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1576.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1577.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1578.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1579.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_158.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1580.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1581.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1582.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1583.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1584.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1585.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1586.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1587.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1588.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1589.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_159.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1590.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1591.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1592.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1593.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1594.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1595.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1596.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1597.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1598.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1599.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_16.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_160.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1600.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1601.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1602.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1603.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1604.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1605.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1606.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1607.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1608.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1609.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_161.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1610.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1611.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1612.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1613.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1614.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1615.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1616.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1617.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1618.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1619.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_162.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1620.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1621.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1622.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1623.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1624.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1625.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1626.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1627.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1628.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1629.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_163.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1630.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1631.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1632.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1633.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1634.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1635.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1636.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1637.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1638.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1639.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_164.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1640.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1641.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1642.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1643.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1644.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1645.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1646.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1647.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1648.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1649.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_165.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1650.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1651.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1652.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1653.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1654.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1655.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1656.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1657.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1658.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1659.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_166.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1660.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1661.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1662.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1663.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1664.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1665.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1666.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1667.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1668.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1669.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_167.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1670.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1671.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1672.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1673.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1674.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1675.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1676.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1677.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1678.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1679.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_168.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1680.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1681.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1682.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1683.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1684.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1685.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1686.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1687.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1688.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1689.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_169.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1690.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1691.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1692.jpg,0,test
eurosat/2750/AnnualCrop/AnnualCrop_1693.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1694.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1695.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1696.jpg,0,train
eurosat/2750/AnnualCrop/AnnualCrop_1697.jpg,0,val
eurosat/2750/AnnualCrop/AnnualCrop_1698.jpg,0,train
eurosat/2750/Annu
[... cut ...]


===== splits/levir_train_exclude.json =====
{
  "dataset": "ericyu/LEVIRCD_Cropped256",
  "split": "train",
  "reason": "imageA identical to a test tile (possible leakage)",
  "indices": [
    3536,
    3540,
    3546,
    3550,
    6889
  ],
  "md5_imageA": [
    "29ae0d06b7f68da9ca76afb8939b5390",
    "317d2be5a080e0679f7c1629b2bc0065",
    "e6b483e0e39fd08ea865f054625d947c",
    "e5a7387082795889f20c167bd5956e01",
    "c577662d73230e0bd66d291f4551af3d"
  ]
}