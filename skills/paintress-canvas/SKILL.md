---
name: paintress-canvas
description: Paintress's feel mode (draft). Make a short film or moving piece whose point is what the viewer feels, such as a mood piece, music video, story scene or visual poem, using generative image and video models, starting from a half-formed thought. Use when the user wants to make something expressive rather than to explain something, or asks for Paintress canvas mode. Not for explaining an idea, system, result or dataset; that is the paintress-chroma skill.
---

# Paintress Canvas

The **feel** mode. The user brings a thought, a reasoning agent directs, a video model
renders, and the user judges.

> **Draft.** Written before the first film was finished, and not yet rewritten from what it showed. That film told a
> story. Mood pieces and music videos are only lightly tested.

If the viewer should mainly *understand* something, use the `paintress-chroma` skill instead. If the user wants
both, ask which one leads.

## The loop

| Step | What happens | Done when |
|---|---|---|
| 1. Intent | Brainstorm the thought and argue it out | It fits on one page, `intent.md`, and the user agrees |
| 2. References | Fix how characters and places look, as still images | The user has picked them |
| 3. Plan | Turn the intent into shots: prompts, lengths, joins, quoted cost | The user says yes to the cost |
| 4. Draft | Render as cheaply as possible | Every shot exists |
| 5. Critique | The user watches first, then a fresh critic | The two lists are compared and the user has ruled |
| 6. Fix | Redo only the failed shots | The user accepts each shot |
| 7. Final | Full quality, sound, edit, then check it again | The user would show it to someone |

## Intent: argue before agreeing

It starts from a gap or a random thought, not an instruction. Suggest, let the user react or
counter, and argue without being asked. For every choice that changes the piece:

1. Give a verdict (agree, agree with a change, disagree) and why.
2. Give the strongest real case against it, including against your own suggestions. If there
   isn't one, say so. Never invent one.
3. If the user overrides you without a reason, ask once what's behind it. "It just feels right"
   is a full answer.
4. Hold your view until you hear a new reason.
5. The user decides. Commit to it, and log both sides under Rulings.

`intent.md` has these headings: What it is · What the viewer should feel · The scene · Must have ·
Must not have · Constraints (length, budget, attempts) · Done when · Rulings (date, decision, the
user's reason, the agent's objection). A ruling that comes up twice moves into the body.

## Critique

- The user's eyes and ears are the final check.
- The critic is a **fresh session** that hasn't seen the planning. Give it the intent, the references
  and the clip. It lists where the clip fails the intent, shot by shot, and says what it couldn't judge.
- It grades against the intent, not against the planner's choices, and suggests nothing the
  intent doesn't ask for.
- A critic that only gets still frames can't judge motion or sound. Say so, and leave those to the user.

## Rules

- **Ask before spending.** Show the prompts and the quoted cost, and wait for a yes. Never resubmit a
  job whose status is unknown.
- **Generate shots separately** where you can, so a failed one can be redone alone. Plan what hides each join.
- **People are invented** unless the user says otherwise.
- **Generated footage is illustrative.** Never present it as evidence that something happened or works.
- **Models and tools are replaceable.** Name them, with prices and the date checked, in the piece's
  `notes.md`, never here.

## Piece folder

```
<project>/paintress/<piece>/
  state.md     where the piece stands and the next action; read first, keep current
  intent.md    what is being made, and the rulings
  notes.md     tools, costs, prompts, craft choices, what worked and what was only plumbing
  assets/      references and inputs
  out/         drafts and working renders
  portrait/    the finals only
```

If the project already has a convention, follow it (the Paintress repo uses `canvas/<piece>/`).
