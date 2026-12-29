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
