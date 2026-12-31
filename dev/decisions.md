# Decisions

Newest first. Each entry: what was decided, why, and who decided.
Older entries keep the names used then (`plugin/`, `CLAUDE.md`). "user" = maintainer decided; "Claude" = Claude proposed and the user accepted or didn't object.

## 2026-12-31: two modes, explain and feel

| # | Decision | Why | By |
|---|---|---|---|
| 55 | The `canvas/` loop becomes **its own skill, beside Paintress and not inside it**, written after `which-time` is finished, from what that piece proves. | Explaining and feeling stay apart (decision 48); a skill written before anything is tried would only be tidier notes. | user (a skill, separate), Claude (after the first piece) |
| 54 | `which-time` goes **back to Google Flow, by hand**; Higgsfield is parked for scaling up. Supersedes decision 53, restores 51. | It is only a test, and Flow is already paid for. | user |
| 53 | `which-time` moves to **Higgsfield**; Google Flow is parked. Supersedes decision 51. | It has an official connector, so the agent can run the loop itself; none was found for Flow. Cost: a paid plan, where Flow was already covered. | user |
| 52 | **Agents argue before agreeing, unprompted** (`AGENTS.md`), in both modes: verdict, strongest real objection, ask for the reason, hold until a new one, then commit and log it. Not added to the shipped skill. | "Friction is welcome" didn't produce any: it named no trigger and nothing visible to check. The user shouldn't have to ask for pushback. | user (the gap), Claude (the mechanism) |
| 51 | `which-time` uses **Google Flow through the user's existing AI Pro plan**, not a new Higgsfield subscription. Tool details stay in the piece's `notes.md`. | Already paid for, and the allowance covers the whole run. | user has the plan, Claude proposed the tool |
| 50 | First `canvas/` piece: **`which-time`**, a scene of about 20 s adapted from the user's own story, filmed from inside a fridge. Funny and a bit lonely leads; the unease arrives afterwards. | Small enough for a first run, and only the user knows how it should feel, so his critique means something. A Bad Apple remake was dropped. | Claude proposed, user agreed |
| 49 | Jobs folder `canvas/` renamed **`chroma/`** (explain); **`canvas/`** now holds the new feel mode. Updates decisions 12, 13, 33 and 47: read `canvas/` there as `chroma/`. | Two modes need two folders. | user |
| 48 | **Explaining and feeling are separate modes.** Paintress (the skill) stays about understanding; generative film is its own loop in `canvas/`, outside the skill. Move something across only once a real piece proves it useful. | Mixing them would muddy the Brief, which starts from a takeaway. | user |

## 2026-12-22: move to Windows, model-neutral

| # | Decision | Why | By |
|---|---|---|---|
| 47 | **Blender route proven on Windows** by `canvas/blender-smoke/` (Poly Haven chair + HDRI, lit, EEVEE render, GLB export). Poly Haven had to be switched on in the add-on first. The MCP server didn't connect because `uv` was installed after the client started (restart the client); `canvas/blender-smoke/src/bl.py` drives the add-on socket directly as a fallback. Still no `backends/blender.md`: it waits for a real job (decision 6). | Setup was only checked by version numbers; a run found the gaps. | Claude |
| 46 | `CLAUDE.md` renamed **`AGENTS.md`**, and no `CLAUDE.md` is kept. Wording made agent-neutral. Updates decision 9. | One instruction file for every agent. Claude Code (2.1.277+) reads `AGENTS.md` itself when there is no `CLAUDE.md`. | user |
| 45 | **Plugin packaging removed**; Paintress is a plain skill folder, **`skills/paintress/`**, copied into whichever agent's skills folder. Icon kept in `dev/icon/icon.png` and shown in the README. Supersedes decisions 1, 27 and the plugin parts of 31. No version number any more. | The user wants to be model-free; the plugin only served Claude Code. Cost: no one-command install or automatic updates. | user |
| 44 | The repo is worked on **natively in Windows** (`D:\Projects\paintress`; not under `D:\gdrive`, which syncs to Google Drive), no longer in WSL. Blender MCP is registered in **`.mcp.json`** (`uvx`, pinned 2.5.0, telemetry off); the WSL wrapper is kept but unused. Supersedes the WSL part of decision 20. | Blender (and possibly AutoCAD later) runs on Windows; no cross-system networking or temp-path workaround. | user |

