# Changelog

## 0.4.1 (2026-12-31)

- No skill changes. Releases now publish from GitHub Actions
  through npm trusted publishing, so there is no manual approval
  step and no long-lived token. This patch is the first release
  on the new route.

## 0.4.0 (2026-12-31)

- HyperFrames adapter in `model-adapters`: HTML in, MP4 out for
  graphics, captions and explainers. Pinned version, telemetry
  off before the first command, local render by default, hosted
  options approval-gated, untrusted compositions treated as
  untrusted code.
- Muse Video 2 app-surface notes in `muse-video-2`: state the
  target duration in the prompt when there is no duration field,
  keep reference file names ASCII, chain segments from the
  previous segment (`previous_video` on the API), and tell a 403
  account block apart from a busy service. POV and talking-head
  prompt shapes added.

## 0.3.1 (2026-12-28)

- Production graph validator accepts version 1 graphs without
  `lockfile_revision` again; the field stays required for
  version 2 graphs. The example graph now declares version 2.
- Example records name identifiable licenses and artifact
  hashes instead of conclusions: the workflow lockfile example
  records a license per model, and the diarized transcript
  example pins recognizer, aligner, and diarizer files by
  SHA-256 with a lockfile revision.
- Router review fixes: validator accepts empty settings,
  unreconciled actual cost, and version 1 takes without
  provenance fields; quality gate and adapter sheets state
  their coverage honestly; doc and example consistency fixes
  across the pack.

## 0.3.0 (2026-12-24)

Includes the 0.2.1 fixes listed below, which were never published
separately.

- Local TTS and voice cloning reference in `dialogue-and-audio`:
  consent record per cloned voice, reference clip discipline,
  emotion-tag direction, watermark disclosure, a weights-license
  table (permissive vs revenue-capped vs non-commercial), and
  hardware honesty. Worked example consent and casting record.
- Diarization and word alignment in transcript-first editing:
  speaker mapping, gated-model and attribution step, overlap and
  number-timing limits. Worked example two-speaker transcript.
- Code-rendered video choice matrix in style presets and code
  motion: renderer families by job shape, license trap, agent
  surface, and failure mode, with a license check before building
  a series on one.
- Workflow lockfile discipline in production graph and takes, and
  node-pack plus MCP arbitrary-code rules in tool and skill safety.
  Worked example lockfile.
- Lossless trimming in stitching: stream copy first, keyframe
  rounding caveat, verify the export, and a build-license note.
- Generated music licensing check in the mix reference: underscore
  is only as usable as its weights terms.

## 0.2.1 (2026-12-22)

- Consent gate in `muse-video-2`: editing or extending existing
  footage uploads it to Meta or a partner, so the skill now requires
  the `source.consent` and `source.processing` record before anything
  is sent, matching the pack standard in `editing-existing-footage`.
  Standalone use had no such instruction on the editing path.
- Concat helper audio identity: `concat.py` now compares language and
  disposition per audio track, so same-format tracks swapped between
  clips are rejected instead of landing in the wrong stream, and it
  maps every stream through so extra audio tracks are no longer
  dropped silently. The per-clip report prints aspect ratio too.
- Doc and example corrections from review: ceiling math in the
  Muse Video 2 examples now states which limit binds first, the
  ceiling rule reads 2.2 times everywhere, partner rates are scoped
  to the surfaces that bill per second, references-on-extension
  carries the partner-surface caveat, upscale advice is gone in favor
  of native 720p with crop or pad, retention and limit claims carry
  re-verification markers, the multishot keeper is told not to speak,
  and reference binding carries the registry ID and frozen
  description.

## 0.2.0 (2026-12-21)

- New skill `muse-video-2`: Meta's Muse Video 2 end to end, from
  official specs and first-days real-world testing. Multi-shot
  shot-spec prompting, reference sheets and voice binding, extension
  chaining with seam rules, video-to-video editing with keep-lists,
  per-second cost math including input billing, and a dated failure
  mode list. Three worked examples added; examples now total 29 files.
  The Muse adapter sheet was rewritten to current facts, and the
  router gained a Muse Video 2 route. Twelve skills total.

- Optimization pass: context budget in the router (what to load per
  job size, what to skip), production profiles reference (serial
  narrated episode, single short, multi-language dub pack, talking-head
  edit, product clip) with clip math, attempt caps, and deliverables,
  cheapest-first QA order with regenerate-only-the-failed-beat, attempt
  caps and stop rules in model routing, series-level asset registry,
  and a serial episode example. Examples now total 26 files.

- Production discipline across the pack: a production graph reference
  with typed nodes, ports, stale marking, explicit run scope, provider
  pinning, take history with per-take cost, and a graph validator
  script with smoke-test coverage. New references for serial episodes
  and adaptation with a runtime audit, blocking and action with 3D
  previz, casting and entity locks, model routing and cost ledgers,
  localization and lip-sync, preflight audit before spending, and
  prompt diagnosis with aspect reframing. Four new examples: production
  graph, episode runtime audit, model routing ledger, and localization
  matrix. Examples grew to 25 files in that step.

