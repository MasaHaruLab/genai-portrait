from genai_portrait.cli import build_parser


def test_help_parser_builds_without_credentials() -> None:
    parser = build_parser()
    assert parser.prog == "genai-portrait"


def test_edit_accepts_multiple_ordered_inputs() -> None:
    args = build_parser().parse_args(
        [
            "edit",
            "--provider",
            "openai",
            "--input",
            "identity.png",
            "--input",
            "lighting.png",
            "--prompt",
            "Transfer only lighting",
            "--output-dir",
            "runs/example",
        ]
    )
    assert [path.name for path in args.input] == ["identity.png", "lighting.png"]