## 2026-12-06: 3D geometry sources, pitching, palette

| # | Decision | Why | By |
|---|---|---|---|
| 43 | A user's own style packs live **in their project** (`<project>/paintress/styles/`), like recipes; no personal/global folder. | A look comes back on purpose (decision 15); packs travel with the project. | user |
| 42 | **Blind judging against a reference stays inside the blender-by-parts hand-off**, not in core `review.md`. Revisit if a public job needs a quality bar against a reference. | Cost (28 of 34 agents on his engine were judges or inspectors); decision 25 already offers an independent reviewer for jobs that ship. | Claude |
| 41 | `routing.md` gains 3D rows as ◻ hand-off stubs (text-to-cad, blender-by-parts, blender-to-web) and a geometry tie-breaker (real CAD → import; fit/motion → exact CAD; looks only → meshes). Backend files wait for a job. | Routing knows the options now; proving them needs a run (decision 28). | Claude |
| 40 | **Default palette fixed and measured**: series reordered and purple `#8250DF` → `#9A3FC9`; adjacent pairs ΔE ≥ 19.9 under protan/deutan on light and dark; a 3-colour `series_any_pair` set for scatter and maps; good/bad needs an icon or label. Measured with the dataviz skill's validator. | It failed: green↔orange adjacent (ΔE 5.6 deutan), blue↔purple hard to tell apart even with full colour vision. | Claude |
| 39 | **Pitch 2–3 directions at routing** (each: what the viewer sees, deciding frame, form and backend, cost, what it gives up; one may go beyond the literal request), recommend one, the user picks. Replaces "one route + runner-up"; Brief `route.runner_up` → `route.pitched`. Added before a job used it, so it's listed in `dev/unproven.md`. | The user can't propose what he doesn't know is possible; the kit only helps if the pitch draws on it. | user |
| 38 | CLAUDE.md: the maintainer's background is for pitching explanations, not for predicting what he'll make. | Claude leaned on one past job and his field to guess his future jobs; his work varies. | user |
| 37 | Vendored **text-to-cad** (earthtojake, MIT) as `vendor/skills/text-to-cad`. We use its `cad`, `render` and `robot-simulation` skills; the manufacturing, PCB and fabrication skills are out of scope. | Real CAD (exact solids, joints, exact interference, GLB/STEP/URDF) for objects that must be correct: the CAD-first route, already packaged. Searched alternatives: build123d-mcp and agentcad (lower level, covered), Zoo (paid key, proprietary language), blender-modeler (weaker), EL4CTEO/blender-skills (craft pack, not a pipeline). | user |
| 36 | Vendored **blender-to-web** (cth9191, MIT; from a video on the method) as `vendor/skills/blender-to-web`: `blender-by-parts` (invented detailed objects built from a numbers file by parallel agents, judged blind) and `blender-to-web` (any Blender model to a three.js page). Not redundant with blender-mcp (live single assets) or lemo/shotcraft (look, promo shots); its overlap is with Paintress core (own intake, contracts, judges). | Fills the "original detailed 3D object" and "3D model on a page, pulled apart" gaps. Hand-off plus knowledge source, per decision 2. | user |
| — | Geometry source follows the Brief's truth: real CAD if it exists (never re-modelled), text-to-cad when fit/motion must hold, blender-by-parts for looks-only hero objects. Table in `vendor/INDEX.md`. No backend or recipe until a job needs it. | Blender is meshes for appearance; CAD is exact solids. Pick by what must be true. | Claude |

## 2026-12-04: Founding decisions

