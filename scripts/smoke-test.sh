#!/bin/bash
# Smoke test for the video-qa and assembly helper scripts.
# Generates synthetic clips with ffmpeg, then exercises concat.py,
# contact_sheet.py, and the graceful-degradation path of identity_score.py.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CONCAT="$ROOT/skills/assembly-and-delivery/scripts/concat.py"
SHEET="$ROOT/skills/video-qa/scripts/contact_sheet.py"
SCORE="$ROOT/skills/video-qa/scripts/identity_score.py"
EDIT_PLAN="$ROOT/skills/editing-existing-footage/scripts/validate_edit_plan.py"
GRAPH="$ROOT/skills/video-production/scripts/validate_production_graph.py"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

pass() { echo "PASS: $1"; }
fail() { echo "FAIL: $1"; exit 1; }

echo "== 1. generate test clips =="
ffmpeg -y -v error -f lavfi -i "testsrc=duration=2:size=640x480:rate=30" \
  -pix_fmt yuv420p "$TMP/a.mp4"
ffmpeg -y -v error -f lavfi -i "testsrc=duration=2:size=640x480:rate=30" \
  -pix_fmt yuv420p "$TMP/b.mp4"
ffmpeg -y -v error -f lavfi -i "testsrc=duration=1:size=640x480:rate=30" \
  -f lavfi -i "sine=frequency=440:duration=1" -pix_fmt yuv420p \
  -shortest "$TMP/with-audio.mp4"

echo "== 2. concat.py happy path =="
python3 "$CONCAT" "$TMP/a.mp4" "$TMP/b.mp4" -o "$TMP/master.mp4" \
  | grep -q "^Done:" || fail "concat happy path"
pass "concat happy path"

echo "== 3. concat.py audio-mismatch gate =="
# NB: concat exits non-zero on mismatch by design; capture output first
# so `set -o pipefail` doesn't trip the check.
out=$(python3 "$CONCAT" "$TMP/a.mp4" "$TMP/with-audio.mp4" \
  -o "$TMP/nope.mp4" 2>&1 || true)
if echo "$out" | grep -q "MISMATCH"; then
  pass "audio-mismatch gate"
else
  fail "audio-mismatch gate (silent+audio clips must not concat)"
fi

echo "== 4. concat.py refuses output==input =="
out=$(python3 "$CONCAT" "$TMP/a.mp4" -o "$TMP/a.mp4" 2>&1 || true)
if echo "$out" | grep -q "refusing"; then
  pass "output==input guard"
else
  fail "output==input guard"
fi

echo "== 5. contact_sheet.py =="
python3 "$SHEET" "$TMP/master.mp4" -o "$TMP/sheet.jpg" --n 4 \
  | grep -q "^Wrote" || fail "contact sheet"
test -s "$TMP/sheet.jpg" || fail "contact sheet file empty"
pass "contact_sheet"

echo "== 6. contact_sheet.py rejects bad args =="
out=$(python3 "$SHEET" "$TMP/master.mp4" -o "$TMP/x.jpg" --n 0 2>&1 || true)
echo "$out" | grep -q "must be >= 1" || fail "--n 0 validation"
out=$(python3 "$SHEET" "$TMP/master.mp4" -o "$TMP/x.jpg" --cols 0 2>&1 || true)
echo "$out" | grep -q "must be >= 1" || fail "--cols 0 validation"
out=$(python3 "$SHEET" "$TMP/master.mp4" -o "$TMP/x.jpg" --thumb 0 2>&1 || true)
echo "$out" | grep -q "must be >= 1" || fail "--thumb 0 validation"
out=$(python3 "$SHEET" "$TMP/master.mp4" -o "$TMP/x.jpg" \
  --times "abc" 2>&1 || true)
echo "$out" | grep -q "comma-separated numbers" \
  || fail "--times validation"
pass "arg validation"

echo "== 7. identity_score.py arg validation and graceful without torch =="
# argparse validation runs before dependency loading, so the --frames
# check holds whether or not torch is installed.
out=$(python3 "$SCORE" --ref x --clips y --frames 0 --threshold 0.3 \
  2>&1 || true)
echo "$out" | grep -q "must be >= 1" || fail "--frames 0 validation"
pass "--frames validation"
if python3 -c "import torch" 2>/dev/null; then
  echo "SKIP: torch present (graceful path not testable here)"
else
  out=$(python3 "$SCORE" --ref x --clips y --threshold 0.3 2>&1 || true)
  echo "$out" | grep -q "pip install" || fail "graceful dep message"
  pass "graceful dep message"
fi

