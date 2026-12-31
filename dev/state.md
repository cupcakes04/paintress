# State: Paintress

The one state file for the whole project. Read this first in a new session, then open what "Now"
points to. Update it whenever a step finishes or the next action changes. Why things were decided
is in `dev/decisions.md`. Last updated: 2027-01-01.

## Now

**`canvas/what-else/`, the first Canvas piece, "What Else?", is finished:** `canvas/what-else/portrait/what-else.mp4`, 1080p, 65 s. `intent.md` describes it, `notes.md` says how to build it again.

The first new viewer followed the story, got it on the second watch, and asked "is it the guy is ai also?", which is the question it was made to raise.

**The Canvas skill is rewritten from it** (decision 68), in a session that had only the written record. `skills/paintress-canvas/SKILL.md`
is no longer a draft: its last section says what one film proved and what is still a guess. The user accepted it on 2027-01-01.

### Next action: a second Canvas piece, when the user has a thought for one

Follow the skill step by step. What the piece has to test is in `dev/unproven.md`. Most useful first:

1. **A critic that takes in video and sound.** Can be tried before any new piece: give it `portrait/what-else.mp4` and `intent.md`, and compare its list with the user's.
2. **A spending limit,** set before the first paid render.
3. **A stronger video model.** Check what is best at that moment, and its price, before choosing.

New viewers are welcome, not required (decision 69).

### About the first piece

**Tried and dropped:** him in bed wanting to be chased (not relatable to him), the day off, and the peach and the railway. Details in `notes.md`.
**Kept for later:** "Is that all I am?" "That's all I keep."

### Working with Flow

- The agent runs Flow itself in the user's Chrome, through the Claude in Chrome extension. In VS Code the user
  connects it by typing `@browser` in the prompt. How-to and traps are under
  "Working Flow through Chrome" in `notes.md`.
- **Credits:** 770 used of 1,000 a month, adding up the prices Flow quoted. He said on 2026-12-31 that the rest may all be used. The user said to put quality before saving credits, so clips and retakes for agreed
  scenes don't need a yes each time. Say what was spent, and ask before starting a scene he hasn't agreed to.

### Files, in `canvas/what-else/`

The folder was called `which-time` until 2027-01-01 (decision 65).

`assets/` and `out/` are git-ignored: **they exist only on this machine.**
Cleaned up on 2027-01-01 (decision 64): every raw clip, voice take and still is kept, and one cut from each turning point. Other drafts named in `notes.md` are gone.

| Where | What |
|---|---|
| `intent.md` | what the film is, and every ruling with its reason |
| `notes.md` | prompts, costs, verdicts, how to work Flow, lessons |
| `portrait/what-else.mp4` | **the final** |
| `build-master.py`, `out/1080/` | makes the full-size clips for the final. Its output, `out/master/`, was deleted; steps in `notes.md`, "The final" |
| `out/cut22-film.mp4`, `build-film.py` | the same film at 720p, and the script that builds it |
| `out/cut22-opening.mp4`, `build-opening.py` | the opening comes from here, so both are still needed |
| `out/clip24`, `clip27`, `clip28`, `out/voice-gacrux-r6.mp4` | the table with "Try again", "Bu", his human answer, and her new lines |
| `out/cut21-film.mp4`, `out/clip25`, `clip26`, `out/build-film-cut21.py` | the version with "offline" |
| `out/cut11-agent.mp4`, `out/cut19-draft.mp4`, `out/build-film-cut19.py` | the versions before "Try again" |
| `out/clip13`, `clip15`, `out/voice-gacrux-r2.mp4`, `-r3.mp4` | the opening: the wide clip, the close clip, and her replies |
| `out/clip17` to `clip22` | the doors that really close, with his step back; dropped after cut 18 |
| `build-shelf.py`, `assets/still-shelf-*.png`, `assets/shelf-*.png` | the food on the shelf: the stills, and the layers cut out of them |
| `out/clip23-evening-r1.mp4`, `out/voice-gacrux-r1.mp4`, `-r4.mp4`, `-r5.mp4` | the evening, and her lines at the fridge |
| `out/cut17-film.mp4`, `out/build-film-cut17.py`, `-cut18.py` | the version with his step back |
| `out/clip16`, `build-ending.py`, `build-evening.py` | from the drafts on the way here; not needed |
| `out/clip14` | the close clip with "Do you notice?" |
| `out/cut9-shuts.mp4`, `out/1080/cut9-shuts.mp4`, `build-cut.py` | the approved fridge scenes, at 720p and 1080p |
| `out/clip9` to `clip12`, and the same in `out/1080/` | their pictures and the man's voice |
| `out/voice-gacrux-r1.mp4`, `out/clip5-door-morning-r1.mp4` | the unseen voice, and the thud of the door |
| `out/cut8-gacrux.mp4`, `build-cut8.py` | the version before, in which the door drifts shut by itself |
| `out/rough1-smooth.mp4`, `out/rough5-bed-full.mp4` | the first rough cut, and the dropped bed scene |
| `build-rough.py`, `build-preview.py`, `build-bed.py`, `build-dayoff.py`, everything else in `out/` | earlier tries; not needed for the final |

The story behind it: `D:\Projects\typewriter\musings\projects\unless-you-ask\drafts\02-unless-you-ask.md`, part II. Viewers haven't read it.

## Other work

| Where | State |
|---|---|
| Paintress Chroma | No job in progress. What it still has to prove is in `dev/unproven.md`. |
| Git | `main` is on GitHub, which is public, and the user is fine with the story notes being there (decision 60). `canvas-feel-mode` was merged into `main` and pushed on 2027-01-01, at the user's request. |
