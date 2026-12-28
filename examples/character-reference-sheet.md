# Example: Character Reference Sheet (character-consistency)

A reference sheet for one recurring character, plus the verbatim
description block that goes into every brief. The registry entry lives in
`asset-registry.json` as `mara-01`; this sheet is the human-readable
partner to that entry.

## The sheet

Character: Mara, 34. The sheet holds only what a camera can see: no
occupation, no backstory, no mood. Story context lives in the beat sheet,
not here. The notes on this page are not prompt-ready identity text. The
one exception is the verbatim block below, which is written to be pasted
into briefs exactly as it stands.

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
heavy makeup, hat. The same four as `mara-01.never` in the registry; the
two lists must never drift apart.

## Rules this sheet enforces

- **One description, many pastes.** Two wordings of the same face produce
  two faces. The block above is the single source; briefs copy it.
- **References before clips.** The sheet exists before the first
  generation. Fixing identity after five clips means reshooting five
  clips.
- **Attach references on every generation** when the backend supports
  image input. The model does not remember the last clip; you reattach.
- **Check identity on frames, not feelings.** Pull stills from each clip
  and compare against the references this sheet defines, as the shot
  allows: front for hair part side, scar, and jacket color; profile for
  jaw and hairline; full body for jacket length, shoe color, and
  proportions. Front views hide exactly the drift the other two catch.
  The QA verdict names drift when it sees it.
- **Change the sheet deliberately.** If Mara gets a new jacket in shot 6,
  that is a new asset: write a new sheet and registry entry as `mara-02`,
  cite `mara-02` from shot 6 on, and leave `mara-01`, its sheet, and its
  block untouched for the earlier shots that still depend on them.
  Editing `mara-01` in place splits the character in two.
