# State: Paintress

The one state file for the whole project. Read this first in a new session, then open what "Now"
points to. Update it whenever a step finishes or the next action changes. Why things were decided
is in `dev/decisions.md`. Last updated: 2027-01-01.

## Now

**`canvas/what-else/`, the first Canvas piece, "What Else?", is finished:** `canvas/what-else/portrait/what-else.mp4`, 1080p, 65 s. `intent.md` describes it, `notes.md` says how to build it again.

The first new viewer followed the story, got it on the second watch, and asked "is it the guy is ai also?", which is the question it was made to raise.

### Next action: rewrite the Canvas skill, in a fresh session

`skills/paintress-canvas/SKILL.md` is a draft, written before any piece was finished. Rewrite it from what this one proved. A fresh session, so that the skill comes from the record and not from
one long conversation. Nothing about the film itself is open.

**Read, in this order**

1. `skills/paintress-canvas/SKILL.md`: the draft, and the loop it promises.
2. `canvas/what-else/intent.md`: skip to Rulings. They show how the story really got there, and which objections turned out right.
3. `canvas/what-else/notes.md`: "Lessons" at the end first, then the "Cut" headings from cut 10 on. Skip the prompts, and "Working Flow through Chrome", unless something is unclear.
4. The film, `portrait/what-else.mp4`. If you can't watch it, take a contact sheet.
5. `dev/decisions.md`, 48, 55 to 59, 61 to 63, 66 and 67.

**Hold the draft's loop against what happened**

| The draft says | What happened |
|---|---|
| Agree the intent, then make pictures | The words changed until cut 22. The big gains came from judging a cheap draft: the table scene, "Try again", his human answer |
| The user judges, then a fresh critic | It held, once. A written review of the whole draft came in at cut 21; the agent sorted it and the user agreed. Five changes came from it, among them "Bu", his human answer and the phone voice; three suggestions were turned down. One new viewer saw cut 22 |
| Ask before spending, every time | Replaced in the middle: agreed scenes needed no yes each time. 770 credits in all; many were for scenes that were dropped later |
| Shots made separately, joins hidden | It held. Clips from the same still, cuts in the dark, matched light and a glide between poses |
| Nothing on sound | Voices, hum, thud and silence carry the film, and the agent couldn't hear any of it |

**Settled with the user (2027-01-01, decisions 61 to 63, 66 and 67)**

- A new viewer comes in twice: once on the words alone, once on the first full draft.
- The skill is written for films with a story. Mood pieces and music videos stay in its description, marked as lightly tested: a Chroma trailer was cut to a music beat, but neither kind has been made in Canvas.
- The fresh critic stays, on the first full draft. The agent sorts the critique into do and don't, with reasons, and the user decides.
- Spending: one yes per agreed scene, within a limit the user sets. Not one yes per render.
- The method for still cameras gets one short, optional section.

**Rules for the rewrite**

- No tool names, prices or prompts, and nothing from this film as the only example (`AGENTS.md`: neutral, varied examples). Leave out what only this film needed. Shorter is better.
- Say what is proven by one piece and what is still a guess.
- Keep "argue before agreeing". It worked: the user's own objections led to him shutting the door himself and to the food on the shelf.
- Done when: the draft label is gone or says exactly what isn't proven, `dev/scripts/check-skill.sh` passes, `canvas/README.md` and the root `README.md` still match, and the decision is in `dev/decisions.md`.

**To start it,** the user can paste: *"Read AGENTS.md and dev/state.md, then do the next action: rewrite the Canvas skill."*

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
