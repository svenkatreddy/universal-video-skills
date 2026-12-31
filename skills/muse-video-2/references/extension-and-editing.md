# Extension and Editing

Two different operations share one model. Confusing them is the most
common early mistake, so name the operation in the first line of the
prompt.

## Extension: continue the clip

Extension takes the last frame of a previous clip and generates the
next segment, 4 to 30 seconds, returning only the new part. Chain hops
to build past 30 seconds. There is no published cap on chain count;
drift is the practical cap.

What works:

- Open with the relationship: "Continue seamlessly from @Video1" for
  one unbroken shot, or "Hard cut to a new angle" when the join should
  read as a cut. Unstated joins land somewhere in between.
- End each segment on a stable frame: settled pose, camera at rest,
  nothing mid-gesture. A stable last frame is a clean handoff; a frame
  caught mid-motion smears into the next segment.
- Re-send character sheets and voice samples on every hop. Identity,
  color, and audio drift a little per handoff, and references are the
  brake. Note that some partner surfaces cannot attach references on
  extension; the API can. Check your surface before planning a chain.
- Chain with the previous segment itself, not a bare ID. On the API
  that is `previous_video`, sent as a `video_url`, `file_id`, or
  `video_id`. App surfaces may hand back a snapshot ID instead; use
  it only where that surface documents it as a resume point, and do
  not carry an ID from one surface to another. Either way, say in
  the prompt which part of the whole piece this segment is ("part 2
  of 3, seconds 20 to 40, same people, same room, same light").
  Write only this segment's shots, not the whole film again. The
  previous segment carries context the prompt cannot, but it does
  not replace the references above.
- If identity still drifts with both in place, look at where. Drift
  that grows inside a segment means shorter hops. Drift that jumps
  at each handoff means the opposite: fewer, longer extensions, so
  there are fewer handoffs to drift across.
- Restate the sound bed every hop. Music restarts, ambience shifts,
  and silence fills in unless forbidden again.
- Plan hop length around 10 seconds. Longer hops drift more and cost
  more to redo when the tail goes wrong.

Cost: input and output both bill. A 60 second piece built as six
10 second hops bills roughly 110 seconds of video once input segments
are counted, about $8.80 before retakes at $0.08 per second (rate
verified 2026-12-17; see `cost-and-surfaces.md` and verify before
quoting). Price the chain, not the clip.

QA the seams specifically: last frame of one segment against first
frame of the next, color and costume continuity, audio level and room
tone across the join. A seam you cannot see at full speed is a seam
that passes.

## Editing: change the clip you have

Consent gate first. Editing uploads existing footage to Meta or a
partner surface, and so does sending it as an extension reference.
Before any of it leaves your machine, record the basis for using the
footage (`source.rights`: owned, licensed, permission, or
public-domain), consent from the people in it (`source.consent`), and
the destination it may be sent to for processing
(`source.processing`), the same record `editing-existing-footage`
step 1 requires and its edit-plan validator enforces. If any of it is
unclear, stop and clear it. Convenience is not permission.

Editing is the strongest mode in early testing. Send reference video
plus a stated change: look, objects, people, camera, motion, sound, or
a full restyle. Output length follows the duration you set, not the
source length. Audio is regenerated unless the prompt keeps the
original.

The prompt shape that works:

1. "Edit @Video1. Do not continue it."
2. The change, stated plainly: "Flood the studio floor with ankle-deep
   water reflecting the lights."
3. The keep-list: "Keep the same woman, same timing, same camera move,
   same dialogue and original audio."
4. Exclusions: "No new people. No text."

Whole-clip edits hold together better than surgical ones. Asking for a
new environment, season, wardrobe, or camera path works. Asking to fix
one hand in one second often redraws more than asked; hands and
clothing details are the usual collateral, and the voice sometimes
gets redone despite the keep-list. When the voice matters, strip the
edited clip's audio and re-lay the original in post.

Good uses beyond fixes:

- Restyle a previs or rough phone shot into the target look
- Swap product, signage, or wardrobe without a reshoot
- Reframe performance into a new setting for a variant cut
- Change time of day or weather across a whole scene

## Which operation when

| Need | Operation |
|---|---|
| More seconds of the same shot | Extension, seamless |
| Next shot, same scene and cast | Extension with hard cut, or a fresh clip with references |
| Same performance, different world | Edit |
| Fix a defect in one clip | Regenerate that clip; edit only if the take is irreplaceable |
| New scene, new cast | Fresh generation |

## Input format checklist

Before sending video in: MP4 or MOV, exactly an output size for the
chosen ratio, exactly 24 frames per second, no rotation metadata, each
clip at least 4 seconds, total input at most 30 seconds. Convert with
ffmpeg and probe the result. A rejected upload costs a round trip; a
wrong-size input that slips through costs a generation.
