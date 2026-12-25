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
