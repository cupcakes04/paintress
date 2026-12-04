# aras-showcase: notes

## Intake log

**Round 1** (2026-12-04)
- Audience: user only. Purpose: test Paintress end to end.
- Takeaway: C (showcase) chosen over A (how it works) and B (radar vs camera).
- Truth: illustrative is fine (private).
- Footage: private use, so the third-party YouTube clip is fine; own demo clips preferred anyway.

**Findings while exploring the source**
- Prototype is on a **bicycle**; the README and report describe a **motorcycle** system.
- Real footage of 4 scenarios exists (`demo/`), plus CAD for every printed part.
- No recorded radar/IMU/GPS/tracker logs exist; the dashboard screenshot shows simulated objects.
- The report says "100 epochs" for training, but results.csv has 10; it says YOLOv5, but the demo used v8s.
- The demo reel ends with an Evangelion title-card bonus: a likely taste reference.

**Round 2** (2026-12-04)
- Form: both (web first, then trailer). Vehicle: motorcycle. Hero: Claude decides.
- Look: Evangelion, specifically the MAGI three-computer screen ("the 3 AI side").
- Taste references are not saved globally; they stay in this Brief unless promoted later.
- Success: "we'd want to show it to someone"; made concrete in the Brief.

**Round 3** (2026-12-04): Brief + route approved.
- Trailer: pure renders, no bicycle footage.
- Text: English only; the heavy condensed serif stands in for the Eva kanji headings.

## Decisions

- **Hero = forward collision with auto-brake** (Claude). It's the only scenario that
  needs all three conditions (vision sees it, radar TTC < 2 s, ego speed in 5–50 km/h),
  so it maps 1:1 onto the three-panel vote. Warnings alone need fewer conditions.
- **Contrast beat as a stretch goal**: at 70 km/h EGO votes no, so it warns but
  doesn't brake. It shows the vote isn't decoration.
- **Trailer = capture of the web piece**, not a separate animation, so there's one
  source of truth. Avoids building the Remotion stub just for this.

**Vendor consult** (2026-12-04, prompted by the user)
- shotcraft `tension-camera-moves` A (bullet-time freeze orbit) → signature shot at the vote lock.
- shotcraft `fui-hud-moves` (reticle lock-on, ≤2 per film) → VISION locking the lead car.
- shotcraft aesthetic rules R1, R3, Q4, Q5, Q7, Q11 → hold ≥1 s, slow by default, one glow per shot, one hero in the opening, object close-up grammar, min text height.
- shotcraft core principle "visual language grows from the product" → add an Aras-dashboard-palette variant.
- Lemo `hologram-hud` grammar → CAD parts scanned as wireframe, brackets lock on, numbers roll; accent only on locked values (here: green only on a yes vote).
- Lemo DIRECTOR → hook in first 3 s, one signature shot, ≥4 camera moves, subject ≥1/3 frame height at key moments.

## Style variants (key frame: the vote locks, T+4.62 s)

Rendered `out/variants/{magi,aras,holo}.png` + `sheet.png` (`node src/shoot.mjs variants`).
Same layout and data in all three; they differ in palette source and scene rendering:
- **A faithful**: black, hazard-orange structure, phosphor-green only on yes votes, heavy condensed serif title, orange schematic edges, CRT scanlines.
- **B Aras-native**: the dashboard's own navy/blue/green, solid shaded models, no glow. Caveat: the dashboard's green ego vehicle clashes with "green = yes".
- **C hologram**: ice-cyan light-wireframes, green only on yes votes, bloom, translucent plates.

Self-review fixes before showing: bike was cropped off-frame (camera + view offset), sky
rendered lighter than bg (clear colour → scene.background), bloom blew out the bike in C
(threshold 0.15 → 0.55, strength 0.9 → 0.6), EGO tag hit the chamfer, connectors floated on rect panels.

Known, deferred to the build: the procedural bike is blocky and reads a bit dirt-bike;
rear radar and black-box placement floats off the tail; no rider.

**Pick (round 4):** A. The user asked why a rider would be hand-coded when vendors exist →
kit check rule added (decision 18). Finding: blender-mcp can source (Poly Haven,
Sketchfab, Poly Pizza) or generate (Meshy, Tripo, Rodin, Hunyuan) a motorcycle and
rider, but Blender isn't installed here. Decision pending: set up Blender, or a code
mannequin, or no rider.

**Round 5:** (a) Blender route. Blender 5.3 installed by the user; add-on + MCP server set up
(`dev/setup-blender-mcp.md`). Next: source a motorcycle + rider (Poly Pizza / Poly Haven),
export GLB into `assets/models/`, render in style A edges. Record model credits here.

