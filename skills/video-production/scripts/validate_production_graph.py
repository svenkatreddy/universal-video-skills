#!/usr/bin/env python3
"""Validate a production graph before any paid generation runs.

The graph is the plan: typed nodes, ported edges, take history, and an
explicit run scope. Catching a missing reference, a cycle, or an
ambiguous scope here costs nothing. Catching them at the provider
costs money and a confusing error.
"""

import argparse
import json
import math
import sys
from pathlib import Path

NODE_TYPES = {
    "text", "script", "director", "image", "video", "audio",
    "editor", "stage3d",
}
PORTS = {
    "first_frame", "end_frame", "reference", "voiceover", "music",
    "effect", "clip", "script", "prompt",
}
STATES = {"missing", "ready", "in_flight", "stale", "verified"}
TAKE_VERDICTS = {"ship", "fix", "cut"}


def is_number(value):
    if isinstance(value, bool):
        return False
    if isinstance(value, int):
        return True
    return isinstance(value, float) and math.isfinite(value)


def check_graph(graph, errors):
    if not isinstance(graph, dict):
        errors.append("graph must be a JSON object")
        return
    version = graph.get("version")
    if not isinstance(version, int) or isinstance(version, bool) \
            or version not in (1, 2):
        errors.append("version must be the integer 1 or 2")
    revision = graph.get("revision")
    if not isinstance(revision, int) or isinstance(revision, bool) \
            or revision < 0:
        errors.append("revision must be a non-negative integer")

    nodes = graph.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        errors.append("nodes must be a non-empty list")
        return
    ids = set()
    for node in nodes:
        if not isinstance(node, dict):
            errors.append("every node must be an object")
            continue
        node_id = node.get("id")
        if not isinstance(node_id, str) or not node_id:
            errors.append("every node needs a non-empty string id")
            continue
        if node_id in ids:
            errors.append(f"duplicate node id: {node_id}")
        ids.add(node_id)
        node_type = node.get("type")
        if not isinstance(node_type, str) or node_type not in NODE_TYPES:
            errors.append(f"{node_id}: unknown node type {node_type!r}")
        state = node.get("state", "ready")
        if not isinstance(state, str) or state not in STATES:
            errors.append(f"{node_id}: unknown state {state!r}")
        takes = node.get("takes", [])
        if not isinstance(takes, list):
            errors.append(f"{node_id}: takes must be a list")
            takes = []
        for take in takes:
            if not isinstance(take, dict):
                errors.append(f"{node_id}: every take must be an object")
                continue
            for field in ("model", "provider", "input_fingerprint"):
                value = take.get(field)
                if not isinstance(value, str) or not value.strip():
                    errors.append(f"{node_id}: take {field} must be "
                                  "a non-empty string")
            settings = take.get("settings")
            if not isinstance(settings, dict) or not settings:
                errors.append(f"{node_id}: take needs its settings")
            verdict = take.get("verdict")
            if not isinstance(verdict, str) \
                    or verdict not in TAKE_VERDICTS:
                errors.append(f"{node_id}: take verdict must be ship, "
                              "fix, or cut")
            # A take from a lockfiled local workflow names the lockfile
            # revision that produced it. Hosted takes carry null, on
            # purpose, so a missing field cannot hide an untraced pin.
            # Version 1 graphs predate the field, so a missing one
            # there only means not recorded, and still validates.
            # Version 2 is where the field became required, so new
            # graphs declare 2 and old ones keep working as they are.
            if "lockfile_revision" not in take:
                if version == 2:
                    errors.append(f"{node_id}: take needs "
                                  "lockfile_revision (the lockfile "
                                  "revision, or null for a hosted take)")
            else:
                revision_id = take["lockfile_revision"]
                if revision_id is not None and (
                        not isinstance(revision_id, str)
                        or not revision_id.strip()):
                    errors.append(f"{node_id}: take lockfile_revision "
                                  "must be a non-empty string or null")
            for field in ("estimated_cost", "actual_cost"):
                value = take.get(field)
                if not is_number(value) or value < 0:
                    errors.append(f"{node_id}: take {field} must be >= 0")
        active = node.get("active_take")
        if takes:
            if not isinstance(active, int) or isinstance(active, bool) \
                    or not 0 <= active < len(takes):
                errors.append(f"{node_id}: active_take must index a take")
        elif active is not None:
            errors.append(f"{node_id}: active_take set but no takes exist")

    edges = graph.get("edges", [])
    if not isinstance(edges, list):
        errors.append("edges must be a list")
        edges = []
    adjacency = {node_id: [] for node_id in ids}
    for edge in edges:
        if not isinstance(edge, dict):
            errors.append("every edge must be an object")
            continue
        source, target = edge.get("from"), edge.get("to")
        if not isinstance(source, str) or not isinstance(target, str) \
                or source not in ids or target not in ids:
            errors.append(f"edge {source!r} -> {target!r} hits a missing node")
            continue
        port = edge.get("port")
        if not isinstance(port, str) or port not in PORTS:
            errors.append(f"edge {source} -> {target}: unknown port "
                          f"{port!r}")
        adjacency[source].append(target)

    # A production graph must be acyclic: a shot cannot feed itself,
    # even through three other nodes.
    visiting, done = set(), set()

    def visit(node_id):
        if node_id in done:
            return False
        if node_id in visiting:
            return True
        visiting.add(node_id)
        for nxt in adjacency.get(node_id, []):
            if visit(nxt):
                return True
        visiting.discard(node_id)
        done.add(node_id)
        return False

    for node_id in ids:
        if visit(node_id):
            errors.append("graph has a cycle")
            break

    scope = graph.get("run_scope")
    if not isinstance(scope, dict):
        errors.append("run_scope must state node_ids or all")
    else:
        node_ids = scope.get("node_ids")
        run_all = scope.get("all")
        if "node_ids" in scope and (not isinstance(node_ids, list)
                                     or not node_ids):
            errors.append("run_scope node_ids must be a non-empty list")
            node_ids = []
        if "all" in scope and not isinstance(run_all, bool):
            errors.append("run_scope all must be true or false")
            run_all = None
        has_ids = isinstance(node_ids, list) and len(node_ids) > 0
        if has_ids and run_all:
            errors.append("run_scope is ambiguous: node_ids and all both set")
        elif not has_ids and run_all is not True:
            errors.append("run_scope is empty: name node_ids or set all true")
        if has_ids:
            if len(set(map(repr, node_ids))) != len(node_ids):
                errors.append("run_scope node_ids must be unique")
            for node_id in node_ids:
                if not isinstance(node_id, str) or node_id not in ids:
                    errors.append(f"run_scope names missing node {node_id!r}")

    ceiling = graph.get("budget_ceiling")
    if ceiling is not None and (not is_number(ceiling) or ceiling <= 0):
        errors.append("budget_ceiling must be a positive number")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", help="path to a production graph JSON file")
    args = parser.parse_args(argv)
    try:
        graph = json.loads(Path(args.graph).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Invalid production graph: cannot read {args.graph}: {exc}")
        return 1
    errors = []
    check_graph(graph, errors)
    if errors:
        print("Invalid production graph:")
        for error in errors:
            print(f"  - {error}")
        return 1
    nodes = graph["nodes"]
    takes = sum(len(n.get("takes", [])) for n in nodes)
    print(f"Valid production graph: {len(nodes)} nodes, "
          f"{len(graph.get('edges', []))} edges, {takes} takes, "
          f"revision {graph['revision']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
