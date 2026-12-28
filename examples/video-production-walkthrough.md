# Example: End-to-End Walkthrough (video-production)

One job from brief to delivery, showing which skill ran at each step and
what artifact passed each gate. The job: a 30-second vertical product
clip for a fictional refillable water bottle. No real brand, no real
people.

## Intake

- Exists already: nothing but a one-line brief. "Show the bottle surviving
  a day in a backpack."
- Target: 9:16, 30 seconds, one social platform.
- Backend: a text-to-video generator, model chosen at the adapter step.
- Budget: 12 generations max, cheap tier for drafts. Four shots planned,
  so roughly two attempts per shot plus headroom.
- Rights: no footage, no likeness. Music is not licensed yet, so the
  rights gate stays open until a licensed track is picked and its terms
  recorded. No generation before that gate clears.

Route chosen: idea or brief. Story, consistency, prompt craft with
cinematic direction, adapter, QA, assembly, delivery.

## Gate 1: plan

Skill: `story-and-shots`. Four beats, one shot each. Each clip is
generated at 8 seconds of source, and the planned edit durations are
7, 8, 8, and 7 seconds, which add up to the 30-second target before
generation starts. Assembly trims to the plan instead of discovering
the two extra seconds at the end.

1. Morning: bottle filled at a kitchen tap. Edit duration 7 seconds.
2. Commute: bottle in a backpack side pocket, train window light. Edit
   duration 8 seconds.
3. Desk: bottle next to a laptop, condensation, hand takes a drink.
   Edit duration 8 seconds.
4. Evening: bottle refilled, day counter on the cap clicks to 2. Edit
   duration 7 seconds.

Shot list rows carry duration, story job, and join notes (cut on motion
from 1 to 2, match cut on the bottle from 3 to 4). Approved before any
generation. Artifact: beat list plus shot list. See `beat-sheet.md` for
the shape.

## Gate 2: rights and budget

Skills: `character-consistency` for the asset lock, `model-adapters` for
cost. The bottle gets a registry entry: matte sage green, steel cap,
white day-counter ring, no logo text. Frozen description written once,
pasted verbatim into every brief. Music: a licensed track selected and
its license terms recorded in the project file, so the rights gate
clears before generation, not at assembly. Budget check: 4 shots, 12
generations ceiling, cheap tier drafts. Both recorded in the intake
file (`production-intake.json` shows the shape).

## Generation

Skills: `video-prompt-craft` for briefs, `cinematic-direction` for the
look (window light, shallow depth of field, locked horizon), then
`model-adapters` to translate each brief for the chosen model. Shot IDs
on every file: `bottle-01` through `bottle-04`, attempts suffixed.

Shot 2 needed a second attempt (the pocket swallowed the bottle). Shot 4
failed twice (the counter ring kept turning into readable numbers, which
the brief forbids), so it went back to planning before a third attempt.
Two changes came out of that replan: the action was simplified and
shortened within the same 7-second edit duration, and the ring was held
still and blank. The revised plan was approved, so Gate 4 still trims
shot 4 to 7 seconds and the total stays 30.0 seconds. Attempt 3 passed.
Seven generations in total.

## Gate 3: per-clip QA

Skill: `video-qa`. Verdicts written per clip with frame evidence:

- `bottle-01` ship. Fill line and cap color hold to the last frame.
- `bottle-02` attempt 2 ship. Attempt 1 cut: bottle hidden for 5 of 8
  seconds.
- `bottle-03` ship. Condensation reads, hand has five fingers throughout.
- `bottle-04` attempt 3 ship with a note: counter ring stays blank, as
  briefed. The click is added in post, not generated.

Total spend: 7 of 12 generations. Under budget, recorded.

## Gate 4: assembly

Skills: `dialogue-and-audio` for sound, `assembly-and-delivery` for the
cut. No dialogue. Licensed music bed, tap and train ambience under it,
loudness target -14 LUFS. Clips trimmed to 7, 8, 8, and 7 seconds.
Render verified as a file: 30.0 seconds, 1080x1920, 30 fps, one audio
stream, joins watched at full size. Commands in `assembly-commands.md`.

## Gate 5: delivery

One export at platform spec plus a subtitle file for the single on-screen
line of text added in post ("Day 2. Same bottle."). Subtitles checked
against the final cut, not the plan. Known limits stated to the client in
plain words: the cap counter does not show numbers, by design, because
generated numerals came out wrong twice; the click sound is post audio.

## What the router actually did

It asked five questions once, picked the route, and held five gates. It
wrote no prompts and judged no clips. Every craft decision above belongs
to the skill named next to it. That separation is the point: when shot 4
failed twice, it went back to planning with two changes, a shorter action
inside the same 7 seconds and a ring held still and blank, not to
assembly to be hidden with a crop.
