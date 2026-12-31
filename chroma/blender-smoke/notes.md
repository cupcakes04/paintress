# blender-smoke

Not a real job: no Brief, no audience. A check that the Blender route works on the native
Windows setup (decision 44) end to end: source, light, render, export.

## What ran (2026-12-22)

| Step | Result |
|---|---|
| Blender 5.3 add-on socket on `localhost:9876` | up; `ping` and `get_scene_info` fine |
| Poly Haven (CC0, no key) | was **off** in the add-on; switched on (`scene.blendermcp_use_polyhaven = True`, setup step 5) |
| Source a model | `BarberShopChair_01` (Poly Haven, CC0, Fernando Quinn), 1k, imported with materials |
| Source lighting | HDRI `photo_studio_01` (CC0, Sergej Majboroda) as light only; camera sees a dark backdrop |
| Light + camera + render | warm key, cool rim, 70 mm, EEVEE, 1280x720 PNG: `out/chair_35.png`, `out/chair_-32.png` |
| Export for web | `assets/barber_chair.glb`, 5.2 MB; one warning: several image nodes feed one texture slot, glTF keeps the first |

## What did not work

- **The MCP server never connected in this session** (`CONNECTION_CLOSED`): `uv` was installed
  after the AI client started, so `uvx` was not on its PATH. Fix: restart the client. Meanwhile
  `src/bl.py` drives the add-on socket directly with the same commands (`execute_code`,
  `download_polyhaven_asset`, ...), so the route doesn't depend on the MCP layer.
- `download_polyhaven_asset` takes only `blend` for models (not `gltf`).
- EEVEE draft: the rim light's glare on the floor is noisy at -32 deg. Cycles or a rougher floor if it matters.

## Credits

Chair: Fernando Quinn, https://polyhaven.com/a/BarberShopChair_01 (CC0).
HDRI: Sergej Majboroda, https://polyhaven.com/a/photo_studio_01 (CC0).

## Promote?

Nothing. If a real job uses Blender, it should produce `backends/blender.md` (decision 6: backends
come from real jobs); this folder's `src/` is raw material for it, not a recipe.
