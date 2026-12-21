# Serial Episodes, Adaptation, and Format Recipes

Short serial video is its own craft. The viewer decides in seconds,
the episode must pay off and still leave a reason to return, and the
budget only works if the structure is right before generation starts.
This file covers serial pacing, adapting existing material honestly,
the runtime audit, and beat recipes for common formats.

## Hook, escalation, cliffhanger

- **Open on a contradiction.** First shot, first three seconds: a
  visual problem plus one sharp line. No establishing stroll, no
  backstory. If the opening needs explanation, it is not an opening.
- **Escalate on a clock.** Every five to eight seconds something must
  flip: status changes, a clue lands, stakes rise, a lie is exposed.
  Walking, waiting, and arriving shots are filler; cut them or make
  them carry a reveal.
- **End mid-revelation.** The last beat opens a door it does not walk
  through: a name spoken, a face recognized, a decision interrupted.
  Hold a beat longer than comfortable, then cut. A tidy ending kills
  the next episode.
- **Write hooks as variants.** For a weak opening, draft three: a
  suspense reveal, a status reversal, an emotional confrontation.
  Each variant is a visual, one line, and one sound cue. Pick on
  evidence, keep the losers in the file.

## The runtime audit

Before generating, prove the episode fits its target length. Three
tables, kept with the project:

1. **Global bible.** Aspect ratio, target duration, style and palette
   locks, the entity list with voice assignments. Anything the user
   specified exactly (dialogue, models, assets) is preserved verbatim;
   conflicts get flagged, never silently rewritten.
2. **Rhythm audit.** Beats from hook to cliffhanger with seconds each.
   The sum must equal the target. If it does not, report the exact
   delta and rebalance on paper. Alternate takes and A/B siblings do
   not count toward the cut's duration.
3. **Shot table.** One row per shot: beat, duration, scale and camera,
   references needed, keyframe prompt, motion prompt, exact dialogue,
   sound cue, suggested model tier. Asset dependencies are named per
   shot so a preflight check can prove zero missing references.

Dialogue pace is arithmetic, not vibes. English lines run about 2.2 to
2.8 words per second at natural speed. A 12-word line needs roughly
five seconds; giving it three produces rushed, unusable audio. Read
every line aloud at speed. If it does not fit, cut exposition before
speeding anything up.

Shot length follows the model, not a house rule. Check the chosen
model's real duration limits, input image limits, and native audio
behavior, and plan inside them. A missing limit is unknown, not
unlimited. Rigid caps copied from another tool's workflow produce
either waste or impossible shots.

## Adapting existing material

Adaptation means keeping the dramatic mechanics and replacing the
surface. Preserve the causality chain, the emotional contrast, the
reaction rhythm, and the camera grammar. Replace characters, setting,
dialogue, and visuals with original assets. Face-swapping or cloning
a reference is not adaptation; it is copying with extra steps.

Two checks come first, before any breakdown:

- **Rights.** Do you have the right to ingest this reference, this
  likeness, this music? A public link is not permission. If the answer
  is unclear, stop at analysis for your own learning and do not build
  a publishable derivative.
- **Grounding.** Break the reference down from observed frames and
  heard dialogue. Mark inference as inference. Leave gaps empty rather
  than inventing beats to fill them. A breakdown built on guesses
  produces a script built on guesses.

Then present two or three adaptation directions, each naming the
structure it keeps and the surface it replaces, and let a human pick.
Keep the core cast small; crowds become atmosphere, not characters.
Decide the ending feeling first and work backwards. Track who knows
what on entry and exit of each scene. Every turn needs a setup the
audience saw. Dialogue must change what the other character does next,
or it is narration wearing a costume.

## Format recipes

Beat templates, not scripts. Adapt the seconds to the model and the
material.

- **Vertical short drama (9:16).** Hook shot with stakes and a sharp
  line, escalation slots, close-up dialogue, cliffhanger exit. Keep
  faces in the upper two thirds; the bottom fifth stays clear for
  subtitles.
- **Motion comic and anime panels.** One style lock and one palette
  lock across all panels. Draft panels cheap, finish hero panels with
  the strong model, upscale hero close-ups before adding motion so
  linework survives. Motion lives in layered atmosphere: hair and
  cloth in wind, particles, parallax backgrounds, a gentle push-in.
  Anchor prompts against photorealistic drift in so many words.
- **Music video.** Map sections before shots. Verse: contained
  framing, restrained palette. Pre-chorus: push in, faster
  environmental motion, light starts to pulse. Chorus: kinetic camera,
  vibrant rim light. Measure the track, mark section boundaries, and
  make shot durations sum to the segment. Section-level alignment is
  honest; claiming beat-perfect sync without a beat grid is not.
- **15 second commerce ad.** Three seconds of pain hook, four seconds
  of product reveal, five seconds of presenter testimonial, three
  seconds of call to action with a clean safe zone. Preserve exact
  product claims. Never invent discounts, medical claims, or specs;
  a generated ad that lies is still an ad that lies.
- **Game trailer.** Real gameplay carries authenticity; generated
  shots fill gaps. World hook, hero reveal, gameplay montage with one
  or two generated impact cutaways, climax and title lockup. Match
  aspect ratio across imported and generated material from the start.
- **Product hero.** Covered with entity locks in
  `../../character-consistency/references/casting-and-entity-locks.md`:
  geometry fidelity first, three standard angles, slow moves only.

Every recipe runs the same way. Before generation: runtime audit,
preflight check, cost estimate, confirmation. After generation, the
clips still owe the rest of the pipeline: a written per-clip QA
verdict (`../../video-qa/SKILL.md`), then assembly verified as a
file and delivery checked against each platform spec
(`../../assembly-and-delivery/SKILL.md`). Generation is the middle
of the job, not the end of it. The format changes; the discipline
does not.