**Round 6:** blender tools live (Blender 5.3, add-on 2.2, telemetry off). Poly Haven has
no motorcycle or people; waiting on a Poly Pizza key. Storyboard v1 drafted (`storyboard.md`).

**Round 7** (storyboard approved; sound: "try a bit"; tagline kept)
- Models (Blender, `assets/models/aras_rider.{blend,glb}`):
  - Bike: Poly Pizza `dse64pqMKAR`, picked from 5 candidates (side + 3/4 renders).
  - Rider: Quaternius "Animated Human", posed seated: hands on grips, feet on pegs, torso leaned.
  - Helmet: Poly Pizza `uSCGe4LD2v`.
  - Aras CAD mounted: front radar + camera in the lower nose, rear radar on the plate hanger,
    black box (shell + body) on the pillion seat, actuator by the right grip.
- three.js now loads the GLB (`scene.js`); roles by node name (Bike, Rider/Helmet, HW_*).
- Key frame re-rendered: `out/variants/magi.png`.

Lessons (recipe candidates):
- The Quaternius/Mixamo glTF rig imports with ~6 mm bones, so Blender IK can't reach.
  Solve two-bone IK by hand from joint positions (aim bones in world space).
- Character orientation: check shoulder axis in the **rest** pose; the animated pose misled.
- glTF roots use quaternion rotation, so `rotation_euler` edits silently do nothing;
  rotate via `matrix_world`.
- WSL ↔ Windows Blender temp paths: see `dev/setup-blender-mcp.md` (wrapper script).

**Round 8: first draft** (web player, full 29 s timeline)
- `src/timeline.js`: two clocks (film t, world w); physics consistent with Aras thresholds:
  both at 32 km/h, gap 14.5 m; car brakes 6.2 m/s² at w = 10.5, so at the decision
  (w = 11.5) gap 11.4 m, closing 6.2 m/s, TTC 1.84 s; bike brakes 4.4 m/s² and stops 3.0 m short.
- `src/hud.js`: modes screen / drive / parts / freeze, plus brake and end layers.
- `src/main.js`: player (space, ←/→, 1–8 beats, o free orbit); `?capture=1` + `window.__setT` for frame-exact capture.
- Review fixes: vote-screen layout collided with the title block; the freeze orbit lost the
  subject (it aimed at a fixed point) → now orbits the bike, looking at it; hardware orbit
  cropped the head; label after the stop; end card cleared; telemetry moved onto a dark
  plate, off the wireframe (Lemo: text never on the subject).
- Key frames: `out/keyframes/sheet.png` (`node src/shoot.mjs keyframes`).

View it: `cd canvas/aras-showcase && python3 -m http.server 8000`, then open
http://localhost:8000/src/index.html (WSL mirrored networking: the Windows browser works).

**Round 9: review of the first draft.** The user: pacing ok; the hook felt "a bit cringe" on
first watch, better on rewatch; the end card looked cut off.
- Diagnosis, hook: it opened on an unexplained UI panel flashing CONTACT, so the viewer
  had to decode an interface before knowing the subject. Lemo: the hook is the subject,
  no logo reveal before anything happens. Now a scan-in of the world around the moving
  bike; the three-panel screen's first appearance is saved for the vote (bigger reveal).
- Diagnosis, end card: the tagline was still scrambling when the loop restarted, and the
  card held only ~0.5 s (shotcraft R1 wants ≥1 s). Now 31 s, the tagline resolves in
  0.45 s and holds ~2 s; the stage is centred in the window.
- Sound: synthesised in `src/sfx.py` (uv + numpy) → `assets/audio/aras_sfx.wav`: pad bed,
  scan sweep, callout ticks, FCW two-tone, lock-on click, rising flip beeps, verdict stamp,
  time-stop ring, brake thump + clack, haptic buzz every 0.35 s (matching the rings), title hit.
  First mix had the title hit dominating, so it was rebalanced. Not yet listened to by a human.
- Player: picture clock leads, audio re-synced on drift > 80 ms (audio-as-master stalled
  headless and while loading). `m` mutes.

