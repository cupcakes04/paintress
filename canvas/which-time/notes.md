# Notes: Which Time?

## Tool: Google Flow, on the user's AI Pro plan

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
| One full round, 8 s + 10 s at 720p | 54 |
| Upscaling the approved clips to 1080p | 0 |
| **Two rounds** (the limit in `intent.md`) | **108** |

Draft at 720p, not 360p: an approved draft can then be upscaled as it is, not remade as a different take.
**Images cost 0 credits** on Pro, with daily limits per model, the lowest being 75 a day for Nano Banana 3 at
2K ([image help](https://support.google.com/flow/answer/16729550), read 31 December 2026). So test
everything possible as stills before paying for video. Where to look in Flow: cost before generating, Settings at the top right of the
prompt box; balance, the profile picture; history, <https://one.google.com/ai/activity>.

Not confirmed: a visible watermark on video, how good the speech and sound are.

No official connector was found. Unofficial ones are ruled out: at least one works around Google's
bot checks. The official Claude in Chrome extension
operates Flow in the user's browser: used from clip 3 on, see "Working Flow through Chrome".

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

## Character sheet prompt, realistic (run 2026-12-31)

> Character reference sheet of one invented man, photorealistic, on a plain light grey background
> with soft even light. He is 38, ordinary-looking, slightly heavy around the middle, with short dark
> hair flattened on one side from sleep, two days of stubble and tired, kind eyes. He wears a faded
> navy T-shirt with a stretched collar and grey pyjama bottoms. He is barefoot. Top row: full body
> from the front, three-quarter and side. Bottom row: three close-ups of his face: blank and half
> asleep; quietly confused; taking in something slightly sad and slightly funny. The same man and
> clothes in every view. Natural skin, no glamour. No text, no logos.

Approve it on one question: **would you feel a bit sorry for him and still smile?**

**Results:** `assets/man-a.jpg` and `assets/man-b.jpg`, both 2720 × 1530, no watermark visible. The agent
prefers B: sleepier eyes, messier hair, a more faded shirt, and pyjama bottoms where A has cuffed joggers.
In both, the last face is a plain friendly smile, not "slightly sad and slightly funny".
The user finds realistic people a bit weird, so a stylised version gets tried before anything is approved.

## Character sheet prompt, stop-motion puppet (run 2026-12-31)

> Character reference sheet of one invented man as a handmade stop-motion animation puppet,
> photographed in a studio on a plain light grey background with soft even light. He is 38,
> ordinary-looking, slightly heavy around the middle, with natural adult proportions, not cute and not a
> caricature. Matte, softly textured skin with faint sculpting marks, short dark hair flattened on one
> side from sleep, painted stubble, small tired, kind eyes with heavy lids. He wears a faded navy
> T-shirt with a stretched collar and grey pyjama bottoms, sewn from real fabric at miniature scale. He
> is barefoot. Top row: full body from the front, three-quarter and side. Bottom row: three close-ups of
> his face: blank and half asleep; quietly confused; mouth almost still, brows slightly raised, as if he
> has just been told something sad that is also a little funny. The same puppet and clothes in every
> view. No visible joints, seams, strings or stands. No text, no logos.

**Results:** `assets/puppet-a.jpg` and `assets/puppet-b.jpg`, both 2720 × 1530, no watermark visible.
Both are plainly handmade and both get the sad-and-funny face the realistic sheets missed. The agent
prefers B: clean clothes (A has stains on the shirt and trousers, which say "neglected" and are hard to keep
the same across clips) and the stronger last face. Against B: its big head and short legs look a
little like a toddler at full length. The film mostly shows him from the chest up, so that should matter less.

## Kitchen prompt, night (run 2026-12-31)

> A handmade miniature stop-motion film set, photographed from inside an open fridge looking out into a
> small, ordinary kitchen at night. Wide 16:9 frame, camera level with an adult's face, perfectly
> straight on. The edges of the frame show the inside of the fridge, slightly out of focus: a glass shelf along the
> bottom with half a lemon, a plain jar and one covered bowl, the white fridge wall on the left, and
> the open door with its empty racks on the right. The middle of the frame is clear and empty, where a person
> would stand. Beyond it: a worn worktop, a kettle, one mug, one chair at a small table, a window with
> dark blue night outside. The only light is the cool white fridge light, falling from the camera's side
> onto the nearest floor and cupboards and fading to near darkness at the back. Real materials at
> miniature scale: painted wood, tiny ceramic, fabric. Quiet, lived in, a little lonely, not scary. No
> people, no puppets, no text, no labels, no logos, no screens.

**Results:** `assets/kitchen-night-a.jpg` (**approved**) and `assets/kitchen-night-b.jpg`. A feels more homey,
and its window sits to one side, so the man won't cover it and the change to morning stays visible. B has a second fridge
in the background. In A, the lemon and jar seem to float a little above the shelf; fix it only if it shows in the video.

## Kitchen prompt, morning (run 2026-12-31)

An edit of `kitchen-night-a.jpg`, so the kitchen stays the same.

> Keep this exact image: same set, same camera, same objects in exactly the same places. Change only
> the time of day. It is now early morning. Soft, pale daylight comes in through the window and gently
> fills the kitchen; the sky outside is pale and plain. The fridge light is barely noticeable. Do not add,
> move or remove anything.

**Result:** `assets/kitchen-morning-a.jpg`, 2720 × 1530. Everything stayed in place, but only the window changed:
the room is nearly as dark as at night. Too dim, because the viewer has to see it's morning the moment the door opens.
Not redone on its own: the morning gets made from the approved night still with the man in it, so he is
sure to stand in the same spot. Prompt at the bottom.

## Test still: the man at the fridge, night (run 2026-12-31)

Uses `kitchen-night-a.jpg` and `puppet-b.jpg` as references. It checks the framing and the match between man and set for free,
and can be the starting picture for clip 1.

> Put the stop-motion puppet man from the character sheet into this kitchen, seen from inside the fridge.
> Same set, same camera, same objects. He stands right at the open fridge, close to the camera, in the
> middle of the frame, seen from the chest up, and his face fills at least a third of the height of the
> picture. The hand on the right side of the frame holds the edge of the open door. He looks down at the shelf,
> blank and half asleep. The cool white fridge light falls on his face and chest; the kitchen behind him
> stays dark. He is the same handmade puppet: same face, hair, faded navy T-shirt and grey pyjama
> bottoms. The window stays visible beside him. No text, no logos.

**Results:** `assets/still-night-a.jpg` and `assets/still-night-b.jpg` (**approved**), both 2720 × 1530. The man
and the set match, and the light on him is right. In B his face takes nearly half the height (about a third in A), so the
tired look reads, and his hand rests naturally on the door rack.

The agent thought B had no legs and asked for an edit. Wrong: his pyjama bottoms start just below the shirt, right
where the frame ends, and it only shows when brightened. The edit (`still-night-b2.jpg`) came back almost unchanged; ignore it.
**Lessons:** zoom in and brighten before calling something a fault. An edit prompt that opens with "keep this exact image" can
change too little (the morning kitchen did the same), so lead with the change.

## Test still: the man at the fridge, morning (run 2026-12-31)

An edit of `still-night-b.jpg`.

> Change this scene from night to bright morning. Pale daylight pours in through the window and lights the whole
> kitchen: the walls, worktop, cupboards and floor behind him are now clearly bright, with no dark corners.
> The sky outside is pale and plain. The inside of the fridge is dimmer than the kitchen behind him. Calm,
> plain light, not golden and not sunny. Change his expression too: he looks lost and quietly confused, eyes a little
> wider, brows slightly raised, mouth just open, looking just past the camera at nothing in particular. Everything else stays: the same
> puppet man standing in the same spot, same clothes, same hand on the door, same camera, same objects in the same places.

**Result:** `assets/still-morning-a.jpg` (**approved**), 2720 × 1530. Clearly morning, and the man, pose and set match the night still.
Leading with the change worked.

## Video plan

- **Model:** Omni Flash 1.2, Frames to Video, with the still as the start frame. 720p, 16:9, **one output**.
  It takes 3 to 15 s on Pro ([create videos](https://support.google.com/flow/answer/16353334)).
- **The door opening isn't generated.** Both stills start with the door open, so each clip ends with the door closing, and
  the edit plays that closing backwards as the opening. Untested. Small jumps at the join should pass as stop-motion.
- **Sound:** the hum, the door and the operator's voice are added in the edit. The man's line comes from the model, to match his lips.
- One clip at a time. Clip 1 also shows whether there's a watermark and what the sound is like.
- Not stated on the help pages: whether every output is charged, whether failed runs are, and the default number of outputs.

### Clip 1, night (round 1 run 2026-12-31): 8 s, 24 credits, start frame `still-night-b.jpg`

> Handmade stop-motion animation, moving in small, slightly uneven steps. The camera is fixed inside the fridge
> and never moves. The puppet man stands at the open fridge at night, half asleep. His eyes move slowly along the shelf, from the
> lemon to the jar to the bowl. He blinks once, slowly. His shoulders sink a little: there is nothing he wants. He
> takes nothing. Then he pulls the fridge door shut. The door swings across the view from the right and
> shuts out the kitchen, and as it closes the light goes out and the picture turns completely black. It stays black until the end.
> Everything on the shelf stays still. He does not speak. No music. Only the low hum of the fridge and the soft
> thud of the door.

**Round 1:** `out/clip1-night-r1.mp4`, 1280 × 720, 24 fps, 8 s, with sound. No watermark seen in the frames checked.

- **The user:** kind of bad; the stop-motion puppet idea made it worse.
- **The agent, from frames and measurements (it can't judge motion or sound by eye and ear):**
  - He moves smoothly on every frame, though the prompt asked for uneven stop-motion steps. A puppet that glides
    looks like cheap computer animation.
  - He turns his whole head where the prompt asked only for his eyes. Too busy for someone half asleep.
  - Before the door closes, his hand reaches down behind the bowl, as if to take it, and then the door seems to move by itself.
  - What works: the face, the set, the light going out with the door, the black, the hum and the thud.
- **Free tests** (`out/test1-*.mp4`; `build-rough.py` now does the same): the closing played backwards works as the opening.
  `out/test1-smooth.mp4` keeps his movement; `out/test1-stepped.mp4` holds each pose for 3 frames (8 poses a second), which is what
  stop-motion really does. In both, the reach is sped up.

**Choice:** stepped. Flow is asked for smooth, small movement, and the edit adds the held poses. It ignored the request for uneven steps
anyway, and this way the timing can still be changed for free.

### Clip 2, morning (round 1 run 2026-12-31): 10 s, 30 credits, start frame `still-morning-a.jpg`

Goes before clip 1 is redone: it holds the joke, so it decides whether the film works. The round 1 night clip stands in until then.

> The camera is fixed inside the fridge and never moves. It is morning. A handmade puppet man stands at the open fridge, one
> hand resting on the door. He moves very little: his body and head stay almost still, and only his eyes, brows and mouth
> move. He looks lost, as if he has just woken up standing here. After a short pause he asks, quietly and seriously, in a low
> voice rough from sleep, to nobody in particular: "How long was I off?" Then he closes his mouth and waits, listening,
> completely still, for three full seconds. One slow blink. His brows lift slightly, as if he has been told something he cannot argue
> with. Then he slowly pulls the door shut with the same hand, which never leaves the door. The door
> swings in from the right and covers the view, and as it closes the light goes out and the picture turns completely black. It
> stays black until the end. Everything on the shelf stays still, and he never reaches for it. Nobody answers him and no other
> voice is heard. No music. Only the low hum of the fridge.

**Round 1:** `out/clip2-morning-r1.mp4`, 1280 × 720, 24 fps, 10 s, with sound. The agent's list, from frames and measurements only:

- He barely moves, speaks from 1.85 to 2.9 s, then waits in silence for over three seconds. Asking for less movement worked.
- He blinks and lifts his brows after the wait, so the reply lands before the reaction.
- The door is better but his hand still lets go as it closes. Food appears in the door's top rack, which is empty in the still and
  at night.
- His exact words are not checked: the speech-to-text model couldn't be downloaded (Hugging Face returned "too many requests").

### Rough cut 1

Kept as `out/rough1-stepped.mp4` and
`out/rough1-smooth.mp4`, 24 s: night (round 1), black, morning, black, hum clicks off.

- Held poses: 8 a second, 12 while he speaks, so the lips have a chance to match.
- The hum is taken from clip 2, looped under everything and doubled in level, because the film ends on it stopping.
- **Stand-in operator:** Kokoro (runs offline, free), voice `am_michael`, speed 0.85, 1.6 s after the question. Chosen by measurement:
  one of the flattest, and higher than the man's, so they don't sound alike. Not heard by the agent.
- The final click is made in code as a stand-in. Look for a real recording for the final.

**The user's verdict:** he heard "Which time?" but didn't understand it, and didn't know what was meant by the hum stopping. What bothered him most: the
hand on the right as the door opens and closes.

**Why it failed (the agent's mistake in the intent):** the line needs a setup the film left out. In the story it follows "the light in the
fridge has been off since he shut the door", and he is cut off in the middle of a thought and it is suddenly morning. In the film
nothing says that he goes off, or that it has happened before.
**Lesson:** list what the viewer must already know for a line to work, and check that the film shows it. The people who know
the story can't be the test for that.

### Rough cut 2: the setup

`out/rough2-stepped.mp4`, 30 s, same clips, no credits. After the night scene the door opens and shuts three more times, quickly:
night, night, dawn. He is always there, in the same spot. Then the morning scene. The viewer has now seen it happen, and he hasn't
noticed. (`FLASHES` in `build-rough.py` turns it off.)

**The user's verdict:** the line is confusing in general and has to change; the ending is nothing, it feels like the video just ends.

### Rough cut 3: a new line and a new ending

`python build-rough.py assets/operator-everytime.wav <temp folder> out/rough3-everytime.mp4`, from the piece's folder. 27 s, same clips,
no credits. Two versions, `rough3-everytime.mp4` ("You ask that every time.") and `rough3-thistime.mp4` ("This time?"). The agent prefers the first.

The ending: the door shuts, then opens again on a different evening. Same man, same spot. "How long was I off" and everything goes
dark on that word. The question comes back word for word, which proves the operator right and shows what "off" means. It is the
same take with an orange tint; the final needs its own evening still.

**Verdict, passed on by the user:** confusing; it needs context. (Exact words not recorded.)

### Rough cut 4: context

`out/rough4-context.mp4`, 31 s, same clips, no credits. Same command as rough cut 3; the talk is `CONTEXT` in `build-rough.py`. At night, before he shuts the door:

> Man: "Does the light go off when I shut the door?" Voice: "Yes." Man: "Does it know?" Voice: "No."

Then the door shuts and it goes dark. It sets up what the rest needs: there is a voice he talks to, things go off when the door shuts, and what is off
doesn't know it. It comes from the story ("The light in the fridge has been off since he shut the door").
Rough: his lips don't move at night, and his night voice is a stand-in (Kokoro `am_onyx`) that differs from his morning voice.

**The user's verdict:** it sucks; not good. He wants a new scene made in Flow, not one rigged from the old clips. The agent stops patching.

### The new scene: three pitches

1. **Mid-sentence** (the agent's pick; the user is provisionally fine with it). He gives the voice his shopping list, the door drifts shut
   on "and", and it opens on the same pose in the morning: "Eggs." Then "How long was I off?" It shows all three facts at once, and the door
   shutting by itself becomes part of the idea. Against it: it can look like an ordinary film cut.
2. **Catching the light.** He keeps whipping the door open to prove the light never goes off, and each time the window behind him has
   moved on. Against it: viewers must spot the window, and it needs a lot of door movement.
3. **"Turn everything off."** He asks the voice for it at bedtime, and he goes off too. Against it: it nearly says he is a machine.

### Preview 5: mid-sentence

`python build-preview.py <temp folder> out/preview5-midsentence.mp4`, 27 s, no credits. Only for judging the story and the timing. The night talk
is a still, so his lips don't move; the door and the morning come from the old clips.

> Man: "You there?" Voice: "I'm here." Man: "We need milk, and bread, and" (dark, morning) "Eggs." Then: "How long was I off?" Voice: "You ask that
> every time." The evening ending from rough cut 3 follows.

All the man's lines use one stand-in voice (Kokoro `am_onyx`), so "Eggs" clearly comes from the same person. The agent hasn't heard it.
**The user's verdict** (by voice, so roughly transcribed): he sees the vision. Not really funny to him, and he seemed to say that isn't the goal
anyway (to confirm: `intent.md` says funny and lonely). His biggest criticism is the delivery: the man isn't talking and the sound is weird. He read
the shopping list as an analogy for an agent doing assigned work, and asked whether there is a better way to show that.

**The agent's proposal (not agreed yet):** in preview 5 the man gives the orders, so the analogy points the wrong way. Turn it round: the voice asks
"What are we out of?" and he checks the fridge. "Milk. Bread. And" (dark, morning) "Eggs. How long was I off?" "You ask that every time. What else?"
Against it: the voice becomes a bit of a boss, and the analogy must stay underneath. Alternative: in the morning he finds a note in his own
handwriting that says "eggs". Against that: it needs readable text and a close look, and explains more.

**Agreed to try** (2026-12-31): the voice gives the task; lonely first. See the Rulings.

### New night scene, round 1: 8 s, 24 credits, run 2026-12-31

**Start still**, an edit of `still-night-b.jpg` made by the agent in Flow through Chrome, 0 credits. It is version 4 of "Puppet man at open fridge" in
Flow, not downloaded yet. His hands are down and out of sight, the door stands open by itself, and the rest matches.

> Take his hand off the fridge door. Both of his arms now hang relaxed at his sides, with his hands below the glass shelf and out of sight. The door
> stands open by itself and nobody touches it. Change his expression a little: still sleepy, but attentive, as if he has just been asked a question and
> is about to answer, mouth closed, eyes looking down along the shelf. Everything else stays the same: the same puppet man in the same spot, same
> clothes, same night, same cool fridge light, same camera, same objects in the same places. No text.

**Video**, Omni 1.2 Flash, 720p, 16:9. The two silent seconds at the start are for the voice's question, added in the edit.

> The camera is fixed inside the fridge and never moves. It is night. A handmade puppet man stands at the open fridge, checking what is missing. He moves
> very little: his body, head and arms stay almost still, and only his eyes, brows and mouth move. For the first two seconds he is silent, looking along
> the shelf. Then, in a low, quiet voice rough from sleep, he makes a list, slowly, thinking between the words: "Milk." A pause. "Bread." A pause. While
> he is still looking for the next thing, the fridge door slowly drifts shut by itself, swinging in from the right. He does not notice the door and does
> not touch it. Just before it closes he says "And", as if there is more to come. The door covers the view, the light goes out and the picture turns
> completely black. It stays black and silent until the end. He never finishes the sentence. His hands stay down and out of sight. Everything on the
> shelf stays still. No other voice is heard. No music. Only the low hum of the fridge and the soft thud of the door.

**Result:** `out/clip3-list-r1.mp4`, 1280 × 720, 24 fps, 8 s, with sound. The agent's list, from frames and measurements only:

- Works: silent until 2.3 s, then three separate bits of speech at about 2.4, 3.9 and 6.5 to 6.95 s, which fits "Milk", "Bread", "And". He barely moves, his
  hands stay out of sight, and he doesn't react to the door. The words themselves are not checked.
- **There are two doors.** From about 5.9 s a dark panel slides in from the right, in front of the real door, which is still half open. Try to fix it in the
  edit first: he is uncovered until about 6.5 s.
- Food appears in the door's top rack again as it swings, as in clip 2.
- A loud thud at 7.35 s, just after it goes black (7.25 s).

**The user's verdict:** he liked it. It doesn't make him feel sorry for the man, but it matches the tone. He sees the vision and said to go on, and to focus
on quality instead of saving credits.

### New morning scene and the two door clips, round 1 (run 2026-12-31): 30 + 12 + 12 credits

**Acting and door are now separate clips from the same start still.** The door clip played backwards opens exactly onto the first frame of the acting, and
a bad door can't ruin a good performance.

**Morning still**, an edit of the new night still (version 5 of "Puppet man at open fridge" in Flow). His face is kept exactly as at night, because
he doesn't know that time has passed. The prompt is the earlier morning one, with the man "does not change at all".

**Acting**, `out/clip4-eggs-r1.mp4`, 10 s:

> The camera is fixed inside the fridge and never moves. It is morning. A handmade puppet man stands at the open fridge in the middle of making a list of
> what is missing. He moves very little: his body and arms stay almost still, and only his eyes, brows and mouth move, with one small movement of the head.
> Almost at once he says one word, flat and ordinary, in a low, quiet voice rough from sleep, as if finishing a sentence: "Eggs." His eyes stay on the shelf. A
> pause of two seconds. Slowly his eyes lift and his brows rise a little: he notices that it is daylight. Quietly and seriously, in the same low voice, to
> nobody in particular, he asks: "How long was I off?" Then he closes his mouth and waits, listening, completely still, for three full seconds. One slow
> blink. His face settles, tired, as if he has been given an answer he has heard before. Then his eyes drop back down to the shelf and he goes on checking
> it, silently. The fridge door stays wide open and does not move at all. His hands stay down and out of sight. Everything on the shelf stays still. Nobody
> answers him and no other voice is heard. No music. Only the low hum of the fridge.

**Door**, `out/clip5-door-morning-r1.mp4` and `out/clip6-door-night-r1.mp4`, 4 s each. What fixed the second door: "There is only one door: the white door with
the empty racks, already visible standing open on the right side of the picture", and "No second door, no dark panel, nothing passes in front of the camera".
Everything but the door is told to stay still.

Both did what was asked on the first try, going by the frames.

### Cut 6

`python build-cut.py <temp folder> out/cut6-eggs.mp4`, 34 s. The night acting switches to the clean door clip on his blink, where both doors line up. "And" is
spoken once the door hides his mouth. Movement is smooth, since that is the clip he liked. Stand-ins: the evening (the morning clip, tinted) and the
unseen voice (Kokoro, now with a little room sound).

**The user's verdict:** go on with "Butter" in the evening. "What are we out of?" sounds weird, so leave it out for now; "You ask that every time" is fine. He
also spotted that **the door goes through the man**. The agent had checked these frames and missed it.

### Evening, round 1 (run 2026-12-31): 24 + 12 credits

**Evening still**, an edit of the morning still (version 6 in Flow), 0 credits. The prompt asked for a dusky orange and violet window, a kitchen sunk into
brown shadow, and the cool fridge light still on his face: "do not tint the whole picture orange". The man "does not change at all".

**Acting**, `out/clip7-butter-r1.mp4`, 8 s: the morning acting prompt with "Butter.", a shorter pause, "he notices that the light has changed", and "as if
asking it for the first time". **Door**, `out/clip8-door-evening-r1.mp4`, 4 s: the same door prompt.

By the frames, both did what was asked on the first try. The evening door's racks have extra dividers that the others don't; it barely shows.

### Cut 7

`python build-cut.py <temp folder> out/cut7-butter.mp4`, 33 s.

- **The door no longer goes through him.** He stands where it has to swing, so no full closing can work in this framing. The light now goes out just before the door
  reaches him, and the thud follows in the dark. The openings start from the same point.
- "And" is said on camera and cut off by the dark. His face is from clip 3, the door side of the picture from clip 6.

**The user's verdict:** something is missing in the door: it swings a little and nobody closes it. He asked whether that was because it's too unreliable. Not
blocking. He wants Flow to make the voice.

**The agent's view (not agreed yet):** he's right, the door has no cause. The hand was dropped because Flow got it wrong in clips 1 and 2, and because
a door that drifts shut let him be cut off mid-sentence. Better: he shuts it himself without thinking, still listing, so he switches himself off and doesn't know
it. Against it: hands are what Flow does worst, and it is less eerie.

### The unseen voice, from Flow (run 2026-12-31): 2 × 18 credits

- Flow has a list of voices (add media, then Voices), each with a name and description. A voice can't be used alone: it needs a reference picture. The agent
  used the empty kitchen and kept only the sound. The assistant in Flow quotes the price and waits for approval.
- `out/voice-gacrux-r1.mp4` (Gacrux: female, mature). `out/voice-schedar-r1.mp4` (Schedar: male, even), **but it came out at about 200 Hz, like the first**, so
  the chosen voice was ignored. The man is at about 90 Hz, so they can't be confused.
- Clicking into Flow's search box can fail, and typed letters then act as page shortcuts. Look before typing.

> A fixed shot of a small, empty, quiet kitchen in pale morning light. Nobody is visible and nothing moves. An unseen person, off screen but close by in
> the same room, speaks two short lines in the attached voice. Tired and flat, near the end of a long shift, quiet and unhurried, like someone who has
> answered this a thousand times: bored with the question, never with the person. No sigh, no sarcasm, no menace. After one second of silence: 'You ask that
> every time.' A pause of one second. Then, just as quietly, going back to work: 'What else?' Then silence until the end. No other voices, no music, no sound
> effects, only very faint room tone.

### Cut 8

`python build-cut8.py <temp folder> out/cut8-gacrux.mp4 gacrux` (or `schedar`). Cut 7 with the new voice; the picture is the same.

**The user's verdict:** both voices are good, the agent may choose (Gacrux). Yes to him closing the door himself.

### He shuts the door himself (run 2026-12-31): 24 + 42 + 24 + 12 credits

- **The grip.** Two free tries at a hand wrapped around the door's outer edge put it on the hinge side. The first approved still (version 1, hand on the
  door's rack) already had a natural grip. Versions 9 and 10 are the same picture in the morning and the evening.
- **Why it works now:** Flow still lets the hand slip off the rack halfway. The light goes out before that, so it is never seen.
- **Night**, `clip9-shuts-night-r1.mp4`, 8 s: the list and the pull in one clip. Good on the first try.
- **Morning**, `clip10-shuts-morning-r1.mp4`, 12 s (42 credits; over 10 s costs extra): the acting is good up to 10.8 s, then his other arm comes across to push
  the door. So the pull is a separate clip, `clip12-pull-morning-r1.mp4`, 4 s, with "His other arm hangs down out of sight and never moves and never appears".
- **Evening**, `clip11-shuts-evening-r1.mp4`, 8 s: "Butter", the question, then a pull used only to open the scene, played backwards.

The words that made the pull work: "without thinking and without looking at the door, still busy with his list, he begins to pull the door shut with the hand that
is already holding it. His fingers stay hooked over the rack the whole time, and hand, arm and door move together slowly as one piece, towards him."

### Cut 9

`python build-cut.py <temp folder> out/cut9-shuts.mp4`, 32 s. Both closings are slowed to 60%, so the pull looks absent-minded and "And" fits before the dark.

**The user's verdict:** happy with both the door and the voices. **Approved.** `build-cut.py` now reads the size from the clips, so the same script makes the
1080p version; at 720p it reproduces the approved picture exactly.

### The missing context (open, 2026-12-31)

The user finds cut 9 impossible to follow. **The agent's reading:** the film took the story's answer and left out its question. In the story we first learn that he
wants something (to be chased), and he is cut off in the middle of finding out why. In the film he is cut off in the middle of a shopping list, so nothing is lost,
and the black reads as an ordinary film cut. Options (the user chose to try 1 first):

1. **Before the fridge: him in bed, wanting to be chased** (the agent's pick). He asks the voice to find out why, and the dark cuts him off. Against it: a second
   set, it leaves the fridge camera, and the night list may have to go.
2. **At the fridge: what he is.** The fridge light. Against it: close to rough cut 4, which the user rejected.
3. (Kept for later by the user.) **After the fridge: "Is that all I am?" "That's all I keep."** Against it: it explains the idea, and the viewer is lost until then.

A narrator reading the story's own lines over any of these is worth trying: in the story, the narrator carries most of the context.

### Rough cut 5: the bed (2026-12-31), 0 credits

`python build-bed.py <temp folder> out/rough5-bed-<version>.mp4 full|short`. Stills and stand-in lines, so his lips don't move and his bed voice (Kokoro `am_onyx`)
isn't his fridge voice. The lamp click is made in code. **Not yet seen by the user.**

> Him: "I'd quite like to be chased." "Find out what made me want that." Voice: "What else?" Him: "Find out what made me want to find out." "And then, find out
> what" (he switches off the lamp and goes dark with it)

- **full**, 49 s: the bed, then all of cut 9. **short**, 37 s: the bed replaces the night list, so "Eggs" and "Butter" go too. The agent prefers short.
- The camera is where the lamp is, as it is where the light is in the fridge. "What else?" is the recording from the fridge scene, so the voice needed nothing new.
- **Stills**, edits of the morning still in Flow, versions 11 and 12 of "Puppet man at open fridge", right on the first try: `assets/still-bed-a.jpg` and
  `assets/still-bed-reach-a.jpg`. In the second his short sleeve has become a long one: fix it before making a clip from it.
- The voice tools still exist in the temp folder of the first session (`...\s\158276435458\scratchpad\voice`, with `kokoro.onnx` and `voices.bin`).

Prompt, bed:

> Move this man out of the kitchen and into his bed. A completely new place: his small, plain bedroom at night, a handmade miniature stop-motion film set. The fridge, its shelves, the food and the kitchen are all gone. He lies on his side in bed, awake, his head on a slightly crumpled white pillow, a plain grey-blue blanket pulled up to his chest. The camera is where the bedside lamp stands, level with the pillow and close to him, and he faces it. His face takes up nearly half the height of the picture, in the middle of the frame. The only light is the warm, soft lamplight falling on his face from the camera's side; the lamp itself is not visible. Behind him the other half of the bed is empty and flat, and beyond it the room falls into darkness, with one small window of dark blue night. His eyes are open and he looks past the camera at nothing in particular, wide awake, thinking of something from long ago, a little wistful. Both hands are under the blanket. He is the same handmade puppet: same face, hair, eyebrows, stubble and faded navy T-shirt. Real fabric at miniature scale. Quiet and a little lonely, not scary. No phone, no screens, no text, no logos.

Prompt, reaching:

> He reaches out for the bedside lamp to switch it off. His near arm has come out from under the blanket and stretches towards the camera, past its lower right edge, so the forearm is large and slightly out of focus in the foreground and the hand is just outside the picture. His lips are slightly open, in the middle of a sentence, and his eyes are still far away, looking past the camera and not at his hand. The lamp is not visible. Everything else stays the same: the same puppet man, same face, same pillow and blanket, same bed, same window, same warm lamplight, same camera.

## Working Flow through Chrome

- Ask the user which connected browser to use, then open the project from Flow's front page. It is "testing as a canvas"; the film's stills and clips are in the
  collection "kitchen".
- **Stills:** open the picture, choose the version in the history on the right, press Edit, describe the change, send. 0 credits with Nano Banana 3.
- **Clips:** choose the version, press Animate, type the prompt. The button with "Video · 720p · 8s" holds the length and **shows the price before sending**.
  Arrow keys on the slider change the length by a second. Over 10 s costs extra: 12 s was 42 credits.
- **Check the selected version before typing.** Opening the picture can land on a different one than last time.
- **Reload before deciding that a clip is missing.** The page doesn't always show new ones. Never resend before checking.
- **The download icon on a clip in the grid has no menu:** it saves the 720p file at once. For 1080p, open the clip and use the icon at the top right. Upscales
  run one at a time, about a minute each; free up to 10 s, 2 credits for 12 s.
- Downloads land in the user's Downloads folder. Choose 720p for drafts. The toolbar is laid out differently for pictures and clips.
- Typing without a focused text box triggers page shortcuts. Click, look, then type.
- Uploading a file from disk didn't work: it opens a Windows dialog.

## Lessons so far, for rewriting the skill

**Worked**
- Stills first: they cost no credits, and look, set and framing were settled before any video.
- One image or clip at a time, checked before the next. Two prompts at once confused the user.
- Edit prompts that open with the change. "Keep this exact image" came back almost unchanged.
- Asking for very little movement. The still, quiet clip 2 was much better than the busy clip 1.
- One job per clip. Acting and door as separate clips from the same start still: each worked on the first try, and they join without a visible cut.
- Making the other times of day as edits of one approved still, so the man and the set match exactly.
- Choosing a grip or pose the model already does well, and cutting before the moment it fails, instead of fighting it with prompts.
- Turning an objection into the story. The door that moved by itself bothered the user; the man shutting it himself became the point.
- The user reacts before hearing the agent's list. His first reaction found the real problem: the line made no sense.

**Didn't work**
- The intent was agreed without checking what a viewer needs to know first. Three of the four rough cuts were spent on that.
  Test the story in words on someone who doesn't know it, before making any pictures.
- Patching a new scene out of old clips. Good for testing timing or an ending; not for a scene that needs its own acting.
- Prompts can't be relied on for hands and doors. Hide what the model gets wrong.
- Checking frames for faults without asking whether the scene is physically possible. The door passed through the man in every clip, and the user
  saw it first.
- The agent can't hear, and can't judge movement from frames. Say so each time, and leave those to the user.

**Only plumbing**
- `build-rough.py`: joining clips, the door opening played backwards, held poses, one hum under everything, stand-in voices.
- Its stand-in voices and Python tools (not needed for the approved cut) were installed in a temporary folder that may be gone. To redo: a virtual environment with `kokoro-onnx`,
  `soundfile` and `numpy`, plus `kokoro-v1.0.onnx` and `voices-v1.0.bin` from the kokoro-onnx releases on GitHub. The finished voice
  files are in `assets/`.
- Checking speech with faster-whisper never ran: Hugging Face kept answering "too many requests".
