---
name: video-qa
description: "Review AI-generated clips like a QC department: per-shot checklists, frame evidence, continuity across joins, and honest verdicts. Use when deciding whether a clip ships, gets fixed, or gets cut."
---

# Video QA

Every AI clip gets reviewed before it ships. Not watched, but reviewed: against
its brief, frame by frame where it matters, with a written verdict. The
review is short, but it's written down, because "looked fine" is how bad
shots survive into the final cut.

## The workflow

1. **Check against the brief.** The shot-brief is the spec
   (`references/qa-checklist.md`). The clip either does its story job or it
   doesn't. Everything else is secondary. Name failures from the taxonomy
   (`references/failure-taxonomy.md`) so each defect maps to its fix.
2. **Pull frame evidence.** Contact sheets at clip boundaries and key beats
   (`references/frame-evidence.md`, `scripts/contact_sheet.py`). For volume,
   run the embedding triage first (`references/automated-identity-qa.md`,
   `scripts/identity_score.py`). Humans review the failures plus a sample
   of passes for a closer identity check. Eyes miss drift that
   stills catch.
3. **Check the joins.** Continuity across every cut
   (`references/continuity.md`): geography, light, wardrobe, screen
   direction.
4. **Write the verdict.** Ship, fix (with the one variable to change), or
   cut. No fourth option, no "maybe it'll work in the edit."

Before generation, audit the plan itself: references, edge contracts,
aspect parity, duration accounting, media health.
`references/preflight-audit.md`.

## Cheapest check first

Run QA in cost order. A hard failure at step 1 or 2 stops the clip
there; do not spend a full review on a clip a cheap check already
killed. Embedding triage is the exception: its score measures
similarity, not story, motion, or audio, so a triage failure goes to
a human before anything is cut.

1. File facts: duration, dimensions, frame rate, audio streams. Free.
2. Contact sheet across the full duration, tails included. Seconds.
3. Embedding triage against the reference, where volume justifies it.
4. Human review: every triage failure, plus a sample of triage
   passes for a closer identity check. The sample is for that check
   only. Every clip that passed 1 to 3, and every triage failure a
   human clears, still gets a full-speed watch with sound before it
   can ship. The written verdict comes from this step, never from
   the score alone.

A beat-local failure goes back alone: regenerate only that beat, not
the batch around it. A fix that touches a shared input, such as a
reference image, an entity lock, or timing other shots depend on,
makes the neighboring and downstream nodes that used it stale.
Re-review those and regenerate the ones the change actually breaks.
For the ones it does not break, explicitly accept them unchanged, in
writing; that acceptance is what clears the stale state. Until a
stale node is re-run or accepted that way, it stays stale, not
passed. Say which happened, node by node, in the verdict. Cache
verdicts and prompts in the production graph so a passed clip is
never re-reviewed or re-rolled by accident, and a stale one is
never mistaken for passed.

## Rules that don't bend

- **The brief is the spec.** "It's a nice clip" is not a pass. Does it do
  what the shot list row says? That's the only question.
- **Check the tails.** AI clips degrade toward their ends. The last two
  seconds get the hardest look, not the first two.
- **One variable per fix.** A failed clip goes back with exactly one slot
  changed. Two failures with two different changes teach you nothing.
- **Two strikes, then replan.** If a clip fails twice, the problem is the
  shot, not the prompt: simplify it, shorten it, switch to image-to-video,
  or cut it.
- **Write it down.** Clip ID, verdict, what was wrong, what changed. This log
  becomes your project's failure-mode list. The most valuable document you
  own by the end.
