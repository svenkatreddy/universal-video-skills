# Production Profiles

Ready-made starting points for five common jobs. A profile sets intake defaults,
duration and budget math, the gates that apply, and which skills to load or skip, so a
job starts from proven numbers instead of a blank page. Defaults are starting points:
the intake in `../SKILL.md` still runs, and any answer that differs from the profile
wins. Gates are the five in `../SKILL.md`, detailed in `gates-and-handoffs.md`. Craft
stays with the owning skill; a profile points at it and never re-teaches it.

Notation: `C` is the cost of one generation attempt on the chosen backend, in credits or
money. Expected attempts is what a job usually burns; the ceiling is the approved stop
number. When the per-beat attempt cap or the ceiling is hit, generation stops and the
plan changes. Nobody quietly raises a ceiling mid-run.

## 1. Serial narrated episode

A recurring series of narrated story episodes, general audience, built from short
generated clips plus stills.

- **Intake defaults:** 16:9, 5 minutes or longer, one episode per run, script finished
  before any generation, narration added in post, recurring cast and locations, YouTube
  delivery plus short-form cuts from the same material.
- **Narration drives everything:** plan narration at 130 to 150 words per minute.
  Runtime in minutes is script words divided by that rate, so an 840-word script is a
  6-minute episode at 140 words per minute. Beat count comes from runtime: one story
  beat per 20 to 25 seconds of narration, so 6 minutes needs roughly 15 to 18 beats. If
  the numbers fight, trim narration. Never loop a clip to fill unearned time.
- **Clip count:** one unique generated clip per beat, around 8 seconds, placed at the
  beat's action peak. Stills with a slow pan or push carry the rest of the beat,
  typically one before and one after the clip; a quiet beat may be stills only. No clip
  is reused more than twice in an episode, and a reuse must read as a deliberate
  callback, not filler.
- **Audio and locks:** narration is text-to-speech or a recorded voice added in post,
  one locked voice per series. Generated clip audio is discarded, always. Character,
  costume, prop, and location descriptions are frozen in the registry once and reused
  verbatim across episodes; a costume change is a new registry entry, not a prompt edit.
  See `../../character-consistency/SKILL.md` and, for levels,
  `../../dialogue-and-audio/references/mix.md`.
- **Budget formula:** expected credits = unique clips x 1.5 attempts x `C`, plus stills
  at their per-image cost, plus voice cost. The ceiling has three hard parts: clips at
  unique clips x 2 attempts x `C`, stills at planned stills x per-image cost (retries
  come out of contingency, not a silent second helping), and the quoted voice cost.
  Approved episode ceiling = those three parts plus 10 percent contingency, rounded
  up, and it is a total: still and audio spend count against it, not just clips.
  Hard cap is 3 attempts per beat. Stop rule: at the
  cap, simplify the shot (wider framing, fewer characters, stills only) or cut the beat
  and trim its narration. A fourth attempt needs a re-approved ceiling, in writing,
  before it runs.
- **QA gates:** all five. The per-clip gate means full-duration frame QA on every clip
  before assembly: watch the whole clip, not a thumbnail, checking identity, costume,
  hands, and motion from first frame to last. Assembly adds watermark and credits card
  checks; delivery adds subtitle and metadata checks.
- **Subtitles and dubs:** cues are cut at sentence level against the locked narration
  timing. Every language dub reuses the identical visuals and the same sentence cue map,
  so cue count and timing match across languages; only the voice track and cue text
  change.
- **Deliverables:** episode master with a small semi-transparent watermark throughout
  and a full credits card at the end; title, description, tags, and thumbnail brief as a
  metadata pack; subtitle file per language; one master per dubbed language; two or
  three short-form cuts re-edited from the same beats; updated cost ledger.
- **Cost ledger, per episode:** episode ID, script words, planned and actual runtime,
  beats, unique clips, stills, attempts per beat, credits expected, ceiling, and actual,
  voice cost, dub languages shipped, short cuts shipped, notes on any beat that hit its
  cap. The ledger is how the next episode's estimate gets honest.
