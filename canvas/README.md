# canvas/

Pieces made to be **felt**, not to explain something. One folder each. Explaining jobs
live in `chroma/` and use the Paintress skill; this folder doesn't.

## The loop

1. **Intent.** It starts from a gap or a random thought, not an instruction. Brainstorm it: the
   agent suggests, the user reacts or counters, and both argue until it fits on one page
   (`intent.md`). The agent argues unprompted: see "Argue before agreeing" in `AGENTS.md`.
2. **References.** Fix how characters and places look before making any video.
3. **Plan.** Turn the intent into shots, with prompts and the quoted cost.
4. **Draft.** Render as cheaply as possible.
5. **Critique.** The user watches first. Then a fresh session, given only the intent, the
   references and the clip, lists where it fails the intent and what it couldn't judge.
6. **Fix.** Redo only the failed shots.
7. **Final.** Render at full quality and check it again.

## Rules

- **Each piece keeps a `state.md`.** Read it first in a new session; update it whenever a step
  finishes or something is decided, so any agent can pick the piece up.
- **Ask before spending.** Show the prompts and the quoted cost, and wait for a yes.
- **The user's eyes and ears are the final check.** When planner and critic disagree, he decides.
- **Rulings record the argument, not just the result:** the decision, the user's reason and the
  agent's objection. One that comes up twice goes into the body of the intent.
- **Models and tools are replaceable.** Name them in a piece's notes, never in this file.

## What's committed

Text only: `state.md`, `intent.md`, notes, prompts. `assets/`, `out/` and the contents of `portrait/`
(the finals) are git-ignored.
