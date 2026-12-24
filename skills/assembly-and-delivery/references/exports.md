# Platform Exports

One master, many shapes. The master is 16:9 at full quality; everything else
is derived. Never upscale, never export from an export.

## The master

- **Codec:** H.264 (`libx264`), `yuv420p`, for compatibility; H.265 if size
  matters more than compatibility.
- **Bitrate:** 12–20 Mbps for 1080p masters. Masters are for archiving and
  deriving. Don't starve them.
- **Audio:** AAC, 48kHz, 320kbps stereo.

## Social crops

**9:16 (Shorts/Reels/TikTok).** Center-crop the 16:9 master, sized to
the master's height so nothing is upscaled. For a 1920x1080 master:

```bash
ffmpeg -i master.mp4 -vf "crop=608:1080:656:0" -c:v libx264 \
       -b:v 8M -c:a aac short-916.mp4
```

For a native 720p master (1280x720, what some generators deliver),
the same crop at that height:

```bash
ffmpeg -i master.mp4 -vf "crop=404:720:438:0" -c:v libx264 \
       -b:v 8M -c:a aac short-916.mp4
```

Crop width is height times 9/16, rounded down to an even number, and
the x offset centers it. A 1080-tall crop filter on a 720p master
fails outright; match the preset to the source instead of scaling the
source up to the preset.

But check every shot after cropping. The interesting thing is often not in
the center. For shots where it isn't, reframe per shot (crop offsets differ)
and concat the reframed clips. AI footage framed for 16:9 rarely survives a
blind center crop.

**1:1 (feed posts).** Same idea, square crop. Check faces.

**Bitrates for delivery:** 8–12 Mbps for 1080p uploads. Platforms recompress
anyway; give them enough to work with.

## Subtitles per export

- YouTube: upload the `.srt` sidecar.
- Shorts/Reels/TikTok: burn them in. These players are unreliable with
  sidecars, and most viewers watch muted.

## The export checklist

- [ ] Master plays end to end, no glitches at joins
- [ ] Each crop checked shot by shot (nothing important cropped out)
- [ ] Subtitles present and timed on every export
- [ ] Loudness sane on a phone speaker
- [ ] File names carry version and aspect: `night-market-v3-916.mp4`