echo "== 8. edit plan validation =="
python3 "$EDIT_PLAN" "$ROOT/examples/edit-plan.json" \
  | grep -q "^Valid edit plan:" || fail "valid edit plan"
cat > "$TMP/bad-edit-plan.json" <<'JSON'
{
  "version": 1,
  "source": {"path": "talk.mp4", "duration_seconds": 120, "rights": "unknown"},
  "output": {
    "aspect_ratio": "9:16",
    "width": 1080,
    "height": 1080,
    "max_duration_seconds": 30
  },
  "segments": [
    {"id": "a", "start": 10, "end": 8, "purpose": "broken"},
    {"id": "a", "start": 20, "end": 55, "purpose": "too long"}
  ],
  "captions": {"mode": "burned-in", "max_chars_per_line": 32}
}
JSON
out=$(python3 "$EDIT_PLAN" "$TMP/bad-edit-plan.json" 2>&1 || true)
echo "$out" | grep -q "source.rights" || fail "edit plan rights check"
echo "$out" | grep -q "duplicate segment id" || fail "edit plan id check"
echo "$out" | grep -q "do not match aspect_ratio" \
  || fail "edit plan aspect check"
pass "edit plan validation"

echo "== 9. skill frontmatter names and example JSON =="
python3 - "$ROOT" <<'PY' || fail "frontmatter or example JSON check"
import json
import pathlib
import sys

root = pathlib.Path(sys.argv[1])
skills = sorted((root / "skills").glob("*/SKILL.md"))
if not skills:
    print("no skills found")
    sys.exit(1)
for skill in skills:
    lines = skill.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        print(f"{skill}: missing frontmatter")
        sys.exit(1)
    name = None
    closed = False
    for line in lines[1:]:
        if line.strip() == "---":
            closed = True
            break
        if line.startswith("name:"):
            name = line.split(":", 1)[1].strip().strip('"').strip("'")
    if not closed:
        print(f"{skill}: frontmatter never closes")
        sys.exit(1)
    if name != skill.parent.name:
        print(f"{skill}: name {name!r} != folder {skill.parent.name!r}")
        sys.exit(1)
examples = sorted((root / "examples").glob("*.json"))
if not examples:
    print("no example JSON found")
    sys.exit(1)
for example in examples:
    try:
        json.loads(example.read_text(encoding="utf-8"))
    except json.JSONDecodeError as err:
        print(f"{example}: invalid JSON: {err}")
        sys.exit(1)
print(f"{len(skills)} skills, {len(examples)} example JSON files OK")
PY
pass "frontmatter names and example JSON"

echo "== 10. production graph validation =="
python3 "$GRAPH" "$ROOT/examples/production-graph.json" \
  | grep -q "^Valid production graph:" || fail "valid production graph"
cat > "$TMP/bad-graph.json" <<'JSON'
{
  "version": 1,
  "revision": 2,
  "run_scope": {"node_ids": ["a"], "all": true},
  "nodes": [
    {"id": "a", "type": "video", "state": "ready"},
    {"id": "a", "type": "hologram", "state": "ready"},
    {"id": "b", "type": "editor", "state": "ready",
     "takes": [{"estimated_cost": 1}], "active_take": 5}
  ],
  "edges": [
    {"from": "a", "to": "b", "port": "clip"},
    {"from": "b", "to": "a", "port": "clip"},
    {"from": "a", "to": "ghost", "port": "clip"}
  ]
}
JSON
out=$(python3 "$GRAPH" "$TMP/bad-graph.json" 2>&1 || true)
echo "$out" | grep -q "duplicate node id" || fail "graph id check"
echo "$out" | grep -q "unknown node type" || fail "graph type check"
echo "$out" | grep -q "cycle" || fail "graph cycle check"
echo "$out" | grep -q "ambiguous" || fail "graph scope check"
echo "$out" | grep -q "active_take" || fail "graph take check"
# lockfile_revision became required at graph version 2. A version 1
# graph without it is an old graph, not a broken one, and must keep
# validating; the same graph at version 2 must not.
python3 - "$ROOT" "$TMP" <<'PYEOF'
import json
import pathlib
import sys

root, tmp = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
graph = json.loads((root / "examples/production-graph.json")
                   .read_text(encoding="utf-8"))
for node in graph["nodes"]:
    for take in node.get("takes", []):
        take.pop("lockfile_revision", None)
graph["version"] = 1
(tmp / "old-graph.json").write_text(json.dumps(graph), encoding="utf-8")
graph["version"] = 2
(tmp / "new-graph.json").write_text(json.dumps(graph), encoding="utf-8")
PYEOF
python3 "$GRAPH" "$TMP/old-graph.json" \
  | grep -q "^Valid production graph:" \
  || fail "version 1 graph without lockfile_revision"
