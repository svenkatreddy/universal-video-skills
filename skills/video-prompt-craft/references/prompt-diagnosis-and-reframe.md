# Prompt Diagnosis and Aspect Reframe

When a prompt fails, diagnose before rewriting. A rewrite that does
not name the failure usually keeps it. Diagnosis is plan-only work:
it spends nothing, it returns root causes and a side-by-side rewrite,
and it changes project files only when asked.

## Five failure modes

1. **Conflicting camera moves.** "Orbit left while dollying in and
   panning right" gives the model three trajectories and it picks
   none cleanly. Distill to one primary move per shot; secondary
   motion belongs to the subject or the environment.
2. **Unanchored subject.** A character described from memory drifts.
   Rebind the prompt to the entity lock: invariants verbatim plus
   reference images wired in. Adjectives are not identity.
3. **Still-image quality spam.** Words like masterpiece, ultra
   detailed, and 8k describe a photograph, not a moving shot.
   Replace them with motion, physics, and camera velocity: what
   moves, how fast, what it pushes against.
4. **Abstract emotion.** "She feels betrayed" is unfilmable. Replace
   inner states with observable cues: posture, a hand stopping
   mid-reach, wardrobe physics, an eyeline that drops and returns.
5. **Aspect framing collision.** The composition was designed for a
   different rectangle. Reframe deliberately, below, instead of
   cropping and hoping.

Report at most four root causes, ordered by damage. A list of
fourteen nitpicks teaches nothing and delays the fix.

## Preserve the locks

A rewrite must never delete what the user locked: exact dialogue,
brand copy, chosen model, entity invariants, legal claims. Diff the
rewrite against the original and call out every lock touched. If a
lock itself causes the failure, say so and let the owner decide;
do not quietly edit it away.

## Aspect reframe rules

- **16:9 to 9:16.** Two-shots become over-shoulder or staggered
  depth. Eyes sit in the upper third. The bottom fifth stays clear
  for subtitles and interface chrome. Re-specify who is in front;
  the wide shot's left-right blocking does not survive the crop.
- **9:16 to 16:9.** Expand the environment instead of stretching
  the subject. Add leading lines, background layers, and a reason
  for the width. Re-specify left and right blocking explicitly.
- **Either to 1:1.** Center the hero with breathing room on all
  sides, keep text and faces out of the outer tenth, and check the
  crop against platform safe zones.
- **Any reframe** re-checks subtitle space, title placement, and
  where the eye lands first. A reframe is a new composition that
  reuses material, not a smaller copy of the old one.

## Asset tokens and preset snippets

Reference assets by token in prompts and plans, for example
`@mara-01`, `@market-wide`, `@bottle-hero`, resolved against the
asset registry before generation. Tokens make missing references
findable by search instead of by failed jobs, and they survive
renames better than pasted file paths.

Style presets work as named snippets: a preset appends a delimited
block of prompt text (palette, lens, grain, rhythm) and removing the
preset removes exactly that block. Bookkeeping matters. A prompt
that accretes three half-remembered style blocks from three
experiments is a prompt nobody can debug. One active style preset
per shot, named in the shot record, removable in one step.

## The diagnosis deliverable

```text
Shot 07 prompt diagnosis
Root causes: two camera moves fight; subject unanchored;
  quality spam where motion should be
Locks preserved: dialogue line, mara-01 invariants, model choice
Rewrite: [before and after, side by side]
Expected change: single orbit, face holds, apron and key visible
```

If the rewrite cannot state its expected change in one line, it is
a new guess, not a diagnosis.
