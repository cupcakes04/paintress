<img src="dev/icon/icon.png" alt="Paintress icon" width="160">

# Paintress

> Draft. Expect everything here to change after the first few real jobs.

Paintress helps people who are technical but not designers make visual work with an AI agent.
You bring what it should say or how it should feel. The agent carries the craft.

It has two modes, each its own agent skill (plain Markdown, for Claude Code, Codex and other AI
agents that read `SKILL.md`):

| Mode | The viewer should | For example | State |
|---|---|---|---|
| **Paintress Chroma** | **understand** something | an explainer animation, an interactive slide, a data replay, a 3D demo | v1, used on one real job |
| **Paintress Canvas** | **feel** something | a mood piece, a music video, a scene from a story | written from one finished film, not yet used on a second; music and mood pieces only lightly tested |

They are kept apart on purpose. Chroma starts from a takeaway and can be checked against facts. Canvas
starts from a half-formed thought and is judged by whether it lands. If you want both, pick the one
that leads.

## Paintress Chroma: explain

You say what the viewer should understand. Chroma works out how to show it, what it needs from
you, and builds it.

### Three layers, cleanly separated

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
Chroma questions you hard about what must be communicated. It challenges vague
takeaways, names contradictions and states its assumptions for you to correct, because
ambiguity there wastes the whole build. On looks, it asks for **references** (a game,
film or site you like) rather than design vocabulary, turns them into a style, and
shows two or three variants for you to pick. It never asks you to choose a font or a hex code.

## Paintress Canvas: feel

You bring a thought, the agent directs, a generative video model renders, and you judge:

```mermaid
flowchart LR
    I["Intent<br/>argued out,<br/>one page"] --> W["Words<br/>every line<br/>and sound"] --> S["Stills<br/>people,<br/>places"] --> R["Rough<br/>stand-ins,<br/>almost free"] --> G["Scenes<br/>one yes<br/>each"] --> D["Full draft<br/>you, then a<br/>fresh critic"]
    D -- "the story fails" --> W
    D -- "a clip fails" --> G
    D --> F["Final<br/>full quality,<br/>checked again"]
```

- **The agent argues before agreeing**, without being asked. You decide, and both sides are written down.
- **Your eyes and ears are the final check.** You watch first. A fresh critic's list gets sorted, and you decide.
- **You set a spending limit** and say yes once per scene, not once per render.
- **Tools are replaceable.** The intent and your rulings are the part that lasts.

## Status

| Piece | State |
|---|---|
| Chroma: core pipeline (`skills/paintress-chroma/`) | v1, tested end to end on one real job (`chroma/aras-showcase/`) |
| Backend: `web-interactive` | used: 3D showcase + frame-captured trailer |
| Backend: `manim` | tested (`dev/tests/manim/main.py`): install, data-driven scene, renders, previews |
| Blender (via blender-mcp) | asset stage working (setup: `dev/setup-blender-mcp.md`) |
| Other backends | stubs, listed in the routing table |
| Recipes | `showcase--web-interactive--decision-timeline` |
| Style packs | `default`, `phosphor-hazard` |
| Canvas (`skills/paintress-canvas/`) | rewritten from its first finished piece (`canvas/what-else/`); some steps are still guesses, marked in the skill |
| Known gaps | `dev/unproven.md` |

## Install

Copy `skills/paintress-chroma/`, `skills/paintress-canvas/` or both into the folder your agent reads skills from:

| Agent | All your projects | One project |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.agents/skills/` | `.agents/skills/` |

Then ask for a visual in plain words, or invoke a skill by name. Only Chroma has been tested,
and only with Claude Code, before it was renamed from `paintress`. Other agents: point them at `SKILL.md`.

## Repo layout

```
AGENTS.md              instructions for AI agents working on this repo
.mcp.json              Blender MCP server for Claude Code
skills/                the two skills; the only folders you install
  paintress-chroma/    explain mode: core, backends, styles, recipes
  paintress-canvas/    feel mode: one file, the loop
chroma/                the maintainer's own explain jobs (not shipped)
canvas/                the maintainer's own feel pieces (not shipped)
dev/                   decisions, setup guides, scripts (not shipped)
vendor/                git submodules: engine and skill sources, for reference only
                       (not needed to use the skills, see vendor/README.md)
```

## Licence

MIT for this repo's own files. Vendored projects keep their own licences, see
[vendor/README.md](vendor/README.md).
