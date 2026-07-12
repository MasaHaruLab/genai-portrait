from PIL import Image

from genai_portrait.inspection import contact_sheet


def test_contact_sheet_is_created(tmp_path) -> None:
    first = tmp_path / "first.png"
    second = tmp_path / "second.png"
    output = tmp_path / "sheet.jpg"
    Image.new("RGB", (20, 10), "white").save(first)
    Image.new("RGB", (10, 20), "black").save(second)

    contact_sheet([first, second], output, tile_size=64)

    assert output.is_file()
    assert Image.open(output).size == (200, 160)
