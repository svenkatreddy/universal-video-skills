# Universal Video Skills

![A video production studio with a storyboard wall, editing timeline, and scenes from many genres](assets/hero.webp)

A skill pack for AI agents that make video. Twelve skills cover the whole
job: an all-in-one router that runs a job from brief to delivery, prompt
writing, camera direction, multi-shot story planning, character
consistency, dialogue and audio, editing footage that already exists,
stitching the final cut, checking the result before it ships, and an
end-to-end Veo web workflow, and a Muse Video 2 workflow for
multi-shot clips, extension chains, and edits of existing footage.

The one thing it refuses to do: lock you into a single video model. Write
the prompt once, then translate it for whichever generator you are using
(Muse, Gemini/Veo, Sora, Kling, Runway, Pika, Luma, or Hailuo) with a
per-model adapter sheet.

Website: https://svenkatreddy.github.io/universal-video-skills/

It works in any agent that reads the open
[Agent Skills](https://agentskills.io) format: Claude Code, Muse,
Gemini CLI, Grok, Cursor, Codex, and the rest.

## Why this exists

Every video skill I found was welded to one tool. One assumed a built-in
generator, another assumed an unreleased model, a third assumed a specific
API toolchain, and a fourth was motion-graphics code with no AI generation
at all. The craft inside them was often excellent: prompt grammars,
continuity systems, review gates. But you could not take any of it to a
different model without rewriting it yourself.

So I took the craft and left the lock-in. The prompting grammar, the
continuity discipline, the review gates, and the assembly scripts are
written in plain English, with the model-specific bits isolated in adapter
sheets that are dated and honest about going stale.

## The twelve skills

| Skill | What it does |
| --- | --- |
| `video-production` | Start here: one intake, routing to the skill that owns each step, five gates from brief to delivery |
| `video-prompt-craft` | Shot-brief grammar, JSON prompting, negative prompts, failure-mode hardening |
| `cinematic-direction` | Camera language, lighting and color, style lenses |
| `story-and-shots` | Beats, shot lists, storyboards, review gates, fast track for simple jobs |
| `character-consistency` | Asset registry, reference sheets, verbatim descriptions, no face drift |
| `dialogue-and-audio` | Voiceover writing and casting, subtitles, mixing |
| `editing-existing-footage` | Transcript-first cuts, edit plans, local render checks, short-form repurposing |
| `assembly-and-delivery` | ffmpeg stitching, transitions, titles, watermarks, platform exports |
| `model-adapters` | Per-model translation sheets: Muse, Veo, Sora, Kling, Runway, Pika, Luma, Hailuo, plus HyperFrames HTML video |
| `video-qa` | Per-shot checklists, frame evidence, continuity across joins, written verdicts |
| `muse-google-veo-web` | End-to-end Veo via Google Flow on the web: setup, prompting, browser ops, full-duration QA, stitching |
| `muse-video-2` | Meta Muse Video 2: multi-shot prompts, references, extension chains, video edits, native dialogue, per-second cost control |

Each skill is a thin `SKILL.md` that routes into deep reference files.
Install all twelve or just the ones you need. They are self-contained and
cross-link with relative paths.

## Quick start

```bash
npx skills add svenkatreddy/universal-video-skills
```

Or via npm:

```bash
npm install universal-video-skills
```

Per-agent install paths (Claude Code, Muse, Gemini CLI, Grok, Cursor,
and others) are in [docs/install.md](docs/install.md).

## Examples

Start with the [examples index](examples/README.md). It has a full
brief-to-delivery walkthrough, a production graph, a serial episode
profile, an episode runtime audit, beat sheets, shot briefs, a character
reference sheet, a voiceover script with subtitles, a localization
matrix, a model routing ledger, an edit plan, QA verdicts, assembly
commands, and a delivery checklist. Every skill has at least one worked
example.

Two of the visual examples, generated for this repo:

![Eight storyboard frames following a courier through a rainy city to a sunrise delivery](assets/storyboard-example.webp)

*One character, eight beats, same outfit and face in every frame. That is
the consistency bar the QA skill checks against.*

![Character reference sheet with front, side, and three-quarter views, expressions, and costume details](assets/character-sheet-example.webp)

*A reference sheet locks the design before generation starts: views,
expressions, and the costume pieces that must not drift.*

## The workflow

![The production pipeline from script to storyboard, generation, editing, QA, and delivery in every aspect ratio](assets/pipeline.webp)

Start with `video-production` for the intake and the route. Plan the story
in beats, shot-list every beat, and lock your characters and style before
generating anything. Write each shot as a timed brief with a negative
block, translate it through the target model's adapter, generate, and
review every clip against its brief with frame evidence. Then stitch,
mix the audio, subtitle everything, and export per platform.

When the footage already exists, start from a timestamped transcript,
write the edit plan, render locally, and verify the file you made.

The skills walk you through each step. The gates tell you when to move on.

## Honest limits

This pack does not generate video. It teaches agents to direct it. It
cannot make a model do what the model cannot do: readable text, perfect
lip sync, and complex physics are still hard everywhere. Model specs go
stale, so every adapter is dated. Verify before you plan around a number.

The full list is in [docs/honest-limits.md](docs/honest-limits.md). Read
it before you decide this is for you.

## Acknowledgments

Thanks to the people whose published work informed parts of this pack:

- Mason Mosen, for prompt grammar and stitch discipline
- Jiang Yong Luo, for thin-router architecture, phase gates, and asset
  registry ideas
- ImagineVid, for shot-brief structure and case standards
- Pluviobyte, for motion grammar and evidence gates
- 0xzgbot, for the image-to-video prompt-subtraction principle
- xiaowli, for failure taxonomy and layered-gate structure
- ndpvt-web, for the embedding-based identity QA pattern
- The wider community, for vendor-neutral, multi-agent positioning

## Contributing

New adapters, durable craft references, and real shipped examples are
welcome. Vendors' proprietary features, copied prose, and AI-sounding
filler are not. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
