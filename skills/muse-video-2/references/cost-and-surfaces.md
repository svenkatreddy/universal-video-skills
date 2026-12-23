# Cost and Surfaces

Prices, retention, and availability verified 2026-12-17 across Meta's
API pricing and partner platforms. They will move. Verify before
quoting a job or relying on a retention claim.

## The rate

$0.08 per second of output video, plus $0.08 per second of input video
on edits and extensions. Reference images and audio are included.
720p is the only resolution, so there is no resolution tier to game.

Worked numbers:

| Job | Billed seconds | Cost |
|---|---|---|
| 10s clip from scratch | 10 out | $0.80 |
| 30s clip from scratch | 30 out | $2.40 |
| Edit a 10s clip, 10s out | 10 in + 10 out | $1.60 |
| Edit a 30s clip, 30s out | 30 in + 30 out | $4.80 |
| 60s piece, six 10s hops | about 110 total | about $8.80 |

Retakes multiply everything. Budget with the pack rule: expected cost
at 1.5 times the clean-run cost, ceiling at 2.2 times the clean-run
cost (2x, plus 10 percent on top), hard attempt cap per clip. Stop at
whichever limit binds first, then simplify.

## Where the money leaks

- **Input seconds.** Sending a 30 second source to edit 6 seconds of
  it bills all 30. Trim first.
- **Long drafts.** A failed 30 second generation costs five failed
  6 second drafts. Prove look, casting, and dialogue short, then go
  long once.
- **Extension chains priced as clips.** Each hop bills its input too.
  Price the chain before starting it.
- **Stills skipped.** A reference sheet approved as stills costs cents.
  The same argument held over generated clips costs dollars. Iterate
  on images, commit on video.
- **Promo math.** Partner credit bundles and launch promos can beat
  the API rate while they last, and some advertised per-second prices
  in launch week did not match the billing pages. Check the actual
  charge on a small job before moving volume.

## Surfaces

- **Meta Model API.** Model id `muse-video-2.0`, asynchronous: create,
  poll, download. Full parameter set, reference tags, extension via
  previous video. Finished videos are deleted after 30 days, so
  download and archive what you ship. No zero-data-retention option
  was available at launch.
- **Muse app and Muse Code.** Conversational generation inside the
  assistant. Convenient for exploration; quotas are plan-based rather
  than per-second, so cost accounting is fuzzy. Move production runs
  to a metered surface where the ledger is exact.
- **Partner platforms.** fal, Higgsfield, Runway, OpenRouter, Vercel
  AI Gateway, Krea, and WaveSpeed listed the model in launch week,
  mostly at the same $0.08 rate with their own credit wrappers.
  Parameter exposure differs: some surfaces cannot attach references
  on extension, some default duration differently. Read the surface's
  schema, not the launch post.
- **Adobe Firefly** was announced as coming, not live, at launch.

Availability limits to know: the API was barred for access and
end-user offering in Illinois and Texas at launch, consumer rollout
was staged by country and plan, and rate limits for the video model
were not in the published table. Check all three before promising a
client a date.

## Provenance

Meta's Content Seal invisible watermark applies to Muse and Meta
AI-generated media. Whether every API and partner output carries it
was not stated at launch. Assume generated output is identifiable,
disclose AI generation where the platform or client requires it, and
never sell the output as camera footage.

## Choosing against other backends

Rough launch-week comparison, per output second at 720p-class quality:
Muse Video 2 at $0.08, Veo 3.1 Fast around $0.10 to $0.12 with an
8 second cap, Veo 3.1 full around $0.40 with 1080p, Kling 4.0 around
$0.16. Leaderboards in launch week put Muse Video 2 first in
text-to-video on Arena and Artificial Analysis, with image-to-video
effectively tied at the top. Small vote counts, fast movement: treat
rankings as a reason to test, not a verdict.

Pick Muse Video 2 for multi-shot scenes, reference-heavy character
work, edits of existing footage, and volume on a budget. Pick a
1080p-native backend when delivery resolution is contractual. Pick
separate-shot generation on any backend when cuts must land on exact
frames.
