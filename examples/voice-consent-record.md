# Voice Consent and Casting Record

One record per cloned voice, filed with the project before the first
line is generated. Fictional project: a seed library explainer series.

## Voice: narrator

| Field | Value |
|---|---|
| Voice owner | The series presenter, recorded in person |
| Reference clip | `voices/narrator-ref.wav`, 22 seconds, quiet room |
| Reference transcript | Filed beside the clip, word for word |
| Languages approved | English, Hindi |
| May say | Narration for this series, channel trailers |
| May not say | Product endorsements, political content, other channels |
| Paid use | Monetized episodes yes, sponsored segments no |
| Permission runs | 2026-01-01 to 2027-12-31, renewable in writing |
| Withdrawal | Owner may withdraw with 30 days notice; reference and derived files deleted within 7 days of notice |
| Operators | Project editor only |
| Storage | Project drive, access limited, never in a public repo |

## Model and license

| Field | Value |
|---|---|
| Model family | Local TTS with zero-shot cloning, permissive weights |
| Version pinned | Recorded in the workflow lockfile |
| Weights terms checked | 2026-12-20, commercial use allowed |
| Watermark | Outputs carry an inaudible watermark; noted for delivery |
| Disclosure | Episode description states the narration is a synthetic clone of the presenter, used with permission |

## Casting notes

- One voice for the whole series. A recast mid-series needs a new
  record and a note in the episode where it changes.
- Hindi lines use a separate Hindi reference clip from the same
  session, so the accent is the presenter's own.
- Emotion tags used: emphasis and pause only. Laughter tags tested
  badly on this voice and are banned in the directed script.
- Retake rule: regenerate the single failed line, one change at a
  time, and keep the directed script beside the approved audio.
