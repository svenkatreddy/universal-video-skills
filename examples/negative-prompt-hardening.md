# Example: Negative Prompt and Failure Hardening (video-prompt-craft)

A brief that failed twice, what the frames showed, and the hardened
version. The subject: a lighthouse keeper climbs the tower stairs with a
lantern. Eight seconds, 16:9.

## The brief that failed

> An old lighthouse keeper climbs spiral stairs holding a lantern,
> cinematic, moody light.

Attempt 1: the keeper walked through the railing twice and the lantern
changed hands without moving. Attempt 2: the stairs flattened into a
ramp halfway up and a second keeper appeared at the top.

Nothing here is a model mystery. The brief never said how many keepers,
which hand holds the lantern, what the stairs do, or what the camera
does. The model invented all four, differently each time.

## Naming the failures first

From the failure list in the skill, the defects map to fixes:

| Defect seen | Cause in the brief | Fix |
|---|---|---|
| Body through railing | No spatial anchors | Pin keeper to the outer wall, railing on his left |
| Lantern swaps hands | Hand never specified | Lantern in right hand, stated twice |
| Stairs become a ramp | Stair shape not described | Stone steps, each step visible, curving right |
| Second keeper appears | Count never pinned | One keeper, alone, stated in preserve block |

## The hardened brief

8s, 16:9. One lighthouse keeper (68, white beard, navy oilskin coat,
wool cap) climbs stone spiral stairs inside the tower, outer wall on his
right, iron railing on his left, lantern in his right hand, left hand
trailing the railing.

Camera: slow dolly up the stairwell center, keeping him frame right,
35mm, deep focus. No shake.

Beats:
- 0-3s: he enters from below frame, lantern swinging slightly
- 3-6s: he passes a narrow window, sea light crosses his face
- 6-8s: he stops, lifts the lantern, listens

Audio: boots on stone, wind at the window, lantern creak. No dialogue.

Style: cold blue window light against warm lantern glow, wet stone,
muted grade, fine grain.

Preserve: exactly one keeper; lantern in the right hand for the whole
clip; stone steps stay separate and curved; keeper stays between the
outer wall on his right and the railing on his left for the whole climb.

Avoid: extra people, duplicated limbs, lantern changing hands, stairs
flattening or melting, readable text, camera shake, slow motion.

## Why this version holds

- **Counts and hands are pinned.** One keeper, right hand, left railing.
  The three cheapest words in the brief prevent the three worst defects.
- **The negative block names seen failures**, not generic fears. Every
  avoid item came from a frame somebody actually looked at.
- **One variable per retry still applies.** If attempt 3 fails on the
  window light, change the light slot only. The preserve block stays
  frozen so fixes do not reintroduce old defects.
- **The brief admits its limit.** A full climb to the lamp room in 8
  seconds was cut to a partial climb with a stop. Shortening the action
  beat a cleverer prompt.
