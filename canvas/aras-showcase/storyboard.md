# aras-showcase: storyboard v2

v2 (after first-draft review): the hook is now a scan-in on the subject, not a UI
screen; the film runs 31 s so the end card holds ~2 s.

Takeaway: three independent minds (vision, radar, ego-motion) watch the road; when all
three agree, the motorcycle brakes itself. Style A. ~31 s, 16:9. The web page plays this
timeline (scrub + free-orbit toggle); the trailer is a frame-exact capture of it.

Guidance applied (vendor craft guides):
- Lemo DIRECTOR: hook in the first 3 s, one subject/goal/turn, one signature shot at the
  peak, at least 4 camera moves, an ending that echoes the opening.
- shotcraft: R1 hold key info at least 1 s; R3 slow by default, main action arc at least 3 s;
  Q4 one glow moment per shot; Q5 one hero in the opening; Q7 object close-up = side tilt +
  visible height + orbit + dark ground; `fui-hud-moves` lock-on at most twice;
  `tension-camera-moves` A (bullet-time freeze orbit) as the signature.

| # | Time | Beat | Picture | Camera | HUD / type |
|---|---|---|---|---|---|
| 1 | 0.0–3.0 | **Hook** | A plane of light sweeps forward and draws the world into existence around the moving bike: road, bike, rider, traffic. | wide and high, pushing in (continues into beat 2) | "ARAS // SYSTEM ONLINE · SENSORS 5/5"; clock counts T−3 → T+0 |
| 2 | 3.0–8.0 | **Ride** | Motorcycle (+ rider) cruising a city road at 32 km/h, lead car ahead, traffic in other lanes. | chase cam, slow push-in (move 1) | corner telemetry only: speed, lean, T+ |
| 3 | 8.0–12.0 | **The hardware** | Lines scan over the bike; brackets lock onto the 4 Aras parts in turn: front radar+camera, black box, rear radar, brake actuator. Labels roll from glyphs to values. | low orbit around the bike, ~70° (move 2) | part callouts on dark plates; accent only on locked values |
| 4 | 12.0–15.0 | **Trouble** | Lead car's brake lights flare; it slows hard. Threat corridor (2 m) draws itself forward from the bike. VISION·1 brackets snap onto the car (lock-on 1 of 2). | back to chase, slight push | "VISION·1 LOCK · CAR 0.91"; TTC readout starts counting down |
| 5 | 15.0–19.0 | **The vote** | Hard cut to the full-frame three-panel screen. Panels flip green one at a time: VISION·1 → RADAR·2 (TTC 1.84 < 2.00) → EGO·3 (32 km/h in 5–50). Each holds ≥ 0.8 s. "3 / 3 AGREE". | none (screen) | the centrepiece; heavy serif "AUTO-BRAKE" header |
| 6 | 19.0–23.0 | **Signature: freeze** | Cut back: the instant before braking, frozen. Bike, car, corridor, HUD all still; "BRAKE" verdict stamped. | bullet-time orbit ~52° around bike and car, then back (move 3) | verdict box; everything else static |
| 7 | 23.0–26.0 | **Brake** | Time resumes. Actuator pulses (one glow); bike decelerates, nose dips; gap settles ~3 m; handlebar grips pulse (haptic rings). TTC climbs back to ∞. | chase, slight shake on the pulse only | TTC → "—"; EGO speed falls to 0 |
| 8 | 26.0–31.0 | **Resolve** | World dims; bike stopped safely behind the car. Cut to the panel screen, now all green, then the "ARAS" title holds ~2 s with credits. | crane pull-back, isolation (move 4) | "ALL CLEAR"; title + tagline |

Second scenario on the web page (built, round 11; `?scenario=highway` or key `h`): the **70 km/h
contrast**. Same beats; the car brakes 3.0 m/s², TTC 1.79 s; EGO votes REJECT (outside 5–50),
verdict WARN, no actuator; the haptic alert gets the rider braking after 0.5 s at 8.5 m/s²
(closest 2.2 m). The heading says AUTO-BRAKE until the verdict, so the result isn't spoiled.

Approved (round 7): beats and timing, tagline. Sound: synthesised (decision 22).
v2 hook change: Claude's call after the user's "a bit cringe" note; the user to confirm on the next watch.
