# SPDX-License-Identifier: MIT
"""Optional Tools revision 1 reference adapter. Host calls run on its control thread."""
from dataclasses import dataclass
from hashlib import sha256
import json
import re

from ostf_sdk import read_core_note_window, validate_candidate_core_take_groups
from ostf_sdk.tools import (encode_draft_tool_proposal_request, negotiate_draft_tool,
                            parse_draft_tool_description)

LISTEN = "example.org/audition-midi-v1"
EDIT = "example.org/add-adopt-midi-take-v1"
TARGET = "track-tick-range"
REQUIRED = {LISTEN: ("audition-start", "audition-stop", "track-instrument-output"),
            EDIT: ("midi-take-add", "comp-select", "edit-transaction", "undo")}
HOST = dict(revisions=[1], operations=[dict(operation=k, target=TARGET, requiredHostFeatures=[])
                                      for k in REQUIRED])
LIMIT = 262144


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def unique(pairs):
    result = dict(pairs)
    check(len(result) == len(pairs), "duplicate JSON key")
    return result


def decode(raw):
    return json.loads(raw.decode("utf8"), object_pairs_hook=unique)


def one(rows, key):
    found = [r for r in rows if r["id"] == key]
    check(len(found) == 1, "missing or ambiguous ID")
    return found[0]


@dataclass(frozen=True)
class Snapshot:
    project: str
    revision: int
    score: bytes


@dataclass(frozen=True)
class Selection:
    track: str
    start: int
    end: int
    group: str | None = None


def inspect(base, scope, op):
    check(type(base.score) is bytes and len(base.score) <= LIMIT, "score size")
    score = decode(base.score)
    check(score["version"] == "6.0.0" and score["format"] == "OSTF", "Core edition")
    check(type(scope.start) is type(scope.end) is int
          and 0 <= scope.start < scope.end <= score["timeline"]["duration"], "Source Tick range")
    track = one(score["tracks"], scope.track)
    check(track["trackType"] == "melodic" and track.get("enabled", True) is True, "track")
    read_core_note_window(base.score, scope.start, scope.end, LIMIT, 100000, scope.track)
    ctx = dict(project=base.project, revision=base.revision, sha256=sha256(base.score).hexdigest(),
               trackId=scope.track, startTick=scope.start, endTick=scope.end, ppq=score["ppq"])
    group = None
    if op == EDIT:
        check(not any(k in score for k in ("clipChoices", "extensions", "generation")), "dependencies")
        check(not validate_candidate_core_take_groups(base.score, LIMIT, 100000).diagnostics, "Take Group")
        group = one(score["takeGroups"], scope.group)
        check(group["trackId"] == scope.track and group["startTick"] == scope.start
              and group["durationTicks"] == scope.end - scope.start, "whole owned group required")
        check(not any(k in group for k in ("visitSelections", "liveSelection")), "dynamic selection")
        ctx.update(groupId=scope.group, activeCompId=group["activeCompId"])
    else:
        check(scope.group is None, "audition takes a track range")
    return ctx, score, track, group


def materialize(score, track, group, key, notes):
    check(isinstance(key, str) and re.fullmatch(r"[a-z][a-z0-9-]{0,31}", key), "invalid ID")
    clips = [c for t in score["tracks"] for c in t["clips"]]
    used = {c["id"] for c in clips} | {n["id"] for c in clips for n in c["notes"]}
    for rows in (group["takes"], group["comps"], *(c["compRegions"] for c in group["comps"])):
        used.update(r["id"] for r in rows)

    def fresh(suffix):
        value = key + "-" + suffix
        check(value not in used, "ID collision")
        used.add(value)
        return value

    start, length = group["startTick"], group["durationTicks"]
    managed = set()
    for take in group["takes"]:
        for cid in take["clipIds"]:
            check(cid not in managed and one(track["clips"], cid)["enabled"] is False, "candidate flags")
            managed.add(cid)
    for comp in group["comps"]:
        for cid in comp["outputClipIds"]:
            clip = one(track["clips"], cid)
            check(cid not in managed and clip["enabled"] is (comp["id"] == group["activeCompId"]),
                  "saved output flags")
            managed.add(cid)
            clip["enabled"] = False

    def add_clip(label, enabled):
        cid = fresh(label)
        rows = [dict(n, id=fresh(f"{label}-{i}")) for i, n in enumerate(notes)]
        track["clips"].append(dict(id=cid, start=start, duration=length, enabled=enabled, notes=rows))
        return cid

    source, output = add_clip("source", False), add_clip("out", True)
    take, comp = fresh("take"), fresh("comp")
    group["takes"].append(dict(id=take, kind="take", clipIds=[source]))
    region = dict(id=fresh("region"), kind="source", startTick=start, durationTicks=length,
                  takeId=take, clipId=source)
    group["comps"].append(dict(id=comp, noteBoundary="authored", outputClipIds=[output], compRegions=[region]))
    group["activeCompId"] = comp
    return encode(score)


