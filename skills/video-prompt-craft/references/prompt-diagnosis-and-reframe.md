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
   Rebind the prompt to the entity lock, in the form the mode takes:
   text-to-video pastes the frozen description and invariants
   verbatim; image-to-video attaches the reference image and
   describes only the motion, naming the invariants in Preserve as
   what must hold while things move. Subtract the obvious, not the
   ambiguous: identity details the image barely shows, or hides
   behind something else, go in Preserve too, so the model is told
   what to hold. Restating static appearance next to its own
   reference image invites the model to reinvent it
   (`i2v-prompting.md`). Adjectives are not identity.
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

## Asset IDs and preset snippets

Plans and briefs cite assets by their plain registry ID, for example
`mara-01`, `market-wide`, `bottle-hero`. The ID is bookkeeping for
humans and tools; it is not prompt text, and no generator resolves
it for you. Before generation, resolve each ID yourself against the
registry: paste the frozen description where text carries identity,
attach the registered reference image where the mode accepts one.
Sending an unresolved ID, or an `@`-style token no adapter sheet
documents for that backend, sends the model a name with nothing
behind it and quietly drops the lock. Cited IDs still make missing
references findable by search instead of by failed jobs.

Style presets work as named snippets: a preset appends a delimited
block of prompt text (palette, lens, grain, rhythm) and removing the
preset removes exactly that block. Bookkeeping matters. A prompt
that accretes three half-remembered style blocks from three
experiments is a prompt nobody can debug. The preset is the project's
one style lens, chosen once for the whole project and recorded by
name in every shot record, removable in one step. Shots do not each
pick their own; a different preset per shot is a different look per
shot. Changing the preset mid-project is a project decision, and
shots already made under the old one get re-checked against it.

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
