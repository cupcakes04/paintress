# Styles

A style pack is art direction as data, independent of any engine. Backends read the
tokens and map them to their own settings. This is where design knowledge lives, so the
user doesn't need any.

## A pack

```
styles/<name>/
  style.md      tokens (below), mood in a sentence, do / don't, when to use
  swatch.png    optional: a rendered sample, used when offering choices
```

Tokens every pack defines:

| Group | Tokens |
|---|---|
| colour | `bg`, `fg`, `muted`, `accent`, `series` (ordered, 4–8), `good`, `bad` |
| type | `font-display`, `font-body`, `font-mono`, scale (sizes for title / body / label) |
| space | base unit, generous or dense |
| motion | `fast`, `normal`, `slow` durations; default easing; "calm" or "energetic" |
| shape | corner radius, stroke width, flat or shaded |

## From references to a pack

When the Brief has `style.references`, this is your job, not the user's:

1. **Extract qualities.** For each reference, write down what makes it feel that way,
   in these dimensions: palette (family, contrast, saturation), light (flat, dramatic,
   soft), texture (clean vector, painterly, grain, pixel), type (classical, technical,
   handwritten), shape (geometric, ornamental, organic), motion (calm, snappy, weighty),
   composition (centred, sparse, dense), mood (one or two words).
   Record them in `style.qualities` in the Brief.
2. **Check fit with the takeaway.** A reference's mood can fight the message: a moody,
   dark look can bury a chart that must be read at a glance. If it does, say so and
   propose how to keep the feel without losing legibility.
3. **Make 2–3 variants** that interpret the qualities differently (e.g. faithful,
   restrained, bold), render the same key frame in each, and let the user pick.
4. **Save the winner** as a pack if the user is likely to reuse it (see *Where packs live*).

### Borrow qualities, not the thing

References are for *feel*. Never reproduce a source's characters, logos, UI, specific
artwork, names or music, even recoloured or renamed, and especially not in anything
public. "Gold ornament on near-black, painterly brush texture, melancholy" is a
quality; a recognisable character or the game's title card is not.

## Choosing a pack

- No references and `style.pack: auto` → use `default`, unless the Brief's audience
  or venue clearly calls for something else.
- If the look matters to the user (`effort: polish`, a showcase, public release),
  render the **same key frame** in 2–3 packs and let them pick. Don't describe styles in words.
- A choice the user makes repeatedly is a signal: offer to save it as their own pack.

## Where packs live

- Packs that ship with Paintress: `styles/` in this plugin.
- A user's own packs: **in their project**, `<project>/paintress/styles/<name>/`, next to
  their recipes. Never in a personal or global folder: a look comes back on purpose, not by
  default. To use a pack in another project, copy it there.
- Check both locations when choosing a pack (step 5).

## Borrowing

Other projects' style libraries (e.g. Lemo-Opuscar's) are good references for a film
look, but check their licence before copying any text into a pack here.
Lemo-Opuscar's style docs are CC BY-NC 4.0: reading and following them for one
film is allowed; copying them into this repo is not.