class Session:
    def __init__(self, host, tool):
        self.host, self.tool = host, tool
        self.playing = None

    def discover(self):
        check(self.tool is not None, "disconnected")
        return parse_draft_tool_description(self.tool.describe())

    def negotiate(self, scope):
        description = self.discover()
        names = {f for fs in REQUIRED.values() for f in fs}
        names.update(f for row in description["operations"] for f in row["requiredHostFeatures"])
        features = {f for f in names if self.host.supports(f, scope)}
        agreement = negotiate_draft_tool(HOST, description, TARGET, features)
        # Descriptors can add requirements but cannot relax the operation minimum.
        operations = tuple(op for op in (agreement or {}).get("operations", [])
                           if set(REQUIRED[op]) <= features
                           and (op == EDIT) == (scope.group is not None)
                           and callable(getattr(self.tool, "propose", None)))
        return description, features, operations

    def available(self, scope):
        return self.negotiate(scope)[2]

    def prepare(self, op, scope):
        description, features, operations = self.negotiate(scope)
        check(op in operations and self.host.selection() == scope, "unavailable operation or selection")
        base = self.host.snapshot()
        ctx, *_ = inspect(base, scope, op)
        wire = encode_draft_tool_proposal_request(HOST, description, TARGET, features, op, encode(ctx))
        reply = self.tool.propose(wire)
        check(type(reply) is bytes and len(reply) <= 65536, "proposal size")
        plan = (op, scope, base, reply)
        self.validate(plan)
        return plan

    def validate(self, plan):
        op, scope, base, reply = plan
        check(op in self.available(scope) and self.host.selection() == scope
              and base == self.host.snapshot(), "stale or unavailable")
        ctx, score, track, group = inspect(base, scope, op)
        check(len(reply) <= 65536, "proposal size")
        result = decode(reply)
        fields = {"operation", "context", "notes"} | ({"id"} if op == EDIT else set())
        check(isinstance(result, dict) and set(result) == fields and result["operation"] == op
              and encode(result["context"]) == encode(ctx), "proposal binding")
        notes = result["notes"]
        check(isinstance(notes, list) and 1 <= len(notes) <= 128, "note count")
        for n in notes:
            check(isinstance(n, dict) and set(n) == {"start", "duration", "pitch", "velocity"}
                  and all(type(x) is int for x in n.values()) and 0 <= n["pitch"] <= 127
                  and 1 <= n["velocity"] <= 127 and n["start"] >= 0 and n["duration"] > 0
                  and n["start"] + n["duration"] <= scope.end - scope.start, "invalid MIDI gate")
        if op == LISTEN:
            return notes
        output = materialize(score, track, group, result["id"], notes)
        inspect(Snapshot(base.project, base.revision, output), scope, op)
        return output

    def apply(self, plan):
        op, scope, base, _ = plan
        change = self.validate(plan)
        if op == EDIT:
            self.stop()
            return self.host.commit(base, scope, change)
        check(self.playing is None, "already playing")
        self.playing = self.host.start(base, scope)
        check(self.playing is not None, "audition did not start")
        try:
            self.host.output(self.playing, scope.track, change)
        except Exception:
            self.stop()
            raise

    def stop(self):
        if self.playing is not None:
            self.host.stop(self.playing)
            self.playing = None

    def disconnect(self):
        self.stop()
        self.tool = None

    def undo(self, receipt):
        self.stop()
        return self.host.undo(receipt)
