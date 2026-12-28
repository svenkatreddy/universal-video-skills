# Episode Runtime Audit

One 60 second vertical episode, proved on paper before generation.
The same night market project as the other examples.

## Global bible

- Aspect 9:16, target 60 seconds, faces in the upper two thirds,
  bottom fifth clear for subtitles.
- Style lock: warm practical light, teal and rust palette, gentle
  grain. One preset, named `market-night`, removable as a block.
- Entities: mara-01 (lead, warm alto voice) and market-location-01
  (location), both already in `asset-registry.json`; theo-01 (rival
  vendor, dry tenor), door-voice-01 (unseen speaker behind the door, low
  unhurried voice, identity withheld until next episode), stranger-01
  (the stranger Mara gives the key to, seen in shots 07 and 08), and
  brass-key (prop), all new this episode. The door voice is locked
  before generation and cast in every dub; being unseen makes the voice
  the whole character.
- Preserved verbatim, hook line: "This key was buried with my mother."
  Cliffhanger line, spoken from inside the door: "You took long enough,
  Mara." Neither line gets paraphrased in a prompt or a dub.
- Registry status: theo-01, door-voice-01, stranger-01, and brass-key
  have no registry entry or reference image yet. All four get frozen
  descriptions and reference assets (a locked voice for door-voice-01)
  before generation; until then reference preflight fails and no shot
  that cites them is ready, whatever the runtime math says.

## Rhythm audit

| Beat | Seconds | Job |
|---|---:|---|
| Hook: key turns in a lock that is not hers | 4 | contradiction plus sharp line |
| Mara pockets the key, stall lights die | 7 | stakes rise |
| Theo names the price of silence | 8 | status flip |
| Chase through closing stalls | 12 | escalation, no filler |
| Key fits the wrong door, alarm wakes | 9 | clue lands |
| Mara chooses the stranger over the key | 11 | character turn |
| Cliffhanger: the door opens from inside | 9 | mid-revelation exit |
| Total | 60 | matches target, delta 0 |

A/B sibling for the hook shot is generated for comparison and does
not count toward the 60 seconds.

## Shot table

Nine shots for seven beats: the chase and the character turn split in
two, the rest run one shot per beat. Seconds sum to the rhythm audit
above, beat by beat.

| Shot | Beat | Sec | Scale and camera | Refs | Dialogue | Sound | Keyframe prompt | Motion prompt | Tier |
|---|---|---:|---|---|---|---|---|---|---|
| 01 | Hook | 4 | close-up, slow push-in | mara-01, brass-key | "This key was buried with my mother." (7 words, fits 4s) | lock click, market hush | Mara's hand turning the brass key in a stall lock, market-night style | slow push-in as the key turns and stops | hero |
| 02 | Lights die | 7 | wide, locked off | mara-01, market-location-01 | none | power sag, distant bell | Mara small in the market alley, stall lights lit, market-night style | lights die stall by stall, Mara does not move | standard |
| 03 | Theo's price | 8 | over-shoulder two-shot | mara-01, theo-01 | "Silence costs more after dark, Mara." (6 words, fits) | stall shutters | Theo facing Mara across a dark stall counter, market-night style | Theo leans in on the line, Mara holds still | standard |
| 04 | Chase | 6 | tracking, waist height | mara-01, market-location-01 | none | shutters, crates, breath | Mara mid-stride between closing stalls, market-night style | tracking alongside her, stalls sliding past | standard |
| 05 | Chase | 6 | tracking, reverse angle | mara-01, theo-01, market-location-01 | none | footsteps on wet stone | Theo cutting through a side alley toward Mara, market-night style | tracking with Theo, Mara crossing ahead of him | standard |
| 06 | Wrong door | 9 | medium, slow dolly in | mara-01, brass-key | none | key scraping, alarm waking | Mara at a plain door, brass key raised, market-night style | dolly in as the key refuses, alarm light starting; 8s generation plus 1s held frame in the edit | standard |
| 07 | Character turn | 6 | medium three-shot | mara-01, theo-01, stranger-01, brass-key | "Go. I'll hold them here." (5 words, fits) | alarm under, market hush | Mara between Theo and the stranger (stranger-01), brass key lowered, market-night style | Mara steps across Theo's path as she speaks | standard |
| 08 | Character turn | 5 | close-up, locked off | mara-01, stranger-01, brass-key | none | key changing hands, footsteps leaving | Mara's hand giving up the brass key, market-night style | hand opens, key taken, her fingers stay open a beat | standard |
| 09 | Cliffhanger | 9 | medium, locked off | mara-01, door-voice-01, market-location-01 | "You took long enough, Mara." (5 words, fits), from inside the door | door latch, silence after | Mara facing the closed door in the dark alley, market-night style | door opens from inside on the line, cut before anyone is seen; 8s generation plus 1s held frame in the edit | hero |

Dialogue check: at 2.2 to 2.8 words per second, every line fits its
shot with room for a reaction beat. Shots with no dialogue are marked
none rather than left blank, so a missing line cannot hide in an empty
cell.

## Verdict before spend

Runtime sums to target: 60 seconds across nine shots, matching the
rhythm audit beat by beat. Every shot names its references, prompts,
and tier. Two shots are hero tier (01 hook, 09 cliffhanger), the other
seven standard, which is the split the routing ledger prices. The
episode is not proven ready to generate yet: theo-01, door-voice-01,
stranger-01, and brass-key still need registry entries and reference
assets, and the estimate in the routing ledger still needs
confirmation. Generation waits for both.