**Round 10: sound v2 + vendor pass** (the user asked whether the vendored tools were really used;
the honest answer was: mostly guidance, little tooling. Redo approved.)
- Read shotcraft `aesthetic-rules.md` §S, `sound-design.md`, `sfx-sourcing.md`, `final-review.md`.
- v1 broke S1 (game-like synth beeps) and S4 (silent motorcycle). v2 (`src/sound.py`, replaces
  `sfx.py`): Freesound CC0 Foley via shotcraft's `sfx-source.py` (engine, idle, wind, whooshes,
  switches, impacts, riser, servo, vibration motor, tyres); Mixkit "House Vibez" via librosa beat grid
  (123.05 BPM, downbeat on T+0, **drop at 62.555 s lands on the brake at t = 23.0**); music and engine
  play on the world clock, so they **tape-stop** as time freezes. Synthesised only where justified: FCW
  alert (diegetic, §3.3), freeze drone, sparkle (only Freesound match was UI-labelled).
- Cue sheet: `assets/audio/cue-sheet.json` (37 cues, each annotated, peak-aligned per file).
- Delivered both versions (shotcraft §2 / A8): `out/aras_trailer.mp4`, `out/aras_trailer_nobgm.mp4`.

Vendor pass: shotcraft `final-review.md`, section A, **self-review** (the checklist wants an
independent clean-context reviewer; not done, see open items):

| Item | Result |
|---|---|
| A1 BGM leaves room | ✓ music ×0.6, ducked under the hardware beat; section RMS: ride −22.0, vote −24.6, freeze −26.5, brake −18.1, end −17.2 dB |
| A2 SFX on the action frame | ✗→✓ four whooshes moved from move start to mid-move (lock-on, freeze out/back, pull-back) |
| A3 cuts within 3 frames of the beat | ✓ T+0 and the brake sit exactly on librosa downbeats |
| A4 riser → impact → sparkle | ✗→✓ verdict had it; title had no riser, added |
| A5 long samples windowed | ✓ engine/idle/wind enveloped; sub drop cut to 2.4 s |
| A6 audible in the render | ✗→✓ callout clicks were 7–14 dB under the bed; raised (stepped), music ducked. All cues now ≥ −3 dB vs bed at their peak (broadband, not perceptual) |
| A7 UI timbres justified | ✓ only the FCW tone, diegetic |
| A8 with/without music, same timeline | ✓ |
| A9 output offset measured | ✓ 0 samples at 3 transients (14.23, 15.0, 23.0 s); ffmpeg 8.0.1, libx264 + AAC 192k, 48 kHz, MP4 (edit list carries the priming) |
| A10 sources recorded | ✓ manifest + `FREESOUND-CREDITS.md`; all CC0; Mixkit licence noted |
| Rendered level | max −1.2 dB, mean −21.2 dB, no clipping |

