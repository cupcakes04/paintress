# Using and shipping the plugin

## How the maintainer works
Work happens in the IDE inside this repo. Jobs live in `canvas/<job>/` (link or copy a
project's material in there), finished deliverables go to `canvas/<job>/portrait/`. The plugin is
installed for this project only (`--scope local`), which is all that's needed here.
To use Paintress in another project: `claude plugin install paintress@paintress --scope user`.

## After changing the skill
1. Bump `version` in `plugin/.claude-plugin/plugin.json` (installs update by version only).
2. `dev/scripts/check-plugin.sh`: nothing heavy or generated inside `plugin/` (every file there
   is copied into every install).
3. `claude plugin validate plugin` and `claude plugin validate .` (marketplace).
4. `claude plugin marketplace update paintress && claude plugin update paintress@paintress --scope local`,
   then restart Claude Code.

## Trigger test (does the skill load by itself?)
From an empty folder, a plain request that doesn't name Paintress, plan mode so nothing is built:

```bash
claude -p "I want to make something visual that helps my parents understand how a heat pump keeps the house warm." \
  --plugin-dir /path/to/paintress/plugin --output-format stream-json --verbose --permission-mode plan
```

Pass: a `Skill` call to `paintress:paintress`, then intake questions (candidate takeaways
with a recommendation). Last run: 2026-12-04, passed, 7 turns, $0.30.

## Icon
`plugin/.claude-plugin/icon.png`, 768 px (720 KB; the painted texture compresses poorly at 1024): variant `d_merged_dark`. Painted in code by `dev/icon/make_icons.py`
(render with `node dev/icon/render.mjs`). The validator notes a marketplace listing takes
the icon only the first time the plugin is submitted, so settle it before submitting.
