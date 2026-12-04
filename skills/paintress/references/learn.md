# Learn

Paintress improves by keeping what worked. After the user is satisfied, offer once:
"Save this as a recipe?"

## A recipe is

```
recipes/<form>--<backend>--<short-name>/
  brief.yaml      the final Brief, with private data paths replaced by descriptions
  src/            the minimal working source (no private data, no large assets)
  preview.png     one key frame
  notes.md        see below
```

`notes.md` answers:
- Which intake questions mattered, and which turned out not to?
- What changed after the first review, and why?
- What would you do first next time?
- Anything the routing table got wrong? (Then fix `routing.md` too.)

## Where recipes go

- While developing Paintress: into `skills/paintress/recipes/` in this repo, by PR or commit.
- In someone else's project: into `<project>/paintress/recipes/`. Paintress checks
  both locations at step 6.

Never put the user's private data or proprietary assets into a recipe that may be
published. Ask if unsure.
