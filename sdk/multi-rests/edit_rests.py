"""Atomic D6-113 display edits for standalone scores. Python 3.11+, standard library."""
import argparse
from dataclasses import dataclass
from hashlib import sha256
import json
import re
import sys

from multi_rests import CODE, LEGACY, LIMIT, _rest_at_tick, inspect_rests, integer, require, unique


@dataclass(frozen=True, slots=True)
class RestEdit:
    """The host owns adoption and history. Undo and redo only accept the expected snapshot."""
    before: bytes
    after: bytes

    def undo(self, current: bytes) -> bytes:
        require(current == self.after, "STALE_UNDO")
        return self.before

    def redo(self, current: bytes) -> bytes:
        require(current == self.before, "STALE_REDO")
        return self.after


def _children(text, start):
    # Input has already passed duplicate-key and syntax checks. Locate the actual
    # JSON tokens, including escaped keys, without normalizing other numbers.
    decode = json.JSONDecoder().raw_decode
    obj = text[start] == "{"
    pos = start + 1
    while True:
        pos = re.compile(r"[\t\r\n ,]*").match(text, pos).end()
        if text[pos] in "]}":
            return
        key = None
        if obj:
            key, pos = decode(text, pos)
            pos = re.compile(r"[\t\r\n ]*:[\t\r\n ]*").match(text, pos).end()
        value, end = decode(text, pos)
        yield key, pos, end, value
        pos = end


def _splice(source, remove_ids, additions, order):
    text = source.decode("utf-8")
    root = len(text) - len(text.lstrip())
    start = next(i for key, i, _, _ in _children(text, root) if key == "notation")
    field = next(((a, b) for k, a, b, _ in _children(text, start) if k == "spans"), None)
    tokens = []
    if field is None:
        a = b = start + 1
    else:
        a, b = field
        for _, i, j, span in _children(text, a):
            if span["id"] in remove_ids:
                continue
            rank = order[span["start"]["measureId"]] if span.get("code") == CODE else None
            tokens.append((rank, text[i:j]))
    # Merge new groups into SDK written order without sorting retained span tokens.
    pending = sorted(((order[s["start"]["measureId"]], json.dumps(s, separators=(",", ":")))
                      for s in additions), reverse=True)
    output = []
    for rank, token in tokens:
        while pending and rank is not None and pending[-1][0] < rank:
            output.append(pending.pop()[1])
        output.append(token)
    output.extend(token for _, token in reversed(pending))
    array = "[" + ",".join(output) + "]"
    if field is None:
        array = '"spans":' + array + ","
    return (text[:a] + array + text[b:]).encode("utf-8")


def _ranges(rows, order):
    require(isinstance(rows, (list, tuple)), "INVALID_SELECTION")
    result = []
    for row in rows:
        require(isinstance(row, (list, tuple)) and len(row) >= 2, "TOO_SHORT")
        require(all(isinstance(k, str) and k in order for k in row), "UNKNOWN_MEASURE")
        start = order[row[0]]
        require(all(order[k] == start+i for i, k in enumerate(row)), "NONCONTIGUOUS")
        result.append(tuple(row))
    require(len(set(result)) == len(result), "DUPLICATE_SELECTION")
    return result


def _references(value, names):
    if isinstance(value, dict):
        return any(_references(item, names) for item in value.values())
    if isinstance(value, list):
        return any(_references(item, names) for item in value)
    return isinstance(value, str) and value in names


def _checked(source, report):
    require(isinstance(source, bytes) and len(source) <= LIMIT, "INPUT_SIZE_OR_TYPE")
    require(isinstance(report, dict) and report.get("protocol") == "ostf.multi-rests/0.1",
            "INVALID_REPORT")
    require(report.get("sourceSha256") == sha256(source).hexdigest(), "STALE_SOURCE")
    require(report.get("target") == "d6-113", "PREVIEW_REQUIRED")
    measures = report.get("measures")
    require(isinstance(measures, list) and measures and isinstance(measures[0], dict), "INVALID_REPORT")
    origin = measures[0].get("startTick")
    checked = inspect_rests(source, origin_tick=origin)
    require(checked == report, "STALE_REPORT")
    doc = json.loads(source)
    notation = doc["notation"]
    require(LEGACY not in notation.get("extensions", {}), "MIGRATE_LEGACY_FIRST")
    return doc, checked


def stage_reveal(source: bytes, report: dict, measure_ids: list[str]) -> RestEdit:
    """Expose selected written bars and keep each remaining run of two or more."""
    _, report = _checked(source, report)
    return _reveal_checked(source, report, measure_ids)


