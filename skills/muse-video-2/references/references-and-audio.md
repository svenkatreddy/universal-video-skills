# References and Audio

Limits verified 2026-12-17: up to 20 reference images, 5 reference
videos, and 5 reference audio clips per request. Tags in the prompt bind
files to jobs: `@Image1`, `@Video1`, `@Audio1`, numbered per type and
case-sensitive. A mistyped tag silently unbinds the reference.

Keep reference file names plain ASCII. Uploads with non-ASCII names
have been rejected with a 400 on the app surface; renaming the same
file fixed it. Check the file is still where you left it before
generating, too. A reference parked in a temp folder can be cleaned
up between planning the shot and running it.

## Character sheets beat single photos

One photo gives the model one angle and one expression to extrapolate
from, and it extrapolates badly. A sheet holds identity across shots:

- Front, side, and back views, full body, neutral background
- Two or three expression close-ups
- Costume pieces shown separately if they must not drift
- One consistent style across the sheet; mixed styles average out

Generate the sheet with an image model first, approve it, then freeze
it in the asset registry (`../../character-consistency/SKILL.md`). The
same sheet goes into every generation for that character, including
extension hops and edits. Testers who skipped re-sending references on
extensions got drift; the model has no memory of the previous clip.

Bind each reference to one job in words, carrying the registry ID and
the frozen description pasted verbatim from the registry entry, never
paraphrased, the same lock character-consistency requires. For the
example registry's mara-01 that reads: "@Image1 is mara-01. MARA, 34,
sharp jawline, straight nose, dark brown eyes, no glasses. Copper-red
bob, straight, jaw-length, side part on the left. 5'7", lean. Olive
bomber jacket, black t-shirt, dark jeans, worn white sneakers. Small
silver hoop earrings. Faint scar through the left eyebrow. @Image2 is
the stall interior. @Image3 is the parcel label, keep it readable."
A bare name, or a description rewritten from memory, lets the
character drift between prompts; the ID means the registry entry, and
the pasted text is the entry. Unbound references get used as loose
inspiration.

## Reference video

Reference videos carry motion, performance, camera moves, or a scene to
edit. Input clips must be MP4 or MOV, exactly one of the output sizes,
exactly 24 frames per second, no rotation metadata, at least 4 seconds
each, and 30 seconds total across the request. Convert before sending;
format rejections are a common first-days failure and they burn time,
not money.

Remember input seconds bill at the same $0.08 rate as output. Send the
segment you need, not the whole take.

## Voice and dialogue

Three ways to get speech, in order of reliability from early tests:

1. **Recorded voice, copied.** Record the line yourself or have the
   actor record it, attach as `@Audio1`, and prompt "copy @Audio1
   exactly". Testers preserved even small mouth sounds this way. This
   is the route when the voice is a real person's identity.
2. **Voice sample plus quoted lines.** A clean 10 to 12 second sample
   of the voice, then quoted dialogue with the speaker named. Works,
   but a cloned voice from a short sample can sound synthetic; listen
   before committing a series to it.
3. **Described voice only.** "A warm female voice" invents a new voice
   per clip, accents included. Fine for one-offs, useless for a series.

Rules that held across reports:

- Quote each line once. Repeating a line in the prompt can make the
  character say it twice.
- Name the speaker every time, especially with two people in frame.
- Do not describe the voice with adjectives when a sample is attached;
  the description fights the sample.
- Keep lines short enough for the beat. Dialogue that overruns its
  timed shot gets rushed or truncated.
- Two-speaker scenes and non-English dialogue are barely tested in
  public yet. Test with one short clip before planning a series on it.

## Sound bed and music

Native audio includes ambience and music, generated with the picture.
State the bed explicitly: what is heard, what is not. "No music" leaks
occasionally; if music would ruin the cut, plan to strip and re-lay
audio in post, and budget the minute it takes.

Extension restarts music. A score that flows across a chain needs
either a no-music instruction on every hop with music added in post, or
acceptance that each segment starts its own cue.

## Consent and rights

Reference images and voices of real people need a rights basis recorded
before generation, same gate as the rest of the pack. The platform
blocks some public figures and iconic characters, and moderation runs
on prompt, references, and output. A blocked job is a stop, not a
prompt-rewording puzzle. Whether blocked or failed jobs bill is not
stated in the docs yet; check your first invoice.
