# Voice Consent and Casting Record

One record per cloned voice, filed with the project before the first
line is generated. Fictional project: a seed library explainer series.

## Voice: narrator

| Field | Value |
|---|---|
| Voice owner | The series presenter |
| Recorded by | The project editor, in person, with the presenter present |
| Reference clip | `voices/narrator-ref.wav`, 22 seconds, quiet room |
| Reference transcript | Filed beside the clip, word for word |
| Languages approved | English, Hindi |
| May say | Narration for this series, channel trailers |
| May not say | Product endorsements, political content, other channels |
| Publish where | This series channel and its trailers only; no syndication, no other channel, no client work |
| Paid use | Monetized episodes yes, sponsored segments no |
| Permission runs | 2026-01-01 to 2027-12-31, renewable in writing |
| Withdrawal | Owner may withdraw with 30 days notice; new generation stops on notice, reference and derived files deleted within 7 days, published episodes handled per the takedown terms below |
| Withdrawal notice received | None yet; record the date here when it arrives |
| Deletion completed | Not applicable yet; record the date and who deleted |
| Takedown terms | Published episodes stay up unless the owner asks in the notice; if asked, unlist within 14 days |
| Operators | Project editor only |
| Storage | Project drive, access limited, never in a public repo |

## Model and license

| Field | Value |
|---|---|
| Model family | Local TTS with zero-shot cloning |
| Version pinned | Exact version and file hash in the workflow lockfile, revision 2026-12-20-r1 |
| Code license checked | 2026-12-20, Apache-2.0 (SPDX), same identifier as the workflow lockfile |
| Weights terms checked | 2026-12-20, Apache-2.0 (SPDX) for the pinned version, matching the lockfile weights_license |
| Hosted-service restriction | Offering the clone as a service is barred; own-channel use only, which matches this record |
| Attribution | None required by code or weights terms for this version |
| Runtime and dependency terms | Checked 2026-12-20, nothing bars commercial publication |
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
