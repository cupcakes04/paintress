# State: Paintress

The one state file for the whole project. Read this first in a new session, then open what "Now"
points to. Update it whenever a step finishes or the next action changes. Why things were decided
is in `dev/decisions.md`. Last updated: 2026-12-31.

## Now

**`canvas/which-time/`, the first Canvas piece: cut 9 is built in full quality, but the user finds the film impossible to follow. What's next is the missing context.**

A man lists what's missing from his fridge. Each time he shuts the door he goes off in the middle of it, like the fridge light, and each time it
opens he carries on with the list and doesn't know. 32 seconds, a handmade stop-motion puppet, filmed from inside the fridge.
Watch `canvas/which-time/out/cut9-shuts.mp4` first: that is the approved cut. `intent.md` describes it.

| Step | State |
|---|---|
| 1 to 6. Intent to fix | done. The user is happy with cut 9: him shutting the door, and the voices |
| 7. Final | built at 1080p; on hold, because the story needs context first |

### Next action: the user watches rough cut 5, the bed scene

The user finds the film impossible to follow without context. He chose to try a scene before the fridge: the man in bed, wanting to be chased, cut off when he switches off
the lamp. Built from stills with a stand-in voice, 0 credits, in two versions in `canvas/which-time/out/`: `rough5-bed-short.mp4` (it replaces the night list; the agent's
pick) and `rough5-bed-full.mp4` (it comes before all of cut 9). Script, prompts and flaws: "Rough cut 5" in `canvas/which-time/notes.md`.

1. Get his reaction first, then ask: does he now know what happened to the man, and which version?
2. If the scene works, fix the sleeve in the second still, quote the price of the real clip, and get his yes.
3. "Is that all I am?" "That's all I keep." is kept for a later scene.

The full-quality version of cut 9 is built, `canvas/which-time/out/cut9-shuts-1080.mp4`, and stays in `out/` until the story is settled:

- The four 1080p clips are in `out/1080/`, with the right size and frame counts. The user agreed to the 2 credits for the 12 s one.
- Faces and hands match the 720p cut in the frames checked. The upscale adds a fine wormy pattern to the shirt. The user hasn't watched it yet.
- **Title:** "Which Time?" goes. The agent suggested "What Else?"; not confirmed, and the context may change it.
- Nobody who doesn't know the story has seen the film. Ask them only "What happened to him?"

### After the final

- **The next clip** is the one that gives this film its context (see "Next action").
- **Rewrite `skills/paintress-canvas/SKILL.md`** (still a draft) from what this piece proved: "Lessons" at the end of `canvas/which-time/notes.md`. Prompts,
  prices and tool details stay in the notes. Run `dev/scripts/check-skill.sh` afterwards.

### Working with Flow

- The agent runs Flow itself in the user's Chrome, through the Claude in Chrome extension: ask which browser (it was the Windows one). How-to and traps are under
  "Working Flow through Chrome" in `notes.md`.
- **Credits:** 308 used of 1,000 a month, adding up the prices Flow quoted. The user said to put quality before saving credits, so clips and retakes for agreed
  scenes don't need a yes each time. Say what was spent, and ask before starting a scene he hasn't agreed to.

### Files, in `canvas/which-time/`

`assets/` and `out/` are git-ignored: **they exist only on this machine.**

| Where | What |
|---|---|
| `intent.md` | what the film is, and every ruling with its reason |
| `notes.md` | prompts, costs, verdicts, how to work Flow, lessons |
| `build-cut.py` | builds the approved cut, at 720p or 1080p |
| `out/cut9-shuts.mp4` | the approved cut |
| `out/clip9` to `clip12` | its pictures and the man's voice |
| `out/voice-gacrux-r1.mp4`, `out/clip5-door-morning-r1.mp4` | the unseen voice, and the thud of the door |
| `out/cut8-gacrux.mp4`, `build-cut8.py` | the version before, in which the door drifts shut by itself |
| `build-rough.py`, `build-preview.py`, everything else in `out/` | earlier tries; not needed for the final |

The story behind it: `D:\Projects\typewriter\musings\projects\unless-you-ask\drafts\02-unless-you-ask.md`, part II. Viewers haven't read it.

## Other work

| Where | State |
|---|---|
| Paintress Chroma | No job in progress. What it still has to prove is in `dev/unproven.md`. |
| Git | `canvas-feel-mode` is merged into `main` on this machine, not pushed. The GitHub repo is **public** (checked 2026-12-31), and `canvas/which-time/` quotes and summarises the user's unpublished story: push only once he has said yes knowing that. |
