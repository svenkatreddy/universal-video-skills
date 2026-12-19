# Casting and Entity Locks

Consistency is a casting decision made before generation, not a fix
applied after drift. Extract every recurring entity from the script,
lock what makes it recognizable, and inject that lock into every
downstream image and video prompt. This file extends the asset
registry with casting discipline.

## Extract entities first

Read the script and list entities by type: characters, locations,
props, wardrobe pieces, products, and recurring style elements. Each
entity gets an ID, a one-line description, its reference assets, and
where it appears. Anything that appears twice is an entity. Anything
named in dialogue is an entity even if it appears once, because the
audience will look for it.

## Three invariants per lead

Each lead character gets three unmistakable visual invariants, chosen
so no two characters can be confused at thumbnail size:

1. A hair or head silhouette.
2. A signature garment with a fixed color and material.
3. One prop, scar, accessory, or marking that is always present.

Invariants travel with every shot that uses the character, in the
form the mode accepts: pasted verbatim into a text-to-video prompt, or
carried by the reference image in image-to-video and reference modes,
where the prompt names them only as what must hold during the motion.
If a generated shot loses an invariant, it fails QA even if
it is beautiful. Supporting characters get at least one invariant;
background crowds get a palette and a density, not faces.

## The turnaround sheet

One reference image per lead, built to a spec so models can use it:

- Neutral gray background, even soft light, no dramatic shadows.
- Full-body front, three-quarter, and back views in one frame, plus a
  neutral portrait inset.
- Wardrobe exactly as locked, invariants clearly visible.
- Wide enough aspect ratio that views are not cropped or squeezed.

Importing a real person's photo as a casting reference needs their
permission for this use, recorded with the entity. A photo you found
is not a casting decision; it is a rights problem.

## The lock and how it travels

The project lock is a small record: entity IDs in scope, the shared
style prompt, the palette, and the reference asset for each entity.
Every downstream generation that uses a locked entity receives the
relevant slice, shaped by the selected mode's input contract:
identity text for text-to-video, which takes no reference images;
reference images plus motion and preserve notes for image-to-video
and reference modes that accept them. Never wire a reference image
into a mode that cannot take one. A pure one-off shot with no
recurring entity needs no lock at all, which is what keeps the fast
track fast. When the lock changes, downstream nodes are stale (see
the production graph reference in `video-production`) and get
re-run or explicitly accepted. Editing a lock silently mid-episode is how a character
changes coats between scenes.

Voice is part of casting. One locked voice per speaker, recorded in
the same entity record, with pronunciation notes for names and
invented words. Distinct voices per character matter more than
beautiful voices; the audience tracks who is speaking by ear.

## Locations and props

Locations get invariants too: the window wall, the counter shape, the
sign that must never be readable text. Props get a scale anchor (next
to a hand, on the table) because generators resize objects freely.
Wardrobe is registered per character per story day, so continuity
checks have something to check against.

## Products: geometry fidelity

For a product, the source photo is wired into every edit and
reference-to-video generation, with an explicit instruction to keep
silhouette, label layout, proportions, and finish. Prompt wording
alone does not guarantee fidelity, so QA compares the output against
the source side by side; a warped label fails the shot.

Three standard angles cover most commercial needs: a hero
three-quarter studio shot with negative space for brand text, a macro
material detail, and a lifestyle context shot. Upscale the chosen
still before animating it. Slow, stabilized moves only; a product
spinning like a coin reads as a toy.

## Casting sheet shape

```text
id: mara-01
role: lead, night market vendor
invariants: cropped silver hair; rust-red canvas apron; brass key on cord
wardrobe: apron over dark teal shirt, story days 1 to 3
voice: warm alto, unhurried; name pronounced MAH-rah
references: turnaround sheet, portrait inset, apron detail
permission: original character, no likeness used
```

If the sheet cannot be filled in, the character is not cast yet, and
generating shots of them is spending money on a stranger.
