# Intake

Goal: an **unambiguous** Brief. Grill hard on intent; don't ask about taste.

Friction is welcome here when it's productive. The test for every question:
**would a different answer change what gets built?** If yes, ask, and keep asking
until the answer is specific. If no, don't ask: decide and note it as an assumption.

## Required

| Field | Opening question | Why it matters |
|---|---|---|
| `takeaway` | "After seeing this, what should the viewer understand, feel, or do? One sentence." | Everything is judged against this. |
| `audience` | "Who sees it, and what do they already know?" | Sets the level of detail and what to explain. |
| `venue` | "Where will it be shown: a slide, a web link, a video, a printout, live on screen, something people play?" | Picks the family of backends. |
| `truth` | "Will anyone check the numbers? Must this match real data or a real model, or can it be illustrative?" | Decides whether you may simplify or invent. |

## Ask when relevant

| Field | Ask when |
|---|---|
| `data` | `truth` is `data-true` or `model-true`: "What data, equations or simulation output do you have? What format, what columns, what units?" |
| `interaction` | venue is web, live or game: "Should viewers just watch, scrub through, explore by dragging, or play?" |
| `duration_or_size` | venue is video, slide or print |
| `deadline` / `effort` | the job looks big: "Is this a quick sketch or something to polish?" |
| `style.references` | **always ask once**, see below |

## Ask for taste references

Ask once per job, in plain words: "Anything you've seen that has the feel you want?
A game, film, show, website, artist, or a screenshot. Names are enough. 'No idea' is fine."

- A name or a screenshot is plenty. Don't make them explain *why*: working that out
  is the art department's job (`styles/README.md`).
- If they give several, ask which one matters most.
- If they give none, use the default pack. Don't push.
- Ask it after the takeaway is settled, so the look serves the message rather than leading it.

## Grill the takeaway

A takeaway passes only when all of these hold. Push back until it does:

- **Specific**: names the thing and the claim. "Shows how the model works" fails;
  "the model's errors cluster at night" passes.
- **One claim**: two claims → two visuals, or pick the primary. Ask which.
- **Could be wrong**: if no data or result could contradict it, it's a topic, not a takeaway.
- **Has a deciding frame**: ask "If the viewer saw only one frame, what is on it?"
  If the user can't say, the takeaway isn't settled yet.

When the takeaway is fuzzy, offer 2–3 candidate sentences a viewer could say afterwards
("Quicksort is fast because each split roughly halves the work" vs "Quicksort beats
bubble sort on large inputs") and make the user pick or edit one. Never start building on a fuzzy takeaway.

## Challenge, don't just collect

- **Play the skeptical viewer.** "Someone in your audience sees this and says ___. What should they have seen to not say that?" This finds missing context and success criteria.
- **Surface contradictions.** E.g. "illustrative" truth but an audience that will check numbers; a 10-second slot for a mechanism with six steps. Name it and make the user choose.
- **Follow up vague answers once more.** "General audience" → "Technical or not? Would they know what a histogram is?"
- **State assumptions out loud.** End each round with "Assuming: …" and let the user correct them. A silent assumption is an ambiguity you've hidden.

## Never ask

- Design vocabulary: colours, fonts, easing, layout. Those are craft decisions; make
  them from the references and show variants (`styles/README.md`). The user may just
  accept them; that's fine.
- Which engine or library. That's routing's job; state the choice afterwards.
- Anything you can find out by reading the user's files.

## Rounds and stopping

- Rounds of at most 4 questions, each answerable in a few words, with a recommended
  answer where you have one. Several rounds are normal for anything non-trivial.
- If the user says "you decide" on an **intent** question, decide, but say what you
  decided and what it changes, so they can object.
- **Stop when** every required field is specific, the takeaway passes the checks above,
  and every remaining open question would not change the build. Then write the Brief.
