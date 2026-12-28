# Model Routing Ledger

One 60 second episode priced before the run, actuals recorded after.
Prices are illustrative shapes, not quotes; verify against your
provider on the day you plan.

## Estimate, confirmed before generation

Provider and model names are pinned in the project file before the run.
The names and rates here are placeholders showing the shape: record the
real provider, model, and settings in each row, plus the date the rates
were checked against that provider, before anyone approves the total.

| Stage | Provider/model (pinned) | Quantity | Unit rate | Settings | Estimate |
|---|---|---:|---:|---|---:|
| Script breakdown and beat audit | pinned provider, text model | 1 episode | 0.05 | per episode | 0.05 |
| Character turnaround and location plates | pinned provider, hero image model | 4 images | 0.04 | 16:9 plates | 0.16 |
| Keyframes, draft pass, 9 shots | pinned provider, draft image model | 9 images | 0.03 | 16:9 | 0.27 |
| Keyframes, hero pass, 2 shots | pinned provider, hero image model | 2 images | 0.04 | 16:9 | 0.08 |
| Video, 7 standard shots | pinned provider, standard video model | 7 shots | 0.45 | 16:9, 8s clips (shot 06 held 1s in edit) | 3.15 |
| Video, hook and cliffhanger | pinned provider, hero video model | 2 shots | 0.90 | 16:9, 8s clips (shot 09 held 1s in edit) | 1.80 |
| A/B sibling for hook | pinned provider, standard video model | 1 shot | 0.45 | 16:9, 8s clip | 0.45 |
| Voices, 14 lines | pinned provider, speech model | 14 lines | 0.02 | locked voice | 0.28 |
| Music bed and effects | pinned provider, audio model | 1 track | 0.30 | 60 second bed | 0.30 |
| Lip-sync, 3 close-ups | pinned provider, specialist model | 3 clips | 0.20 | close-ups only | 0.60 |
| Upscale, 2 hero keyframes before animation | pinned provider, specialist model | 2 images | 0.125 | stills only, never the master | 0.25 |
| Total estimate | | | | | 7.39 |
| Ceiling agreed with client | | | | | 12.00 |

Prices checked on: record the date here, against the pinned provider,
before generation. Fallback priced separately and not used without
re-confirmation.

Attempt caps and the stop rule, also written before generation: at most
3 attempts per video shot. The ceiling leaves 4.61 of retry headroom over
the 7.39 estimate. Full caps on every shot would cost far more than that
(2 extra attempts on 7 standard shots and the A/B sibling at 0.45, plus
2 extra on 2 hero shots at 0.90, is 10.80 of retries alone), so the ceiling binds first:
generation stops at 12.00 even if a shot still has attempts left, and a
shot that hits its cap is simplified, switched, or cut. Going past either
limit needs a re-approved ceiling in writing, not a quiet extra roll.

## Actuals, retries included

| Item | Estimate | Actual | Note |
|---|---:|---:|---|
| Keyframes | 0.35 | 0.39 | one extra draft round |
| Standard video | 3.15 | 4.05 | two re-rolls, apron drift and a lost prop |
| Hero video | 1.80 | 1.80 | first takes kept |
| A/B sibling | 0.45 | 0.45 | loser kept as evidence |
| Everything else | 1.64 | 1.58 | voices came in under |
| Total | 7.39 | 8.27 | retry rate 2 of 9 primary video shots; the A/B sibling is counted separately, not in that 9 |

## Reading the ledger

The episode cost 8.27 against a 12.00 ceiling. The honest unit cost
includes the re-rolls and the A/B loser. Removing only the standard
video retry overage would claim 7.37, and that figure still includes the
0.45 A/B loser kept as evidence. Kept takes alone would claim 6.88:
8.27 total, minus 0.90 of standard video re-rolls, minus the 0.45 A/B
loser, minus the 0.04 extra keyframe draft round. Either number would
teach the next budget to be wrong. If a savings claim is made, it names
the baseline model, the date prices were
checked, and this retry rate.
