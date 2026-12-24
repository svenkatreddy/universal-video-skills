# Local TTS and Voice Cloning

Hosted voices are easy until the bill, the terms, or the outage decides
for you. Running text-to-speech locally gives you a voice you control,
at a fixed hardware cost, with no per-character meter. It also makes you
responsible for three things a hosted service used to hide: consent,
licensing, and disclosure. This file is the discipline for all three.

## Consent comes first

A cloned voice is a person's likeness. Before you clone anyone,
including yourself for a project someone else will publish, write a
consent record and keep it with the project:

- who the voice belongs to, and who recorded the reference
- what the clone may say: topics, languages, and formats
- where it may be published, and whether paid or sponsored use counts
- how long the permission runs, and how it can be withdrawn
- who may operate the clone, and where the reference audio is stored

No record, no clone. A reference clip found online, a podcast guest, a
client's old voiceover: none of these is permission. If the person
cannot be asked, cast a stock or synthetic voice instead. When consent
is withdrawn, stop generating new lines at once, delete the reference
and the derived voice files, and follow the record's takedown or
retention terms for material already published; deleting local files
does not pull a published clone back. Note the notice and deletion
dates in the record. `../../../examples/voice-consent-record.md`
shows the shape.

## Reference clip discipline

Cloning quality is set by the reference, not the prompt.

- Record 10 to 30 seconds of clean speech in a quiet room, one speaker,
  no music, no reverb tail. Longer is not better past the model's
  stated window; it is just more chances to include a cough.
- Keep the exact transcript of the reference beside the audio. Models
  that take a transcript clone pronunciation from it, and a wrong
  transcript teaches wrong sounds.
- Match the target delivery: a whispered reference clones a whisper.
  Record at the energy the lines need.
- One reference per language. A voice cloned from English reading will
  carry that accent into every other language, which may or may not be
  what the casting wants. Decide on purpose.
- Store references like credentials. They are biometric material.
  Keep them out of public repos, shared drives, and example folders.

## Directing the performance

Modern local models take direction inside the text, but the syntax
is per model family, not a shared contract. A tag one model reads as
laughter, another ignores or speaks aloud. Use only controls
documented for the model you pinned, and test each one on the actual
voice before it reaches a script:

- **Emotion and prosody tags.** Inline tags for laughter, sighs,
  emphasis, or pace, placed where the beat happens, in the exact
  syntax the selected model documents. One tag per beat; stacking
  tags makes the model guess.
- **Punctuation is timing.** Commas breathe, periods land, ellipses
  trail. Write the line the way it should sound, then read it aloud.
- **Multi-speaker scenes.** Some models render a whole exchange from
  one script with speaker markers. Useful for timing, risky for
  control: per-line files still win when a single line needs a retake.
- **Revision passes.** Generate, listen, mark the exact word that
  failed, and regenerate that line with one change. Changing three
  things at once teaches you nothing about which one worked.

Keep the directed script as the record. The tags and punctuation that
produced the approved take belong in the project, next to the audio.

## The license check that matters

Code license and weights license are different documents, and
either can decide what you may publish. Before building a series on
a local voice, read the weights terms, the code license, and any
runtime or dependency terms that travel with them, and file the
answer for each. The weights table is where most series get caught:

| Weights terms | What it means in practice |
|---|---|
| Permissive (MIT or Apache style) | Commercial use is clean. Still keep the consent record. |
| Revenue capped | Free below a stated revenue line, paid or barred above it. Know your number before the channel grows into the cap. |
| Non-commercial only | Fine for tests and private work. A monetized video, a client job, or a sponsored post is outside the terms. |
| Research only | Do not publish with it at all. |

Also check: hosted-service bans (some terms forbid offering the clone
as a service even when your own use is fine), attribution duties,
restrictions on the output itself, and whether the terms changed
between model versions; they do change. A voice is publishable only
when every one of those checks passes for the exact version you
pinned. Pin the exact model version you approved, and re-read the
terms before upgrading mid-series. A voice that was legal in episode one and is not
in episode nine is a recast you did not plan.

## Watermarks and disclosure

Some local models bake an inaudible watermark into every output. That
is a provenance feature, not a defect, but it is part of your delivery:
note it in the project record, and do not promise a client or platform
an unmarked master you cannot produce. Whether or not a watermark
exists, disclose synthetic voices wherever the law, your contracts,
the platform rules, or the audience expects it, and check all four
before calling disclosure done. A cloned narrator presented as a live
recording is a trust problem waiting for its moment.

## Hardware honesty

Local is not free; it is prepaid. Small models run on a CPU and suit
drafts and short lines. The expressive multi-speaker models want a
serious GPU, sometimes more memory than a typical workstation card
has. Price the whole path before committing: card, render time per
finished minute, and the retake rate you actually get. If the honest
math says hosted is cheaper for this project, use hosted and keep the
consent and licensing discipline anyway. It transfers.

## Retired and frozen models

Open voice models get abandoned. A retired model with permissive
weights can still be the right choice, but adopt it as a frozen asset
you maintain: pin every dependency, vendor what you can, and expect
install friction to grow. Never let a series depend on a model whose
weights you cannot legally keep and run offline.
