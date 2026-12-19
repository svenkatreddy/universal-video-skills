# Localization and Lip-Sync

One master cut, several language versions. The work is a ladder, and
each rung costs more and convinces more. Choose the rung per market
on purpose instead of discovering mid-delivery that subtitles were
never going to be enough.

## The ladder

1. **Subtitles only.** Cheapest, fastest, keeps original voices.
   Right for social feeds and markets used to reading.
2. **Dubbed audio, original picture.** New voice track per language
   over the same picture. The source dialogue comes out, muted or
   replaced, never left running under the new voice: mix the dub
   over a dialogue-free music-and-effects stem. No stem means
   rebuilding music and effects first, or the original language
   ghosts through every line. Mouths will not match; keep dialogue
   shots wider or shorter if that bothers the audience.
3. **Dub plus lip-sync pass.** Dialogue close-ups get a lip-sync
   treatment against the new audio. Most convincing, most expensive,
   and the quality ceiling is the lip-sync model, not your effort.
4. **Re-shot language version.** Regenerate dialogue shots per
   language with native lines. Reserved for hero markets.

Price each rung per language before promising any of them. The
matrix in `../../../examples/localization-matrix.md` is the shape.

## Casting per language

One locked voice per speaker per language, cast for distinctness
first, beauty second. Record voice IDs, pronunciation notes, and
pace in the entity record next to the original casting. A character
whose voice changes age or gender between languages breaks the
series for bilingual viewers, and they will say so.

Translate for the ear and the clock. A line that fits four seconds in
English may need six in another language. Time every translated line
against its shot, cut exposition before speeding delivery, and keep
names, numbers, and claims exact. Jokes get rewritten to land, not
translated to explain.

## Lip-sync rules

- **Only the speaker's mouth moves.** In multi-face shots, listeners
  react with closed mouths or turn over-shoulder. Two mouths moving
  to one voice is the fastest way to look generated.
- **Feed clean audio.** Lip-sync models follow the voice track; music
  bleed and room echo become mouth errors. Send the dry dialogue
  stem.
- **Short lines, honest angles.** Long unbroken close-ups expose
  every drift. Cut to the listener, the hands, the prop.
- **Check at full size with sound.** Lip-sync that passes on a phone
  preview fails on a television. QA verdicts record the check, not
  the hope.
- **Design around failure.** If a shot will not sync, widen it,
  shorten it, or put the line off-screen. Prompting harder at a
  model limit is spend without a plan.

## Safe zones and subtitle space

Vertical video is watched with interface chrome and captions over
it. Keep faces and key action in the upper two thirds and the bottom
fifth clear for subtitles and platform buttons. Burned-in captions
for social exports, sidecar files for platforms that render their
own, and a subtitle track in the master for accessibility. Each
language version gets its own timed subtitle file checked against
its own audio, never a retimed copy of another language's file
assumed to fit.

## Version discipline

Every language version is a deliverable with its own QA pass: sync,
levels, subtitle timing, claims, and end-card text. Track versions
in one matrix with status per language, so "the Spanish version" is
a row with a state, not a memory. The master stays untouched;
language work branches from it and never edits it in place.