- New skill `video-production`: the all-in-one entry point. One intake,
  a routing table from starting point to the skill that owns each step,
  five gates (plan; rights and budget; per-clip QA; assembly verified as
  a file; delivery), a fast track for single-clip jobs, and reference
  files on intake, handoff artifacts, and failure routing. It routes and
  holds gates; it does not duplicate the craft in the other ten skills.
- Examples grew from 5 files to 21, covering all eleven skills, with an
  index at `examples/README.md`: an end-to-end walkthrough and intake
  record, beat sheet, negative-prompt hardening, cinematic setups,
  character reference sheet, voiceover script, subtitles, mix notes,
  transcript scoring, one brief translated for three models, a Veo
  session plan, QA verdicts, assembly commands, and a delivery
  checklist with export specs.
- `smoke-test.sh`: new ninth check. Every `skills/*/SKILL.md` frontmatter
  name must match its folder, and every `examples/*.json` must parse.
- New skill `editing-existing-footage`: transcript-first editing, a JSON
  edit plan with a validator script, local render verification,
  short-form repurposing, style presets, code-rendered motion,
  reference-motion notes, and tool safety review. Includes
  `examples/edit-plan.json`.

- `stitching.md`: the transcode fix-up now covers silent clips. The old
  single command could not fix a silent odd clip (ffmpeg will not invent
  an audio stream for `-c:a`), so the concat gate kept failing after
  following the doc. Added the `-an` variant for silent projects and the
  silent-track (`anullsrc`) variant for silent clips joining a project
  with audio.
- `stitching.md`: the `xfade` example mapped video only, silently dropping
  audio and tripping the concat gate downstream. Documented the `offset`
  math and added the `acrossfade` variant that preserves audio.
- `contact_sheet.py`: `--cols` and `--thumb` now validate like `--n`
  (previously `--cols 0` crashed with `ZeroDivisionError`).
- `identity_score.py`: `--frames` now validates as a positive int
  (previously `--frames 0` died in `max()` on an empty frame list).
- `smoke-test.sh`: the arg-validation checks now cover the new cases.
- `package.json`: fixed the `author` field (URL sat in the email slot);
  `scripts/` is now in the published tarball so the documented smoke
  test runs from an npm install. Invoked via `bash scripts/smoke-test.sh`
  (CONTRIBUTING.md updated) because the exec bit does not survive npm
  tarballs or GitHub API pushes.

## 0.1.0 (2026-10-08)

First release. Eight skills, written from scratch:

- `video-prompt-craft`: shot-brief grammar, JSON prompting, negative
  prompts, failure modes
- `cinematic-direction`: camera language, lighting and color, style lenses
- `story-and-shots`: beats, shot lists, storyboards, quality gates
- `character-consistency`: asset registry, reference sheets
- `dialogue-and-audio`: voiceover, subtitles, mixing
- `assembly-and-delivery`: ffmpeg concat script, transitions, platform exports
- `model-adapters`: Muse, Gemini/Veo, Sora, Kling, Runway, Pika, Luma,
  Hailuo (all dated 2026-10-08)
- `video-qa`: checklists, frame-evidence contact-sheet script, continuity

Plus worked examples, per-agent install docs, and an honest-limits page.

### Added post-review (still 0.1.0, pre-publish)

- `video-prompt-craft/references/i2v-prompting.md`: the I2V prompt
  subtraction principle: describe only motion, never redescribe the anchor
  image (after hermes-media-skill-pack, MIT)
- `video-qa/references/failure-taxonomy.md`: defect → fix table with
  layered gates, cheapest checks first (after openmontage indie-qa;
  AGPLv3, concepts only)
- `video-qa/references/automated-identity-qa.md` +
  `video-qa/scripts/identity_score.py`: CLIP-embedding frame scoring vs.
  a reference image, with mandatory per-project calibration
  (after capy-video-gen-skill, MIT)
- New skill `muse-google-veo-web`: end-to-end Veo production through
  Google Flow on the web (AI Pro subscription): project setup and credit
  budgeting, five-part Veo prompting, browser ops, full-duration QA,
  stitching. Written from a real production workflow, generalized for any
  use case.

### Honest-review fixes (still 0.1.0, pre-publish)

- `concat.py`: audio streams now gated like video (docstring claimed it;
  code didn't), single-quote escaping in the concat list, refuse
  output==input, `+genpts` for safer joins
- `identity_score.py`: warns about the ~350MB first-run CLIP download
- `contact_sheet.py`: clean errors for `--n 0` / bad `--times`
- New `scripts/smoke-test.sh`: 7 checks, all passing
