# Production Graph and Takes

A multi-shot job is a graph, not a folder of clips. Shots depend on
references, references depend on a script, audio depends on locked
voices, and the editor depends on everything. Writing that graph down,
even as one JSON file, is what lets an agent plan, price, and audit a
job before spending anything. This file is the graph discipline the
router holds across skills. The craft inside each node still belongs to
the owning skill.

## Nodes and ports

Use a small node vocabulary and do not invent new types mid-project:

| Node type | Holds | Owned by |
|---|---|---|
| `text` | Brief, notes, a single prompt draft | `video-production` |
| `script` | Beats, lines, episode structure | `story-and-shots` |
| `director` | A planning step that breaks work into child nodes | `video-production` |
| `image` | Keyframe, reference sheet, panel, product still | `character-consistency`, `video-prompt-craft` |
| `video` | One generated or imported shot | `model-adapters` |
| `audio` | Voice line, music bed, effect hit | `dialogue-and-audio` |
| `editor` | Ordered clips, tracks, subtitles, export settings | `assembly-and-delivery` |
| `stage3d` | A blocking set or camera plan, if you previz in 3D | `cinematic-direction` |

Edges carry a port name, because what flows matters: `first_frame`,
`end_frame`, `reference`, `voiceover`, `music`, `effect`, `clip`,
`script`, `prompt`. A video node wired with two references is a different job from one wired
with a first and an end frame, and the graph should say which. The
preflight audit in `../../video-qa/references/preflight-audit.md` checks
these contracts before any spend.

## Stale means stale

When an input changes, everything downstream of it is stale until it is
re-run or explicitly accepted as is. A new character sheet makes old
keyframes stale. A re-timed voice line makes the editor node stale.
Mark stale nodes in the graph file. Never let a stale clip slip into
assembly because it looked fine last week; either re-run it, or record
who accepted it and why.

## Execution scope and confirmation

Paid generation is where agents waste money, so the rules are strict:

1. **Scope is explicit.** A run names the exact node IDs it will execute,
   or it says all, in so many words. An empty scope, a duplicate ID, or
   a scope inferred from what happens to be selected is rejected.
   Writing the all scope as `{"node_ids": [], "all": true}` is fine,
   because the empty list names nothing extra. Naming nodes and setting
   `all: true` together is ambiguous and rejected, and an empty
   `node_ids` without `all: true` names nothing and is rejected too.
2. **Estimate before running.** Every run prints, per node, the model,
   the settings that affect price, and the estimated cost, plus a total.
   A human confirms before the first paid node runs. Plan-only work
   (breakdowns, audits, prompt rewrites) needs no confirmation because
   it spends nothing.
3. **Pin the provider.** If a run was priced on one provider, it runs on
   that provider. A silent switch to a pricier route is a budget breach,
   even if the output looks the same.
4. **Unknown outcome means stop and check.** If a job times out or the
   connection drops, check the job and node state before regenerating.
   Regenerating blind is how one shot gets paid for three times.
5. **Declare the boundary.** Every skill or recipe states its class up
   front: plan-only, confirm before changing the graph, or confirm
   before paid generation. Nobody should discover the class from a bill.

## Takes and A/B branches

A node keeps its take history. A re-run appends a take; it never
overwrites the previous one. Each take records `model`, `provider`,
`settings`, `input_fingerprint` (a hash of prompt plus reference
files), `lockfile_revision`, `estimated_cost`, `actual_cost`, and
the QA `verdict`: ship, fix, or cut. `lockfile_revision` names the
workflow lockfile revision that produced the take, or is null for a
hosted take with no lockfile; null is a statement, a missing field
is a hole. Two values that look empty are statements too. A
`settings` of `{}` means the provider defaults were used and
nothing was overridden. An `actual_cost` of null means the charge
is not reconciled yet, which covers a take still in flight and one
that failed before any charge landed; it becomes a number once the
bill is known, and it is never a made-up zero. `estimated_cost` is
always a number, since the estimate exists before the run starts.
A node that has not run yet may also carry its own `estimated_cost`,
the figure the run was priced on. That field is optional, but the
validator checks it is a number when it is present, so a stray
label cannot sit where budget math expects a price.

Full take provenance arrived with graph version 2, so the validator
rejects a version 2 take missing any of these fields, because a
take without provenance cannot be audited or safely re-run. Version
1 graphs were written before some of these fields existed, so a
version 1 take may leave any of them out and still validate; there,
missing means not recorded. A field that is present in a version 1
take still has to be well-formed, so an old graph cannot carry a
broken model name or a negative cost just because it is old. When
you next edit a version 1 graph, fill the fields in where you can
and bump the graph to version 2.
One take is marked active; switching the active take is how you roll
back.

For a pivotal shot, branch on purpose: two video nodes wired from the
same keyframe, different models or settings, compared side by side.
The loser stays in history as evidence, excluded from the cut's
duration and cut cost. It still counts in total production spend
against the budget ceiling, because it was still paid generation.
A/B everything and the budget doubles; A/B the shots the audience
will remember.

## Revisions and concurrent editors

If a human and one or more agents edit the same graph, every write
carries the revision it was based on. If the graph moved since, the
write is rejected and the editor re-reads before retrying. Silent
last-writer-wins is how a locked character sheet quietly un-locks.

## Project folder and archive

Keep the project a plain folder a human can inspect:

```text
project/
  project.json        intake, graph revision, budget ceiling
  graph.json          nodes, edges, takes, stale marks
  assets/             characters, images, videos, audio, scripts
  exports/            verified masters and subtitle files
```

Archive it as one zip for handoff. Two modes, chosen on purpose:
share mode carries the graph, assets, and exports, and leaves agent
conversations, session logs, and local paths behind; backup mode
carries everything. Default to share. Check for missing assets before
zipping, not after someone else unzips it.

## Templates and remix

A finished graph can become a template: keep the structure, strip the
project-specific assets, and record what a remix must swap (cast,
style, voices, language, product). Instantiating a template creates a
new project; it never edits the template. Before reusing anyone else's
template, check its license and credit terms, and check the rights on
every asset baked into it. A template with unclear provenance is a
liability with good pacing.

`../../../examples/production-graph.json` shows the shape, and
`../scripts/validate_production_graph.py` checks it: unique IDs,
known node types and ports, complete take records, edges that land
on real nodes, no cycles, an explicit run scope, and an active take
that exists.

## Workflow lockfiles

A node-graph workflow file alone does not reproduce a shot. The same
graph on a newer engine, a swapped model file, or a different seed
renders a different take, and nobody can say which change did it.
The unit of reproducibility is the workflow plus a lockfile:

- the workflow file itself, in the format the engine executes, with
  its hash
- engine version, language runtime, and every extension or custom
  node pack with its version or commit
- every model file by name and hash, with its code and weights
  licenses named exactly (the SPDX identifier where one exists,
  not a summary like permissive) and the date you checked them
- the fixed seed and the sampler settings that affect the result
- input files by role and hash, including consent records for
  cloned voices, so replacing a file in place cannot hide
- a revision identifier for the lockfile itself, such as
  `2026-12-20-r1`

Keep the lockfile beside the graph. Every take it produces records
that revision identifier in `lockfile_revision`. Changing any pinned
item creates a new revision and marks downstream takes stale, same
as changing a character sheet. That trace is the point: when a pin
changes, you can name exactly which takes the old pins produced. `../../../examples/workflow-lockfile.json` shows
the shape.