- **Load:** `../../story-and-shots/SKILL.md` with
  `../../story-and-shots/references/serial-and-adaptation.md`,
  `../../character-consistency/SKILL.md`, `../../video-prompt-craft/SKILL.md`,
  `../../cinematic-direction/SKILL.md`, `../../dialogue-and-audio/SKILL.md`,
  `../../video-qa/SKILL.md`, `../../assembly-and-delivery/SKILL.md`, and
  `../../model-adapters/SKILL.md` for the chosen backend. **Skip:**
  `../../editing-existing-footage/SKILL.md`, unless a recap or compilation episode is
  cut from finished episodes.

## 2. Single short

One idea, one hook, built for a vertical feed.

- **Intake defaults:** 9:16, 15 to 60 seconds, one platform named, no recurring cast
  unless the short is a series pilot, captions burned in or sidecar per platform habit.
- **Clip count and duration:** clips = target seconds divided by clip length, rounded
  up. A 30-second short from 8-second clips is 4 clips with trims, not 6 clips squeezed.
  The hook lands in the first clip; if the idea needs a setup clip before anything
  happens, it is not a short yet. Beat craft: `../../story-and-shots/SKILL.md`.
- **Budget formula:** expected = clips x 1.5 attempts x `C`; ceiling = clips x 2.5
  attempts x `C`. Cap is 4 attempts on the hook clip, 3 on the rest. Stop rule: a beat
  that fails its cap merges into its neighbor, or the short gets shorter.
- **QA gates:** plan gate in miniature (beat list with seconds), rights and budget,
  per-clip verdicts, delivery spec. Assembly still applies: watch the exported file end
  to end.
- **Deliverables:** vertical master, caption file, poster frame, title and description
  text, and a 16:9 or 1:1 variant only if intake asked.
- **Load:** `../../video-prompt-craft/SKILL.md`, `../../cinematic-direction/SKILL.md`,
  `../../video-qa/SKILL.md`, `../../assembly-and-delivery/SKILL.md`,
  `../../model-adapters/SKILL.md`. **Skip:** `../../character-consistency/SKILL.md` when
  nothing recurs, `../../dialogue-and-audio/SKILL.md` when there is no voice,
  `../../editing-existing-footage/SKILL.md` when nothing was filmed.

## 3. Multi-language dub pack

One locked master, several language versions over identical visuals.

- **Intake defaults:** base master finished and frozen first, language list named, one
  voice per language locked for the series, subtitles in every language including the
  original.
- **Count and duration math:** visuals do not change, so clip count is zero unless
  on-screen text plates must be regenerated. The unit of work is the sentence cue: count
  cues in the base subtitle file, and every language ships the same cue count on the
  same timing map. Translated narration must fit its cue window; a line that runs long
  is re-translated shorter, never sped up past intelligibility and never allowed to push
  the visuals. Method: `../../dialogue-and-audio/references/localization-and-lipsync.md`
  and `../../dialogue-and-audio/references/subtitles.md`.
- **Budget formula:** per language, expected = translation cost + voice cost + one
  review pass. Voice attempts cap at 3 takes per cue block; a block that fails on
  pronunciation gets its spelling respelled for the voice tool or gets a human take, in
  that order. If the intake includes regenerated text plates or a lip-sync pass, price
  them into the same per-language number before approving either: text plates at
  plates x 2 attempts x `C`, lip-sync at treated clips x 2 attempts x its per-clip
  cost, each with that attempt count as its hard cap. Pack ceiling = the sum of
  each language's expected cost (conditional work included, priced per language,
  since rungs differ), plus 15 percent for the language that always surprises you.
- **QA gates:** delivery gate per language, plus fluent review of every cue, a
  pronunciation check on names against a written list, and a full watch of every
  language master end to end; one watched dub says nothing about another language's
  audio or subtitles. Per-clip gate covers regenerated text plates and, when a
  lip-sync pass was chosen, every treated clip, each with a written verdict before
  delivery.
- **Deliverables:** one master per language, subtitle file per language, shared cue map,
  pronunciation list, metadata pack translated per language.
