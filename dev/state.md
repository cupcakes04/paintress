# State: Paintress

The one state file for the whole project. Read this first in a new session, then open what "Now"
points to. Update it whenever a step finishes or the next action changes. Why things were decided
is in `dev/decisions.md`. Last updated: 2026-12-31.

## Now

**`canvas/which-time/`, the first Canvas piece: the film is approved at 720p. What's left is the full-quality version.**

A man lists what's missing from his fridge. Each time he shuts the door he goes off in the middle of it, like the fridge light, and each time it
opens he carries on with the list and doesn't know. 32 seconds, a handmade stop-motion puppet, filmed from inside the fridge.
Watch `canvas/which-time/out/cut9-shuts.mp4` first: that is the approved cut. `intent.md` describes it.

| Step | State |
|---|---|
| 1 to 6. Intent to fix | done. The user is happy with cut 9: him shutting the door, and the voices |
| 7. Final | **next**: 1080p clips, build, final check, title |

### Next action: the full-quality version

1. **Download the four picture clips from Flow in 1080p** (download menu, "1080p Upscaled"). In Flow they are in the project "testing as a canvas",
   collection "kitchen". Save them in `canvas/which-time/out/1080/` under exactly these names:

   | Name | In Flow |
   |---|---|
   | `clip9-shuts-night-r1.mp4` | "Puppet man closes fridge door", night, 8 s |
   | `clip10-shuts-morning-r1.mp4` | "Puppet checks fridge contents", morning, **12 s, hand on the door** (the 10 s one with his hands down is an older take) |
   | `clip11-shuts-evening-r1.mp4` | "Puppet man closing fridge door", evening, 8 s |
   | `clip12-pull-morning-r1.mp4` | "Puppet man closing fridge door", morning, 4 s |

   Upscaling is free up to 10 s. For the 12 s clip Flow showed a small charge: read the price, tell the user, and get his yes, since he hasn't seen it.
2. **Check them against the 720p ones:** 1920 × 1080, 24 frames a second, and 192, 288, 192 and 96 frames. The edit is timed to the frame.
3. **Build**, from `canvas/which-time/`: `python build-cut.py <temp folder> portrait/<title>.mp4 out/1080`. It needs only ffmpeg and numpy and takes
   about a minute and a half. Tried at 1080p with enlarged stand-ins: it works. The sound comes from the 720p files in `out/`, so keep those.
4. **Look at it closely.** Upscaling can change faces and hands: compare the frames around each time the door moves and each time he speaks. The agent can't hear or judge movement,
   so the user watches it with sound.
5. **Title.** "Which Time?" was the old line. The agent suggested "What Else?", the last thing the voice says; the user hasn't answered.
6. If he can, **show it to someone who doesn't know the story** and ask only "What happened to him?" Nobody new has seen it yet.

### After the final

- **The next clip is open.** The user wants another one but hasn't said what. Ask him; don't assume it continues this film.
- **Rewrite `skills/paintress-canvas/SKILL.md`** (still a draft) from what this piece proved: "Lessons" at the end of `canvas/which-time/notes.md`. Prompts,
  prices and tool details stay in the notes. Run `dev/scripts/check-skill.sh` afterwards.

### Working with Flow

- The agent runs Flow itself in the user's Chrome, through the Claude in Chrome extension: ask which browser (it was the Windows one). How-to and traps are under
  "Working Flow through Chrome" in `notes.md`.
- **Credits:** 306 used of 1,000 a month, adding up the prices Flow quoted. The user said to put quality before saving credits, so clips and retakes for agreed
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
| Git | Branch `canvas-feel-mode`, local only, not pushed or merged. **This session's text and scripts are not committed yet.** If the GitHub repo is public, pushing puts part of the user's unpublished story online: ask first. |
