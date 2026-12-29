# Prompting Muse Video 2

Verified against Meta's prompting guide and first-days tester reports,
2026-12-17. Limits below (prompt length, default duration, ratios)
were verified 2026-12-17; re-check before relying on them. The model
plans before it renders, so a prompt written like a shot spec beats a
prompt written like a wish.

## The shot-spec order

Write in this order. Each block answers one question the planner asks.

1. **Reference binding.** Who and what the attached files are:
   "@Image1 is Mara, the courier. @Image2 is the night market stall.
   @Audio1 is Mara's voice."
2. **Set.** The place, wall by wall if the camera moves: surfaces,
   props, where light comes from. Name the light source ("one bare bulb
   over the counter"), not just the mood ("moody").
3. **Camera.** Shot size plus one move per shot: "medium shot, slow
   push in". Two moves in one shot reads as a mistake.
4. **Timed beats.** What happens, in seconds: "0 to 3s: Mara enters
   frame left. 3 to 6s: she sets the parcel down." Beats the model can
   observe, not feelings it must guess.
5. **Dialogue.** Quoted, with the speaker named, once:
   `Mara says: "Last delivery of the night."`
6. **Sound bed.** Ambience, music, or explicit silence: "Rain on canvas,
   distant traffic, no music."

## Observable action, not emotion

This is the single most repeated finding from early testers. "She tries
not to laugh" produced invented filler sounds and a generic face. "She
presses her lips together, shoulders shaking, eyes on the parcel"
produced the performance. Emotion words are directions to an actor who
cannot hear you. Write what the camera sees: hands, gaze, posture,
timing.

The same rule covers comedy, fear, and tenderness. If you cannot point
at it in a frame, rewrite it until you can.

## Multi-shot prompts

Multi-shot is prompt-only: one generation, timed cuts inside it.

- State the setting once at the top, then number the shots with time
  ranges: "Shot 1 (0 to 4s): wide shot... Shot 2 (4 to 7s): cut to
  close-up..."
- Give every shot a defined ending pose or frame. Open endings are
  where the next shot leaks in early.
- Budget shots honestly. Around 10 seconds total is the sweet spot.
  Five shots across 20 seconds held up in tests. Twenty-one shots in
  30 seconds lost the ending. Past roughly 20 seconds, shots get
  dropped or reordered; split into chained clips instead.
- Events-only prompts still produce cuts, but the reaction shot gets
  buried in the wide. If a reaction matters, give it its own timed shot.
- Cut timing is approximate. Testers measured cuts up to about a second
  off the prompted time, in both directions. Do not promise beat-exact
  edits from one generation.

For two speakers or a busy set, rigid blocks help: cast with an exact
headcount ("CAST: exactly 2 people"), set described wall by wall, action
in timed intervals. This is the pattern in Meta's own showcase prompts
and it is what testers copied for 15 to 30 second dialogue scenes.

## POV and talking head

Two shapes fail in predictable ways.

First-person POV: say it hard and say it first. "Strict first
person throughout. The camera is her eyes. She never appears in
frame; only her hands may cross the edge of it." A soft version of
that line gets ignored and a shoulder walks into shot.

Talking head: face the speaker to camera, eyes on the lens, and say
what it is not. "Not a selfie. No phone or camera visible." Quote
the lines, name the tone in plain words, and ask for lip sync in so
many words. Then listen to the result yourself. Frame checks cannot
hear a wrong word or a wrong accent.

## Text in frame

Short, large, named text works. Name the exact words and the surface:
`a hand-painted sign reading "AUDITIONS TODAY"`. Unnamed text becomes
scribble; named text rendered correctly across repeated shots in tests.
Keep it to a few words. Paragraphs, small print, and dense labels still
fail, as they do everywhere.

For factual graphics (flags, charts, logos, labels), do not ask the
model to draw them from words. Pre-make stills and pass them as
reference images. Words-only flags failed; the same shot built from
prepared stills worked.

## Negative direction

There is no separate negative prompt field. Put exclusions in the prompt
as plain statements, near the thing they constrain:

- "No other people in frame."
- "No music. Rain and footsteps only."
- "She does not speak in this shot."
- "The parcel stays closed."

Silence is not a default. Without a sound instruction the model adds
ambience, music, or speech. Without a headcount it adds bystanders.

## Aspect ratio and duration

Six ratios: 16:9 (default), 9:16, 4:3, 3:4, 1:1, and 21:9, all at 720p.
Duration is whole seconds, 4 to 30, default 10 on the API. Shorter is
cheaper to fail: draft beats at 4 to 6 seconds to check look and
casting, then generate the full timed version once the design holds.

In the Muse app there is no duration field to set, so state the
target length in the prompt itself, up front: "20 seconds, vertical".
Leave it out and the clip comes back around 10 seconds with your
beats squeezed to fit. Spread the time-coded beats across the full
length you asked for, then probe the finished file. A prompt that
says 20 seconds does not prove the clip is 20 seconds.

## Prompt length

Partner APIs accept prompts up to about 10,000 characters. Long is not
the goal. A complete shot spec for a 10 second clip is usually 150 to
300 words. If the prompt needs more, the scene probably needs splitting.
