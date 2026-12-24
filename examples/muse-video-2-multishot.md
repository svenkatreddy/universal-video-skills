# Example: Muse Video 2 multi-shot prompt

One 15 second clip, three shots, dialogue, sound bed. References:
`@Image1` character sheet for Mara the courier, `@Image2` night market
stall, `@Audio1` ten second voice sample.

```text
@Image1 is Mara, a courier in a teal jacket with a red backpack.
@Image2 is the night market stall: canvas roof, string lights, one bare
bulb over the counter, wet pavement. @Audio1 is Mara's voice.
CAST: exactly 2 people, Mara and the stall keeper, an older woman in a
grey cardigan. No other people.
SET: night market, rain easing, steam from a soup pot, crates stacked
left of the counter. Light comes from the bare bulb and the string
lights.
Shot 1 (0 to 5s): wide shot, slow push in. Mara rides in from frame
left, brakes beside the stall, one foot down. Rain on canvas, distant
traffic, no music.
Shot 2 (5 to 10s): cut to medium shot at the counter. Mara sets a
cardboard parcel on the counter and slides it forward. The keeper
looks up, wipes her hands on her apron.
Shot 3 (10 to 15s): cut to close-up on Mara. She presses her lips
together, then smiles with her eyes on the parcel. Mara says: "Last
delivery of the night." The keeper's hands take the parcel out of
frame. End on Mara's settled smile.
No text in frame. The parcel stays closed. The keeper does not speak.
```

Why it is shaped this way:

- References bound to jobs in the first lines, cast headcount exact
- Set and light source stated once, before the shots
- Timed shots with size, one move, and a defined ending frame
- Observable action ("presses her lips together") instead of emotion
- Dialogue quoted once, speaker named, voice carried by `@Audio1`
- Sound bed and exclusions stated, not assumed

Cost: 15 output seconds at $0.08 is $1.20 per attempt. Expected at
1.5 times the clean run: $1.80. Ceiling at 2.2 times: $2.64. Attempt
cap: 3, whose worst case is $3.60, so the ceiling binds first: stop
at $2.64 even with an attempt left, then simplify or split.
