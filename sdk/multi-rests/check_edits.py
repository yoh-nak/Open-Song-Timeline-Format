"""Isolated host example and regression checks. No SDK installation required."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from edit_rests import stage_rests, stage_reveal, stage_regroup, stage_reveal_ticks, stage_reveal_playhead, stage_split_playhead
from multi_rests import inspect_rests, inspect_rest_playhead, LEGACY

HERE = Path(__file__).resolve().parent


def read(data):
    return inspect_rests(data, origin_tick=0)


def pack(doc):
    return json.dumps(doc, separators=(",", ":")).encode()


def rejected(code, fn):
    try:
        fn()
    except ValueError as err:
        assert str(err) == code, (code, str(err))
    else:
        raise AssertionError(code)


def check():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    base = (HERE / "acceptance.ostf").read_bytes()
    preview = (HERE / "preview.ostf").read_bytes()
    report = read(base)
    groups = [g["measureIds"] for g in report["candidates"]]
    all_groups = stage_rests(base, report, add=groups[::-1])
    assert all_groups.after == preview
    first, second, third, last = groups
    ticks = stage_reveal_ticks(preview, read(preview), 10080, 12960)
    assert ticks.after == stage_reveal(preview, read(preview), last[:1]).after
    assert ticks.undo(ticks.after) == preview

    def locate(data, tick):
        return inspect_rest_playhead(data, origin_tick=0, plan_id="notation-repeat", performance_tick=tick)

    def expose(data, tick, review=None, plan="notation-repeat"):
        return stage_reveal_playhead(data, read(data) if review is None else review,
                                     plan_id=plan, performance_tick=tick)

    # The second pass resolves to the same written bar as the first, after a pickup.
    repeated = expose(preview, 7200)
    assert repeated.after == expose(preview, 480).after == stage_reveal(preview, read(preview), first[:1]).after
    assert locate(repeated.after, 480) is None and locate(repeated.after, 7200) is None
    assert expose(preview, 7199).after == stage_reveal(preview, read(preview), second[-1:]).after
    assert repeated.undo(repeated.after) == preview and repeated.redo(preview) == repeated.after

    partial = expose(preview, 18240)
    assert partial.after == ticks.after == expose(preview, 19679).after
    assert locate(partial.after, 18240) is None
    for t, position in [(19680, 1), (21120, 2), (22559, 2)]:
        before, after = locate(preview, t), locate(partial.after, t)
        assert after == dict(before, measureIds=last[1:], measureCount=2, measureNumberInRest=position)
    assert expose(preview, 19680).after == stage_reveal(preview, read(preview), last).after
    assert partial.undo(partial.after) == preview
    for data in (partial.after, repeated.after):
        a, b = json.loads(preview), json.loads(data)
        for doc in (a, b):
            doc["notation"]["spans"] = [s for s in doc["notation"]["spans"] if s.get("code") != "ostf:multi-measure-rest"]
        assert a == b
    for t in (479, 16800, 22560):
        rejected("NO_GROUP_AT_PLAYHEAD", lambda: expose(preview, t))
    rejected("NO_GROUP_AT_PLAYHEAD", lambda: expose(base, 480))
    rejected("INVALID_INTEGER", lambda: expose(preview, True))
    rejected("UNKNOWN_PLAN", lambda: expose(preview, 480, plan="other"))
    rejected("STALE_SOURCE", lambda: expose(partial.after, 19680, read(preview)))
    rejected("PREVIEW_REQUIRED", lambda: expose(preview, 480, inspect_rests(
        preview, origin_tick=0, target="ostf-6.0.0")))
    assert stage_reveal_ticks(preview, read(preview), 10080, 12961).after == stage_reveal(
        preview, read(preview), last).after
    for a, b in [(False, 960), (-1, 960), (480, 480), (0, 15841)]:
        rejected("INVALID_TICKS", lambda: stage_reveal_ticks(preview, read(preview), a, b))
    rejected("NO_GROUP_IN_RANGE", lambda: stage_reveal_ticks(preview, read(preview), 10080, 11520))
    opened = stage_reveal(preview, read(preview), [first[1], last[0]])
    assert [g["measureIds"] for g in read(opened.after)["saved"]] == [second, third, last[1:]]
    assert opened.undo(opened.after) == preview and opened.redo(preview) == opened.after
    assert stage_reveal(preview, read(preview), last).after == stage_rests(
        preview, read(preview), remove=[last]).after
    rejected("STALE_SOURCE", lambda: stage_reveal(preview, report, [first[0]]))
    rejected("NOT_SAVED", lambda: stage_reveal(preview, read(preview), [first[0], "bar:7"]))
    rejected("UNKNOWN_MEASURE", lambda: stage_reveal(preview, read(preview), ["missing"]))
    rejected("DUPLICATE_SELECTION", lambda: stage_reveal(preview, read(preview), [first[0]]*2))
    rejected("INVALID_SELECTION", lambda: stage_reveal(preview, read(preview), []))
    add = stage_rests(base, report, add=[last, first])
    assert [g["measureIds"] for g in read(add.after)["saved"]] == [first, last]
    resize = stage_rests(add.after, read(add.after), remove=[last], add=[last[1:]])
    extend = stage_rests(resize.after, read(resize.after), remove=[last[1:]], add=[last])
    assert extend.after == add.after
    clear = stage_rests(extend.after, read(extend.after), remove=[first, last])
    assert clear.after == base
    state = base
    history = [add, resize, extend, clear]
    for edit in history:
        state = edit.redo(state)
        flat = json.loads(state)
        flat["notation"]["spans"] = []
        assert pack(flat) == base
    for edit in reversed(history):
        state = edit.undo(state)
    assert state == base
    rejected("STALE_UNDO", lambda: add.undo(resize.after))
    rejected("STALE_REDO", lambda: add.redo(preview))
    rejected("STALE_SOURCE", lambda: stage_rests(base+b" ", report, add=[first]))
    stale = deepcopy(report)
    stale["measures"][7]["blocked"].clear()
    rejected("STALE_REPORT", lambda: stage_rests(base, stale, add=[last]))
    public = inspect_rests(base, origin_tick=0, target="ostf-6.0.0")
    rejected("PREVIEW_REQUIRED", lambda: stage_rests(base, public, add=[first]))
    for code, rows in [
        ("METER_CHANGE", [first+second]), ("REPEAT", [second+third]),
        ("VOICE_MISMATCH", [first, third+["bar:7"]]), ("PICKUP", [["bar:0"]+first]),
        ("TOO_SHORT", [first[:1]]), ("NONCONTIGUOUS", [last[::-1]]),
        ("UNKNOWN_MEASURE", [["absent", "bar:1"]]), ("OVERLAP", [last, last[1:]]),
        ("DUPLICATE_SELECTION", [last, last]), ("EMPTY_EDIT", [])]:
        rejected(code, lambda: stage_rests(base, report, add=rows))
    rejected("NOT_SAVED", lambda: stage_rests(base, report, remove=[first]))
    rejected("OVERLAP", lambda: stage_rests(preview, read(preview), add=[last]))
    assert read(base) == report

    # With no repeat or visit edge in the middle, adjacent groups can merge.
    simple = json.loads(base)
    del simple["performancePlans"], simple["notation"]["navigation"], simple["notation"]["performancePlanRefs"]
    plain = pack(simple)
    pair = stage_rests(plain, read(plain), add=[second, third]).after
    merged = stage_rests(pair, read(pair), remove=[second, third], add=[second+third])
    split = stage_rests(merged.after, read(merged.after), remove=[second+third], add=[second, third])
    assert split.after == pair and split.undo(pair) == merged.after
    # Repeat the entire four-bar rest. Each bar spans 1440 ticks after the meter change.
    loop = json.loads(merged.after)
    loop["performancePlans"] = [dict(id="notation-repeat", mode="orderedFinite",
        defaultRealization="fixed", visits=[
            dict(id=f"pass:{i}", ordinal=i, parts=[], sourceRange=dict(start=start, duration=length))
            for i, (start, length) in enumerate([(0, 10080), (4320, 11520)])])]
    loop["notation"]["performancePlanRefs"] = json.loads(preview)["notation"]["performancePlanRefs"]
    repeated_rest = pack(loop)

    def divide(t, data=repeated_rest, review=None):
        return stage_split_playhead(data, read(data) if review is None else review,
                                    plan_id="notation-repeat", performance_tick=t)

    divided = divide(7200)
    assert divided.after == divide(12960).after == divide(14399).after
    assert divided.after == stage_rests(repeated_rest, read(repeated_rest),
                                        remove=[second+third], add=[second, third]).after
    assert divided.undo(divided.after) == repeated_rest and divided.redo(repeated_rest) == divided.after
    assert stage_regroup(divided.after, read(divided.after), second+third).after == repeated_rest
    for tick in (4320, 7199, 7200, 10079, 10080, 12959, 12960, 15839):
        prior, current = locate(repeated_rest, tick), locate(divided.after, tick)
        assert current == dict(prior, measureCount=2, measureIds=second if prior["measureNumberInRest"] <= 2 else third,
                               measureNumberInRest=(prior["measureNumberInRest"] - 1) % 2 + 1)
    for t in (4320, 7199, 8640, 12959, 14400):
        rejected("REST_SIDE_TOO_SHORT", lambda: divide(t))
    rejected("NO_GROUP_AT_PLAYHEAD", lambda: divide(15840))
    rejected("REST_SIDE_TOO_SHORT", lambda: divide(19680, preview))
    rejected("STALE_SOURCE", lambda: divide(7200, divided.after, read(repeated_rest)))
    rejected("INVALID_INTEGER", lambda: divide(False))
    before, after = json.loads(repeated_rest), json.loads(divided.after)
    for doc in (before, after):
        doc["notation"]["spans"] = [s for s in doc["notation"]["spans"] if s.get("code") != "ostf:multi-measure-rest"]
    assert before == after
    # Use the final four-bar run for independent endpoint and singleton checks.
    edge = stage_reveal(merged.after, read(merged.after), [second[0], third[1]])
    assert read(edge.after)["saved"][0]["measureIds"] == [second[1], third[0]]

    # Keep duplicate-looking text, escaped property names and high precision opaque data verbatim.
    extra = b'"extensions":{"test.example":{"version":"1.0.0","data":{"spans":[],"n":1.000000000000000001}}},'
    decorated = b' { '+extra+base[1:].replace(b'"spans":[]', b'"sp\\u0061ns" : []')+b'\n'
    decorated_edit = stage_rests(decorated, read(decorated), add=[first])
    assert extra in decorated_edit.after and decorated_edit.undo(decorated_edit.after) == decorated
    legacy = json.loads(base)
    legacy["notation"]["extensions"] = {LEGACY: {"version": "1.0.0", "data": {"groups": [last]}}}
    raw = pack(legacy)
    rejected("MIGRATE_LEGACY_FIRST", lambda: stage_rests(raw, read(raw), remove=[last]))
    protected = json.loads(preview)
    protected["notation"]["spans"][0]["placement"] = "above"
    raw = pack(protected)
    rejected("PROTECTED_SPAN", lambda: stage_rests(raw, read(raw), remove=[first]))
    untouched = stage_rests(raw, read(raw), remove=[last]).after
    assert json.loads(untouched)["notation"]["spans"][0] == protected["notation"]["spans"][0]
    ref = json.loads(preview)
    ref["extensions"] = {"test.example": {"version": "1.0.0", "data": {"ref": "multi-rest:1"}}}
    raw = pack(ref)
    rejected("REFERENCED_SPAN", lambda: stage_rests(raw, read(raw), remove=[first]))

    collision = json.loads(base)
    collision["notation"]["id"] = "multi-rest:1"
    raw = pack(collision)
    rejected("ID_COLLISION", lambda: stage_rests(raw, read(raw), add=[first]))
    missing = json.loads(base)
    del missing["notation"]["spans"]
    raw = pack(missing)
    assert read(stage_rests(raw, read(raw), add=[first]).after)["saved"] == report["candidates"][:1]
    all_ids = [m["measureId"] for m in report["measures"]]
    assert stage_regroup(base, report, all_ids).after == preview
    assert stage_regroup(opened.after, read(opened.after), all_ids).after == preview
    assert stage_regroup(pair, read(pair), second+third).after == merged.after
    partial = stage_regroup(base, report, second+third).after
    assert [g["measureIds"] for g in read(partial)["saved"]] == [second, third]
    rejected("PARTIAL_GROUP", lambda: stage_regroup(preview, read(preview), last[1:]))
    rejected("UNCHANGED_SELECTION", lambda: stage_regroup(preview, read(preview), all_ids))
    rejected("STALE_SOURCE", lambda: stage_regroup(base, read(preview), first))
    rejected("NONCONTIGUOUS", lambda: stage_regroup(base, report, first+third))
    with tempfile.TemporaryDirectory() as temp:
        request = Path(temp) / "edit.json"
        request.write_bytes(pack(dict(report=report, add=groups)))
        cmd = [sys.executable, "-ESB", str(HERE / "edit_rests.py"), str(request)]
        assert subprocess.check_output(cmd, input=base) == preview
        failed = subprocess.run(cmd, input=preview, capture_output=True)
        assert failed.returncode == 2 and not failed.stdout
        assert json.loads(failed.stderr)["error"] == "STALE_SOURCE"
        request.write_bytes(pack(dict(report=read(preview), reveal=[first[1], last[0]])))
        assert subprocess.check_output(cmd, input=preview) == opened.after
        request.write_bytes(pack(dict(report=read(preview), revealTicks=[10080, 12960])))
        assert subprocess.check_output(cmd, input=preview) == ticks.after
        split_point = dict(planId="notation-repeat", performanceTick=12960)
        request.write_bytes(pack(dict(report=read(repeated_rest), splitPlayhead=split_point)))
        assert subprocess.check_output(cmd, input=repeated_rest) == divided.after
        request.write_bytes(pack(dict(report=read(repeated_rest), splitPlayhead=split_point,
                                      revealPlayhead=split_point)))
        denied = subprocess.run(cmd, input=repeated_rest, capture_output=True)
        assert denied.returncode == 2 and not denied.stdout and json.loads(denied.stderr)["error"] == "INVALID_REQUEST"
        point = dict(planId="notation-repeat", performanceTick=7200)
        request.write_bytes(pack(dict(report=read(preview), revealPlayhead=point)))
        assert subprocess.check_output(cmd, input=preview) == repeated.after
        for args, reason in [({"revealPlayhead": point, "reveal": first}, "INVALID_REQUEST"),
                             ({"revealPlayhead": dict(point, sourceTick=480)}, "INVALID_REQUEST"),
                             ({"revealPlayhead": dict(point, performanceTick=16800)}, "NO_GROUP_AT_PLAYHEAD")]:
            request.write_bytes(pack(dict(report=read(preview), **args)))
            denied = subprocess.run(cmd, input=preview, capture_output=True)
            assert denied.returncode == 2 and not denied.stdout and json.loads(denied.stderr)["error"] == reason
        request.write_bytes(pack(dict(report=report, regroup=all_ids)))
        assert subprocess.check_output(cmd, input=base) == preview
        request.write_bytes(pack(dict(report=read(preview), reveal=last, remove=[first])))
        denied = subprocess.run(cmd, input=preview, capture_output=True)
        assert denied.returncode == 2 and not denied.stdout
        assert json.loads(denied.stderr)["error"] == "INVALID_REQUEST"
    print("Playhead split: 4 to 2+2 on both visits, preserved positions, exact regroup, undo and CLI passed.")
    print("Playhead reveal: both visits, partial groups, unchanged score data, undo and CLI passed.")
    print("Selection, resize, split, merge, clear, regroup, exact undo/redo and CLI checks passed.")


if __name__ == "__main__":
    check()
