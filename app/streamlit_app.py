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
