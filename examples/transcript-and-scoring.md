# Example: Transcript Excerpt and Candidate Scoring (editing-existing-footage)

Cutting a 60-second vertical clip from a 30-minute recorded talk. The
transcript comes first, candidates get scored in the open, and the edit
plan (`edit-plan.json`) is written from the winners. Speaker and talk are
fictional.

## Transcript excerpt (timestamps from the recognizer)

```text
[02:04.2] The first version failed in a useful way.
[02:07.9] It was fast, and it was wrong, and both of those
          were easy to measure.
[06:41.5] So we ran the same test three times.
[06:44.0] Three runs, same answer, every time.
[06:47.3] That is when we started trusting it.
[15:05.1] Small tests beat big rewrites.
[15:08.4] A big rewrite hides ten changes.
[15:11.2] A small test hides none.
[22:30.7] And then, uh, the roadmap slide, which
          I will skip because lunch exists.
```

Uncertain words would be marked in a real transcript instead of silently
guessed. Names and numbers get checked against the audio before captions
are burned in.

## Candidate scoring

Scored 1 to 5 on each axis. The human picks; the table just makes the
reasoning visible.

| Candidate | Hook | Stands alone | Clean boundaries | Total | Decision |
|---|---|---|---|---|---|
| 02:04 first version failed | 5 | 4 | 5 | 14 | Keep as opener |
| 06:41 three runs same answer | 3 | 5 | 5 | 13 | Keep as proof |
| 15:05 small tests beat big rewrites | 5 | 5 | 4 | 14 | Keep as payoff |
| 22:30 roadmap joke | 2 | 1 | 3 | 6 | Cut: needs context, filler words |

## From scores to edit plan

The three keepers become the segments in `edit-plan.json`: hook, proof,
payoff, 40.9 seconds total against a 60-second ceiling. Boundaries snap
to sentence ends with a breath of room, never mid-word. Captions are
written from the checked transcript, split to the 32-character line
limit, and the plan records rights, consent, and local-only processing
before any render happens.

Burned-in captions cover every spoken line in each selected span, not
just the sentence that scored the segment. One caption per sentence,
timed from the transcript:

| Segment | Source time | Caption |
|---|---|---|
| hook | 02:04.2 | The first version failed / in a useful way. |
| hook | 02:07.9 | It was fast, and it was wrong, / and both of those were / easy to measure. |
| proof | 06:41.5 | So we ran the same test / three times. |
| proof | 06:44.0 | Three runs, same answer, / every time. |
| proof | 06:47.3 | That is when we / started trusting it. |
| payoff | 15:05.1 | Small tests beat / big rewrites. |
| payoff | 15:08.4 | A big rewrite / hides ten changes. |
| payoff | 15:11.2 | A small test hides none. |

A segment whose captions name only its first sentence would ship the
rest of its dialogue uncaptioned. If a span is too long to caption
honestly, shorten the span, not the caption list.

What the scoring prevented: opening on the roadmap joke because it got a
laugh in the room. In the clip, without the room, it is dead air. The
table said so before rendering proved it.
