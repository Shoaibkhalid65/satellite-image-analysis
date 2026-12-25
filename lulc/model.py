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
