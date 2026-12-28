# Example: Veo Session Plan (muse-google-veo-web)

A generation session planned before the browser opens. Project: six
8-second clips for a fictional bakery short, Veo through Flow on the
web, cheap tier for drafts. Credit figures below are planning shapes,
not quotes: verify current costs in the skill's flow reference before
budgeting a real session, because allowances and prices change.

## Before the session

- One Flow project for this video, one account for the whole job.
- Reference images ready: baker front and profile, shopfront, oven,
  and the baker's hands and work bench for the dough shot. Anything that
  must repeat gets a reference before clip one.
- Six shot-briefs written and numbered, each one beat, each 8 seconds.
  No brief, no generation.
- Audio decision made: native audio off, all sound in post. Decided now,
  not per clip.

## Clip list and credit budget

| Clip | Beat | Mode | Draft attempts budgeted |
|---|---|---|---|
| bakery-01 | Shutters up, dawn street | Text-to-video | 2 |
| bakery-02 | Baker at the oven, first tray out | Ingredients-to-Video, baker reference | 3 |
| bakery-03 | Hands scoring dough | Ingredients-to-Video, hands and bench reference | 2 |
| bakery-04 | Window display filling up | Ingredients-to-Video, shopfront reference | 2 |
| bakery-05 | First customer at the counter | Ingredients-to-Video, baker reference | 3 |
| bakery-06 | Empty shelves, evening, lights off | Text-to-video | 2 |

Budget: 14 cheap-tier attempts ceiling for 6 draft clips, plus a
reserved Quality-tier generation for each clip that passes draft QA, up
to 6 finals. For this example only, assume 20 credits per cheap-tier
(Fast) attempt and 100 credits per Quality final. Those are example
assumptions, not current prices. At those assumed rates the combined
ceiling is 14 x 20 plus 6 x 100, which is 880 credits, written down
before starting. Replace both assumed rates with the current per-clip
costs and recompute the ceiling before a real session. Downloading the
best file a cheap draft offers is not a Quality final. If two clips
burn their attempts early, the plan shrinks (drop bakery-04, the display can be one still) instead
of the budget quietly growing.

## Session order

1. Generate bakery-02 first. It carries the character and the hardest
   action. If the baker cannot hold identity here, learn it in clip one,
   not clip five.
2. Queue the rest sequentially in the same session. Renders take a
   while; a batch running in the background is normal, not a stall.
3. QA each clip across its full 8 seconds as it lands: five evenly
   spaced frames including the last second, then a denser frame pass for
   clips that survive the first screen, and a final end-to-end watch
   with sound before any clip ships. Classify failures before
   regenerating: identity drift, action miss, physics break, text
   artifact.
4. One variable per retry. Prompt, reference, or mode. Never all three.

## End of session

- Generate the Quality-tier final for every clip that passed draft QA,
  run the same QA pass on the final, then download the highest quality
  offered for every shipped clip.
- File names match shot IDs, attempts kept until the cut is locked.
- Verdicts written per clip, spend recorded against the ceiling.
- Assembly handed to `assembly-and-delivery` with the audio decision
  attached: native audio stripped, post sound to come.

The plan's real product is not the clips. It is knowing, before the
first render, what failure would cost and which shot gets cut when the
budget says so.
