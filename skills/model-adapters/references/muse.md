# Muse Video 2 (Adapter)

_Last verified: 2026-12-17. Muse Video 2 launched 2026-12-16. Specs
and prices are moving; verify before budgeting. Full workflow:
`../../muse-video-2/SKILL.md`._

## In one line

Meta's video model: 4 to 30 second clips at 720p with native synced
audio, multi-shot prompts, reference-driven consistency, extension
chaining, and video-to-video editing, billed per second.

## Hard limits

- Duration 4 to 30 seconds, whole seconds, default 10. Around 10
  seconds is the multi-shot sweet spot; past 20, shots drop or reorder.
- 720p only. Six ratios: 16:9, 9:16, 4:3, 3:4, 1:1, 21:9.
- References per request: 20 images, 5 videos, 5 audio clips. Tags
  `@Image1`, `@Video1`, `@Audio1` are case-sensitive.
- Input video: MP4 or MOV, exact output size, exactly 24fps, no
  rotation metadata, 4 seconds minimum each, 30 seconds total.
- Price: on the Meta Model API and metered partner surfaces, $0.08
  per output second plus $0.08 per input second on edits and
  extensions. A 30 second edit is $4.80, not $2.40. The Muse app and
  Muse Code are plan-based quotas, not per-second; check each
  partner's actual charge before budgeting.

- Supported modes: multi-shot prompts, reference-driven generation,
  extension, and video-to-video editing are recorded above.
  First-last-frame is not recorded here. Check current model docs
  and verify before planning a shot around it.

## Prompt quirks

- Shot-spec order: reference binding, set, camera size and one move,
  named light source, time-coded beats, quoted dialogue with speaker
  named, sound bed.
- Observable action beats emotion words. "Presses her lips together"
  works; "tries not to laugh" invents filler sounds.
- Timed shots for multi-shot: "Shot 2 (5 to 10s): cut to close-up".
  Cut timing lands within about a second of the prompt, not exact.
- No negative field. Exclusions go in the prompt: exact headcount,
  no music, no speech, no extra people.
- Short named text renders; unnamed text scribbles. Factual graphics
  belong in reference stills, not in words.

## Good at / weak at

- Good at: multi-shot dialogue scenes, character consistency from
  reference sheets, editing existing footage, volume on a budget.
- Weak at: fast-motion melting, counting and hands, dense physics,
  frame-exact cuts, anything needing native output above 720p.

## Translating a shot-brief

- Merge adjacent beats into one 10 to 15 second multi-shot prompt
  when the scene, cast, and set stay constant. Split at scene changes.
- Attach the character sheet and voice sample on every generation,
  including extension hops. The model remembers nothing. Verify the
  surface accepts references on extension first; some partner
  surfaces cannot, and the API can.
- Quote dialogue once, name the speaker, state the sound bed.
- Price input seconds before editing or extending; trim sources first.
- QA cut timing, last two seconds, hands, text, and voice identity
  before accepting the clip (`../../video-qa/SKILL.md`).
