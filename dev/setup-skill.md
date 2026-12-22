# Using and shipping the skill

## How the maintainer works
Work happens inside this repo, with any AI agent. `AGENTS.md` points the agent at
`skills/paintress/SKILL.md`, so nothing needs installing here. Jobs live in `canvas/<job>/`
(link or copy a project's material in there), finished deliverables go to `canvas/<job>/portrait/`.

`AGENTS.md` is read directly by Codex and by Claude Code 2.1.277 or later. Claude Code only does so
when the folder has no `CLAUDE.md`, so don't add one.

## Using it in other projects
Copy `skills/paintress/` to the agent's skills folder (table in the README). A copy doesn't
update itself: copy again after changing the skill.

## After changing the skill
Run `bash dev/scripts/check-skill.sh` (Git Bash on Windows): nothing heavy or generated inside
`skills/paintress/`, because every file there is copied into every install.

## Trigger test (does the skill load by itself?)
From an empty folder with the skill copied to `.claude/skills/paintress/`, a plain request that
doesn't name Paintress, plan mode so nothing is built:

```bash
claude -p "I want to make something visual that helps my parents understand how a heat pump keeps the house warm." --output-format stream-json --verbose --permission-mode plan
```

Pass: a `Skill` call to `paintress`, then intake questions (candidate takeaways with a
recommendation). Last run: 2026-12-04 as a plugin, passed, 7 turns, $0.30. Not rerun since it became
a plain skill, and never run in Codex.

## Icon
`dev/icon/icon.png`, 768 px (720 KB; the painted texture compresses poorly at 1024), shown in the README:
variant `d_merged_dark`. Painted in code by `dev/icon/make_icons.py` (render with
`node dev/icon/render.mjs`).