def stage_reveal_playhead(source: bytes, report: dict, *, plan_id: str,
                          performance_tick: int) -> RestEdit:
    """Expose the written bar under the playhead on every visit to that bar."""
    checked, hit = _playing_rest(source, report, plan_id, performance_tick)
    return _reveal_checked(source, checked, [hit["measureId"]])


def _playing_rest(source, report, plan_id, performance_tick):
    doc, checked = _checked(source, report)
    hit = _rest_at_tick(doc, checked, plan_id, integer(performance_tick))
    require(hit is not None, "NO_GROUP_AT_PLAYHEAD")
    return checked, hit


def stage_split_playhead(source: bytes, report: dict, *, plan_id: str,
                         performance_tick: int) -> RestEdit:
    """Split before the playing measure, keeping at least two bars on either side."""
    checked, hit = _playing_rest(source, report, plan_id, performance_tick)
    group = hit["measureIds"]
    index = hit["measureNumberInRest"] - 1
    require(2 <= index <= len(group) - 2, "REST_SIDE_TOO_SHORT")
    return stage_rests(source, checked, remove=[group], add=[group[:index], group[index:]])


def _reveal_checked(source, report, measure_ids):
    require(isinstance(measure_ids, list) and measure_ids and
            all(isinstance(key, str) for key in measure_ids), "INVALID_SELECTION")
    selected = set(measure_ids)
    require(len(selected) == len(measure_ids), "DUPLICATE_SELECTION")
    require(selected <= {row["measureId"] for row in report["measures"]}, "UNKNOWN_MEASURE")
    remove, add = [], []
    for row in report["saved"]:
        group = row["measureIds"]
        if selected.isdisjoint(group):
            continue
        remove.append(group)
        start = 0
        for i, key in enumerate(group):
            if key in selected:
                if i - start >= 2:
                    add.append(group[start:i])
                start = i + 1
                selected.remove(key)
        if len(group) - start >= 2:
            add.append(group[start:])
    require(not selected, "NOT_SAVED")
    return stage_rests(source, report, remove=remove, add=add)


def _grouped_ticks(report, start_tick, end_tick_exclusive):
    measures = report["measures"]
    require(type(start_tick) is int and type(end_tick_exclusive) is int and
            measures[0]["startTick"] <= start_tick < end_tick_exclusive <= measures[-1]["endTickExclusive"],
            "INVALID_TICKS")
    grouped = {key for g in report["saved"] for key in g["measureIds"]}
    return [m["measureId"] for m in measures if m["measureId"] in grouped
            and m["startTick"] < end_tick_exclusive and m["endTickExclusive"] > start_tick]


def stage_reveal_ticks(source: bytes, report: dict, start_tick: int, end_tick_exclusive: int) -> RestEdit:
    """Reveal grouped bars intersecting a half-open interval on the written Source Tick clock."""
    _, checked = _checked(source, report)
    ids = _grouped_ticks(checked, start_tick, end_tick_exclusive)
    require(ids, "NO_GROUP_IN_RANGE")
    return stage_reveal(source, checked, ids)


def _regroup_changes(report, measure_ids):
    rows = report["measures"]
    order = {m["measureId"]: i for i, m in enumerate(rows)}
    selection, = _ranges([measure_ids], order)
    selected = set(selection)
    old = set()
    for group in report["saved"]:
        ids = group["measureIds"]
        if not selected.isdisjoint(ids):
            require(selected.issuperset(ids), "PARTIAL_GROUP")
            old.add(tuple(ids))
    new = set()
    run = []
    for key in selection:
        row = rows[order[key]]
        # These two flags describe the previous grouping, not musical obstacles.
        blocked = set(row["blocked"]) - {"ALREADY_GROUPED", "TOO_SHORT"}
        if blocked or row["cutBefore"]:
            if len(run) >= 2:
                new.add(tuple(run))
            run = []
        if not blocked:
            run.append(key)
    if len(run) >= 2:
        new.add(tuple(run))
    return sorted(old - new), sorted(new - old)


def stage_regroup(source: bytes, report: dict, measure_ids: list[str]) -> RestEdit:
    """Recompute complete silent runs only inside an explicit written selection."""
    _, checked = _checked(source, report)
    remove, add = _regroup_changes(checked, measure_ids)
    require(remove or add, "UNCHANGED_SELECTION")
    return stage_rests(source, checked, remove=remove, add=add)


