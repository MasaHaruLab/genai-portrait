import json

from PIL import Image

from genai_portrait.artifacts import write_manifest


def test_manifest_uses_relative_paths_and_declares_no_rgb_change(tmp_path) -> None:
    inputs = tmp_path / "inputs"
    prompts = tmp_path / "prompts"
    outputs = tmp_path / "outputs"
    for directory in (inputs, prompts, outputs):
        directory.mkdir()
    source = inputs / "source.png"
    output = outputs / "candidate.png"
    prompt = prompts / "prompt.txt"
    Image.new("RGB", (4, 4), "white").save(source)
    Image.new("RGB", (4, 4), "black").save(output)
    prompt.write_text("Preserve identity.\n")

    path = write_manifest(tmp_path, "openai", "gpt-image-2", [source], prompt, output)
    data = json.loads(path.read_text())

    assert data["inputs"][0]["path"] == "inputs/source.png"
    assert data["artifacts"][0]["path"] == "outputs/candidate.png"
    assert data["python_processing"]["rgb_modified_by_python"] is False
    assert str(tmp_path) not in path.read_text()
