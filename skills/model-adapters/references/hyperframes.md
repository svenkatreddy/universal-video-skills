# HyperFrames (Adapter)

_Last verified: 2026-12-30. Version 0.10.82. Still 0.x and moving
fast, so pin exact and recheck before planning._

## In one line

Not a video model. A local renderer: write the composition as HTML,
render a finished MP4. Right tool when the video is graphics, captions,
explainers or title cards. Wrong tool when the video is generated
footage. Apache 2.0, by HeyGen, no render fees.

## When it beats generative video

- Text must be exact: captions, prices, names, code, charts. Generated
  footage mangles text. HTML does not.
- The same template runs many times with different data.
- Timing must land on the frame: lyric captions, beat cuts, counters.
- The look is design, not photography.

When the shot needs a face, a place or physics, generate the footage
with a model adapter and use HyperFrames for the graphics layer on top.

## Setup, safely

- Needs Node 22.19 or newer and FFmpeg. The npm package is about
  29 MB with a headless Chrome in the real install weight.
- Turn telemetry off before the first command runs, init included.
  It is on by default outside Europe, so the opt-out has to be in
  the environment before the CLI starts, not set afterwards:

  ```bash
  export HYPERFRAMES_NO_TELEMETRY=1
  ```

  `export DO_NOT_TRACK=1` works too. Put the export in the shell
  profile so every later command inherits it.
  `npx hyperframes@0.10.82 telemetry disable` also turns it off,
  but that command is itself a first run, so the environment
  variable comes first. Separately, the vendor's own
  skills ask the agent to send a usage beacon at startup. We do
  not send beacons.
- Pin the exact version. Never float on latest:

  ```bash
  HYPERFRAMES_NO_TELEMETRY=1 npx hyperframes@0.10.82 init my-video
  ```
- Local render needs no account and no API key. Hosted voices, music,
  avatars and cloud render are paid extras behind a HeyGen account.
  They are options the user approves by name, never defaults, and
  cloud render means uploading the composition and its assets.

## The loop

1. Plan the composition: canvas size, duration, scenes, where text
   sits. Storyboard rules from `../../story-and-shots/` still apply.
2. Write the HTML composition. Keep it deterministic: no random
   values, no wall-clock time, no network fonts or images at render
   time. Download assets first, reference local files, so the same
   input renders the same frames twice.
3. Lint and snapshot before rendering. Look at still frames first;
   a broken layout is cheaper to catch in a snapshot than in an MP4.
4. Render locally. Then hand the file to `../../video-qa/` like any
   other clip: frame evidence, captions checked word by word, verdict
   in writing.

## Hard limits and risks

- Rendering executes the composition's HTML and JavaScript in headless
  Chrome with local file access. That is the product. Only render
  compositions you wrote or audited line by line. A stranger's
  composition is untrusted code, not a template.
- Template and catalog fetches and font downloads reach the network by
  default. Audit what a template pulls before using it.
- 0.x churn: flags and file formats change between minor versions.
  The pin is the contract. Bump it through a reviewed change, rerun
  the loop on a known composition, compare frames.
- Captions and audio: bring your own voiceover and music files where
  possible. Hosted providers are approval-gated, and voice cloning
  needs the voice owner's clear consent.

## Translating a shot-brief

A shot-brief becomes a scene list. The Preserve slot becomes exact
text, colors and logo files. Camera language becomes CSS transforms
and easing. Duration becomes a frame count. If a brief asks for
something HTML cannot fake honestly, say so and route that shot to a
generative model instead of shipping a cheap imitation.