- **Load:** `../../dialogue-and-audio/SKILL.md`, `../../assembly-and-delivery/SKILL.md`.
  If text plates or a lip-sync pass were in the intake, also load
  `../../video-prompt-craft/SKILL.md` to write the briefs for the regenerated
  plates and treated clips, `../../model-adapters/SKILL.md` for backend
  translation and preflight, and `../../video-qa/SKILL.md` for the per-asset
  verdicts. **Skip:** the rest of the generation skills, and prompt craft too
  when nothing is regenerated. Dubbing is an audio job; do not let it drift
  into re-generation.

## 4. Talking-head edit

A person speaks to camera; the job is cutting, not generating.

- **Intake defaults:** footage owned or consented in writing, target length and platform
  named, captions expected, b-roll only where the talk needs cover.
- **Count and duration math:** transcript first. Spoken words divided by 140 to 160
  words per minute estimates raw runtime; set the edit target as a cut ratio against
  that, for example 20 raw minutes to a 6-minute cut. Segment picks are scored before
  any render; method in `../../editing-existing-footage/SKILL.md`. Generated b-roll is
  one clip per cover point, never decoration.
- **Budget formula:** mostly edit time, stated as hours with a ceiling. Generation, if
  used, is b-roll clips x 2 attempts x `C` as a hard sub-ceiling. Cap 3 attempts per
  b-roll clip; past that, use a still, a graphic, or stay on the speaker.
- **QA gates:** plan gate is the approved edit plan; rights and consent gate is
  mandatory and first. Per-clip gate covers generated b-roll, and the edited render
  gets its written verdict before it ships. Assembly and delivery
  as usual, with caption accuracy checked against the final cut, not the transcript
  draft.
- **Deliverables:** master per platform aspect, caption file, transcript of the final
  cut, thumbnail frame, title and description text, short cuts pulled from scored
  segments.
- **Load:** `../../editing-existing-footage/SKILL.md`,
  `../../dialogue-and-audio/SKILL.md` for captions and mix,
  `../../assembly-and-delivery/SKILL.md`. **Skip:** `../../story-and-shots/SKILL.md`,
  `../../character-consistency/SKILL.md`, and `../../video-prompt-craft/SKILL.md` unless
  b-roll is generated, in which case load prompt craft, `../../model-adapters/SKILL.md`
  to translate each b-roll brief for the chosen backend, and `../../video-qa/SKILL.md`
  for those clips only.

## 5. Product clip

A product shown honestly, close enough to sell, accurate enough to trust.

- **Intake defaults:** product reference photos supplied, claims list approved by
  whoever owns the product, 10 to 30 seconds, aspects named per placement, price or
  offer text only if intake supplies it verbatim.
- **Clip count and duration:** four story jobs, one clip each: hook, demonstration,
  detail, closing frame with call to action. A 20-second clip is those four at about 5
  seconds of screen time each, trimmed from longer generations. The product is a locked
  entity like a character: registry entry, verbatim description, reference images, per
  `../../character-consistency/SKILL.md`.
- **Budget formula:** expected = clips x 2 attempts x `C`, because labels, logos, and
  proportions fail more often than scenery. Ceiling = clips x 3 attempts x `C`. Cap 4
  attempts on the hero demonstration clip, 3 elsewhere. Stop rule: a detail that will
  not render truthfully gets shot as a still or dropped from the claims, never faked
  closer.
- **QA gates:** all five, with the per-clip gate checking label legibility, color
  accuracy against the reference photos, and every spoken or written claim against the
  approved list. An invented feature is a failed gate, however good it looks.
- **Deliverables:** master per aspect, caption file, poster frame, claims checklist
  signed off, text-free variant if placements add their own overlays.
- **Load:** `../../character-consistency/SKILL.md`, `../../video-prompt-craft/SKILL.md`,
  `../../cinematic-direction/SKILL.md`, `../../video-qa/SKILL.md`,
  `../../assembly-and-delivery/SKILL.md`, `../../model-adapters/SKILL.md`. **Skip:**
  serial and dubbing material, and `../../editing-existing-footage/SKILL.md` unless real
  product footage was supplied, in which case that skill leads and generation only fills
  gaps.
