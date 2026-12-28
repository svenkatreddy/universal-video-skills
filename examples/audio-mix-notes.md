# Example: Audio Mix Notes (dialogue-and-audio)

Mix notes for the seed library explainer: one voiceover, one music bed,
light room tone, and Foley timed to picture. Written before the mix so
the session is execution, not exploration.

## Tracks

| Track | Source | Job |
|---|---|---|
| Voice | Narrator recording, dry, close mic | Carries every word; nothing competes with it |
| Music | Licensed acoustic guitar loop | Warmth and pace; sits under, never leads |
| Room tone | Neutral room tone, one continuous bed | Place. Kept low and continuous under the whole cut |
| Foley | Drawer slides, paper envelopes, timed to picture | Confirms what the picture shows; separate track so hits can be balanced on their own |

## Levels

- Voice peaks around -6 dB, average speech near -16 LUFS before the
  final loudness pass.
- Music ducked 10 to 12 dB under speech, easing back up in the pauses
  and the final 4 seconds.
- Room tone 18 dB under the voice. If a listener can name the room tone,
  it is too loud.
- Foley is not bound by the room-tone level. Each hit is set against the
  picture by ear: the drawer slide should register as an event, then get
  out of the way of the line. Peaks stay under the voice.
- Final master: -14 LUFS integrated, true peak ceiling -1 dB. That suits
  the common social and web platforms; broadcast targets differ, so check
  the delivery spec before reusing these numbers.

## Moves worth writing down

- Drawer slide sound effect lands on the first line, not before it. The
  picture opens the drawer; the sound confirms it. The first line starts
  at 0.5 seconds, after the master head fade below has finished, so the
  fade does not eat the first word and the drawer still lands with it.
- Music dips a touch deeper under "kept in envelopes", the slowest line.
  Space around the sentence is the emphasis.
- No reverb on the voice. The room tone already places it; added
  reverb makes narration sound like a station announcement.
- Fade music out over the last 2 seconds. Hard cuts on music read as
  mistakes even when they are choices.
- Put a short fade on the master itself, head and tail, 10 frames each
  at 30 fps, which is about 0.33 seconds each. The voice starts at
  0.5 seconds, after the head fade, for the reason above. The music fade
  does not cover voice or room tone, and a hard start or a clipped tail
  is the first thing a listener hears.

## Checks before delivery

1. Listen on phone speakers at low volume. If words survive that, they
   survive most rooms.
2. Listen with picture off. Pauses should feel paced, not empty.
3. Measure loudness on the rendered file, not the session. Exports lie;
   files do not.
4. Confirm the music license covers the platforms in the delivery list,
   and file the license next to the project.
