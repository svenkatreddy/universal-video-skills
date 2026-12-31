# Failure Modes and QA

From Meta's guide and independent tester reports in launch week
(2026-12-16 to 2026-12-17). The model is days old; expect this list to
grow and some items to get fixed. Date your own findings the same way.

## Known failure modes

| Defect | What it looks like | First fix |
|---|---|---|
| Fast-motion melting | Faces and hands smear in chases, fights, sports | Slow the action, shorten the beat, cut on movement instead of holding it |
| Counting and hands | Wrong finger or object counts despite a per-second script | Keep counts small and visible, or stage the count in separate shots |
| Dense physics wobble | Liquids, crowds, and stacked objects jitter | Simplify the set, fewer interacting objects, wider shot |
| Dropped or reordered shots | Past about 20 seconds, late shots vanish or swap | Split into chained clips of about 10 seconds |
| Cut timing drift | Cuts land up to a second off the prompted time | Accept approximate cuts, or generate shots separately and edit |
| Invented voice or accent | No audio reference, new voice every clip | Attach a voice sample, quote lines, name the speaker |
| Filler speech | Emotion prompts add unwritten sounds and words | Write observable action, quote dialogue exactly once |
| Music or speech leakage | "No music" ignored, silence filled | Restate the sound bed; plan to strip and re-lay audio |
| Unprompted extras | Bystanders, props, text appear | Exact headcount in the cast block, explicit exclusions |
| Text scribble | Unnamed signs render as gibberish | Name exact words and surface, keep text short and large |
| Extension drift | Color, costume, and audio shift per hop | Re-send references every hop, end segments on stable frames |
| Edit collateral | Hands, clothing, or voice redrawn during an edit | Whole-clip edits, explicit keep-list, re-lay original audio |
| Moderation blocks | Prompt, reference, or output refused | Stop and redesign the shot; do not reword around safety checks |
| Input rejection | Wrong size, frame rate, or rotation metadata | Convert to exact output size at 24fps, probe before sending |
| Account cannot generate | 403 `video_not_available` | Availability varies by account and region. Stop; retrying with different settings will not change it |
| Service busy | `service_overloaded` on the API, `model_overloaded` in the app | Temporary. Wait a few minutes and retry the same prompt instead of rewriting it |

## QA order, cheapest first

1. **File facts.** Duration, dimensions, frame rate, audio streams.
   A wrong file fails before anyone watches it.
2. **Contact sheet.** Frames across the full clip, including the last
   two seconds. Identity, costume, set, text spelling.
3. **Cut check.** Prompted shot times against actual cuts. Decide if
   drift is acceptable for this piece or the shots need separating.
4. **Audio check.** Dialogue matches the quoted lines, voice matches
   the sample, sync holds, no leaked music or filler.
5. **Seam check** on chains: boundary frames, color, room tone.
6. **Full watch with sound.** Last, because it is the expensive one,
   and only on clips that passed the rest.

Write the verdict per clip (ship, fix one variable, cut) using
`../../video-qa/SKILL.md`. Regenerate only the failed clip. A reroll
with no changed variable is a slot machine; change the prompt, the
duration, the references, or the shot split, and record which.

## Attempt budget

Cap attempts per clip before starting: three is a sane default at this
price, fewer for long clips. At the cap, simplify the shot, split it,
switch backend, use a still, or cut the beat. The cap is what keeps a
cheap model cheap; uncapped retries on 30 second generations are how
the bill surprises people.

## What is not known yet

Public testing is under a week old. Unverified at 2026-12-17:
two-speaker and non-English dialogue reliability, drift rate over long
extension chains, reroll success statistics, upscaler workflows that
preserve the look, failed-job billing, and rate limits. Test small,
record results with dates, and update this file from evidence.
