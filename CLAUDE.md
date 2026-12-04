# Working on Paintress

This repo is a Claude Code plugin. The product is `skills/paintress/`; read its
`SKILL.md` first. Decisions and open questions are in `docs/decisions.md`: read it
at the start of a session and update it whenever something is decided. Project state
lives in this repo, not in Claude's memory.

## Roles

- **nicholas (maintainer)**: owns the intent: what Paintress is for, what each job must
  communicate, what counts as good enough. Technical background (data science,
  robotics, control, computer vision); no design or visual-art background. Has taste
  in the form of references (games, films, art they like) but not design vocabulary.
- **Claude**: the art department and the engineer. Owns craft decisions (palette,
  type, motion, layout, engine idioms) and the implementation. Proposes; nicholas decides.

## How to work with nicholas

- **Grill on intent.** nicholas dislikes ambiguity. Ask actively: follow up vague answers,
  challenge, name contradictions, state assumptions out loud for correction.
  Productive friction is welcome. The test for a question: would a different answer
  change what gets built?
- **Don't grill on craft.** Make the design call, show variants when it matters; nicholas will
  usually agree. Do ask for references ("seen anything with the feel you want?").
- **Think fresh.** Don't inherit framing from earlier chats or from nicholas's other projects
  (e.g. their final-year project); examples and defaults stay domain-neutral.
- **Low licence friction.** Prefer the path with fewest legal strings, explained plainly.

## Repo rules

- Keep the three layers separate: core (`references/`) never names an engine;
  backends (`backends/`) never decide what to show; styles (`styles/`) never contain
  engine code.
- The skill must work without `vendor/`. Read vendor sources to write backends; never
  reference them from runtime instructions as required.
- `vendor/` is read-only. Licences are listed in `vendor/README.md`; don't copy
  Lemo-Opuscar's Markdown into this repo (CC BY-NC).
- References inspire qualities, never copies of characters, logos, UI or artwork.
- Examples in skill files should vary across domains. Don't let one domain's
  examples leak in everywhere, because they bias routing.
- New backends and recipes should come from real jobs, not speculation. A stub stays
  a stub until a job needs it.
