# SPDX-License-Identifier: MIT
"""Preview MIDI audition and Core take adoption on the host's serialized control thread."""
from dataclasses import dataclass
from hashlib import sha256
from typing import Any
import json
import re

from . import MAX_SAFE_INTEGER, inspect_native_core_candidate, read_core_note_window, validate_candidate_core_take_groups
from ._json import _append_validated_array_members, _replace_validated_array_scalars, parse_json
from .tools import encode_draft_tool_proposal_request, negotiate_draft_tool, parse_draft_tool_description

__all__ = ("LISTEN", "EDIT", "Snapshot", "Selection", "Session")

# Retain the optional operation IDs used by existing revision 1 Tools.

LISTEN = "example.org/audition-midi-v1"
EDIT = "example.org/add-adopt-midi-take-v1"
TARGET = "track-tick-range"
REQUIRED = {LISTEN: ("audition-start", "audition-stop", "track-instrument-output"),
            EDIT: ("midi-take-add", "comp-select", "edit-transaction", "undo")}
HOST = dict(revisions=[1], operations=[dict(operation=k, target=TARGET, requiredHostFeatures=[])
                                      for k in REQUIRED])
LIMIT = 262144
_CALLBACKS = {LISTEN: ("start", "output", "stop"), EDIT: ("commit", "undo")}


def _check(ok, reason):
    if not ok:
        raise ValueError(reason)


def _encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def _unique(pairs):
    result = dict(pairs)
    _check(len(result) == len(pairs), "duplicate JSON key")
    return result


def _decode(raw):
    # Keep integer vs. boolean distinctions in the wire protocol.
    parse_json(raw, require_number_round_trip=True)
    return json.loads(raw.decode("utf8"), object_pairs_hook=_unique)


def _one(rows, key):
    _check(isinstance(rows, list) and all(isinstance(r, dict) for r in rows), "invalid collection")
    found = [r for r in rows if r.get("id") == key]
    _check(len(found) == 1, "missing or ambiguous ID")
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


def _inspect(base, scope, op):
    _check(isinstance(base, Snapshot) and isinstance(base.project, str) and base.project
          and type(base.revision) is int and 0 <= base.revision <= MAX_SAFE_INTEGER, "project identity")
    _check(isinstance(scope, Selection) and isinstance(scope.track, str) and scope.track, "selection")
    _check(type(base.score) is bytes and len(base.score) <= LIMIT, "score size")
    inspect_native_core_candidate(base.score, LIMIT)
    score = _decode(base.score)
    _check(isinstance(score, dict), "Core score")
    _check(score.get("version") == "6.0.0" and score.get("format") == "OSTF", "Core edition")
    _check(type(scope.start) is type(scope.end) is int
          and 0 <= scope.start < scope.end <= score["timeline"]["duration"], "Source Tick range")
    track = _one(score["tracks"], scope.track)
    _check(track["trackType"] == "melodic" and track.get("enabled", True) is True, "track")
    read_core_note_window(base.score, scope.start, scope.end, LIMIT, 100000, scope.track)
    ctx = dict(project=base.project, revision=base.revision, sha256=sha256(base.score).hexdigest(),
               trackId=scope.track, startTick=scope.start, endTick=scope.end, ppq=score["ppq"])
    group = None
    if op == EDIT:
        _check(not any(k in score for k in ("clipChoices", "extensions", "generation")), "dependencies")
        _check(not validate_candidate_core_take_groups(base.score, LIMIT, 100000).diagnostics, "Take Group")
        group = _one(score.get("takeGroups", []), scope.group)
        _check(group["trackId"] == scope.track and group["startTick"] == scope.start
              and group["durationTicks"] == scope.end - scope.start, "whole owned group required")
        _check(not any(k in group for k in ("visitSelections", "liveSelection")), "dynamic selection")
        ctx.update(groupId=scope.group, activeCompId=group["activeCompId"])
    else:
        _check(scope.group is None, "audition takes a track range")
    return ctx, score, track, group


