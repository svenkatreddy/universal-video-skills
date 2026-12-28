# Model Routing and Cost

One model for everything is simple and usually wrong. Drafts, hero
shots, dialogue close-ups, and background plates have different
quality bars and wildly different prices. Routing is the discipline
of matching each stage to the cheapest model that clears its bar,
with the estimate written down before the run.

## Capability matrix first

For every model you actually use, keep one dated row:

| Field | Why it matters |
|---|---|
| Modes | text-to-video, image-to-video, first-last-frame, reference-to-video, extend, lip-sync |
| Duration range | Planning inside real limits beats hoping |
| Aspect ratios and resolutions | Reframe surprises are budget surprises |
| Input limits | How many reference images, what sizes |
| Native audio | Whether dialogue and ambience come free or get replaced |
| Price unit | Per second, per image, per request, per character |
| Verified on | The date you last checked against the provider |

Prices and limits rot within months. A row without a verified date is
a rumor. When a model changes under you, update the row and mark
affected plans stale.

## Channel-first availability

Before naming a model in a plan, confirm it is available on the
account or provider you will actually run through. A model that
exists in a catalog but not on your channel produces a plan that
fails at the first paid node. If the plan must name a model before
availability is known, label it unconfirmed and price the fallback
too.

## Tier by stage

- **Draft tier** for layout, panel options, timing tests, and any
  shot whose job is to be replaced. Cheap and fast wins.
- **Standard tier** for ordinary coverage: establishing shots,
  cutaways, background action.
- **Hero tier** for the shots the audience remembers: opening hook,
  close-up dialogue, the product reveal, the climax. Spend where
  eyes land.
- **Specialists** for one job each: lip-sync, upscale, extend,
  background removal, speech. A specialist pass on a standard-tier
  clip often beats a hero-tier re-roll.

Upscale hero stills before animating them, not after. Detail lost in
motion cannot be recovered by an upscaler that invents it.

## Reconcile on switch

Switching a shot to another model is a translation, not a rename.
Check the new model's duration range, aspect support, input limits,
and mode conflicts (some modes reject combined frame and reference
inputs). Adjust settings to the nearest valid values and record what
changed. A shot silently clamped from eight seconds to five breaks
the runtime audit downstream.

## Estimate, confirm, ledger

Every paid run follows the same loop:

1. Estimate per node: model, settings that affect price, unit price,
   line total. Sum it. State the ceiling it must stay under.
2. A human confirms the estimate before generation.
3. Record actuals per take next to the estimate. Retries count.
   A/B losers count. The honest cost of a shot is everything spent
   to get the kept take.
4. Report the episode total against the ceiling, with the retry rate
   visible. A low unit price with a 60 percent retry rate is not
   cheap; it is a slot machine with good marketing.

Savings claims need a baseline and a date. "Ten times cheaper" than
what, at which settings, including how many retries? If the ledger
cannot answer, do not make the claim to a client or to yourself.

## Attempt caps and stop rules

Price the worst case, not the hope. Before a run, set a hard attempt
cap per shot (three is a sane default) and build the ceiling shot by
shot: for each shot, its cap times its own fully priced per-attempt
cost, meaning its model, duration, and price-bearing settings, plus
the paid passes around it at their own caps: upscaling hero stills
before animation, which is upstream of the shot, and the downstream
passes (lip-sync, extend). Sum those lines. A single
shots-times-cap-times-unit price only works when every shot costs
the same, which routed jobs rarely do, and it quietly underprices
the expensive ones. When a
shot hits its cap, stop rolling it: simplify the shot, switch mode
or tier, use a still, or cut the beat. A fourth identical roll is not persistence, it is an
unpriced decision. Queue the whole batch in one session in shot
order, and cache every prompt, setting, and verdict with its take so
nothing already paid for gets generated or reviewed twice.

## Keys and provider safety

- Bring-your-own-key means the key is yours to protect. Keep keys in
  a secret store or environment variable, never in the project
  folder, the graph file, a prompt, or a chat message.
- Scope keys to the providers and spend you intend. Set provider-side
  budget alerts where they exist.
- A key that has been pasted into a shared document is compromised;
  rotate it.
- Pin the provider for a priced run. If the provider fails mid-run,
  stop and re-price on the fallback instead of silently rerouting
  the remaining shots at unknown cost.
- Local generation is a real option for drafts where hardware allows,
  but price the electricity, time, and quality gap honestly against
  the cloud draft tier. Free inference that takes an hour is a
  schedule decision, not a saving.

`../../../examples/model-routing-ledger.md` shows one episode priced
this way.
