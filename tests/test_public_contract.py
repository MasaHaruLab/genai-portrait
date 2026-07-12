from pathlib import Path


ROOT = Path(__file__).parents[1]


def test_required_public_files_exist() -> None:
    required = [
        "AGENTS.md",
        "README.md",
        ".env.example",
        "docs/prd.md",
        "docs/rfc.md",
        "docs/test.md",
        "docs/working.md",
        "skills/skill_genai_portrait.md",
    ]
    assert all((ROOT / path).is_file() for path in required)


def test_exactly_one_root_skill_is_exposed() -> None:
    assert [path.name for path in (ROOT / "skills").glob("*.md")] == ["skill_genai_portrait.md"]


def test_readme_points_to_root_skill() -> None:
    assert "skills/skill_genai_portrait.md" in (ROOT / "README.md").read_text()
