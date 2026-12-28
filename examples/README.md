# Examples

Worked examples for all twelve skills. They are not one pipeline: the
examples draw on several separate fictional projects, among them a night
market short, a refillable bottle clip, a seed library explainer, and a
bakery opening. Some examples share a project and say so; those can be
traced from one artifact to the next through the cross-references in each
file. The rest stand alone. Read the row for the skill you are learning,
then open the related files that example names in backticks, if it names
any.

| Example | Skill | What it shows | How to use it |
|---|---|---|---|
| `video-production-walkthrough.md` | `video-production` | One job from brief to delivery, gate by gate | Start here to see how the pack fits together |
| `production-intake.json` | `video-production` | The five intake answers as a file | Copy the shape for your own job record |
| `serial-episode-profile.md` | `video-production` | Beat map, clip budget, dub matrix for one narrated episode | Plan a serial episode before generating |
| `production-graph.json` | `video-production` | Typed nodes, ports, takes, explicit run scope | Validate it with the router skill's graph script |
| `episode-runtime-audit.md` | `story-and-shots` | Global bible, rhythm audit, shot table for 60 seconds | Prove the episode fits before generating |
| `model-routing-ledger.md` | `model-adapters` | Estimate, ceiling, actuals with retries counted | Price a run before confirming it |
| `localization-matrix.md` | `dialogue-and-audio` | Language versions by rung, casting, and status | Decide subtitles, dub, or lip-sync per market |
| `beat-sheet.md` | `story-and-shots` | Seven beats with seconds budgeted | Model for breaking a story before shot-listing |
| `storyboard.md` | `story-and-shots` | The same project boarded panel by panel | See how beats become shots with join notes |
| `character-reference-sheet.md` | `character-consistency` | Reference images plus the verbatim description block | Template for any recurring character or product |
| `asset-registry.json` | `character-consistency` | Registry entries for character, prop, location | Machine-readable partner to the reference sheet |
| `shot-brief.md` | `video-prompt-craft` | One finished 8-second brief, every slot filled | The standard a brief should meet before adapting |
| `json-prompt.json` | `video-prompt-craft` | The same brief as JSON | For pipelines and diffable revisions |
| `negative-prompt-hardening.md` | `video-prompt-craft` | A failed brief, defects named, hardened rewrite | Worked example of fixing prompts from evidence |
| `cinematic-setups.md` | `cinematic-direction` | Three camera and lighting setups, one subject | Pick a look by story job; reuse light, color, and style tokens, and lens and depth within the same setup; choose the camera move per shot |
| `voiceover-script.md` | `dialogue-and-audio` | Timed narration script with casting note | Write for the ear, budget the seconds |
| `subtitles.srt` | `dialogue-and-audio` | Subtitle file timed to the final cut | Format reference: numbering, timing, line breaks |
| `audio-mix-notes.md` | `dialogue-and-audio` | Track plan, levels, loudness target | Decide the mix before the session |
| `transcript-and-scoring.md` | `editing-existing-footage` | Transcript excerpt and candidate scoring table | Pick segments in the open before writing a plan |
| `edit-plan.json` | `editing-existing-footage` | Validated edit plan with rights and consent | Run it through the skill's validator script |
| `model-adapter-translation.md` | `model-adapters` | One brief translated for three models | See what changes per model and what must not |
| `veo-session-plan.md` | `muse-google-veo-web` | Clip list, attempt budget, session order | Plan spend before opening the browser |
| `muse-video-2-multishot.md` | `muse-video-2` | Timed three-shot prompt with dialogue and references | Copy the shot-spec shape for multi-shot clips |
| `muse-video-2-extension-chain.md` | `muse-video-2` | Six-hop chain plan with seam rules and cost ledger | Price a chain before starting it |
| `muse-video-2-edit-prompts.md` | `muse-video-2` | Edit prompts with keep-lists for existing footage | Restyle or swap without a reshoot |
| `qa-verdict-report.md` | `video-qa` | Ship, fix, and cut verdicts with frame evidence | The written record every clip should get |
| `assembly-commands.md` | `assembly-and-delivery` | Probe, trim, concat, loudness, verify, export | Command sequence for stitching passed clips |
| `delivery-checklist.md` | `assembly-and-delivery` | Export specs and the final gate checklist | Tick it on the exported files, not the session |
| `voice-consent-record.md` | `dialogue-and-audio` | Consent, casting, and license record for one cloned voice | File it before generating a single cloned line |
| `diarized-transcript.md` | `editing-existing-footage` | Two-speaker transcript with mapping, corrections, limits | Fill the Speaker column honestly |
| `workflow-lockfile.json` | `video-production` | Pinned engine, extensions, model hashes, seed | Make a node-graph take reproducible |

Two habits run through all of them. IDs travel within a project: the
bottle clip's shots keep their names (`bottle-01` to `bottle-04`) from the
walkthrough through the QA verdict to the assembly commands, and the night
market's asset ID (`mara-01`) is the same in the reference sheet, the
registry, and the shot brief. IDs do not carry across projects; the night
market material never becomes the bottle clips. And every number is
checkable: seconds add up, budgets have ceilings, loudness is measured on
the file. Examples that cannot be checked teach nothing.
