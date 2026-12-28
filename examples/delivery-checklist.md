# Example: Delivery Checklist and Export Specs (assembly-and-delivery)

The last gate, written down. Specs below are working defaults, not
promises: platforms change limits without asking, so verify against the
platform's current help page before a big delivery.

## Export specs

| Target | Size | Frame rate | Video | Audio | Notes |
|---|---|---|---|---|---|
| Vertical social | 1080x1920 (9:16) | 30 fps | H.264, CRF 18 or about 12 Mbps | AAC 160 kbps | Keep key action inside the center safe area; platform buttons cover the edges |
| Widescreen web | 1920x1080 (16:9) | 30 fps | H.264, CRF 18 or about 16 Mbps | AAC 192 kbps | Upload the master, let the platform make smaller versions |
| Square feed | 1080x1080 (1:1) | 30 fps | H.264, CRF 18 | AAC 160 kbps | Crop by eye, never blind center crop |
| Archive master | Source size | Source rate | ProRes or CRF 12 H.264 | PCM or AAC 320 kbps | The file future re-edits come from; keep it |

Loudness: -14 LUFS integrated, true peak -1 dB, for web and social.
Broadcast and cinema targets are stricter and different; do not reuse
these numbers there.

## Checklist

Picture:

- [ ] Duration matches the plan within half a second
- [ ] Dimensions and frame rate match the target row above
- [ ] First and last frames are intentional, not half a transition
- [ ] Every join watched at full size, sound on, two seconds on each
      side of the cut, where tail_decay shows, the last seconds of a
      clip falling apart
- [ ] No unapproved watermark, draft overlay, or generator logo left in
      frame; an intentional brand watermark stays only if it was planned

Sound:

- [ ] Loudness measured on the exported file
- [ ] Voice clear on phone speakers at low volume
- [ ] Music license filed and covers these platforms
- [ ] No clipped peaks, no silent gaps that were not planned

Text:

- [ ] Subtitle file timed to this cut, not an earlier one
- [ ] On-screen text readable at phone size, spelled right
- [ ] Title, description, and credits written in plain words

Honesty:

- [ ] Known limits stated to whoever asked: what the model could not do,
      what was fixed in post, what to watch for
- [ ] Source clips, briefs, verdicts, and the intake record kept with
      the project so the cut can be rebuilt

A delivery with every box ticked can still be a bad video. The checklist
only promises it is the video you meant to ship, in the shape each
platform asked for.
