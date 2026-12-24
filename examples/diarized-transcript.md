# Diarized Two-Speaker Transcript

A 3 minute interview excerpt after transcription, word alignment, and
speaker diarization. The recognizer returned SPEAKER_00 and
SPEAKER_01; the editor mapped them to names after listening to the
first exchange, and corrected two terms by hand.

| Start | End | Speaker | Text | Note |
|---|---|---|---|---|
| 00:04.20 | 00:09.80 | Host | When did the seed library outgrow the garage? | clean |
| 00:10.10 | 00:17.60 | Guest | The spring we hit four hundred members. The shelves just gave up. | number checked by ear |
| 00:17.90 | 00:21.30 | Host | Four hundred. And the waiting list? | overlap at start, trimmed |
| 00:21.60 | 00:29.40 | Guest | Ninety families. That is when the council offered the hall. | clean |
| 00:29.70 | 00:34.10 | Host | So the move was not really a choice. | clean |
| 00:34.40 | 00:41.90 | Guest | It was a choice between the hall and turning people away. | hook candidate |

## What the editor did with it

- Speaker labels made the cut list possible: the hook is the guest's
  last line, the context is the host's first question, and nothing in
  between is needed for a 45 second short.
- Word timestamps placed the cut between "away" and the breath after
  it, instead of guessing from the line end. The timed words behind
  that call: "turning" 00:40.61 to 00:40.98, "people" 00:41.02 to
  00:41.31, "away" 00:41.35 to 00:41.72, breath at 00:41.90. The cut
  sits at 00:41.80, checked by ear after the numbers suggested it.
- The overlap at 00:17.90 was flagged in the note column and checked
  by ear. Diarization guesses during crosstalk; the ear decides.
- Numbers (four hundred, ninety) were verified against the audio.
  Recognizers mistime and mishear numbers more than any other words.

## Record kept with the transcript

- Recognizer: local ASR model v2.4, English setting. Alignment:
  forced aligner v1.9, English. Both versions pinned in the project
  lockfile.
- Diarization model v3.1, license CC BY 4.0, attribution line filed
  with the episode credits.
- Gated terms for the diarization model accepted 2026-12-18 by the
  project editor. Read token comes from the project secret store
  under the name DIARIZER_READ_TOKEN; the value itself is never
  written in this record, so a re-run uses the same accepted terms
  instead of bypassing them.
- Speaker mapping: SPEAKER_00 is Host, SPEAKER_01 is Guest, verified
  at 00:04 and again at 00:34.
- Corrections made by hand, so a re-run does not silently undo them.

Selected rows become edit plan segments with stable ids, source start
and end, purpose, and caption text. The transcript stays the map; the
footage stays the territory.
