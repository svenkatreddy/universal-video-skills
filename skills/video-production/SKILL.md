---
name: video-production
description: "All-in-one entry point for making a video with this pack: one intake, a route to the skill that owns each step, and five gates from brief to delivery. Use when starting a video job and you are not sure which skill to open first, or when a job spans planning, generation, editing, and export."
---

# Video Production

This is the front door. It does not teach prompt grammar, camera work, or
QA. The other ten skills do that, each in its own file. This skill asks
the intake questions once, sends each step to the skill that owns it, and
holds the five gates that decide when work moves forward and when it goes
back.

If you already know the step you are on, skip this file and open that
skill directly. Coming here first is for jobs, not for single questions.

One plain limit before anything else: this pack does not generate video.
It teaches an agent to direct video. Generation happens in whatever model
or footage source the job uses, and no route below promises a model can
do something it cannot do.

## Intake: ask once, then stop asking

Five questions, answered before any spend:

1. **What exists already?** Nothing, a script, footage, or finished
   clips.
2. **What is the target?** Platform, aspect ratio, and length. A 9:16
   30-second cut and a 16:9 5-minute cut are different productions.
3. **What is the backend?** Which generator, or existing footage only.
   The answer picks the route, not the craft.
4. **What is the budget?** A credit or cost ceiling when generation is
   involved, stated as a number, not a feeling.
5. **What are the rights?** For existing footage, music, and likeness:
   owned, licensed, permission, or public domain. For footage, also
   record consent from the people in it and where it may be sent for
   processing, such as a cloud transcriber, before anything is
   uploaded. Unclear means stop.

Write the answers down where the job can see them. A worked intake is in
`../../examples/production-intake.json`, and the full walkthrough in
`../../examples/video-production-walkthrough.md`. Detail on running the
intake and picking a route: `references/intake-and-routing.md`.

## Routing: start where the job starts

| Starting point | Route |
|---|---|
| Idea or brief | `../story-and-shots/SKILL.md` for beats and shot list, then `../character-consistency/SKILL.md` to lock anything that repeats, then `../video-prompt-craft/SKILL.md` with `../cinematic-direction/SKILL.md` for each shot |
| Script ready | `../story-and-shots/SKILL.md` to turn lines into a shot list, `../dialogue-and-audio/SKILL.md` for the voice plan and subtitle timing |
| Existing footage | `../editing-existing-footage/SKILL.md`, transcript first, edit plan before any render |
| Clips already generated | `../video-qa/SKILL.md` for a verdict per clip, then `../assembly-and-delivery/SKILL.md` to stitch and export |
| Veo through Flow on the web | `../muse-google-veo-web/SKILL.md` as the backend step, inside the same gates |
| Muse Video 2 | `../muse-video-2/SKILL.md` as the backend step: multi-shot clips, references, extension, edits, per-second cost |
| Any other generator | `../video-prompt-craft/SKILL.md` for the shot brief if one does not exist yet, then `../model-adapters/SKILL.md` to translate each finished brief for that model before generating |

Every route ends the same way: assembly, then delivery. Routes differ in
where they start, not in whether the gates apply.

## The five gates

The gates belong to this skill. The craft inside each gate belongs to the
routed skill. A gate is a written artifact plus a decision, never a vibe.

1. **Plan gate.** Beats and a shot list exist and are approved before any
   generation spend. Owner: `../story-and-shots/SKILL.md`. For existing
   footage, the approved edit plan is the plan.
2. **Rights and budget gate.** Rights basis recorded, consent cleared,
   budget ceiling stated, before ingest or generation. Owners:
   `../editing-existing-footage/SKILL.md` for footage and consent,
   `../model-adapters/SKILL.md` or
   `../muse-google-veo-web/SKILL.md` or `../muse-video-2/SKILL.md`
   for generation cost.
3. **Per-clip gate.** Every clip that ships has a written verdict
   with frame evidence before it touches the timeline. Owner:
   `../video-qa/SKILL.md`. Ship, fix one variable, or cut. No fourth
   option. Every such clip also gets watched end to end at full
   speed, with sound, before it can ship, whatever backend made it;
   frame samples alone do not clear it. Raw source footage needs no
   verdict while it is only source material. The edited render made
   from it does, before that render ships.
4. **Assembly gate.** The stitched render is verified as a file:
   duration, dimensions, frame rate, audio streams, joins watched. Owner:
   `../assembly-and-delivery/SKILL.md`. A command that exits cleanly has
   not proved the edit works.
5. **Delivery gate.** Exports match each platform spec, subtitles are
   checked against the final cut, and anything the model could not do is
   stated plainly to whoever asked for the video. Owners:
   `../assembly-and-delivery/SKILL.md` and
   `../dialogue-and-audio/SKILL.md`.

What passes between steps, and where work goes back when a gate fails:
`references/gates-and-handoffs.md`. For multi-shot jobs, keep the work as a
production graph with typed nodes, explicit run scope, and take history:
`references/production-graph-and-takes.md`, validated by
`scripts/validate_production_graph.py`.

## Fast track

Single clip, no recurring character, no dialogue: skip story and
consistency. Go straight to `../video-prompt-craft/SKILL.md`, translate
with `../model-adapters/SKILL.md`, check the result with
`../video-qa/SKILL.md`, export with
`../assembly-and-delivery/SKILL.md`. All five gates still apply in
miniature: the finished one-shot brief is the plan, rights and
cost are known, look at the frames, verify the exported file itself (probe it, and
watch any joins), then export to spec. Simple
jobs do not need production ceremony. They still need someone to look at
the clip before it ships.

## Context budget: load less, on purpose

Every reference loaded costs context and attention. Load by job size:

| Job | Load | Skip |
|---|---|---|
| Fast track single clip | This file, `../video-prompt-craft/SKILL.md`, one adapter sheet, `../video-qa/SKILL.md` | Story, consistency, serial, localization references |
| Full production | This file plus each routed SKILL.md as its step starts, one reference at a time | References for steps not yet reached, other models' adapter sheets |
| Serial episode | This file, `references/production-profiles.md`, the asset registry, and each skill the profile names as its step starts: story, consistency, prompt craft, cinematic direction, dialogue and audio, the chosen adapter, QA, assembly | Editing-existing-footage references, unused adapter sheets, references for steps not yet reached |
| Existing footage | This file, `../editing-existing-footage/SKILL.md`, its transcript reference, `../assembly-and-delivery/SKILL.md` | Prompt craft and adapter sheets unless new clips are needed |

Rules: never load two adapter sheets for the same shot; never load a
reference "just in case"; when a step ends, its references are done.
Ready-made shapes for common jobs, with intake defaults, clip math,
and budgets: `references/production-profiles.md`.

## Rules that don't bend

- **Route, don't duplicate.** If a step needs craft, open the owning
  skill. Copying its rules here makes two copies that drift apart.
- **No backend lock-in.** Veo on the web is one route among many. The
  intake picks the backend per job; the gates stay the same.
- **No generation without a plan and a budget.** Credits spent before
  the shot list exists are credits spent twice. On the fast track, the
  finished one-shot brief is that plan; it is smaller, not skipped.
- **A failed gate sends work back, not forward.** Fix at the step that
  owns the defect. Assembly cannot rescue a clip that failed QA, and
  delivery cannot rescue a render nobody verified.
- **State the limits at delivery.** If text came out unreadable or lip
  sync is approximate, say so. A quiet ship is how small defects become
  the client's problem.
