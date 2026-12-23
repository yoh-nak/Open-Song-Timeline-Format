"""Run beside move_staff.py with an installed Python SDK."""
from hashlib import sha256
import json

from ostf_sdk.core import (CoreNotePlacement, stage_notation_beams, stage_notation_ending,
                           stage_notation_rests, stage_piano_score)
from move_staff import StaffEditError, inspect_beams, preview_rest_split, split_rest


def digest(data):
    return sha256(data).hexdigest()


def reject(code, data, key, tick, revision=None):
    for operation in (preview_rest_split, split_rest):
        try:
            operation(data, revision or digest(data), key, tick)
        except StaffEditError as exc:
            assert str(exc) == code, (exc, code)
        else:
            raise AssertionError(code)


def check():
    # A pickup followed by a full 6/8 bar. Absolute Tick 1200 is offset 720.
    source = stage_piano_score(2, [], [], [], meters=[(0, 6, 8)], pickup_ticks=480).copy_bytes()
    kept = [("melody", 0, 0, 240), ("melody", 0, 240, 240)]
    source = stage_notation_rests(source, kept).copy_bytes()
    events = inspect_beams(source)["events"]
    key = next(r["eventId"] for r in events if r["sourceTick"] == 480 and r["voiceId"] == "lower-voice")
    args = (source, digest(source), key, 1200)
    plan = preview_rest_split(*args)
    result = split_rest(*args)
    assert plan["candidateSha256"] == digest(result)
    assert [e["value"]["dots"] for e in plan["added"]] == [1, 1]
    assert result == stage_notation_rests(source, kept + [("lower", 1, 0, 720),
                                                         ("lower", 1, 720, 720)]).copy_bytes()
    assert stage_notation_rests(result, kept).copy_bytes() == source
    for tick in (480, 1920, 2400, True):
        reject("NOT_INSIDE_REST", source, key, tick)
    reject("UNSUPPORTED_REST_SPLIT", source, key, 960)
    reject("UNSUPPORTED_REST_SPLIT", source, key, 481)
    reject("UNKNOWN_EVENT", source, "missing", 1200)
    reject("STALE_SOURCE", result, key, 1200, digest(source))

    short = stage_notation_ending(source, 720).copy_bytes()
    divided = split_rest(short, digest(short), key, 960)
    assert inspect_beams(divided)["measures"] == inspect_beams(short)["measures"]
    assert stage_notation_rests(divided, kept).copy_bytes() == short

    # Tuplet rests and sounded notes must never be rewritten as plain rests.
    hand = [CoreNotePlacement("lead", 0, 160, 60)]
    triplet = stage_piano_score(1, hand, [], [], tuplets=[("melody", 0, 3)]).copy_bytes()
    triplet = stage_notation_beams(triplet).copy_bytes()
    rest = next(e for e in json.loads(triplet)["notation"]["events"]
                if e["kind"] == "rest" and "timeModification" in e["value"])
    reject("TUPLET_REST", triplet, rest["id"], 240)
    reject("NOT_REST", triplet, "event:lead:0", 120)
    print("PASS pickup, compound full rest, short final bar, exact reversal and 10 rejection cases")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    check()
