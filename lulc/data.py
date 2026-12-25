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
