import numpy as np
import pytest
from PIL import Image

from genai_portrait.compositing import apply_alpha


def test_apply_alpha_preserves_every_rgb_pixel(tmp_path) -> None:
    rgb = np.array([[[10, 20, 30], [40, 50, 60]], [[70, 80, 90], [100, 110, 120]]], dtype=np.uint8)
    mask = np.array([[0, 64], [128, 255]], dtype=np.uint8)
    image_path = tmp_path / "image.png"
    mask_path = tmp_path / "mask.png"
    output_path = tmp_path / "output.png"
    Image.fromarray(rgb, mode="RGB").save(image_path)
    Image.fromarray(mask, mode="L").save(mask_path)

    apply_alpha(image_path, mask_path, output_path)

    result = np.asarray(Image.open(output_path))
    np.testing.assert_array_equal(result[..., :3], rgb)
    np.testing.assert_array_equal(result[..., 3], mask)


def test_apply_alpha_rejects_implicit_color_conversion(tmp_path) -> None:
    image_path = tmp_path / "palette.png"
    mask_path = tmp_path / "mask.png"
    Image.new("P", (2, 2)).save(image_path)
    Image.new("L", (2, 2), 255).save(mask_path)

    with pytest.raises(ValueError, match="requires RGB or RGBA"):
        apply_alpha(image_path, mask_path, tmp_path / "output.png")