def stage_rests(source: bytes, report: dict, *, remove=(), add=()) -> RestEdit:
    """Stage exact saved ID sequences to remove and ordered new ID sequences to add."""
    doc, checked = _checked(source, report)
    notation = doc["notation"]
    measures = checked["measures"]
    origin = measures[0]["startTick"]
    bars = sorted(notation["measures"], key=lambda b: b["order"])
    order = {bar["id"]: i for i, bar in enumerate(bars)}
    deleted = set(_ranges(remove, order))
    inserted = _ranges(add, order)
    saved = {tuple(g["measureIds"]) for g in checked["saved"]}
    require(deleted <= saved, "NOT_SAVED")
    require(not deleted.intersection(inserted), "UNCHANGED_SELECTION")
    require(deleted or inserted, "EMPTY_EDIT")
    occupied = {k for group in saved - deleted for k in group}
    additions = []
    for group in inserted:
        for i, key in enumerate(group):
            row = measures[order[key]]
            require(key not in occupied, "OVERLAP")
            occupied.add(key)
            for reason in row["blocked"]:
                # A previously isolated bar can join a just-released neighbour.
                if reason not in ("ALREADY_GROUPED", "TOO_SHORT"):
                    raise ValueError(reason)
            if i and row["cutBefore"]:
                raise ValueError(row["cutBefore"][0])
        first, last = group[0], group[-1]
        additions.append(dict(id="multi-rest:" + str(order[first]), kind="other", code=CODE,
                              start=dict(measureId=first, offsetQuarter=dict(numerator=0, denominator=1)),
                              end=dict(measureId=last, offsetQuarter=bars[order[last]]["durationQuarter"])))
    removed = set()
    starts = {group[0] for group in deleted}
    for span in notation.get("spans", []):
        if span.get("code") != CODE or span["start"]["measureId"] not in starts:
            continue
        require(set(span) == {"id", "kind", "code", "start", "end"} and
                all(set(span[k]) == {"measureId", "offsetQuarter"} for k in ("start", "end")),
                "PROTECTED_SPAN")
        removed.add(span["id"])
    require(len(removed) == len(deleted), "NOT_SAVED")
    if removed:
        notation["spans"] = [s for s in notation["spans"] if s["id"] not in removed]
        require(not _references(doc, removed), "REFERENCED_SPAN")
    # Do not accidentally bind an existing opaque reference to a new span.
    new_ids = {s["id"] for s in additions} - removed
    if new_ids:
        require(not _references(doc, new_ids), "ID_COLLISION")
    after = _splice(source, removed, additions, order)
    reopened = inspect_rests(after, origin_tick=origin)
    require({tuple(g["measureIds"]) for g in reopened["saved"]} == (saved - deleted) | set(inserted),
            "REOPEN_MISMATCH")
    return RestEdit(source, after)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("request", type=argparse.FileType("rb"))
    args = parser.parse_args()
    try:
        raw = args.request.read(4*LIMIT + 1)
        require(len(raw) <= 4*LIMIT, "REQUEST_TOO_LARGE")
        request = json.loads(raw, object_pairs_hook=unique)
        require(isinstance(request, dict) and "report" in request, "INVALID_REQUEST")
        source = sys.stdin.buffer.read(LIMIT+1)
        if "revealPlayhead" in request or "splitPlayhead" in request:
            action = "splitPlayhead" if "splitPlayhead" in request else "revealPlayhead"
            point = request[action]
            require(set(request) == {"report", action} and isinstance(point, dict)
                    and set(point) == {"planId", "performanceTick"}, "INVALID_REQUEST")
            stage = stage_split_playhead if action == "splitPlayhead" else stage_reveal_playhead
            edit = stage(source, request["report"], plan_id=point["planId"],
                         performance_tick=point["performanceTick"])
        elif "revealTicks" in request:
            ticks = request["revealTicks"]
            require(set(request) == {"report", "revealTicks"} and isinstance(ticks, list)
                    and len(ticks) == 2, "INVALID_REQUEST")
            edit = stage_reveal_ticks(source, request["report"], *ticks)
        elif "regroup" in request:
            require(set(request) == {"report", "regroup"}, "INVALID_REQUEST")
            edit = stage_regroup(source, request["report"], request["regroup"])
        elif "reveal" in request:
            require(set(request) == {"report", "reveal"}, "INVALID_REQUEST")
            edit = stage_reveal(source, request["report"], request["reveal"])
        else:
            require(set(request) <= {"report", "add", "remove"}, "INVALID_REQUEST")
            edit = stage_rests(source, **request)
        sys.stdout.buffer.write(edit.after)
    except (ValueError, RecursionError) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        sys.exit(2)
