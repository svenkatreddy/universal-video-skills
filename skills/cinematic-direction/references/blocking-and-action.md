# Blocking, Action, and 3D Previz

Generators make shots. Blocking makes a scene. Before cutting a scene
into shots, walk it as one continuous performance, and before paying
for action or multi-angle coverage, consider whether a cheap spatial
plan would prevent expensive confusion.

## Walk the scene first

For each scene, write the continuous performance before the shot list:

- Where each person starts: posture, intent, eyeline, what they hold.
- The path they travel and who owns each prop at each moment.
- The silent-readable physical event: what a muted viewer sees happen.
- The exit state: positions, eyelines, and feelings the next scene
  inherits.

If the scene only works as talking heads in a row, it does not work.
Give hands a job, give the room a geography, and let a visible
consequence land before anyone explains it. Reactions are timed
events, not decoration: strike, witness reaction, then the line.

Six checks while directing:

1. Blocking verbs: every person is doing something nameable.
2. Eyelines match across cuts, and micro-expressions carry the turn.
3. Consequences are visible, with reactions timed to them.
4. Shot sizes alternate on purpose; camera moves are motivated.
5. Continuity holds: wardrobe, props, screen direction, light.
6. Timing comes from performance, not from a fixed seconds-per-shot
   habit.

## Visual prompt versus motion prompt

Split the two jobs. The visual prompt freezes the opening beat before
action starts: who, where, wardrobe, light, framing, the held moment.
The motion prompt is a concrete action chain: gesture, contact,
witness reaction, end state. Mixing them produces clips that start
mid-gesture with the wrong faces. Freeze the start, then choreograph
the change.

Cut points come in three kinds, and naming the kind prevents mushy
joins: same-position continuation (time passes, framing holds),
reverse or angle change (new information, same moment), and scene or
time jump (new place or hour, bridged by sound or a match cut).

## Action choreography

- **Protect the axis.** Give each subject an established screen
  direction and hold it across cuts. In a chase, pursuer and pursued
  travel the same way across the frame, shot after shot, or the
  geography collapses into opposing traffic. In a fight, opponents
  hold their sides of the frame the same way. Crossing the
  180-degree line is a deliberate reversal, bridged by an orbit, a
  neutral shot, or movement the audience can follow, never an
  accident of the next generation.
- **Three beats per exchange.** Anticipation: weight shifts, a foot
  plants, a breath. Impact: the strike, with debris or motion blur
  selling force. Follow-through: recoil, dust settling, eyelines
  locking for the next exchange. A five second shot holds one
  exchange well; chaining extensions holds a combination.
- **Keyframe pairs for control.** For a precise move, generate the
  start and end frames first. Where the selected model supports a
  first-last-frame mode, let that mode connect them. Check the
  model's adapter sheet for its supported modes first, and verify
  against current model docs before planning around a mode; modes
  vary by backend, and a sheet that does not record one has not
  promised it. Where the model does not support it, animate the
  start frame with image-to-video and describe the end state in
  the motion prompt, or cut to the end frame as its own shot. Either
  way it is far cheaper than re-rolling full video until the move
  accidentally happens.
- **Sound sells contact.** Every strike, landing, and fabric snap
  gets a timed effect. Muted action reads as dancing.
- **Keep it stylized and bloodless** unless the brief truly requires
  otherwise, and check platform rules before generating, not after.

## 3D white-box previz

When several shots share one space, a crude 3D blockout pays for
itself. Build the set from plain boxes and cylinders at real scale,
place stand-in figures, pin camera positions, and render stills from
each planned angle. Those renders become composition references for
keyframes, so the doorway stays on the same wall in every shot and
the window light comes from one direction all scene.

Rules that keep previz cheap and useful:

- Gray boxes and flat materials. The render answers where, not what
  it looks like. Six flat material tones are plenty to separate
  floor, walls, trim, props, and glass for the image model.
- One set, many angles. The value is spatial consistency across cuts,
  not a pretty render.
- Camera pins carry focal length and height, so the keyframe prompt
  inherits real numbers instead of adjectives.
- A start-angle and end-angle pair can drive a perspective-transition
  shot that a text prompt would fumble.
- Any 3D tool works, including a scene sketched in a free modeler or
  even a measured floor plan with camera marks. The discipline is the
  point, not the software. Check the license of whatever tool you
  adopt before bundling it into a product or a client deliverable.

Previz is a means to fewer re-rolls. If the scene is one person at a
table, skip it and spend the time on the performance.
