---
name: editing-existing-footage
description: "Edit footage that already exists: transcript-first cuts, a written edit plan, local render checks, short-form repurposing, style presets, and code-rendered motion. Use for interviews, talks, demos, screen recordings, and long videos that need shorter cuts."
---

# Editing Existing Footage

Generated clips start with a brief. Existing footage starts with evidence:
what was said, where the useful moments sit, and what you have the right to
use. Edit from that record, not from memory of watching the file once.

## The workflow

1. **Confirm the source and consent.** Record where the footage came from
   and the basis for using it: owned, licensed, permission, or public
   domain. Clear consent from the people in it, and where the footage may
   be sent for processing. Keep the untouched source separate from every
   render.
2. **Review tools before trusting them.** Pin the version, read the entry
   points, and map file, network, and credential access before installing
   a skill or running its scripts (`references/tool-and-skill-safety.md`).
   A cloud recognizer uploads the footage, so that data flow needs
   approval before transcription, not after.
3. **Transcribe with timestamps.** Speech becomes searchable text with a
   start and end time for each line. Mark uncertain words instead of
   quietly guessing them (`references/transcript-first.md`).
4. **Write the edit plan.** Pick segments by timestamp, give each one a
   job, and state the output shape before rendering. Validate the plan
   with `scripts/validate_edit_plan.py`
   (`references/edit-plan-and-verification.md`).
5. **Render locally and inspect the result.** Probe the output, check its
   duration, picture size, frame rate, captions, and loudness, then watch
   the joins. A command that exits cleanly has not proved the edit works.
6. **Repurpose with intent.** A short cut needs its own hook, context, and
   ending. It is not a random slice of the long version
   (`references/short-form-repurposing.md`).
7. **Apply style as data.** Caption treatment, lower thirds, charts, and
   other motion graphics belong in named presets with fixed values, not in
   a fresh prompt for every clip
   (`references/style-presets-and-code-motion.md`).

## Rules that don't bend

- **Rights before download or reuse.** If the basis for using a source is
  unclear, stop and clear it. Convenience is not permission, and a
  downloader is not a way around access controls.
- **The transcript is the map, not the territory.** Timestamps get you to
  the moment. Your eyes and ears decide whether the cut works.
- **No silent segment.** Every kept segment earns its place: hook, claim,
  proof, turn, or payoff. "It sounded interesting" is not a job.
- **Keep the plan.** Source name, timestamps, captions, style preset, and
  render settings stay with the project so the cut can be rebuilt.
- **Check the file you made.** Duration, dimensions, audio, captions, and
  the first and last seconds get verified on the rendered output.
