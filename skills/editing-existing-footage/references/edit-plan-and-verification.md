# Edit Plan and Verification

An edit plan is a small, plain record of decisions. It lets a person review
the cut before rendering and lets an agent rebuild the same cut later.

## Shape of a plan

```json
{
  "version": 1,
  "source": {
    "path": "interview.mp4",
    "duration_seconds": 1840,
    "rights": "owned",
    "consent": "confirmed by the speaker",
    "processing": "local only"
  },
  "output": {
    "aspect_ratio": "9:16",
    "width": 1080,
    "height": 1920,
    "max_duration_seconds": 60
  },
  "segments": [
    {
      "id": "hook",
      "start": 124.2,
      "end": 131.8,
      "purpose": "state the problem",
      "caption": "The first version failed\nin a useful way."
    },
    {
      "id": "proof",
      "start": 402.0,
      "end": 418.5,
      "purpose": "show the test result",
      "caption": "Three runs gave the same answer."
    }
  ],
  "captions": {
    "mode": "burned-in",
    "max_chars_per_line": 32
  },
  "audio": {
    "loudness_lufs": -14
  }
}
```

Validate it before rendering:

```bash
python3 scripts/validate_edit_plan.py edit-plan.json
```

The validator checks the basics that are cheap to get wrong: rights,
consent, and processing destination are stated, the source duration is
present, segment ids are unique, times run forward without overlap, the
total fits the stated limit, captions exist when the plan asks for them,
and the picture size matches the stated aspect ratio.

## Preflight and approval

Before rendering, probe the source and check the boring constraints:
duration, streams, frame rate, rotation, disk space, output folder, and
whether the chosen preset fits the picture. Classify the footage too.
Talking head, screen recording, podcast, and demo footage need different
reframing and caption choices.

When a person is choosing the cut, present candidates before rendering:
segment id, time range, duration, hook, purpose, and the reason it scored
well. Rendering every candidate first wastes time and makes weak choices
look finished. Record the approved segment ids in the plan or project
notes.

## Tool contracts

Prefer editing tools with a small, explicit contract: named operations,
typed inputs, a dry run when possible, structured results, and a clear
split between stable and experimental operations. The agent should be
able to say what will run, what file it will write, and how success will
be checked before the command starts.

## Render in the open

- Work from a copy or a read-only source. Never render over the only
  original.
- Keep intermediate files named by segment id. `hook.mp4` is easier to
  debug than `tmp17.mp4`.
- Save the render command or script with the plan. A result nobody can
  rebuild is a one-off, not a workflow.
- Prefer local tools for cutting, captioning, reframing, and loudness when
  the footage does not need to leave the machine.

## Verify the output, not the intention

Probe the rendered file and compare it with the plan:

| Check | Why it matters |
|---|---|
| Duration | Catches dropped or duplicated segments |
| Width, height, frame rate | Catches a wrong export preset |
| Audio stream present | Catches a silent render |
| Integrated loudness | Catches a cut that is far from the target |
| Caption timing | Catches text drifting away from speech |
| First and last frames | Catches black heads, clipped words, and abrupt endings |
| Every join | Catches jump cuts, audio clicks, and lost context |

Write the result down in one line: pass, or the exact fix needed. "Rendered
fine" is not a review.

Use a fixed report shape so reviews stay comparable: source, plan version,
output file, probe results, caption check, loudness, joins watched, and
verdict. If a check was skipped, say so in the report instead of leaving
a blank that looks like a pass.
