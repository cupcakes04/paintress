# Review

Never show the user something you haven't looked at yourself.

## 1. Render previews

Every backend must produce, in `out/`:
- the artifact itself;
- **key frames** as PNGs: at least start, the takeaway moment, end. For interactive
  pieces: the default state and one or two interacted states;
- for video: a contact sheet (a grid of frames) is enough to review motion layout.

## 2. Look, then check

Open the frames and check, in this order:

1. **Takeaway**: from the key frame alone, could the audience state the takeaway?
   If not, nothing else matters yet.
2. **Success criteria**: each `success` line in the Brief: pass or fail.
3. **Truth audit**:
   - `data-true`: pick 2–3 marks and trace each back to a value in the data.
   - `model-true`: confirm motion comes from the model code, not hand keyframes.
   - `illustrative`: is it labelled where the audience might mistake it for results?
4. **Legibility**: text readable at the venue's real size (slide at the back of a
   room, phone for web); sufficient contrast; colour isn't the only signal.
5. **Craft**: overlaps, clipping, jitter, inconsistent spacing, leftover placeholders.

Fix what fails and render again. Two or three passes is normal.

## 2b. Vendor pass

For every external skill or guide whose rules shaped this job, run **its own** review
checklist before showing the user (e.g. a video skill's final-review list), and record in
`notes.md` a table: item, result, fix. Mark it a self-review unless an independent reviewer
did it. Guidance you consulted but didn't verify is the most common gap.

## 3. Show the user

Show the key frames or the artifact, then ask about **at most three** specific things
you're unsure of. Not "what do you think?", but "Is the night-time cluster obvious
without reading the axis, or should it be called out?"

## 4. Taste decisions

If the user is unhappy but can't say why, that's a taste question: render 2–3
variants that differ in one dimension (density, colour, pacing, camera) and let them pick.
Record the choice in `notes.md`. It feeds the style pack.
