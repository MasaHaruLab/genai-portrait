# GenAI Portrait Skill

## Repository Purpose

This repository provides an AI-agent skill and artifact-producing CLI for coherent portrait and headshot editing with generative image models.

## Working Environment

Use a project-local uv environment:

```bash
uv venv .venv
uv pip install --python .venv/bin/python -e '.[dev]'
.venv/bin/python -m pytest -v
```

The default test suite must remain offline. Live provider tests require explicit opt-in and real credentials supplied through environment variables.

## Project Boundaries

- `src/genai_portrait/` contains reusable package logic.
- `scripts/` contains thin user-facing wrappers.
- `skills/` exposes exactly one canonical root skill.
- `docs/working.md` records meaningful changes, validation, and lessons.
- Python may manage artifacts, masks, alpha channels, manifests, and inspection views. Python must not simulate or alter portrait lighting in RGB pixels.
- Generative models perform semantic portrait edits. A vision-capable agent owns visual review and iteration decisions.

## Public Safety

Never commit private portraits, API keys, private prompts, absolute local paths, concrete 1Password references, raw provider payloads, or user-generated run directories. Public examples must use synthetic subjects and fake credentials.

Before handoff, run offline tests, CLI smoke checks, and a privacy scan. Update `docs/working.md` with the result.

## Git Workflow

Use `master` as the default branch. Keep commits focused. Do not merge implementation and generated demonstrations into the same change.
