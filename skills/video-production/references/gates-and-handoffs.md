# Gates and Handoffs

A handoff is a file plus a verdict. If the next step cannot tell what it
received and whether it passed, the handoff did not happen, whatever the
chat history says. This file lists what passes between steps and where
work goes when a gate fails.

## Handoff artifacts

| From | To | Artifact that passes |
|---|---|---|
| Intake | Every later step | Intake record: starting point, target, backend, budget, rights, route |
| `../../story-and-shots/SKILL.md` | Prompt and consistency work | Beat list and shot list: one row per shot, duration, story job, join notes |
| `../../character-consistency/SKILL.md` | Prompt writing | Asset registry entries with frozen descriptions and reference images |
| `../../video-prompt-craft/SKILL.md` | Adapter or backend | One shot-brief per shot, timed beats, preserve and avoid blocks |
| `../../model-adapters/SKILL.md` | Generation | Per-model prompt text plus the settings used: duration, aspect, tier |
| Generation | `../../video-qa/SKILL.md` | Generated clip files named by shot ID, with the brief each clip answers to. Raw source footage skips this row only while it is source material, not a shipped clip |
| `../../editing-existing-footage/SKILL.md` | Assembly | Validated edit plan plus the rendered cut and its written verdict, verification notes included. The edited render gets a verdict before it ships, same as a generated clip |
| `../../video-qa/SKILL.md` | Assembly | Written verdict per clip: ship, fix with one variable named, or cut |
| `../../dialogue-and-audio/SKILL.md` | Assembly | Voice tracks, subtitle file timed to the cut, mix notes with loudness target |
| `../../assembly-and-delivery/SKILL.md` | Delivery | Verified master file: probed duration, dimensions, frame rate, audio |
| Delivery | Whoever asked | Per-platform exports, subtitle files, and a plain list of known limits |

Two naming habits make handoffs survive contact with a real project:

- **Shot IDs everywhere.** The shot list row, the brief file, the
  generated clip, and the QA verdict all carry the same ID. "The market
  clip" is not an ID once there are three market clips.
- **Verdicts travel with files.** A folder of clips with no verdicts is
  unreviewed work, however good it looks in a thumbnail grid.

## Failure routing

When a gate fails, send the work to the step that owns the defect. Do not
patch downstream.

| Failure | Goes back to | Why |
|---|---|---|
| Beats do not add up to the target length | `../../story-and-shots/SKILL.md` | Length is a plan property, not an editing fix |
| Face or product drifts between clips | `../../character-consistency/SKILL.md` | The registry or reference sheet is weak; prompts cannot out-argue it |
| Clip ignores its brief | `../../video-prompt-craft/SKILL.md` | One slot changes, then regenerate; see the QA verdict for which |
| Model cannot do what the brief asks | `../../model-adapters/SKILL.md` | Check the constraint sheet, simplify the shot, or change backend |
| Rights or consent unclear | Intake | Stop. No downstream step can clear this |
| Budget spent, clips still failing | Intake, then plan | Cut shots or lengthen the budget. Quietly overspending is not a route |
| Joins jump or audio drops at cuts | `../../assembly-and-delivery/SKILL.md` | Concat and transition settings, verified on the rendered file |
| Subtitles drift from speech | `../../dialogue-and-audio/SKILL.md` | Retiming belongs with the subtitle file, not the export |
| Export rejected or looks soft | `../../assembly-and-delivery/SKILL.md` | Spec mismatch: dimensions, codec, or bitrate, checked against the platform table |

## Gate discipline

- **Two failures, then replan.** A clip or cut that fails the same gate
  twice with different fixes is telling you the plan is wrong. Simplify
  the shot, shorten it, switch approach, or cut it.
- **Gates check artifacts, not effort.** "We generated all day" is not a
  per-clip verdict. The file and the written decision are the gate.
- **Skipping a gate is a decision, so write it down.** Fast-track jobs
  skip plan and consistency on purpose. The intake record says so, which
  keeps a deliberate shortcut from looking like an oversight later.