Not verified: nobody has listened yet (Claude can't hear); independent reviewer not run.

Rest of shotcraft `final-review.md`, **self-review** (independent reviewer not required for
private jobs, decision 25). Shot-card checks (S) compare against the cards' parameters.

| Item | Result |
|---|---|
| P1–P2 positioning, focus | ✓ the three-way vote and the brake carry the piece |
| P3 misleading claims | ✓ callouts state only real capabilities (an invented "77 GHz" was removed); the scenario is illustrative by Brief; motorcycle vs the bicycle prototype is the user's choice |
| F1–F3 every feature visible, no repeats | ✓ four hardware parts, vote, brake, haptics; tagline once |
| V1–V4 look | ✓ style A tokens throughout; no Eva names, logos or kanji |
| S3 lock-on vs card | ✓ fly-in + overshoot 2.2 → 0.94 → 1 in 0.33 s; used once (card limit 2) |
| S3 bullet-time vs card | ✓ ~27 frames out to 52°, slow drift, ~27 frames back; world fully still (world clock 0) while the camera moves |
| B1 storyboard | ✓ v2 (hook changed after review, approved by the user's second watch) |
| B3 holds | ✓ title ~2.6 s; callouts rest 0.5 s after the last lock |
| D1–D4 data and assets | ✓ illustrative declared; personal footage unused; fonts awaited before render |
| Q sharpness, framing, shake, light | ✓ native 1080p SVG text; shake only on the brake pulse; bloom subtle |
| Q transitions | deliberate: hard cuts (Eva grammar); the hook's scan is the in-medium transition Lemo asks for |

**Round 11: 70 km/h scenario + packaging test**
- `SCENARIOS` in `timeline.js` (city / highway); physics, votes, verdict, HUD text, actuator and
  sound all derive from it. City output unchanged (regression frames + identical loudness profile).
- Highway: car 3.0 m/s², τ 1.8 s → decision gap 9.64 m, closing 5.4 m/s, TTC 1.79 s; EGO rejects;
  rider reacts 0.5 s, brakes 8.5 m/s² → closest 2.24 m; bike stops at w = 14.29 (t ≈ 25.7).
- Sound: `src/sound.py highway` → `aras_mix_highway.wav`: no servo; heavy impact on the reject;
  FCW keeps sounding while the rider brakes; no sparkle on WARN.
- Review catch: the highway heading said "WARN ONLY" before EGO voted (spoiler); now it stays
  "AUTO-BRAKE" until the verdict.

**Round 12-13: portrait + icon**
- Finals (on disk only, git-ignored): `portrait/aras_trailer.mp4`, `portrait/aras_trailer_nobgm.mp4`,
  `portrait/aras_trailer_70kmh.mp4`, `portrait/aras_trailer_70kmh_nobgm.mp4` (each 31 s, 1080p30,
  peak −1.2 dB, AAC offset measured 0 samples).
- `build.sh` (in this job) → `out/web/` (self-contained interactive player, tested in both
  scenarios) + `out/posters/`. Serve: `python3 -m http.server 8000 --directory out/web`.

## Credits

- "Motorcycle" by Poly by Google, https://poly.pizza/m/dse64pqMKAR, CC-BY 3.0
- "Helmet" by CreativeTechLab, https://poly.pizza/m/uSCGe4LD2v, CC-BY 3.0
- "Animated Human" by Quaternius, https://poly.pizza/m/c3Ibh9I3udk, CC0 1.0
- Fonts: Archivo, Noto Serif, JetBrains Mono (SIL OFL 1.1), see `src/fonts/SOURCES.md`
- Music: "House Vibez" by Lily J, Mixkit Stock Music Free License (no attribution required), https://assets.mixkit.co/music/745/745.mp3
- Sound effects (Freesound, all CC0):
- "Motorcycle Accelerate and Cruise 28-sec" by brucehep, https://freesound.org/people/brucehep/sounds/724078/, CC0-1.0 (MP3 preview)
- "Motorcycle Startup and Idle" by brucehep, https://freesound.org/people/brucehep/sounds/724080/, CC0-1.0 (MP3 preview)
- "Whoosh For Whip Zoom" by BennettFilmTeacher, https://freesound.org/people/BennettFilmTeacher/sounds/486234/, CC0-1.0 (MP3 preview)
- "Little Whoosh 3" by ch_ase, https://freesound.org/people/ch_ase/sounds/423798/, CC0-1.0 (MP3 preview)
- "Switch Flip #1" by IanStarGem, https://freesound.org/people/IanStarGem/sounds/278205/, CC0-1.0 (MP3 preview)
- "Metallic_Click" by BlondPanda, https://freesound.org/people/BlondPanda/sounds/778444/, CC0-1.0 (MP3 preview)
- "Low Thud" by Qvantor, https://freesound.org/people/Qvantor/sounds/879272/, CC0-1.0 (MP3 preview)
- "Distorted Impact Short.wav" by Rizzard, https://freesound.org/people/Rizzard/sounds/558238/, CC0-1.0 (MP3 preview)
- "Sub Drop Smooth.wav" by newagesoup, https://freesound.org/people/newagesoup/sounds/428073/, CC0-1.0 (MP3 preview)
- "Cinematic Riser #3 subtle" by BeaconStudio, https://freesound.org/people/BeaconStudio/sounds/859482/, CC0-1.0 (MP3 preview)
- "servomotor.wav" by vacuumfan7072, https://freesound.org/people/vacuumfan7072/sounds/264592/, CC0-1.0 (MP3 preview)
- "vibration.wav" by zagalo75, https://freesound.org/people/zagalo75/sounds/642314/, CC0-1.0 (MP3 preview)
- "Tire.ogg" by egomassive, https://freesound.org/people/egomassive/sounds/536769/, CC0-1.0 (MP3 preview)
- "Flying_02.wav" by darrenpasemko, https://freesound.org/people/darrenpasemko/sounds/676851/, CC0-1.0 (MP3 preview)

## Promote?

**Decided (round 12):** 1 promoted, 2 not promoted (lessons kept in the kit index), 3 promoted as
`phosphor-hazard`. Original candidates:
1. Recipe `showcase--web-interactive--decision-timeline`: two-clock timeline (film vs world),
   HUD modes as a pure SVG function, scan-in hook via clipping plane, frame-exact capture
   (`__setT` + Playwright) → trailer, sound on the same clock (tape-stop). Minimal `src/` without assets.
2. Recipe `asset--blender--rider-on-vehicle`: sourcing on Poly Pizza, posing a glTF rig with
   hand-solved two-bone IK, mounting real CAD, GLB export. Mostly notes plus one script.
3. Style pack `magi`: not yet (rule: only when picked again).
