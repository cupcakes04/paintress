# aras-showcase: storyboard v1

Takeaway: three independent minds (vision, radar, ego-motion) watch the road; when all
three agree, the motorcycle brakes itself. Style A. ~29 s, 16:9. The web page plays this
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
| 1 | 0.0–3.0 | **Hook** | Black. The three panels blink on, dark, outlined orange. VISION·1 flashes orange "CONTACT". | locked, frontal | panels STANDBY; hard cut out |
| 2 | 3.0–8.0 | **Ride** | Motorcycle (+ rider) cruising a city road at 32 km/h, lead car ahead, traffic in other lanes. | chase cam, slow push-in (move 1) | corner telemetry only: speed, lean, T+ |
| 3 | 8.0–12.0 | **The hardware** | Lines scan over the bike; brackets lock onto the 4 Aras parts in turn: front radar+camera, black box, rear radar, brake actuator. Labels roll from glyphs to values. | low orbit around the bike, ~70° (move 2) | part callouts on dark plates; accent only on locked values |
| 4 | 12.0–15.0 | **Trouble** | Lead car's brake lights flare; it slows hard. Threat corridor (2 m) draws itself forward from the bike. VISION·1 brackets snap onto the car (lock-on 1 of 2). | back to chase, slight push | "VISION·1 LOCK · CAR 0.91"; TTC readout starts counting down |
| 5 | 15.0–19.0 | **The vote** | Hard cut to the full-frame three-panel screen. Panels flip green one at a time: VISION·1 → RADAR·2 (TTC 1.84 < 2.00) → EGO·3 (32 km/h in 5–50). Each holds ≥ 0.8 s. "3 / 3 AGREE". | none (screen) | the centrepiece; heavy serif "AUTO-BRAKE" header |
| 6 | 19.0–23.0 | **Signature: freeze** | Cut back: the instant before braking, frozen. Bike, car, corridor, HUD all still; "BRAKE" verdict stamped. | bullet-time orbit ~52° around bike and car, then back (move 3) | verdict box; everything else static |
| 7 | 23.0–26.0 | **Brake** | Time resumes. Actuator pulses (one glow); bike decelerates, nose dips; gap settles ~3 m; handlebar grips pulse (haptic rings). TTC climbs back to ∞. | chase, slight shake on the pulse only | TTC → "—"; EGO speed falls to 0 |
| 8 | 26.0–29.0 | **Resolve + echo** | World dims; bike stopped safely behind the car. End on the panel screen again, now all green, then "ARAS" title. | crane pull-back, isolation (move 4) | "ALL CLEAR"; title + tagline |

Stretch, as a second scenario on the web page rather than in the main cut: the **70 km/h
contrast**. EGO votes REJECT (outside 5–50), so it shows WARN and no brake.

Open for approval:
- The beat order and timing above.
- The tagline for beat 8 (draft: "Three minds. One decision.").
- Sound for the trailer (see question in chat).

Key-frame thumbnails come after the real models are in, since the models change every frame.
