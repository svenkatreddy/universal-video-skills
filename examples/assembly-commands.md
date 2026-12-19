# Example: Assembly Commands (assembly-and-delivery)

The ffmpeg steps for the bottle clip from
`video-production-walkthrough.md`: four clips, one music bed, one ambience
bed, one master, two exports. Commands assume clips already passed QA and
share dimensions, frame rate, and codec. When they do not, normalize first;
the stitching reference in the skill covers the silent-clip and mismatch
cases.

## 1. Probe before stitching

```bash
for f in bottle-01.mp4 bottle-02.mp4 bottle-03.mp4 bottle-04.mp4; do
  ffprobe -v error -show_entries format=duration \
    -show_entries stream=width,height,r_frame_rate,codec_name \
    -of compact "$f"
done
```

All four should agree: 1080x1920, 30 fps, same codec. One odd clip gets
transcoded to match before it joins, not forced in.

## 2. Trim to plan

```bash
ffmpeg -i bottle-01.mp4 -t 7 -c copy bottle-01-trim.mp4
ffmpeg -i bottle-04.mp4 -ss 1 -t 7 -c copy bottle-04-trim.mp4
```

Stream copy is fast but cuts on keyframes. If a trim lands visibly late,
re-encode that clip instead of accepting the wrong frame.

## 3. Concat

The pack ships a helper that gates on matching streams:

```bash
python3 skills/assembly-and-delivery/scripts/concat.py \
  bottle-01-trim.mp4 bottle-02.mp4 bottle-03.mp4 bottle-04-trim.mp4 \
  -o picture.mp4
```

It refuses silent-plus-audio mixes on purpose. Fix the odd clip, do not
work around the gate.

## 4. Lay music and ambience, set loudness

The walkthrough's sound plan is a licensed music bed with tap and train
ambience under it, plus the cap click added in post. Those live in
`ambience-bed.wav`, mixed under the music here. The clips' own generated
audio is not mapped: it was muted at the mix stage and rebuilt from real
effects, so nothing intended is lost by leaving it out.

```bash
ffmpeg -i picture.mp4 -i music-bed.wav -i ambience-bed.wav \
  -filter_complex "[2:a]volume=-12dB[amb]; \
    [1:a][amb]amix=inputs=2:normalize=0, \
    loudnorm=I=-14:TP=-1:LRA=11[a]" \
  -map 0:v -map "[a]" -c:v copy -shortest master.mp4
```

## 5. Verify the file you made

```bash
ffprobe -v error -show_entries format=duration \
  -show_entries stream=codec_type,width,height,r_frame_rate \
  -of default=noprint_wrappers=1 master.mp4
ffmpeg -i master.mp4 -af loudnorm=print_format=json -f null -
```

Expected: 30 seconds, 1080x1920, 30 fps, one video and one audio stream,
integrated loudness near -14 LUFS. Then watch the joins at full size.
Numbers pass files that eyes would fail.

## 6. Exports

```bash
# Vertical master as delivered
ffmpeg -i master.mp4 -c:v libx264 -crf 18 -preset slow \
  -c:a aac -b:a 160k bottle-9x16.mp4

# Square cut for feeds that crop
ffmpeg -i master.mp4 -vf "crop=1080:1080:0:420" \
  -c:v libx264 -crf 18 -preset slow -c:a aac -b:a 160k bottle-1x1.mp4
```

Check the square crop by eye before shipping. A center crop that beheads
the subject is a spec-compliant failure.
