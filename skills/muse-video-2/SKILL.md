---
name: muse-video-2
description: "Generate, extend, and edit video with Meta Muse Video 2 (muse-video-2.0): multi-shot prompts, reference images and audio, extension chaining, video-to-video edits, native dialogue, and cost control at per-second billing. Use when the backend is Muse Video 2 in the Muse app, the Meta Model API, Muse Code, or a partner platform."
---

# Muse Video 2

End-to-end production with Meta's Muse Video 2, launched 2026-12-16.
One clip runs 4 to 30 seconds at 720p with native synchronized audio,
and the same model can continue a clip or edit existing footage from a
written instruction. That range makes it a different tool from the
8-second, stitch-everything backends: fewer, longer, planned clips, and
edits that used to need a reshoot.

Specs and prices below were verified against Meta's docs and partner
platforms on 2026-12-17. The model is days old and moving fast. Verify
limits and prices before budgeting a real job.

## When to choose it

Good fits:

- Multi-shot scenes in one generation: a 10 to 20 second clip with timed
  cuts, dialogue, and a sound bed, instead of four separate clips.
- Character work with reference sheets: up to 20 reference images, 5
  reference videos, and 5 reference audio clips per request.
- Editing footage you already have: change the look, swap objects or
  people, move the camera, restyle for a previs, keep the performance.
- Serial work on a budget: at $0.08 per output second it undercuts most
  frontier video models by a wide margin, so attempt budgets can be
  honest instead of hopeful.

Weak fits:

- Anything that must ship above 720p natively. Output is 720p only.
  Deliver at native 720p and crop or pad to the platform shape; never
  upscale. If above-720p delivery is contractual, pick a different
  backend.
- Frame-exact cut timing. Early testers measured cuts landing up to a
  second early or late against the prompt. If a cut must land on a beat,
  generate shots separately and cut in the edit.
- Fast action and dense physics. Melting, wobble, and counting failures
  are the most reported defects in the first days.
- Long single takes past 30 seconds. Chain extensions or stitch; see
  `references/extension-and-editing.md`.

## The workflow

1. **Pick the surface and price the job** (`references/cost-and-surfaces.md`).
   The Meta Model API bills $0.08 per output second, and edits and
   extensions also bill $0.08 per input second. Partner platforms
   mostly listed the same rate at launch, but advertised prices did
   not always match billing, so check each partner's actual charge.
   A 30 second clip from scratch is $2.40. Editing a 30 second clip is $4.80. Write the
   ceiling down before generating.
2. **Lock references before prompts** (`references/references-and-audio.md`).
   Build a character sheet (front, side, back, expression close-ups),
   not a single photo. Bind every reference to a job in the prompt with
   its tag: `@Image1`, `@Video1`, `@Audio1`. Tags are case-sensitive.
3. **Write a shot-spec prompt** (`references/prompting.md`). Reference
   binding first, then set, camera size and one move, named light
   source, time-coded beats, quoted dialogue with the speaker named,
   and the sound bed. Write observable action, not emotion.
4. **Generate at the sweet spot.** Around 10 seconds per clip is where
   multi-shot prompts hold together. Five shots in 20 seconds worked in
   early tests; 21 shots in 30 seconds collapsed at the ending. Split
   long scenes into chained 10 second pieces.
5. **Extend or edit deliberately** (`references/extension-and-editing.md`).
   Say "Continue seamlessly" for a continuation and "Hard cut to" for a
   new shot. For edits, open with "Edit @Video1, do not continue it",
   list what must stay, and keep the original audio when the voice
   matters.
6. **QA every clip in full** (`references/failure-modes.md`). Check cut
   timing against the prompt, hands and counts, text spelling, voice
   identity, and the last two seconds, where dropped shots hide.
   Regenerate only the failed clip.
7. **Assemble and deliver** with `../assembly-and-delivery/SKILL.md`.
   Deliver at native 720p, crop or pad to the platform shape, and
   never upscale. Re-lay audio if an edit redid the voice, and
   subtitle against the final cut.

## Rules that don't bend

- **References on every generation.** The model does not remember the
  last clip. Re-send character sheets and voice samples on every clip,
  every extension hop, every edit.
- **Quote dialogue once, name the speaker.** Unquoted speech gets
  paraphrased, invented accents appear without an audio reference, and
  emotion words add unwritten filler sounds.
- **Say what must not happen.** No speech, no music, no extra people:
  state it explicitly or the model fills the silence itself. Music
  restarts on extension unless you forbid it again.
- **Consent before upload.** Editing or extending existing footage
  sends it to Meta or a partner. Record `source.rights` (owned,
  licensed, permission, or public-domain), `source.consent` (consent
  from the people in it), and `source.processing` (the named
  destination) before sending, per `editing-existing-footage` step 1.
  Unclear means stop.
- **Price input seconds.** Edits and extensions bill the footage you
  send in, not just what comes out. Trim input clips to the segment you
  actually need before sending.
- **Verify the file, not the preview.** Duration, dimensions, frame
  rate, audio sync, and the joins. Early reports include small audio
  offsets; measure, do not assume.
