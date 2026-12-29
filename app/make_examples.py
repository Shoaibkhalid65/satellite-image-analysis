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
