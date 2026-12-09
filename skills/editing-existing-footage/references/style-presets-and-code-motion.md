# Style Presets and Code-Rendered Motion

Talking-head clips, explainers, charts, and lower thirds repeat the same
design decisions. Put those decisions in a preset once, then apply the
preset by name.

## A preset is data

```json
{
  "name": "clean-explainer",
  "caption": {
    "font": "Inter",
    "size": 54,
    "max_chars_per_line": 30,
    "position": "lower-third",
    "highlight": "#ffd166"
  },
  "lower_third": {
    "enter_seconds": 0.25,
    "hold_seconds": 2.5,
    "exit_seconds": 0.2
  },
  "chart": {
    "background": "#101418",
    "grid": "#2a3138",
    "series": ["#7bd88f", "#6cb2f5", "#ffd166"]
  }
}
```

The exact values belong to the project. The discipline is the point:
change the preset in one place, re-render, and every clip moves together.

## Frame brief

Before building a title, chart, or scene, write a one-page frame brief:
canvas size, safe areas, type scale, palette, asset list, caption zone,
and the timing of each entrance and exit. The brief is the design contract.
Without it, every render becomes a fresh taste decision and reviews turn
into arguments about memory.

## Code-rendered scenes

HTML, canvas, and WebGL scenes can make titles, diagrams, kinetic type,
and product turns with a precise timeline. Treat them like any other shot:

1. **Pin the runtime versions.** Scene code written against one library
   release can break or drift on another. Record the versions that
   rendered the approved cut.
2. **Render stills first.** Check layout, type size, contrast, and safe
   areas on frames before rendering the full sequence.
3. **Drive motion from time.** A scene should produce the same frame at
   the same timestamp on every run. Avoid motion that depends on frame
   rate or wall-clock timing.
4. **Keep text real.** Rendered words still need proofreading, caption
   support, and enough contrast at phone size.
5. **Export with handles.** A few extra frames at each end make joins and
   transitions easier in assembly.

## Common mistakes

| Mistake | Fix |
|---|---|
| Mixing examples from different library releases | Pin one release and check names against it |
| Running an unpinned package command | Pin the tool version in the project record |
| Motion tied to frame rate or wall-clock time | Drive every value from scene time |
| Approving animation without stills | Freeze frames at the start, middle, and end |
| Chart labels rounded differently from the data | Trace every number back to its source value |
| Text that fits on desktop but fails on a phone | Proof at final size inside platform safe areas |
| Assets loaded from a moving remote path | Keep approved assets with the project |

Keep a short mistakes list beside the preset. It is often more useful
than another page of theory because it names the failure before it ships.

## Reference motion

A reference clip can teach timing and movement without becoming the shot.
Break it into parts before borrowing anything:

- subject motion: what moves, how far, and how fast
- camera motion: locked, pan, push, orbit, or handheld feel
- timing: anticipation, main move, settle, and hold
- staging: where the subject starts and ends in frame
- rights: whether the reference may be used at all, and for what

Describe those parts in the shot brief or edit plan. Do not copy a
performer's likeness, a branded set, or a distinctive sequence and call
the result original. Borrow the mechanics, make the scene yours.

Test transferred motion on a neutral subject first. Occlusion, fast
turns, loose clothing, hands crossing the body, and several people in
frame are where motion copying usually breaks. Judge identity, timing,
and camera movement separately so one good part does not hide a bad one.