| # | Decision | Why | By |
|---|---|---|---|
| 35 | **Plugin icon: variant D "merged dark"** (crimson painted stroke under a gold stroke of light, embers, on oxblood-black). Painted in code (`dev/icon/make_icons.py`); qualities from the user's references, no source artwork or characters. | The user's pick after A–K. | user |
| 34 | **Portrait videos are committed** (finals only, ~14 MB each). | The user wants the finals in the repo; music licence covers use inside a video. | user |
| 34 | **Portrait stays git-ignored** (briefly committed, then reversed). Default for future large jobs too: finals live on disk; the repo keeps sources, notes and build scripts. | Keep the public repo light. | user |
| 33 | No top-level `portrait/`: each job has **`canvas/<job>/portrait/`** with the finals only (e.g. MP4s); builds stay in `out/`, the build script in the job. Skill's job-folder layout gained `portrait/`. Videos git-ignored by default. | One self-contained place per job; no duplicated build output. | user |
| 32 | `showcase/` renamed **`portrait/`**. | The user's name for the folder of finished pieces. | user |
| 31 | Dev docs: `dev/setup-plugin.md` (maintainer works in the IDE here, local scope; release checklist; trigger test), `dev/unproven.md` (claims no job has exercised). | Keep the workflow and the gaps visible. | user |
| 30 | Promoted: recipe `showcase--web-interactive--decision-timeline` (minimal, tested skeleton) and style pack `phosphor-hazard`. Not promoted: the Blender rider recipe (its lessons live in the kit index). | First job's learning carried forward deliberately. | user |
| 29 | `showcase/<job>/`: finished pieces, self-contained (`build.sh` bundles the player with only its assets). Videos and the web build are git-ignored (size; music licence covers use in video, not redistribution). | A place to see results that doesn't depend on job internals. | user (folder), Claude (contents) |
| 28 | Manim backend tested with a committed fixture (`dev/tests/manim/main.py`); `manim.md` fixed: uv + `--media_dir` commands, font registration (silent fallback otherwise), duration-aware contact sheet, measured timings. | Backends should be proven by a run, not described from memory. | user ("can test") |
| 27 | Plugin lives in **`plugin/`**; the marketplace points at `./plugin`. Icon added. | Installing from the repo root copied 1.3 GB (vendor/, canvas/) into every install; now 144 KB. Tested: validate passes, install works, the skill auto-triggers on a plain request (headless, plan mode, $0.30). | Claude (found in the packaging test the user asked for) |
| 26 | **Kit plan** at routing: `deep` / `outs` / `not_used` (with reasons) in the Brief; revisit on failure. | Can't read every tool up front, but the depth decision should be explicit, with fallbacks named. | user |
| 25 | Independent (clean-context) reviewer: **not required for private jobs**; offer it for jobs that ship or go public. Self-review is always labelled as such. | Cost vs value; vendor checklists still run as self-review. | user |
| 24 | aras-showcase sound v2: Freesound CC0 Foley + Mixkit music on a librosa beat grid, music/engine tape-stop on the world clock; synthesis only with a stated reason. | v1 broke shotcraft S1/S4. | user ("redo"), Claude (craft) |
| 23 | **Vendor pass** added to review (`references/review.md` 2b): run each consulted vendor's own review checklist, log a result table in the job notes. | Consulting guidance at decision time isn't enough; the sound pass skipped two rule sets until asked. | Claude proposed, user agreed to the redo |
| 22 | aras-showcase sound: **synthesised SFX** (lock-on click, warning tone, brake pulse, stamp) made in code; music only if a CC0 track is easy to find. | The user wants to try sound; synthesis has no licence friction and no sourcing step. | Claude (user: "try a bit") |
| 21 | aras-showcase models: Poly Pizza sport bike + Quaternius rider + helmet, posed and mounted with the real Aras CAD in Blender, exported to one GLB. | Real models beat hand-coded ones; Blender is the place to pose and mount. | Claude (craft) |
| 20 | **Blender + blender-mcp set up** (Windows Blender, MCP server in WSL over mirrored localhost, pinned 2.5.0, telemetry off, local scope). Steps in `dev/setup-blender-mcp.md`. | Real models (motorcycle, rider) instead of hand-coded ones; unlocks the blender backend. | user |
| 19 | **Storyboard checkpoint** for time-based media: key-frame strip with timings and camera moves, approved before full production. | Both vendored video skills have one; changes are cheap there. | Claude (user deferred) |
| 18 | **Kit check (step 0)**: know available tools before routing; `vendor/INDEX.md` is the capability map; check sourcing/generation tools before hand-making assets. | Claude is the department and must know its tools; nearly hand-coded a rider that blender-mcp could source. | user |
| 17 | aras-showcase look: **variant A (faithful Eva)**. | Colour carries the story: orange = machine, green = agreement. | user |
| 16 | Before style/storyboard decisions on a canvas job, **consult vendored craft guides** (shotcraft aesthetic rules + shot cards, Lemo DIRECTOR/TECHNIQUE/STYLE). | Claude acts as the art department; the vendored knowledge is the point of vendoring. | user raised it |
| 15 | Taste references are **not saved globally** (no "the user likes X" file). They live in each job's Brief; a look becomes a style pack only when picked again. | Keep defaults neutral; references come in per job, in chat. | user |
| 14 | `docs/` renamed to **`dev/`**. | Maintainer's habit. | user |
| 13 | First real job: **aras-showcase** (`canvas/aras-showcase/`), a private showcase of the user's Aras project, to test Paintress end to end. | Real project, real assets, no audience pressure. | user |
| 12 | Maintainer's jobs live in **`canvas/<job>/`**. Past outputs are **not** read by default; learning carries over only through recipes and style packs, promoted deliberately. Reusing a recipe still requires one departing variant. Media in `canvas/*/assets` and `out` are git-ignored. | Avoid both failure modes: sameness from habitual copying, and no learning at all. | user (folder, concern), Claude (mechanism) |
| 11 | Taste comes in as **references** (games, films, sites the user likes), not design vocabulary. The art department extracts qualities, makes variants. Borrow qualities, never characters/logos/UI/artwork. | Non-designers can name what they like but not why; references strongly shape the result. | user raised it, Claude designed it |
| 10 | **Grill on intent, not on craft.** Active, multi-round questioning with assumptions stated out loud; checkpoints after Brief, route, first draft, and any surprise. | Maintainer dislikes ambiguity; productive friction beats silent assumptions. | user |
| 9 | Project state and working agreement live **in the repo** (`CLAUDE.md`, this file), not in Claude's memory. | Visible, versioned, shared with any future contributor. | user |
| 8 | Keep Remotion submodule despite ~600 MB. | Disk is cheap; may be needed for longer edits. | user |
| 7 | Licence: **MIT**, copyright holder as in LICENSE. Don't relicense to match CC BY-NC sources; hand off to them instead of copying. | NC would block any work/commercial use of Paintress; hand-off has zero friction. | user |
| 6 | v1 backends: **web-interactive** and **manim**; everything else stubbed. | Fastest feedback loops, shareable without installs. Not chosen by domain. | Claude (user deferred) |
| 5 | Every job declares **truth**: data-true / model-true / illustrative. | Prevents plausible-looking but fake visuals of real results. | Claude |
| 4 | The **Brief** (one YAML file) is the contract between core and backends. | Makes the layers swappable and the intent checkable. | Claude |
| 3 | Three layers: **core** (intent, product) / **backends** (engines) / **styles** (art direction). | Product side and art side can be cleanly decoupled. | the user's idea |
| 2 | Vendor engines and existing skills as **shallow submodules** in `vendor/`, reference only; existing skills are used via hand-off, not copied. | Local source to read; no runtime dependency; avoids maintaining others' catalogues. | user (submodules), Claude (hand-off) |
| 1 | Package as a **Claude Code plugin**. Own toolkit first, good enough to publish. | Easy to install and share later. | user |

## Open questions

- Do hand-off backends need a translation layer from the Brief to each skill's own format, or is the Brief enough? Needs the first hand-off job to answer.
- The feel skill (decision 55) needs a name, and `chroma/` and `canvas/` may not say clearly enough which is which. Settle both when the skill is written.
