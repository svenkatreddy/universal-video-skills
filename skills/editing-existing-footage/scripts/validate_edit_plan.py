#!/usr/bin/env python3
"""Validate a small JSON edit plan before rendering.

The checks are deliberately boring: stated rights, sane segment times,
caption coverage, total duration, and an output size that matches the
stated aspect ratio. Catching these here is cheaper than catching them
after a render.
"""

import argparse
import json
import math
import sys
from pathlib import Path

RIGHTS = {"owned", "licensed", "permission", "public-domain"}
CAPTION_MODES = {"burned-in", "sidecar", "none"}


def is_number(value):
    if isinstance(value, bool):
        return False
    if isinstance(value, int):
        return True
    return isinstance(value, float) and math.isfinite(value)


def parse_ratio(value, errors):
    if not isinstance(value, str) or ":" not in value:
        errors.append("output.aspect_ratio must look like '9:16'")
        return None
    left, right = value.split(":", 1)
    try:
        width = float(left)
        height = float(right)
    except ValueError:
        errors.append("output.aspect_ratio must use numbers, like '9:16'")
        return None
    if not math.isfinite(width) or not math.isfinite(height) \
            or width <= 0 or height <= 0:
        errors.append("output.aspect_ratio values must be positive")
        return None
    return width / height


def validate(plan):
    errors = []
    if not isinstance(plan, dict):
        return ["edit plan must be a JSON object"], 0.0

    if plan.get("version") != 1 or isinstance(plan.get("version"), bool):
        errors.append("version must be 1")

    source = plan.get("source")
    if not isinstance(source, dict):
        errors.append("source must be an object")
        source = {}
    if not isinstance(source.get("path"), str) or not source["path"].strip():
        errors.append("source.path must be a non-empty string")
    rights = source.get("rights")
    if not isinstance(rights, str) or rights not in RIGHTS:
        errors.append(
            "source.rights must be one of: " + ", ".join(sorted(RIGHTS))
        )
    for field in ("consent", "processing"):
        value = source.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"source.{field} must be a non-empty string")
    source_duration = source.get("duration_seconds")
    if not is_number(source_duration) or source_duration <= 0:
        errors.append("source.duration_seconds must be a positive number")
        source_duration = None

    output = plan.get("output")
    if not isinstance(output, dict):
        errors.append("output must be an object")
        output = {}
    ratio = parse_ratio(output.get("aspect_ratio"), errors)
    width = output.get("width")
    height = output.get("height")
    if not isinstance(width, int) or isinstance(width, bool) or width <= 0:
        errors.append("output.width must be a positive integer")
    if not isinstance(height, int) or isinstance(height, bool) or height <= 0:
        errors.append("output.height must be a positive integer")
    if ratio and isinstance(width, int) and isinstance(height, int) \
            and width > 0 and height > 0:
        if abs((width / height) - ratio) > 0.01:
            errors.append("output width and height do not match aspect_ratio")
    max_duration = output.get("max_duration_seconds")
    if max_duration is not None and (
        not is_number(max_duration) or max_duration <= 0
    ):
        errors.append("output.max_duration_seconds must be positive")
        max_duration = None

    captions = plan.get("captions", {})
    if not isinstance(captions, dict):
        errors.append("captions must be an object when present")
        captions = {}
    caption_mode = captions.get("mode", "none")
    if not isinstance(caption_mode, str) or caption_mode not in CAPTION_MODES:
        errors.append(
            "captions.mode must be one of: " + ", ".join(sorted(CAPTION_MODES))
        )
        caption_mode = "none"
    max_chars = captions.get("max_chars_per_line")
    if max_chars is not None and (
        not isinstance(max_chars, int)
        or isinstance(max_chars, bool)
        or max_chars < 8
    ):
        errors.append("captions.max_chars_per_line must be an integer >= 8")
        max_chars = None

    audio = plan.get("audio", {})
    if not isinstance(audio, dict):
        errors.append("audio must be an object when present")
        audio = {}
    loudness = audio.get("loudness_lufs")
    if loudness is not None and (
        not is_number(loudness) or loudness < -24 or loudness > -8
    ):
        errors.append("audio.loudness_lufs must be between -24 and -8")

    segments = plan.get("segments")
    if not isinstance(segments, list) or not segments:
        errors.append("segments must be a non-empty list")
        return errors, 0.0

    seen_ids = set()
    previous_end = None
    total = 0.0
    for index, segment in enumerate(segments, start=1):
        label = f"segment {index}"
        if not isinstance(segment, dict):
            errors.append(f"{label} must be an object")
            continue
        segment_id = segment.get("id")
        if not isinstance(segment_id, str) or not segment_id.strip():
            errors.append(f"{label} needs a non-empty id")
        elif segment_id in seen_ids:
            errors.append(f"duplicate segment id: {segment_id}")
        else:
            seen_ids.add(segment_id)
            label = f"segment {segment_id}"

        start = segment.get("start")
        end = segment.get("end")
        if not is_number(start) or not is_number(end):
            errors.append(f"{label} needs numeric start and end times")
            continue
        if start < 0:
            errors.append(f"{label} starts before zero")
        if end <= start:
            errors.append(f"{label} must end after it starts")
            continue
        if previous_end is not None and start < previous_end:
            errors.append(
                f"{label} overlaps or runs before the previous segment"
            )
        previous_end = max(previous_end or end, end)
        if source_duration is not None and end > source_duration:
            errors.append(f"{label} ends after the source duration")
        total += end - start

        purpose = segment.get("purpose")
        if not isinstance(purpose, str) or not purpose.strip():
            errors.append(f"{label} needs a purpose")

        caption = segment.get("caption")
        if caption_mode in {"burned-in", "sidecar"}:
            if not isinstance(caption, str) or not caption.strip():
                errors.append(f"{label} needs caption text")
            elif max_chars:
                for line in caption.splitlines():
                    if len(line) > max_chars:
                        errors.append(
                            f"{label} caption line is longer than "
                            f"{max_chars} characters"
                        )
                        break

    if max_duration is not None and round(total, 6) > max_duration:
        errors.append(
            f"segments total {total:.1f}s, over the {max_duration:g}s limit"
        )
    return errors, total


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", help="path to the edit plan JSON file")
    args = parser.parse_args()

    path = Path(args.plan)
    try:
        plan = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"error: no such file: {path}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"error: invalid JSON: {exc}", file=sys.stderr)
        return 2

    errors, total = validate(plan)
    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 2

    count = len(plan["segments"])
    print(f"Valid edit plan: {count} segments, {total:.1f}s total")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
