# Serial Episode Profile, Worked Example

One episode planned with the serial narrated episode profile in
`../skills/video-production/references/production-profiles.md`. The story is fictional:
Mina, an apprentice gardener, must restart a clockwork garden before the spring
festival, helped by a brass beetle that keeps stealing the winding key. General
audience, 16:9, narration added in post, generated clip audio discarded.

Delivery spec for the master: 1920x1080 at 30 fps, H.264 CRF 18, stereo
AAC at 192 kbps, loudness -14 LUFS integrated with true peak -1 dB,
6:06 long including the credits card. The checklist below probes the
exported file against these numbers.

## Runtime math

Script is 840 words. At the planned 140 words per minute that is exactly 6 minutes, 360
seconds of narration. Sixteen beats at 20 to 25 seconds each cover it, one unique clip
per beat at the action peak, stills with a slow move carrying the rest. A 6-second
credits card brings the master to 366 seconds, 6:06. If a beat runs long in the voice
take, narration is trimmed; no clip is looped to fill the gap.

## Beat map

| Beat | Story job | Narration sec | Visual | Reuse count |
|---:|---|---:|---|---:|
| 1 | Garden stops mid-bloom, festival in one day | 20 | clip c01 + 2 stills | 1 |
| 2 | Mina finds the empty key hook | 22 | clip c02 + 2 stills | 2 |
| 3 | Beetle drags the key under the hedge | 24 | clip c03 + 2 stills | 1 |
| 4 | Mina builds a trap from a teapot | 21 | clip c04 + 2 stills | 1 |
| 5 | Trap catches a watering can instead | 23 | clip c05 + 2 stills | 1 |
| 6 | Beetle trades the key for a shiny button | 25 | clip c06 + 2 stills | 1 |
| 7 | Key turns, only the fountain restarts | 20 | clip c07 + 2 stills | 1 |
| 8 | Mina follows the water to a blocked gear | 22 | clip c08 + 2 stills | 1 |
| 9 | Quiet beat: she listens to the garden tick | 24 | 3 stills, no clip | 1 |
| 10 | A fallen branch jams the main gear | 21 | clip c09 + 2 stills | 1 |
| 11 | Beetle holds the lamp while she climbs | 23 | clip c10 + 2 stills | 1 |
| 12 | Branch freed, gears shudder awake | 25 | clip c11 + 2 stills | 1 |
| 13 | Flowers open in the wrong order | 20 | clip c12 + 2 stills | 1 |
| 14 | Mina rewinds in reverse to reset the beds | 22 | clip c13 + 2 stills | 1 |
| 15 | Callback: key back on its hook, beetle asleep | 24 | clip c02 again + 2 stills | 2 |
| 16 | Festival opens, garden in full bloom | 24 | clip c14 + 2 stills | 1 |
| | Total narration | 360 | 14 unique clips, 33 stills | |

Clip slots are 15, but c02 appears twice as a deliberate callback, so unique clips are
14. Stills are 15 clip beats x 2 plus 3 for the quiet beat, which is 33. No clip is used
more than twice, and none is looped.

## Clip budget

Placeholder cost `C` is 20 credits per generation attempt; swap in the real backend
price before approving anything.

| Line | Math | Credits |
|---|---|---:|
| Expected clip spend | 14 clips x 1.5 attempts x 20 | 420 |
| Approved clip ceiling | 14 x 2 x 20 = 560, plus 10 percent = 616, rounded up | 620 |
| Per-beat attempt cap | 3 attempts, then simplify the shot or cut the beat | hard stop |
| Expected still spend | 33 stills, about 40 attempts x 2 credits | 80 |
| Still ceiling | 50 attempts x 2 credits | 100 |
| Episode total, expected | 420 + 80 | 500 |
| Episode total, ceiling | 620 + 100 | 720 |

The ceiling binds before the caps do: 620 credits buys 31 clip attempts, while 14 beats
at the 3-attempt cap would allow 42. Generation stops at whichever limit arrives first,
and a fourth attempt on any beat needs a re-approved ceiling in writing.

## Dub matrix

Narration is cut into 62 sentence-level cues, about 13 to 14 words each. Every language
reuses the identical visuals and the same 62-cue timing map; only the voice track and
cue text change.

| Version | Visuals | Voice | Cues | Status |
|---|---|---|---:|---|
| English | master | locked series voice | 62 | record first |
| Spanish | identical | locked voice, same pace | 62 | after English locks |
| French | identical | locked voice, same pace | 62 | after English locks |

That is 186 cue placements across three versions, checked cue by cue against the shared
map. A translated line that overruns its window is re-translated shorter; the visuals
never move to fit a dub.

## Deliverables checklist

- [ ] Episode master, 6:06, small semi-transparent watermark throughout
- [ ] Credits card, 6 seconds, closing the master
- [ ] Exported master probed as a file: duration, dimensions, frame
  rate, and audio streams match the delivery spec; two seconds watched
  on each side of every join; whole master played end to end with sound
  before delivery
- [ ] Full-duration frame QA for all 14 clips before assembly, each clip
  also watched end to end at full speed, with a written ship, fix, or
  cut verdict per clip. This per-clip watch is picture-only on purpose:
  generated clip audio is discarded and narration is added in post, so
  there is no clip sound to check. Sound is checked on the master above,
  played end to end with sound, and on each dub master.
- [ ] Metadata pack: title, description, tags, thumbnail brief
- [ ] Subtitle files: English, Spanish, French, 62 cues each
- [ ] Dub masters: Spanish and French over identical visuals
- [ ] Two short-form cuts, about 35 and 40 seconds, re-edited from beats 1 to 6 and 11
  to 16
- [ ] Cost ledger row: 840 words, 360 seconds planned, 16 beats, 14 unique clips, 33
  stills, attempts per beat, 500 credits expected, 720 ceiling, actuals filled in at
  delivery
