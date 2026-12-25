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
