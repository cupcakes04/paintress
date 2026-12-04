# Decisions

Newest first. Each entry: what was decided, why, and who decided.
"nicholas" = maintainer decided; "Claude" = Claude proposed and nicholas accepted or didn't object.

## 2026-12-04: Founding decisions

| # | Decision | Why | By |
|---|---|---|---|
| 20 | **Blender + blender-mcp set up** (Windows Blender, MCP server in WSL over mirrored localhost, pinned 2.5.0, telemetry off, local scope). Steps in `dev/setup-blender-mcp.md`. | Real models (motorcycle, rider) instead of hand-coded ones; unlocks the blender backend. | nicholas |
| 19 | **Storyboard checkpoint** for time-based media: key-frame strip with timings and camera moves, approved before full production. | Both vendored video skills have one; changes are cheap there. | Claude (nicholas deferred) |
| 18 | **Kit check (step 0)**: know available tools before routing; `vendor/INDEX.md` is the capability map; check sourcing/generation tools before hand-making assets. | Claude is the department and must know its tools; nearly hand-coded a rider that blender-mcp could source. | nicholas |
| 17 | aras-showcase look: **variant A (faithful Eva)**. | Colour carries the story: orange = machine, green = agreement. | nicholas |
| 16 | Before style/storyboard decisions on a canvas job, **consult vendored craft guides** (shotcraft aesthetic rules + shot cards, Lemo DIRECTOR/TECHNIQUE/STYLE). | Claude acts as the art department; the vendored knowledge is the point of vendoring. | nicholas raised it |
| 15 | Taste references are **not saved globally** (no "nicholas likes X" file). They live in each job's Brief; a look becomes a style pack only when picked again. | Keep defaults neutral; references come in per job, in chat. | nicholas |
| 14 | `docs/` renamed to **`dev/`**. | Maintainer's habit. | nicholas |
| 13 | First real job: **aras-showcase** (`canvas/aras-showcase/`), a private showcase of nicholas's Aras project, to test Paintress end to end. | Real project, real assets, no audience pressure. | nicholas |
| 12 | Maintainer's jobs live in **`canvas/<job>/`**. Past outputs are **not** read by default; learning carries over only through recipes and style packs, promoted deliberately. Reusing a recipe still requires one departing variant. Media in `canvas/*/assets` and `out` are git-ignored. | Avoid both failure modes: sameness from habitual copying, and no learning at all. | nicholas (folder, concern), Claude (mechanism) |
| 11 | Taste comes in as **references** (games, films, sites the user likes), not design vocabulary. The art department extracts qualities, makes variants. Borrow qualities, never characters/logos/UI/artwork. | Non-designers can name what they like but not why; references strongly shape the result. | nicholas raised it, Claude designed it |
| 10 | **Grill on intent, not on craft.** Active, multi-round questioning with assumptions stated out loud; checkpoints after Brief, route, first draft, and any surprise. | Maintainer dislikes ambiguity; productive friction beats silent assumptions. | nicholas |
| 9 | Project state and working agreement live **in the repo** (`CLAUDE.md`, this file), not in Claude's memory. | Visible, versioned, shared with any future contributor. | nicholas |
| 8 | Keep Remotion submodule despite ~600 MB. | Disk is cheap; may be needed for longer edits. | nicholas |
| 7 | Licence: **MIT**, copyright nicholas. Don't relicense to match CC BY-NC sources; hand off to them instead of copying. | NC would block any work/commercial use of Paintress; hand-off has zero friction. | nicholas |
| 6 | v1 backends: **web-interactive** and **manim**; everything else stubbed. | Fastest feedback loops, shareable without installs. Not chosen by domain. | Claude (nicholas deferred) |
| 5 | Every job declares **truth**: data-true / model-true / illustrative. | Prevents plausible-looking but fake visuals of real results. | Claude |
| 4 | The **Brief** (one YAML file) is the contract between core and backends. | Makes the layers swappable and the intent checkable. | Claude |
| 3 | Three layers: **core** (intent, product) / **backends** (engines) / **styles** (art direction). | Product side and art side can be cleanly decoupled. | nicholas's idea |
| 2 | Vendor engines and existing skills as **shallow submodules** in `vendor/`, reference only; existing skills are used via hand-off, not copied. | Local source to read; no runtime dependency; avoids maintaining others' catalogues. | nicholas (submodules), Claude (hand-off) |
| 1 | Package as a **Claude Code plugin**. Own toolkit first, good enough to publish. | Easy to install and share later. | nicholas |

## Open questions

- The default palette hasn't been checked for colour-blind safety yet.
- Do hand-off backends need a translation layer from the Brief to each skill's own format, or is the Brief enough?
- Where a user's own reusable style packs live (their project vs a personal folder).
