"""Exact step positions across a divisions change."""
import json
from check_notation_clock import fixture as clock, worker

EXPECTED = [{"at": 0, "bpm": 96}, {"at": 240, "bpm": 112.125},
            {"at": 1920, "bpm": 80}, {"at": 2400, "bpm": 120}]


def mark(rate, offset=None):
    shift = "" if offset is None else f"<offset>{offset}</offset>"
    return (f"<direction><direction-type><metronome><beat-unit>quarter</beat-unit>"
            f"<per-minute>{rate}</per-minute></metronome></direction-type>{shift}"
            f'<sound tempo="{rate}"/></direction>').encode()


def fixture():
    end = b"<divisions>12</divisions></attributes>"
    return clock().replace(b"</direction>", b"</direction>" + mark("112.125", 2), 1).replace(
        end, end + mark(80) + mark(120, 12))


def check():
    route = dict(source="musicxml@4.0", target=worker.CORE)
    meta, score = worker.prepare(route, fixture())
    assert meta["report"]["tempoChangeCount"] == 4
    assert json.loads(score)["timeline"]["tempoChanges"] == EXPECTED
    for fmt in ("musicxml@4.0", "mxl@4.0"):
        _, output = worker.prepare(dict(source=worker.CORE, target=fmt), score)
        assert worker.prepare(dict(route, source=fmt), output)[1] == score
    print("MusicXML and MXL matched four tempo positions and rates")


if __name__ == "__main__":
    check()