def _materialize(original, score, track, group, key, notes):
    _check(isinstance(key, str) and re.fullmatch(r"[a-z][a-z0-9-]{0,31}", key), "invalid ID")
    # Reserve IDs across the score, including other tracks and take groups.
    used = set()
    pending = [score]
    while pending:
        item = pending.pop()
        if isinstance(item, dict):
            if isinstance(item.get("id"), str):
                used.add(item["id"])
            pending.extend(item.values())
        elif isinstance(item, list):
            pending.extend(item)

    def fresh(suffix):
        value = key + "-" + suffix
        _check(value not in used, "ID collision")
        used.add(value)
        return value

    start, length = group["startTick"], group["durationTicks"]
    managed = set()
    disable = {}
    track_index = score["tracks"].index(track)
    group_index = score["takeGroups"].index(group)
    clip_path = ("tracks", track_index, "clips")
    group_path = ("takeGroups", group_index)
    for take in group["takes"]:
        for cid in take["clipIds"]:
            _check(cid not in managed and _one(track["clips"], cid)["enabled"] is False, "candidate flags")
            managed.add(cid)
    for comp in group["comps"]:
        for cid in comp["outputClipIds"]:
            clip = _one(track["clips"], cid)
            _check(cid not in managed and clip["enabled"] is (comp["id"] == group["activeCompId"]),
                  "saved output flags")
            managed.add(cid)
            if clip["enabled"]:
                disable[track["clips"].index(clip)] = False

    additions = []

    def add_clip(label, enabled):
        cid = fresh(label)
        rows = [dict(n, id=fresh(f"{label}-{i}")) for i, n in enumerate(notes)]
        additions.append(dict(id=cid, start=start, duration=length, enabled=enabled, notes=rows))
        return cid

    source, output = add_clip("source", False), add_clip("out", True)
    take, comp = fresh("take"), fresh("comp")
    new_take = dict(id=take, kind="take", clipIds=[source])
    region = dict(id=fresh("region"), kind="source", startTick=start, durationTicks=length,
                  takeId=take, clipId=source)
    new_comp = dict(id=comp, noteBoundary="authored", outputClipIds=[output], compRegions=[region])
    # Only splice the new rows and the saved selection. Preserve unrelated tokens exactly.
    changed = _replace_validated_array_scalars(original, clip_path, "enabled", disable, LIMIT)
    for path, rows in ((clip_path, additions), ((*group_path, "takes"), [new_take]),
                       ((*group_path, "comps"), [new_comp])):
        changed = _append_validated_array_members(changed.copy_bytes(), path, rows, LIMIT)
    return _replace_validated_array_scalars(changed.copy_bytes(), "takeGroups", "activeCompId",
                                            {group_index: comp}, LIMIT).copy_bytes()


_Plan = tuple[str, Selection, Snapshot, bytes]