if out=$(python3 "$GRAPH" "$TMP/new-graph.json" 2>&1); then
  fail "version 2 graph must require lockfile_revision"
fi
echo "$out" | grep -q "take needs lockfile_revision" \
  || fail "version 2 graph must require lockfile_revision"
# Take provenance and scope rules, one small graph per case. The
# helpers check the exit status as well as the message, so a
# validator that starts accepting a bad graph fails here instead
# of slipping through on output alone.
expect_graph_error() {
  if out=$(python3 "$GRAPH" "$1" 2>&1); then
    fail "$3 (validator accepted it)"
  fi
  echo "$out" | grep -q "$2" || fail "$3 (no '$2' in: $out)"
}
expect_graph_ok() {
  out=$(python3 "$GRAPH" "$1" 2>&1) \
    || fail "$2 (validator rejected it: $out)"
  echo "$out" | grep -q "^Valid production graph:" || fail "$2"
}
python3 - "$TMP" <<'PYEOF'
import json
import pathlib
import sys

tmp = pathlib.Path(sys.argv[1])
take = {
    "model": "model-x",
    "provider": "provider-y",
    "input_fingerprint": "sha256:abc123",
    "settings": {"seed": 7},
    "verdict": "ship",
    "lockfile_revision": None,
    "estimated_cost": 0.10,
    "actual_cost": 0.10,
}


def graph(version=2, take_value=None, scope=None, node_extra=None):
    node = {"id": "a", "type": "video", "state": "ready",
            "takes": [take if take_value is None else take_value],
            "active_take": 0}
    if node_extra:
        node.update(node_extra)
    return {"version": version, "revision": 1,
            "run_scope": scope or {"node_ids": ["a"]},
            "nodes": [node], "edges": []}


def changed(**changes):
    value = dict(take)
    value.update(changes)
    return value


def without(field):
    value = dict(take)
    del value[field]
    return value


cases = {
    # Must be rejected.
    "missing-verdict.json": graph(take_value=without("verdict")),
    "bad-model.json": graph(take_value=changed(model=123)),
    "bad-all.json": graph(scope={"node_ids": ["a"], "all": "yes"}),
    "bad-node-estimate.json": graph(
        node_extra={"estimated_cost": "cheap"}),
    "empty-scope.json": graph(scope={"node_ids": []}),
    "v2-bare-take.json": graph(take_value={}),
    "v1-bad-model.json": graph(version=1, take_value={"model": 123}),
    "missing-actual.json": graph(take_value=without("actual_cost")),
    # Must validate. Empty settings means provider defaults, a null
    # actual_cost means not reconciled yet, and an empty node_ids
    # next to all true is the all scope written out in full.
    "empty-settings.json": graph(take_value=changed(settings={})),
    "null-actual.json": graph(take_value=changed(actual_cost=None)),
    "all-scope.json": graph(scope={"node_ids": [], "all": True}),
    "v1-bare-take.json": graph(version=1, take_value={}),
    "node-estimate.json": graph(node_extra={"estimated_cost": 0.45}),
}
for name, value in cases.items():
    (tmp / name).write_text(json.dumps(value), encoding="utf-8")
PYEOF
expect_graph_error "$TMP/missing-verdict.json" "take verdict" \
  "version 2 take without verdict"
expect_graph_error "$TMP/bad-model.json" "take model" \
  "take with non-string model"
expect_graph_error "$TMP/bad-all.json" \
  "run_scope all must be true or false" "non-boolean all"
expect_graph_error "$TMP/bad-node-estimate.json" \
  "node estimated_cost" "node with non-numeric estimated_cost"
expect_graph_error "$TMP/empty-scope.json" "run_scope" \
  "empty node_ids without all"
expect_graph_error "$TMP/v2-bare-take.json" "take verdict" \
  "version 2 take missing provenance"
expect_graph_error "$TMP/v1-bad-model.json" "take model" \
  "version 1 take with broken model still checked"
expect_graph_error "$TMP/missing-actual.json" "take needs actual_cost" \
  "version 2 take missing actual_cost"
expect_graph_ok "$TMP/empty-settings.json" "empty settings object"
expect_graph_ok "$TMP/null-actual.json" "null actual_cost"
expect_graph_ok "$TMP/all-scope.json" "empty node_ids with all true"
expect_graph_ok "$TMP/v1-bare-take.json" \
  "version 1 take missing provenance"
expect_graph_ok "$TMP/node-estimate.json" "node estimated_cost"
pass "production graph validation"

echo ""
echo "ALL SMOKE TESTS PASSED"
