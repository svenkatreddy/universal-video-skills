# Example: One Brief, Three Models (model-adapters)

The same shot-brief translated for three backends. The brief is the
source of truth; each translation bends it to that model's habits without
changing the shot. Adapter sheets carry the dated detail. This example
shows the shape of the translation work, so verify current limits in the
sheets before planning around any number here.

## The neutral brief

8s, 16:9. A paper boat (white, folded notebook page, blue ink lines)
floats down a rain gutter toward a storm drain, a child's red boot
stepping beside it, never on it.

Camera: tracking at water level, keeping pace, 35mm, shallow depth of
field.

Beats:
- 0-3s: boat rounds a leaf dam, spins once
- 3-6s: boot lands beside it, splash rocks the boat
- 6-8s: boat straightens, sails toward the drain's dark mouth

Audio: rain, gutter water, one boot splash. No dialogue.

Style: photoreal, overcast rain light, wet pavement reflections, muted
grey and red palette, quiet melancholy mood.

Preserve: one boat, one boot, boat stays upright and dry on top.
Avoid: readable writing on the paper, extra feet, boat sinking, cartoon
style.

## Translation notes per model

**Veo (via Flow on the web).** Five-part formula: cinematography first,
then subject, action, context, style. The locked subject description and
the Preserve and Avoid blocks carry over verbatim, not paraphrased. A
positive hint can sit alongside the Avoid block ("paper surface blank,
ink lines only"), but it does not replace it. Native audio off; rain and
splash go in during post. One clip gets one clear action in Flow, so this
brief becomes three 8-second clips, one per beat, trimmed to 3, 3, and 2
seconds in the edit rather than asked of a single clip.

**Kling.** Leads with subject and motion, camera move stated as its own
short clause. Negative prompt field used for the avoid block instead of
burying it in the main text. The spin at 0-3s is the risky beat; if it
fails, simplify to a wobble rather than fighting the model.

**Runway.** Shorter prompt, motion described in plain verbs, camera
control set in the interface rather than the text where the tool allows.
The boot splash is a physics ask; expect retries, or split the shot:
boat alone, then boot landing as its own clip, cut on the splash.

## What stayed identical

- Subject, counts, and preserve block: one boat, one boot, upright.
- The style line and the story job of the shot. The timed beats stay the
  same on screen, even where a model needs them as separate clips.
- The avoid list, moved between fields but never dropped or paraphrased
  away.

## What changed

- Sentence order and where the camera instruction lives.
- Clip count: one clip where the model can hold the beats, separate
  clips trimmed in the edit where it cannot.
- How negatives are expressed: field, clause, or an added positive hint.
- Audio handling: generated, muted, or built in post.
- Retry expectations: each model has a different beat it will struggle
  with, and the budget should know which.

That split is the whole adapter idea. Craft once, translate per model,
and keep the dated quirks in the adapter sheets where they can be updated
without rewriting every brief you own.
