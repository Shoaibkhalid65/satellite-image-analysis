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
