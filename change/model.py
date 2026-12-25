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
