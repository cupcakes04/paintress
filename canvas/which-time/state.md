# State: Which Time?

Read this first when picking the piece up in a new session. Update it whenever a step
finishes or something is decided. Last updated: 2026-12-31.

How to work on it: `skills/paintress-canvas/SKILL.md` (a draft). Argue before agreeing, without being asked.

## Where we are

**Step 2 of 7: references.** The intent is agreed. Nothing has been generated and no credits spent.

| Step | State |
|---|---|
| 1. Intent | done, `intent.md` |
| 2. References | **now**: the man's character sheet, then the kitchen seen from inside the fridge |
| 3. Plan (prompts for both clips) | not started |
| 4. Draft (720p) | not started |
| 5. Critique | not started |
| 6. Fix | not started |
| 7. Final (1080p, voice, sound, edit) | not started |

## Next action

1. The user opens [Google Flow](https://labs.google/flow), makes an image with the character sheet
   prompt at the bottom of `notes.md`, and saves the best one as `assets/man.png`. He picks on one
   question: would you feel a bit sorry for him and still smile?
2. The agent looks at it against `intent.md`, then writes the prompt for the kitchen seen from
   inside the fridge, and after that the prompts for both clips.

## Who does what

- **The user:** pastes prompts into Flow and saves the results, picks, critiques, has the final say.
- **The agent:** prompts, checking results against the intent, editing, sound, the operator's voice.

## Settled (details in `intent.md` and `notes.md`)

- About 20 s from inside a fridge. Two clips, night and morning, joined by black.
- Funny and a bit lonely leads; the unease comes after.
- The voice is a tired operator, human or AI left open. Bored with the question, never with the man.
- The man is invented.
- Google Flow by hand, on the AI Pro plan the user already has. Higgsfield is parked for scaling up.

## Open

- Not known yet: what an image costs, whether Flow adds a visible watermark, how good its speech is.
- While making this piece, note in `notes.md` what worked and what was only plumbing: the draft skill
  `skills/paintress-canvas/SKILL.md` gets rewritten from it once the piece is finished.
- Work is on the local branch `canvas-feel-mode`, not pushed or merged. If the GitHub repo is public,
  pushing puts part of the user's unpublished story online: ask first.

## Files

| File | Holds |
|---|---|
| `intent.md` | what we are making and the rulings; the critic judges against this |
| `notes.md` | tool, costs, craft choices, prompts |
| `assets/`, `out/`, `portrait/` | inputs, renders, finals (git-ignored) |

The story it comes from: `D:\Projects\typewriter\musings\projects\unless-you-ask\drafts\02-unless-you-ask.md`, part II.
