# Recipe: decision timeline showcase (web-interactive → trailer)

Use when a piece shows **a system deciding something**: checks or sensors vote, a threshold
is crossed, the system acts (or refuses). Proven on aras-showcase (preview: `preview.jpg`;
that look was the job's, not this recipe's).

## Structure (the reusable part)
- **One pure timeline** `at(t)` → scene, camera, HUD state. Player, scrubbing and frame capture
  all call it, so they never disagree.
- **Two clocks**: film time keeps running; world time slows to a stop at the decision instant,
  stays frozen through the vote and a bullet-time orbit, then resumes into the action.
- **Beats**: hook (scan-in on the subject) → ride/approach → (optional) hardware close-up →
  trouble → **vote screen** (each check flips in turn) → **freeze orbit** (signature shot) →
  action → resolve + held title.
- **HUD as SVG** in 1920×1080 design space, regenerated per frame; project 3D anchors for
  brackets and callouts; text on dark plates.
- **Video = frame capture** (`?capture=1`, `window.__setT`, Playwright, ffmpeg).
- **Sound on the same clock**: music and engine read at world time, so they tape-stop with
  the freeze; cue sheet with per-file peak lag; the music's drop placed on the action.
- **Scenarios** as data (thresholds, decelerations); a second scenario where one check
  rejects shows the vote isn't decoration.

## Questions that mattered at intake
- The truth level: "will anyone check the numbers?" → illustrative, but numbers kept
  consistent with the real thresholds (they show on screen).
- A taste reference (here a decision-screen from anime) → the vote became the centrepiece.
- Which moment is the hero → pick the one that needs **all** checks to agree.

## What changed after review (do these first next time)
- Hook on the **subject**, not on UI (a UI-first open felt "cringe" before the viewer knew the story).
- Freeze orbit must **look at the subject** while orbiting; a fixed aim point loses it.
- Hold the title ≥ 1 s after any text finishes resolving.
- Sound: genre vocabulary (whoosh/impact/riser) + real Foley; game-like synth beeps read as a game.
- Check every short sound is audible under the bed (clicks were 7–14 dB buried).
- No spoilers: headings must not announce a verdict before the vote shows it.

## Pitfalls
- Swiftshader capture is ~1 s/frame: render a contact sheet before a full video.
- `file://` won't load modules: serve the folder.
- Test installs from `node_modules` inside the plugin folder get copied into installs: test
  recipes outside the plugin, or delete `node_modules/` and `out/` after.

## Files
`src/`: minimal skeleton of the pattern (`timeline.js`, `hud.js`, `main.js`, `shoot.mjs`).
`npm install` in `src/`, serve it, open `index.html`; `node shoot.mjs keyframes` to capture.
