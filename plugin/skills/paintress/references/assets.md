# Assets

List every asset the visual needs before building. Each one gets a source:

| Source | Meaning | Examples |
|---|---|---|
| `provide` | Only the user has it, or it must be the real thing | data files, CAD/mesh, footage, logos, photos of the real device, voice |
| `generate` | You can make it, with code or a generation tool | icons, diagrams, textures, simple 3D primitives, synthetic audio, title cards |
| `placeholder` | A stand-in shape, clearly swappable later | box for a device, grey rectangle for a screenshot |

## Rules

- Default to `placeholder` for anything that blocks progress. Build the whole piece
  with placeholders first; swap in real assets once the structure is approved.
- `truth`-critical inputs (data, model parameters) are never `placeholder` unless
  `truth` is `illustrative`.
- Name each placeholder in the output (`[PLACEHOLDER: device mesh]`) or in `notes.md`,
  so none ship by accident.
- Record licence and origin for anything not made by you or the user.

## The request list

Send the user **one** list, `provide` items only, each with:
the asset, the format you prefer, and what happens if they don't have it.

```
Needed from you:
1. Evaluation results, CSV, one row per image. Without it: illustrative data only.
2. Product logo, SVG. Without it: text title.
```

Update `assets[].status` in the Brief as things arrive.
