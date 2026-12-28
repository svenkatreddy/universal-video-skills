# Intake and Routing

The router is only as good as its intake. Five answers, written down,
decide the route, the gates that matter most, and where the money goes.
This file covers how to run that intake and how to pick a route when a
job does not fit one row of the table cleanly.

## Running the intake

Ask all five questions in one pass. Do not drip them across the job, and
do not start generating while answers are still "probably".

| Question | Good answer | Bad answer |
|---|---|---|
| What exists? | "A script, 12 lines, no footage" | "Some ideas" |
| Target? | "9:16, 30 seconds, one platform" | "For social" |
| Backend? | "Veo on the web" or "footage only" | "Whatever is best" |
| Budget? | "40 clips max, cheap tier for drafts" | "Keep it reasonable" |
| Rights? | "Footage owned, music licensed, speaker consented" | "Found it online" |

Two answers deserve pressure:

- **Length and clip count must agree.** A 60-second video at 8 seconds a
  clip is eight shots, not fifteen. If the script needs fifteen beats,
  either the length grows or beats merge. Decide at intake, not after
  generation. `../../story-and-shots/SKILL.md` owns the math.
- **Budget is a clip count, not a mood.** Convert credits or dollars into
  "how many generations, including retries". A plan that needs 10 clips
  with no retry budget is a plan for 10 perfect first tries. Budget
  retries at roughly one extra attempt per clip and cut scope if the
  number does not fit.

Record the intake as a file the job keeps. The shape in
`../../../examples/production-intake.json` is enough: starting point,
target, backend, budget, rights, route chosen, gates that apply. When a
later step asks "what did we agree", the file answers.

## Picking a route

The table in `../SKILL.md` covers the common starts. Jobs that mix
starts get sequenced, not forced into one row:

- **Script plus existing footage** (a talk that needs generated cutaways):
  run `../../editing-existing-footage/SKILL.md` for the spine of the cut
  and treat generated shots as inserts. Each insert still goes through
  brief, adapter, and QA like any other clip.
- **Clips generated, some failing**: the route is QA first, and the
  verdicts split the work. Passing clips go to assembly. Failing clips
  go to whoever owns the defect: brief failures back to
  `../../video-prompt-craft/SKILL.md` with one variable changed,
  identity drift to `../../character-consistency/SKILL.md`, model
  limits to `../../model-adapters/SKILL.md` for a simpler shot or a
  different backend, and audio or dialogue defects (bad lines, wrong
  voice, broken lip-sync, a mix problem) to
  `../../dialogue-and-audio/SKILL.md`. A clip none of those can save
  gets cut, and the shot list absorbs the loss.
- **Footage plus a short-form version**: one intake, two targets. The
  long cut and the vertical cut each get their own plan gate. A short is
  its own edit with its own hook, not a crop of the long one.
- **Backend undecided**: write briefs model-neutrally with
  `../../video-prompt-craft/SKILL.md`, then let
  `../../model-adapters/SKILL.md` price the options: clip length limits,
  aspect support, and cost per attempt decide more honestly than habit.

## When to leave the router

Three signs the job no longer needs routing:

1. The remaining work sits inside one skill. Open it and stay there.
2. The same gate fails twice for the same reason. That is a craft
   problem in the owning skill, or a plan problem. It is not a routing
   problem, and re-routing will not fix it.
3. The job shrinks to one clip. Drop to the fast track in `../SKILL.md`
   and stop carrying the full gate paperwork.

The router earns its keep at the start of a job and at gate failures.
Everywhere else it should be invisible.
