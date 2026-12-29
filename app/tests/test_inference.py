import io
import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import inference  # noqa: E402


def noise(width, height, seed=0):
    rng = np.random.default_rng(seed)
    return Image.fromarray(rng.integers(0, 256, (height, width, 3), dtype=np.uint8))


def test_lulc_top3():
    top = inference.predict_lulc(noise(64, 64))
    assert len(top) == 3 and top[0][1] >= top[1][1] >= top[2][1]
    assert sum(p for _, p in top) <= 1 + 1e-5


def test_lulc_all_probabilities_sum_to_one():
    model, meta = inference.load_lulc()
    x = inference.eval_transform(meta["img_size"])(noise(64, 64))[None]
    with inference.torch.inference_mode():
        assert model(x).softmax(1).sum().item() == pytest.approx(1, abs=1e-5)


@pytest.mark.parametrize("size", [(100, 80), (256, 256), (300, 520)])
def test_change_shapes_and_mask(size):
    prob, mask, percent = inference.predict_change(noise(*size), noise(*size, seed=1))
    assert prob.shape == mask.shape == (size[1], size[0])
    assert mask.dtype == np.uint8 and set(np.unique(mask)) <= {0, 1}
    assert 0 <= percent <= 100


def test_threshold_comes_from_checkpoint():
    assert inference.load_change()[1]["threshold"] == pytest.approx(0.39)


def test_size_mismatch():
    with pytest.raises(ValueError, match="sizes differ"):
        inference.predict_change(noise(64, 64), noise(65, 64))


@pytest.mark.parametrize("fmt,size", [("GIF", (10, 10)), ("PNG", (2049, 10))])
def test_bad_uploads(fmt, size):
    buffer = io.BytesIO()
    noise(*size).save(buffer, fmt)
    with pytest.raises(ValueError):
        inference.load_image(buffer.getvalue())


def test_unreadable():
    with pytest.raises(ValueError):
        inference.load_image(b"not an image")
