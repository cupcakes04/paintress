# ARAS: three minds, one decision

A showcase of ARAS, a motorcycle rider-assistance system: three independent checks
(vision, radar, ego-motion) vote, and only when all three agree does the bike brake itself.
Made with Paintress (job: [`canvas/aras-showcase/`](../../canvas/aras-showcase/)).

![The vote](posters/city_t18.60.jpg)

## Watch / open

| | |
|---|---|
| Trailer, with music | `video/aras_trailer.mp4` (31 s, 1080p30) |
| Trailer, effects only | `video/aras_trailer_nobgm.mp4` |
| Interactive | serve `web/` and open it: `python3 -m http.server 8000 --directory web` → http://localhost:8000 |

Interactive keys: space play/pause · ←/→ seek · 1–8 jump to a beat · o free camera ·
m mute · **h switch 32 km/h ↔ 70 km/h**. At 70 km/h the ego check rejects (auto-brake
only works at 5–50 km/h), so ARAS warns instead of braking and the rider brakes on the
haptic alert.

`web/` and `video/` are not in git (size; the soundtrack's music licence covers use in a
video, not redistribution of the track). Rebuild them with `./build.sh` after rendering the job.

## Posters

| | |
|---|---|
| ![](posters/city_t15.80.jpg) | ![](posters/city_t20.60.jpg) |
| ![](posters/city_t24.60.jpg) | ![](posters/highway_t18.60.jpg) |

## Credits

- Models: "Motorcycle" by Poly by Google (CC-BY 3.0) and "Helmet" by CreativeTechLab (CC-BY 3.0),
  via poly.pizza; "Animated Human" by Quaternius (CC0). ARAS hardware: the ARAS project's own CAD.
- Sound: Freesound recordings (all CC0, list in the job's notes); music "House Vibez" by Lily J
  (Mixkit Stock Music Free License).
- Fonts: Archivo, Noto Serif, JetBrains Mono (SIL OFL 1.1).
- Look: qualities borrowed from a decision-screen reference; no source names, logos or frames used.
