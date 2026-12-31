# Notes: Which Time?

## Tool: Google Flow, by hand, on the user's AI Pro plan

From Google's help pages, read 31 December 2026
([costs](https://support.google.com/flow/answer/16526234),
[features](https://support.google.com/flow/answer/16352836)). Limits can change at any time;
trust the figure Flow shows before generating.

- **Allowance:** 1,000 credits a month on Pro, plus 50 a day that don't roll over.
- **Omni Flash 1.2:** 3 credits a second at 720p, up to 10 s a clip. Longer clips cost extra.
- **Upscale to 1080p:** free up to 10 s, for subscribers.
- **Consistency:** reference images ("ingredients") and saved characters can be reused across clips.

| Step | Credits |
|---|---|
| One full round, 16 s at 720p | 48 |
| Upscaling the approved clips to 1080p | 0 |
| **Three rounds** | **about 150**, before images |

Draft at 720p, not 360p: an approved draft can then be upscaled as it is, not remade as a different take.
Not confirmed: the cost of an image, a visible watermark, how good the speech and sound are.

No official connector was found. Unofficial ones are ruled out: at least one works around Google's
bot checks. The official Claude in Chrome extension could operate Flow in the user's browser, untested.

## Parked for later: Higgsfield

The route if this grows and the agent should run the loop itself. Read 31 December 2026, so re-check
([connector](https://higgsfield.ai/mcp), [plans](https://higgsfield.ai/pricing.md),
[rates](https://higgsfield.ai/blog/kling-4-5-multi-shot-video)).

- Official connector: claude.ai/customize/connectors → add `mcp.higgsfield.ai/mcp`. Or the CLI,
  `npm i -g @higgsfield/cli`.
- Starter, billed monthly: $19, 270 credits, renews automatically, unused credits expire.
- Kling 4.5: 2 credits a second at 480p, 7.75 at 1080p. This piece would take about 190 before images.

## Craft choices

- **The camera never moves.** Film guides usually ask for varied camera moves. Broken on purpose:
  the fridge can't move, and the stillness makes it feel like something is watching.
- **His face fills at least a third of the frame**, so the small expressions read.
- **The operator's voice is added afterwards**, so we can try readings without paying for video again.
- **The ending is a sound:** the hum clicking off, after he is already gone.

## Character sheet prompt (not run yet)

> Character reference sheet of one invented man, photorealistic, on a plain light grey background
> with soft even light. He is 38, ordinary-looking, slightly heavy around the middle, with short dark
> hair flattened on one side from sleep, two days of stubble and tired, kind eyes. He wears a faded
> navy T-shirt with a stretched collar and grey pyjama bottoms. He is barefoot. Top row: full body
> from the front, three-quarter and side. Bottom row: three close-ups of his face: blank and half
> asleep; quietly confused; taking in something slightly sad and slightly funny. The same man and
> clothes in every view. Natural skin, no glamour. No text, no logos.

Approve it on one question: **would you feel a bit sorry for him and still smile?**
