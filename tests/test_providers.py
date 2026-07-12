import pytest

from genai_portrait.providers import _aspect_ratio, _gemini_size, _mime_type


def test_gemini_size_and_aspect_ratio_are_both_derived() -> None:
    assert _gemini_size("2048x3072") == "2K"
    assert _aspect_ratio("2048x3072") == "2:3"


def test_mime_type_supports_webp_and_rejects_unknown() -> None:
    from pathlib import Path

    assert _mime_type(Path("portrait.webp")) == "image/webp"
    with pytest.raises(ValueError, match="Unsupported Gemini input"):
        _mime_type(Path("portrait.heic"))
