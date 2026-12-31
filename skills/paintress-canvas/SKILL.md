---
name: paintress-canvas
description: Paintress's feel mode. Make a short film whose point is what the viewer feels, above all a film that tells a story, using generative image and video models and starting from a half-formed thought. Also for mood pieces, music videos and visual poems, which are only lightly tested. Use when the user wants to make something expressive rather than to explain something, or asks for Paintress canvas mode. Not for explaining an idea, system, result or dataset; that is the paintress-chroma skill.
---

# Paintress Canvas

The **feel** mode. The user brings a thought, you direct, a video model renders, and the user judges.

If the viewer should mainly *understand* something, use the `paintress-chroma` skill instead. If the user wants
both, ask which one leads.

Written from **one finished film**: a one-minute story with one character and a still camera. Steps marked ◻
are guesses, not done this way on that film; the last section says how far to trust the rest.

## The loop

| Step | What happens | Done when |
|---|---|---|
| 1. Intent | Argue the thought out | It fits on one page, `intent.md`, and the user agrees |
| 2. Words | Write what we see, every line and every sound | The user agrees, and ◻ a new viewer, if there is one, can say what happens |
| 3. Stills | Settle people, places and framing, one image at a time | The user has picked them |
| 4. Rough | Put stills and stand-in voices in time, almost free | The user believes the story and the pace |
| 5. Scenes | Generate scene by scene, at draft quality | You have checked every clip |
| 6. Full draft | The user watches, then a fresh critic and, if there is one, a new viewer ◻ | The user has ruled on what to change |
| 7. Fix | Redo only what failed | The user accepts the whole film |
| 8. Final | Full quality, then check it from start to end | The user would show it to someone |

**Expect to go back.** Words keep changing until late, and the biggest gains come from that. When a scene doesn't land,
look for the fault in the words before rendering it again. A new scene goes through steps 2 to 4 too.

## Intent: argue before agreeing

It starts from a gap or a random thought, not an instruction. Suggest, let the user react or
counter, and argue without being asked. For every choice that changes the piece:

1. Give a verdict (agree, agree with a change, disagree) and why.
2. Give the strongest real case against it, including against your own suggestions. If there
   isn't one, say so. Never invent one.
3. If the user overrides you without a reason, ask once what's behind it. "It just feels right"
   is a full answer.
4. Hold your view until you hear a new reason.
5. The user decides. Commit to it, and log both sides under Rulings.

When something keeps bothering the user, ask whether the story should answer it before you try to hide it.

`intent.md` has these headings: What it is · What the viewer should feel · What the viewer must know · The scenes ·
Must have · Must not have · Constraints (length, spending limit) · Done when · Rulings (date, decision, the
user's reason, your objection). A ruling that comes up twice moves into the body.

**What the viewer must know:** for each line or image that has to land, list what someone must already know and where
the film shows it. A packed suitcase means nothing until we know who had promised to stay. You and the user
know the story, so neither of you can test this.

## Judging

- **The user goes first,** before hearing your list. If they reject something, ask whether it's the idea or how it was made.
- **Name the stand-ins** before showing a rough. It tests story and pace, not acting or voices.
- **A new viewer** is a person who doesn't know the story. Worth having, never required: the user has to find them. If
  there is nobody, record the gap and carry on. With one, use them on the words, where mistakes are cheapest; a second,
  since the first is no longer new, watches the first full draft. Explain nothing; ask what happened, what they felt and
  where they got lost.
- **A fresh critic** comes in on the first full draft: a session that hasn't seen the planning. Give it the intent, the
  stills and the film. It lists where the film fails the intent, scene by scene, and what it couldn't judge.
  ◻ If you can't watch video or hear sound yourself, suggest a model that can for this job.
- **Sort the critique** into do and don't, against the intent and with reasons. The user decides. Expect to turn some of it down.
- **Say what you can't judge.** From still frames you can't judge movement, and without hearing you can't judge
  sound. Say so each time, and point the user to those moments.

## Making the scenes

- **Generate clips separately,** so a failed one can be redone alone, and plan what hides each join.
- **One job per clip,** with little movement. Split the acting from a difficult action; start both from the same still.
- **Work around what the model gets wrong,** often hands and contact. Pick a pose it does well and cut before it fails.
- **Check that it could really happen,** not only for visual faults. Does the drawer slide through the table?
- **Don't patch a new scene out of old clips,** except to test it. It needs its own acting.
- **Don't speed up people** or play their steps backwards.
- **Draft at a quality that can be enlarged,** so the approved take is the one in the final. Compare an AI upscale with a
  plain enlargement at full size, above all on skin and cloth.

## Sound

Plan it with the words. Voices, a steady background sound, a few clear effects and silence can carry a film.

- Take lines spoken on camera from the clip, so the lips match. Make unseen voices separately, so another
  reading needs no new picture.
- Decide where each voice comes from (a radio, the next room, someone's head) and make it sound that way.
- Measurements and speech recognition can find faults, but not whether a line lands.

## When the camera never moves (optional)

- Make other times of day or seasons as edits of one approved still, so people and set match.
- To join two clips from the same still, match the light, then glide the pose across. A cross-fade shows two faces.
- An object that stands still in front of everything can be laid over finished clips from a still.

## Rules

- **Spending: one yes per scene, within a limit the user sets** before the first paid render. Say what the scene is for and
  what it should cost; the yes covers its clips and retakes. Report what is spent and left, and say when a scene runs
  over its estimate. Ask again for a new scene, and stop at the limit.
- **Never resubmit a job whose status is unknown.**
- **People are invented** unless the user says otherwise.
- **References give qualities** (light, texture, pace), never characters, logos or artwork to copy.
- **Generated footage is illustrative.** Never present it as evidence that something happened or works.
- **Models and tools are replaceable.** Name them, with prices and the date checked, in the piece's
  `notes.md`, never here.

## Piece folder

```
<project>/paintress/<piece>/
  state.md     where the piece stands, what is spent, the next action; read first, keep current
  intent.md    what is being made, and the rulings
  notes.md     tools, costs, prompts, verdicts, how to build it again
  assets/      references and inputs
  out/         drafts and working renders; keep every take that cost something
  portrait/    the finals only
```

If the project already has a convention, follow it.

## How far to trust this

- **Worked on one film:** arguing before agreeing, stills first, cheap roughs, one job per clip, hidden joins,
  separate unseen voices, sorting a written review, and the still-camera section.
- **Learned from its mistakes, not yet tried:** a new viewer on the words (nobody tested them, and early
  roughs failed for missing context); a new viewer on the *first* full draft (the only one saw the last); one yes per
  scene within a limit (that film kept to none, and much went on scenes that were dropped).
- **Not tested:** a moving camera, several characters, longer films, and briefing the critic as described (the one
  review came from outside the loop). That film was directed by an agent that could neither hear it nor see it move, and
  used one video model. A critic that can do both, or a stronger video model, may change what is worth working around.
- **Lightly tested:** mood pieces and music videos. An explainer's trailer was cut to a beat, but neither kind has been
  made with this loop. Agree with the user which steps fit.
