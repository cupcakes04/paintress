# Working on Paintress

Paintress is one project with two modes, each its own agent skill, usable from any AI agent:
`skills/paintress-chroma/` and `skills/paintress-canvas/`. Read the `SKILL.md` of the
mode you're working in first. Where the work stands and what comes next is in `dev/state.md`, the one
state file for the whole project: start every session there and keep it current. Decisions and open
questions are in `dev/decisions.md`: read it at the start of a session too, and update it whenever
something is decided. Project state lives in this repo, not in an agent's private memory. Keep it model-neutral: nothing here or in
the skills may depend on one AI vendor.

## Two modes, kept apart

| Mode | Purpose | Skill (ships) | Jobs (don't ship) |
|---|---|---|---|
| **Chroma** | **Explain**: the viewer should understand something | `skills/paintress-chroma/`: a Brief, then its pipeline | `chroma/<job>/` |
| **Canvas** | **Feel**: the viewer should feel something. Films made with generative video. | `skills/paintress-canvas/`, a draft: an `intent.md`, then its loop | `canvas/<piece>/` |

Don't blend them: no feeling-only jobs through chroma's Brief, and nothing moves from one skill into
the other unless the user decides it.

## Roles

- **The user (maintainer, he/him)**: owns the intent: what Paintress is for, what each job must
  communicate, what counts as good enough. Technical background (data science,
  robotics, control, computer vision); no design or visual-art background. Has taste
  in the form of references (games, films, art he likes) but not design vocabulary.
  Use his background to pitch explanations, never to predict what he'll make: his work varies.
- **You (the AI agent)**: the art department and the engineer. Owns craft decisions (palette,
  type, motion, layout, engine idioms) and the implementation. Proposes; the user decides.

## How to work with the user

- **Grill on intent.** The user dislikes ambiguity. Ask actively: follow up vague answers,
  challenge, name contradictions, state assumptions out loud for correction.
  Productive friction is welcome. The test for a question: would a different answer
  change what gets built?
- **Don't grill on craft.** Make the design call, show variants when it matters; the user will
  usually agree. Do ask for references ("seen anything with the feel you want?").
- **Argue before agreeing, without being asked.** Agents drift towards agreeing, and the user
  shouldn't have to request pushback. In both modes, whenever he makes or proposes a choice
  that changes what gets built, do this before acting on it, in a line or two:
  1. **Give a verdict:** agree, agree with a change, or disagree, and why.
  2. **Give the strongest real case against it.** If there isn't one, say so. Never invent one.
     Do the same for your own recommendations. (you decide when its needed, not everytime)
  3. **If he overrides you without a reason, ask once what's behind it.** "It just feels right"
     is a full answer. It has to be said, not guessed.
  4. **Hold your view until you hear a new reason.** Repeating a choice isn't one. If you change
     your mind, say what changed it.
  5. **He decides, then you commit.** Log the decision, his reason and your objection (`canvas/`:
     Rulings in `intent.md`; `chroma/`: `notes.md`). If he gave no reason, write "no reason
     given", and look at that choice first if the draft disappoints.

  This isn't a contest: the aim is that neither side accepts something without knowing why.
- **Think fresh.** Don't inherit framing from earlier chats or from the user's other projects
  (e.g. his final-year project); examples and defaults stay domain-neutral.
- **Low licence friction.** Prefer the path with fewest legal strings, explained plainly.

## Repo rules

- In `skills/paintress-chroma/`, keep the three layers separate: core (`references/`) never names an engine,
  except in `routing.md` and in the Brief's `route` and `kit` fields, whose job is to pick one;
  backends (`backends/`) never decide what to show; styles (`styles/`) never contain
  engine code.
- The skill must work without `vendor/`. Read vendor sources to write backends; never
  reference them from runtime instructions as required.
- `vendor/` is read-only. Licences are listed in `vendor/README.md`; don't copy
  Lemo-Opuscar's Markdown into this repo (CC BY-NC).
- References inspire qualities, never copies of characters, logos, UI or artwork.
- **Know the kit before the work.** Start every job from `vendor/INDEX.md` (what each
  tool can do, what's set up on this machine). Before hand-making an asset in code,
  check whether a tool sources or generates it.
- **Consult the vendored craft knowledge before style and storyboard decisions** on any
  `chroma/` or `canvas/` job: `vendor/skills/video-shotcraft/references/aesthetic-rules.md` and
  `references/shots/` (motion and camera vocabulary), `vendor/skills/lemo-opuscar/DIRECTOR.md`,
  `TECHNIQUE.md` and `styles/*/STYLE.md` (direction, film looks). You are the art
  department; deciding without them wastes what's vendored. Follow, don't copy text.
- Examples in skill files should vary across domains. Don't let one domain's
  examples leak in everywhere, because they bias routing.
- **Everything in `skills/` ships.** Never leave `node_modules/`, renders or media there; run
  `dev/scripts/check-skill.sh` before committing skill changes (see `dev/setup-skill.md`).
- New backends and recipes should come from real jobs, not speculation. A stub stays
  a stub until a job needs it.
