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
