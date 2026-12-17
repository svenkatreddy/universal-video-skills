# Transcript-First Editing

A timestamped transcript turns a long recording into something an agent can
reason about. It also creates a trap: text looks cleaner than speech. Use
the transcript to find and order moments, then judge the actual footage.

## Build the record

Keep one row per spoken line or sentence:

| Start | End | Speaker | Text | Note |
|---|---|---|---|---|
| 00:12.40 | 00:18.10 | Host | The short version is this. | clean take |
| 00:18.30 | 00:24.90 | Host | We tested it three times. | name unclear |

Useful fields:

- **Start and end:** seconds or timecode, used consistently.
- **Speaker:** needed when two voices overlap or answer each other.
- **Text:** corrected for names and technical terms after listening.
- **Note:** coughs, interruptions, long pauses, off-camera noise, and any
  word the recognizer was unsure about.

## Choose cuts from the text

1. Mark candidate moments by job: hook, problem, claim, example, proof,
   objection, turn, and payoff.
2. Keep enough context for a viewer who did not hear the previous minute.
3. Prefer complete thoughts over punchy fragments that change the meaning.
4. Check the breath before and after each cut. Starting on a clipped word
   feels broken even when the transcript looks tidy.
5. Remove filler only when the sentence still sounds like the speaker.
   Perfectly clean speech can sound pasted together.

## Protect the meaning

- Never join two statements in a way that makes the speaker claim
  something they did not claim.
- Keep qualifiers that matter: "sometimes", "in this test", "for our
  team", and similar limits are part of the point.
- If a caption corrects a spoken mistake, make that choice visible in the
  project notes. Do not silently rewrite the person.
- Names, numbers, and units get a human check. Speech recognition is
  weakest exactly where an error is most embarrassing.

## Word timing and content type

Line timestamps are enough to find moments. Word timestamps are better
when captions highlight speech or cuts must land between words. Keep both
views when the recognizer provides them: readable segments for decisions
and timed words for captions and boundary checks.

Classify the source before reframing it. A talking head, a podcast with
two cameras, a screen recording, and a product demo fail in different
ways. The class decides whether face tracking, speaker switching, panel
cropping, or cursor emphasis matters.

Record the recognizer model, language setting, and any custom vocabulary
with the transcript. A better model can change names and numbers, so the
transcript version belongs in the project record.

## Hand off to the edit plan

Each selected row becomes a segment with a stable id, source start, source
end, purpose, and caption text. The plan is the contract for the render.
If the render needs a different cut, change the plan first and render
again. That keeps the next version explainable.
