# Example: Muse Video 2 extension chain plan

A 60 second narrated piece built as six chained 10 second segments on
the Meta Model API, which accepts references on extension; some
partner surfaces cannot, so this plan does not port as written. Same
character throughout, voiceover added in post, so every segment
forbids speech and music.

| Hop | Operation | Prompt opening | Ends on | Billed |
|---|---|---|---|---|
| 1 | Generate 10s | Shot spec with `@Image1` character sheet | Settled wide shot | 10 out |
| 2 | Extend 10s | "Continue seamlessly from @Video1" plus next beat | Camera at rest | 10 in + 10 out |
| 3 | Extend 10s | "Hard cut to close-up" plus next beat | Held expression | 10 in + 10 out |
| 4 | Extend 10s | "Continue seamlessly" plus next beat | Stable frame, no gesture | 10 in + 10 out |
| 5 | Extend 10s | "Hard cut to wide" plus next beat | Settled pose | 10 in + 10 out |
| 6 | Extend 10s | "Continue seamlessly" plus closing beat | Final frame held 1s | 10 in + 10 out |

Rules applied on every hop:

- `@Image1` character sheet re-sent; identity is never assumed
- Sound bed restated: "Rain and footsteps only. No speech. No music."
- Each segment ends on a stable frame for a clean handoff
- Seam QA after each hop before paying for the next one

## Cost ledger

Clean run: 110 billed seconds at $0.08 is $8.80.
Expected with retakes at 1.5 times: $13.20.
Ceiling at 2.2 times the clean run: $19.36.
Attempt cap: 3 per hop. Three attempts on every hop would bill
$26.40, past the ceiling, so the ceiling binds first. Attempts bill
in whole hops, so treat $19.36 as a hard upper bound: stop before an
attempt that would push the total past it, even with attempts left,
then simplify the beat or cut it.

Compare before committing: six separate 10 second generations with
references and hard cuts in the edit bill 60 output seconds, $4.80
clean. Chaining buys continuous motion across joins. Pay for it only
where continuity is visible.
