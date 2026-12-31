# chroma/

The maintainer's own chroma jobs, one folder each (`chroma/<job-slug>/`, layout as
in `skills/paintress-chroma/SKILL.md` → Job folder). These jobs **explain** something; pieces made
to be felt live in `canvas/`.

## Don't learn from this folder by default

These are **raw outputs, not templates**. When starting a new job, don't open other
jobs here for inspiration unless the user asks. Copying past outputs by habit makes
every job look the same.

Learning goes through two deliberate channels instead:

| Channel | What gets promoted | Where |
|---|---|---|
| Recipe | *How* a job was solved: questions that mattered, routing, structure, pitfalls | `skills/paintress-chroma/recipes/` |
| Style pack | A *look* the user explicitly picked and wants to reuse | `skills/paintress-chroma/styles/` |

A job's `notes.md` ends with a "promote?" line saying what, if anything, should become
a recipe or a pack. Promotion happens only after the user agrees.

## What's committed

Inside each job, `portrait/` holds only the finals (what you'd hand over); builds and
renders stay in `out/`, sources in `src/`, inputs in `assets/`.

`brief.yaml`, `notes.md`, `src/` and any `build.sh` are committed. `assets/`, `out/` and the
contents of `portrait/` are git-ignored: they may hold large renders, personal footage or third-party media,
and this repo may go public.
