# Preflight Audit: Check the Graph Before Spending

Per-clip QA judges output. Preflight judges the plan, while fixing
it is still free. Run it after the graph is wired and before the
first paid node, and again after any lock, model, or script change.
The audit is read-only: it reports findings grouped by severity and
proposes exact fixes. Repairs happen after a human reads the report,
and generation never runs as part of an audit.

## The five checks

1. **Reference integrity.** Every recurring or explicitly locked
   entity exists in the registry, has its reference assets on disk,
   and is wired into the nodes that mention it, in the form each
   node's mode accepts. Modes that require references, such as
   image-to-video and reference-to-video, must have them present. A
   one-off subject in a pure text-to-video shot needs no registry
   entry and no reference asset, as long as nothing later depends on
   it looking the same again. A recurring character described but
   not locked is a drift guarantee.
2. **Edge contracts.** Each generation mode has required inputs:
   first-last-frame needs two images on the right ports; lip-sync
   needs video and clean audio upstream; reference-to-video needs a
   model that accepts references; extend needs a clip the model can
   extend. A missing input found here costs nothing. Found by the
   provider, it costs a failed job and a confusing error.
3. **Format parity.** Everything feeding one editor node agrees on
   aspect ratio, resolution, frame rate, pixel format, codec, and
   audio layout (streams, channels, sample rate), or the conversion
   is planned and priced. Check planned generation settings before
   spend and probe imported files for the same list. Assembly
   rejects mismatches in any of these, and a mixed format discovered
   there becomes a crop, a resample, or a re-render nobody chose.
4. **Duration accounting.** Shot durations in the cut sum to the
   target. A/B siblings and alternate takes are excluded from the
   sum but listed, so the audit shows both the cut length and the
   material generated. Dialogue fits its shots at speaking pace.
5. **Media health.** Imported and generated files probe clean:
   duration non-zero, expected codecs, audio present where the plan
   assumes it, no truncated downloads. Verify files, not intentions.

## Mode contract table

Keep one table per project, filled from the capability matrix in
`model-adapters`:

| Mode | Required inputs | Common failure |
|---|---|---|
| text-to-video | prompt, duration, aspect | identity drift with no references |
| image-to-video | one first frame, motion prompt | still-image prompt reused, nothing moves |
| first-last-frame | two frames, same aspect | end frame from a different scene geometry |
| reference-to-video | reference images, identity text | model without reference support chosen |
| extend | source clip, continuation prompt | style and light shift at the seam |
| lip-sync | video, dry dialogue audio | music bleed in the audio stem |
| upscale | finished clip or still | upscaling before the take is chosen |

## Node states

Every node sits in exactly one state, and the audit reports counts:

- **Missing:** inputs or references absent. Blocking.
- **Ready:** wired and priced, not yet run.
- **In flight:** a job is running. Do not edit its inputs.
- **Stale:** an input changed after the last run. Re-run or accept
  in writing.
- **Verified:** output exists, probed, and passed its QA verdict.

A graph with missing or stale nodes wired into the editor is not
ready to assemble, whatever the calendar says.

## Doctor checks

Before a session, verify the boring things once: ffmpeg and ffprobe
present and recent, disk space for takes, provider credentials valid
without printing them, model availability on the chosen channel, and
the project folder writable. A two-minute doctor pass prevents the
classic failure where twelve shots generate and the thirteenth
discovers the disk is full.

## Report shape

```text
Preflight: episode 3 graph, revision 14
Blocking: shot 07 lip-sync node has no audio input wired
Blocking: mara-01 turnaround missing from assets/characters
Warning: shot 11 is 9:16, editor is 16:9, reframe not priced
Warning: total cut 58s against 60s target, delta 2s
States: 4 missing, 19 ready, 0 in flight, 3 stale, 12 verified
Estimate to run ready nodes: within ceiling, see ledger
```

Severity means something: blocking stops spend, warning needs a
decision, and everything else is noise that should not be in the
report. An audit that cries wolf gets skipped, and a skipped audit
is worse than none because it looks like diligence.