class Session:
    """Bind one host and Tool. The host owns output routing, atomic commit and conditional Undo."""

    def __init__(self, host: Any, tool: Any) -> None:
        self.host, self.tool = host, tool
        self.playing = None

    def discover(self):
        """Read the descriptor without assuming the Tool can execute."""
        _check(self.tool is not None, "disconnected")
        return parse_draft_tool_description(self.tool.describe())

    def _negotiate(self, scope):
        description = self.discover()
        if not callable(getattr(self.host, "supports", None)):
            return description, set(), ()
        names = {f for fs in REQUIRED.values() for f in fs}
        names.update(f for row in description["operations"] for f in row["requiredHostFeatures"])
        features = {f for f in names if self.host.supports(f, scope) is True}
        agreement = negotiate_draft_tool(HOST, description, TARGET, features)
        # Descriptors can add requirements but cannot relax the operation minimum.
        operations = tuple(op for op in (agreement or {}).get("operations", [])
                           if set(REQUIRED[op]) <= features
                           and (op == EDIT) == (scope.group is not None)
                           and callable(getattr(self.tool, "propose", None))
                           and all(callable(getattr(self.host, name, None))
                                   for name in ("selection", "snapshot", *_CALLBACKS[op])))
        return description, features, operations

    def available(self, scope: Selection) -> tuple[str, ...]:
        """Return only operations whose callbacks and explicit grants are present."""
        return self._negotiate(scope)[2]

    def prepare(self, op: str, scope: Selection) -> _Plan:
        """Request and check an immutable plan without dispatching it."""
        description, features, operations = self._negotiate(scope)
        _check(op in operations and self.host.selection() == scope, "unavailable operation or selection")
        base = self.host.snapshot()
        ctx, *_ = _inspect(base, scope, op)
        wire = encode_draft_tool_proposal_request(HOST, description, TARGET, features, op, _encode(ctx))
        reply = self.tool.propose(wire)
        plan = (op, scope, base, reply)
        self.validate(plan)
        return plan

    def validate(self, plan: _Plan) -> bytes | list[dict[str, int]]:
        """Return selection-relative notes or candidate Core bytes for review."""
        op, scope, base, reply = plan
        _check(op in self.available(scope) and self.host.selection() == scope
              and base == self.host.snapshot(), "stale or unavailable")
        ctx, score, track, group = _inspect(base, scope, op)
        _check(type(reply) is bytes and len(reply) <= 65536, "proposal size")
        result = _decode(reply)
        fields = {"operation", "context", "notes"} | ({"id"} if op == EDIT else set())
        _check(isinstance(result, dict) and set(result) == fields and result["operation"] == op
              and _encode(result["context"]) == _encode(ctx), "proposal binding")
        notes = result["notes"]
        _check(isinstance(notes, list) and 1 <= len(notes) <= 128, "note count")
        for n in notes:
            _check(isinstance(n, dict) and set(n) == {"start", "duration", "pitch", "velocity"}
                  and all(type(x) is int for x in n.values()) and 0 <= n["pitch"] <= 127
                  and 1 <= n["velocity"] <= 127 and n["start"] >= 0 and n["duration"] > 0
                  and n["start"] + n["duration"] <= scope.end - scope.start, "invalid MIDI gate")
        if op == LISTEN:
            return notes
        output = _materialize(base.score, score, track, group, result["id"], notes)
        _inspect(Snapshot(base.project, base.revision, output), scope, op)
        return output

    def apply(self, plan: _Plan) -> Snapshot | None:
        """After host confirmation, revalidate and start audition or commit one edit."""
        op, scope, base, _ = plan
        change = self.validate(plan)
        if op == EDIT:
            if self.playing is not None:
                self.stop()
                change = self.validate(plan)
            return self.host.commit(base, scope, change)
        _check(self.playing is None, "already playing")
        self.playing = self.host.start(base, scope)
        if self.playing is None or self.playing is False:
            self.playing = None
            raise ValueError("audition did not start")
        try:
            # start() may have changed the selection or revoked the output route.
            _check(self.tool is not None and all(self.host.supports(f, scope) is True for f in REQUIRED[LISTEN])
                   and self.host.selection() == scope and self.host.snapshot() == base, "stale audition")
            self.host.output(self.playing, scope.track, change)
        except Exception:
            self.stop()
            raise

    def stop(self) -> None:
        """Stop the active voice once, keeping its handle if stopping fails."""
        if self.playing is not None:
            self.host.stop(self.playing)
            self.playing = None

    def disconnect(self) -> None:
        """Stop first, then retire this Tool connection."""
        self.stop()
        self.tool = None

    def undo(self, receipt: Snapshot) -> Snapshot:
        """Ask the host to restore a still-current committed snapshot."""
        self.stop()
        _check(self.tool is not None and self.host.supports("undo", self.host.selection()) is True,
              "disconnected or Undo unavailable")
        _check(isinstance(receipt, Snapshot) and self.host.snapshot() == receipt, "stale Undo")
        return self.host.undo(receipt)
