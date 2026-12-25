"""Paired Core/Lite evidence. Only built-in local experiments can be replayed."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

import capability_routes as cr
import check_route_core as cross
import route_history as history
import route_priorities

STORE = cr.ROOT / "artifacts/route-cross-history"
CONTRACT = "local-cross-history/1"


def identity():
    context = history.identity()
    fixture = cross.FIXTURE.read_bytes()
    score = cr.ROOT / json.loads(fixture)["source"]
    for path in (Path(__file__), Path(cross.__file__), Path(route_priorities.__file__), score):
        context["files"][path.resolve().relative_to(cr.ROOT).as_posix()] = cr.digest(path.read_bytes())
    context["files"][cross.FIXTURE.relative_to(cr.ROOT).as_posix()] = cr.digest(fixture)
    return context


def measure(context):
    pair = {"control": cross.audit(), "injected": cross.audit(True)}
    for result in pair.values():
        core = result["core"]
        if (result["profileSha256"] != context["profileSha256"]
                or core["sha256"] != context["files"].get(core["file"])):
            raise ValueError("input or SDK profile changed")
    def scope(result):
        return [(case["name"], case["window"], case["inputSha256"])
                for case in result["core"]["cases"]]
    if scope(pair["control"]) != scope(pair["injected"]) or identity() != context:
        raise ValueError("comparison context changed")
    return pair


def save(directory=STORE):
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=cr.ROOT, text=True).strip()
    context = identity()
    pair = measure(context)
    data = history.encode(dict(contract=CONTRACT, baseCommit=revision, context=context,
                               recorded=datetime.now(timezone.utc).isoformat(), reports=pair))
    if len(data) > history.LIMIT:
        raise ValueError("record too large")
    key = cr.digest(data)
    directory.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        file = Path(tmp) / "record"
        file.write_bytes(data)
        os.link(file, directory / f"{key}.json")
    return dict(id=key, controlPassed=pair["control"]["passed"],
                injectedPassed=pair["injected"]["passed"])


def read(key, directory):
    if not re.fullmatch("[0-9a-f]{64}", key):
        raise ValueError("invalid record ID")
    file = directory / f"{key}.json"
    if file.is_symlink() or not file.is_file():
        raise ValueError("missing or linked record")
    with file.open("rb") as stream:
        data = stream.read(history.LIMIT + 1)
    if len(data) > history.LIMIT or cr.digest(data) != key:
        raise ValueError("record integrity failure")
    record = json.loads(data)
    if (not isinstance(record, dict) or record.get("contract") != CONTRACT
            or history.encode(record) != data):
        raise ValueError("invalid record")
    return record


def target(feature, example):
    if feature == cross.MIDI:
        finding = example["finding"]
        before, after = finding["expected"], finding["observed"]
        if before["id"] != after["id"] or before["start"] != after["start"]:
            raise ValueError("MIDI event identity changed")
        return dict(inputSha256=example["inputSha256"], window=example["window"],
                    eventId=before["id"], clipOffsetTick=before["start"],
                    observedTick=after["startTick"], expectedTick=before["startTick"])
    note = example["target"]
    return dict(inputSha256=example["sha256"], window=example["window"],
                clipId=note["clipId"], noteId=note["noteId"],
                observedTick=example["difference"]["observed"], expectedTick=note["expectedTick"])


def proposals(pair):
    control, injected = pair["control"], pair["injected"]
    if (not control["passed"] or injected["passed"] or control["synthetic"]
            or not injected["synthetic"] or not control["liteCheckpoints"]
            or control["liteCheckpoints"] != injected["liteCheckpoints"]):
        return []
    for normal, trial in zip(control["core"]["cases"], injected["core"]["cases"], strict=True):
        if any(normal[k] != trial[k] for k in ("notes", "links", "messages")):
            return []
    rules = {
        cr.LOCAL[-1].feature: "Recompute section origin plus exact quarter-note offset at 960 PPQ. Preserve the full gate.",
        cross.MIDI: "Use clip origin plus signed event offset. Preserve message order, values and explicit targets.",
    }
    queue = pair["injected"]["candidateReview"]
    if len(queue) != len(rules) or {row["feature"] for row in queue} != set(rules):
        return []
    result = []
    for row in queue:
        if row["phase"] != "difference" or row["issue"] != "startTick":
            return []
        feature = row["feature"]
        targets = [target(feature, e) for e in row["examples"]]
        if not targets or any(t["observedTick"] - t["expectedTick"] != 1 for t in targets):
            return []
        result.append(dict(priority=row["priority"], feature=feature, rule=rules[feature],
                           regressionTargets=targets))
    return result


def replay(key, directory=STORE):
    record = read(key, directory)
    context = identity()
    if history.encode(record["context"]) != history.encode(context):
        raise ValueError("stale comparison context")
    measured = measure(context)
    if history.encode(record["reports"]) != history.encode(measured):
        raise ValueError("reports not reproduced")
    return dict(id=key, reproduced=True, reviewOnly=True, synthetic=True,
                controlPassed=measured["control"]["passed"], proposals=proposals(measured))


def listing(directory=STORE):
    current = history.encode(identity())
    for file in sorted(directory.glob("*.json")):
        record = read(file.stem, directory)
        yield dict(id=file.stem, recorded=record["recorded"], baseCommit=record["baseCommit"],
                   contextMatches=history.encode(record["context"]) == current)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("save")
    actions.add_parser("list")
    actions.add_parser("replay").add_argument("id")
    args = parser.parse_args()
    try:
        if args.action == "list":
            result = list(listing())
        elif args.action == "save":
            result = save()
        else:
            result = replay(args.id)
    except (ValueError, OSError, TypeError, KeyError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    if args.action == "save" and (not result["controlPassed"] or result["injectedPassed"]):
        raise SystemExit(1)
    if args.action == "replay" and not result["proposals"]:
        raise SystemExit(1)
