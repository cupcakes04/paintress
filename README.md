<img src="dev/icon/icon.png" alt="Paintress icon" width="160">

# Paintress

> Draft. Expect everything here to change after the first few real jobs.

Paintress is an agent skill (plain Markdown, for Claude Code, Codex and
other AI agents that read `SKILL.md`) for making visuals that **communicate something**:
an explainer animation, an interactive slide, a data replay, a 3D demo, a short film,
a game-like toy. You say what the viewer should understand. Paintress works out how
to show it, what it needs from you, and builds it.

It is built for people who are technical but not designers. You are the expert on
the *content*. Paintress carries the *craft*.

## The idea: three layers, cleanly separated

```mermaid
flowchart TB
    CORE["<b>CORE</b> (the producer)<br/>intake → brief → route → assets → review<br/>medium-agnostic, style-agnostic"]
    NOTE["you work here<br/>questions you can answer:<br/>audience, takeaway, data, venue"]

    BACKENDS["<b>BACKENDS</b> (the crew)<br/>one per medium / engine<br/>web, manim, remotion, ..."]
    STYLES["<b>STYLES</b> (the art department)<br/>palette, type, motion, mood<br/>engine-agnostic tokens"]

    CORE -- "a Brief (one YAML file)" --> BACKENDS
    STYLES --> BACKENDS
    NOTE -.- CORE

    classDef note fill:none,stroke:none,font-style:italic
    class NOTE note
```

- **Core**: asks only what a non-designer can answer: who it's for, what they
  should take away, where it will be shown, how true it must be to real data. Writes
  that down as a **Brief**, picks a form and a backend, negotiates assets, and reviews
  the output against the Brief.
- **Backends**: turn a Brief + a Style into an artifact. Each knows one engine's
  idioms, render commands and pitfalls. Some backends hand off to existing skills
  (e.g. pixelfx, video-shotcraft) instead of building from scratch.
- **Styles**: art direction as data, so the same look can apply to a Manim video and
  a web page. You never have to author one: you pick from rendered variants.

The design rule that follows from "not a designer": **grill on intent, show for taste.**
Paintress questions you hard about what must be communicated. It challenges vague
takeaways, names contradictions and states its assumptions for you to correct, because
ambiguity there wastes the whole build. On looks, it asks for **references** (a game,
film or site you like) rather than design vocabulary, turns them into a style, and
shows two or three variants for you to pick. It never asks you to choose a font or a hex code.

## Status

| Piece | State |
|---|---|
| Core pipeline (`skills/paintress/`) | v1, tested end to end on one real job (`chroma/aras-showcase/`) |
| Backend: `web-interactive` | used: 3D showcase + frame-captured trailer |
| Backend: `manim` | tested (`dev/tests/manim/main.py`): install, data-driven scene, renders, previews |
| Blender (via blender-mcp) | asset stage working (setup: `dev/setup-blender-mcp.md`) |
| Other backends | stubs, listed in the routing table |
| Recipes | `showcase--web-interactive--decision-timeline` |
| Style packs | `default`, `phosphor-hazard` |
| Known gaps | `dev/unproven.md` |

## Install

Copy `skills/paintress/` into the folder your agent reads skills from:

| Agent | All your projects | One project |
|---|---|---|
| Claude Code | `~/.claude/skills/paintress/` | `.claude/skills/paintress/` |
| Codex | `~/.agents/skills/paintress/` | `.agents/skills/paintress/` |

Then ask for a visual in plain words, or invoke the skill by name. Tested with Claude
Code only so far. Other agents: point them at `SKILL.md`.

## Repo layout

```
AGENTS.md              instructions for AI agents working on this repo
.mcp.json              Blender MCP server for Claude Code
skills/paintress/      the skill: core, backends, styles, recipes; the only folder you install
chroma/                the maintainer's own Paintress jobs (not shipped); each has portrait/ for its finals
canvas/                a separate mode: pieces made to be felt, not to explain (not shipped, not part of the skill)
dev/                   decisions, setup guides, scripts (not shipped)
vendor/                git submodules: engine and skill sources, for reference only
                       (not needed to use the skill, see vendor/README.md)
```

## Licence

MIT for this repo's own files. Vendored projects keep their own licences, see
[vendor/README.md](vendor/README.md).
