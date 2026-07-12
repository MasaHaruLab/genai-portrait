# GenAI Portrait Skill

GenAI Portrait Skill helps vision-capable AI agents edit portraits and headshots as coherent photographs rather than isolated collections of pixels.

The intended scope includes background adaptation, relighting, ID-photo preparation, cleanup, reframing, wardrobe adjustments, restrained appearance changes, and other portrait-specific edits. A difficult request such as moving a bright white-background headshot onto a black website is treated as a photographic transformation: the background, subject lighting, color, edge behavior, and visual separation must all agree.

This repository is currently scaffolded. The CLI and canonical agent skill will be added in the next development phase.

## Design Direction

- Define success through identity preservation, photographic coherence, and artifact-free output.
- Let a vision-capable agent inspect candidates and choose whether to accept, retry, switch models, or revise prompts.
- Use generative models for semantic image edits.
- Keep local Python processing auditable and limited to artifacts, masks, alpha compositing, manifests, and inspection views.
- Treat user portraits as private data. Public examples use synthetic subjects.

## Planned Agent Installation

The repository will expose one canonical Markdown skill under `skills/`. A human will be able to give this GitHub repository URL to Codex, Claude Code, Cursor, OpenCode, or another coding agent and ask it to install the root skill into the workspace's existing discovery chain.

## License

MIT
