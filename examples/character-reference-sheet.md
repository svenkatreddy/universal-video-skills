# Example: Character Reference Sheet (character-consistency)

A reference sheet for one recurring character, plus the verbatim
description block that goes into every brief. The registry entry lives in
`asset-registry.json` as `mara-01`; this sheet is the human-readable
partner to that entry.

## The sheet

Character: Mara, 34. Night market courier, hunts for people who owe her
answers.

Reference images to generate or select first, before any clip:

- Front: head and shoulders, neutral expression, plain background, even
  light. This is the identity anchor.
- Profile: same setup, head turned fully left. Catches jaw and hairline
  drift that front views hide.
- Full body: standing, arms relaxed, wardrobe complete. Catches jacket
  length, shoe color, and proportions.
- Expression set: slight smile, frown, looking up. Small range on
  purpose; big expressions invite a different face.

Wardrobe lock: olive bomber jacket, black t-shirt, dark jeans, worn white
sneakers, small silver hoop earrings. One outfit for the whole project
unless the story changes it on screen.

## The verbatim block

Paste this into every brief, character for character. Do not paraphrase,
do not shorten it because the brief is getting long.

> MARA, 34, sharp jawline, straight nose, dark brown eyes, no glasses.
> Copper-red bob, straight, jaw-length, side part on the left. 5'7",
> lean. Olive bomber jacket, black t-shirt, dark jeans, worn white
> sneakers. Small silver hoop earrings. Faint scar through the left
> eyebrow.

Never list, for the negative block: long hair, different jacket color,
heavy makeup, glasses, hat.

## Rules this sheet enforces

- **One description, many pastes.** Two wordings of the same face produce
  two faces. The block above is the single source; briefs copy it.
- **References before clips.** The sheet exists before the first
  generation. Fixing identity after five clips means reshooting five
  clips.
- **Attach references on every generation** when the backend supports
  image input. The model does not remember the last clip; you reattach.
- **Check identity on frames, not feelings.** Pull stills from each clip
  and compare against the front reference: hair part side, scar, jacket
  color. The QA verdict names drift when it sees it.
- **Change the sheet deliberately.** If Mara gets a new jacket in shot 6,
  update the sheet and the registry, note the shot where it changes, and
  keep the old block for earlier shots. Silent edits split the character
  in two.
