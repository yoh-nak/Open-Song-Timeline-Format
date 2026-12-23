# SPDX-License-Identifier: MIT
"""Replay a DAW tempo lane and mixed-meter grid from Core 5.4 and 6.0."""

from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import sys

if len(sys.argv) > 1:
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))

from ostf_sdk import SdkError
from ostf_sdk.core import (
    CoreMeterPoint, CoreTempoPoint, read_core_source_frame_positions, read_core_source_tick_positions,
    read_core_tempo_meter_map,
)


ROOT = Path(__file__).resolve().parents[2]
LIMIT = 120_000
POINT_LIMIT = 6


def read_fixture(root):
    return json.dumps(root, ensure_ascii=False).encode()


def verify_edition(score):
    ppq = score["ppq"]
    timeline = score["timeline"]
    timeline.update(
        tempoChanges=[{"at": 0, "bpm": 120}, {"at": ppq, "bpm": 90.125}, {"at": 4 * ppq, "bpm": 60}],
        meterChanges=[{"at": 0, "numerator": 4, "denominator": 4},
                      {"at": 4 * ppq, "numerator": 5, "denominator": 8, "beatGroups": [2, 3]},
                      {"at": 13 * ppq // 2, "numerator": 7, "denominator": 8, "beatGroups": [2, 2, 3]}],
        duration=10 * ppq, barOrigin=0,
    )
    original = read_fixture(score)
    source = bytearray(original)
    result = read_core_tempo_meter_map(source, LIMIT, POINT_LIMIT)
    assert (result.ppq, result.duration_ticks, result.bar_origin) == (ppq, 10 * ppq, 0)
    assert result.tempos == (CoreTempoPoint(0, "120", "1"), CoreTempoPoint(ppq, "721", "8"),
                             CoreTempoPoint(4 * ppq, "60", "1"))
    assert result.meters == (CoreMeterPoint(0, 4, 4, None), CoreMeterPoint(4 * ppq, 5, 8, (2, 3)),
                             CoreMeterPoint(13 * ppq // 2, 7, 8, (2, 2, 3)))
    ticks = [0, ppq - 1, ppq, ppq + 1, 4 * ppq - 1, 4 * ppq, 13 * ppq // 2, 10 * ppq]
    for rate in (44_100, 48_000, 96_000):
        frames = read_core_source_frame_positions(source, ticks, rate, LIMIT, 30)
        for point, tick in zip(frames, ticks, strict=True):
            quarters = Fraction(tick, ppq)
            seconds = min(quarters, 1) * Fraction(1, 2) + max(0, min(quarters - 1, 3)) * Fraction(480, 721)
            seconds += max(0, quarters - 4)
            expected = seconds * rate
            assert (point.source_tick, Fraction(int(point.numerator), int(point.denominator)),
                    point.sample_frame) == (tick, expected, round(expected))
        inverse = read_core_source_tick_positions(source, [rate // 2 - 1, rate // 2, rate // 2 + 1],
                                                  rate, 0, LIMIT, 30)
        assert [Fraction(int(row.numerator), int(row.denominator)) for row in inverse] == [
            ppq - Fraction(2 * ppq, rate), Fraction(ppq), ppq + Fraction(721 * ppq, 480 * rate)]
    assert source == original
    precise = original.replace(b'"bpm": 120', b'"bpm": 120.100000000000000001', 1)
    initial = read_core_tempo_meter_map(precise, LIMIT, POINT_LIMIT).tempos[0]
    assert initial == CoreTempoPoint(0, "120100000000000000001", "1000000000000000000")
    for key in ("duration", "barOrigin"):
        del timeline[key]
    absent = read_core_tempo_meter_map(read_fixture(score), LIMIT, POINT_LIMIT)
    assert absent.duration_ticks is None and absent.bar_origin is None
    return original


def verify_refusals(original):
    cases = 0

    def refuse(score, code, pointer=None, limit=LIMIT, points=POINT_LIMIT):
        nonlocal cases
        before = bytes(score)
        try:
            read_core_tempo_meter_map(score, limit, points)
        except SdkError as error:
            assert error.diagnostic.code == code, error
            if pointer:
                assert error.pointer == pointer, (error.pointer, error.diagnostic)
        else:
            raise AssertionError(f"Expected {code} at {pointer}")
        assert bytes(score) == before
        cases += 1

    baseline = json.loads(original)
    for path, field, value, pointer in [
        ("tempoChanges", "at", 2, "/timeline/tempoChanges"),
        ("tempoChanges", "bpm", False, "/timeline/tempoChanges"),
        ("tempoChanges", "bpm", 0, "/timeline/tempoChanges"),
        ("tempoChanges", "bpm", 1001, "/timeline/tempoChanges"),
        ("meterChanges", "at", 2, "/timeline/meterChanges"),
        ("meterChanges", "numerator", 0, "/timeline/meterChanges/0"),
        ("meterChanges", "denominator", 3, "/timeline/meterChanges/0"),
        ("meterChanges", "beatGroups", [2, 1], "/timeline/meterChanges/0/beatGroups"),
        ("meterChanges", "beatGroups", [True, 3], "/timeline/meterChanges/0/beatGroups"),
    ]:
        score = deepcopy(baseline)
        score["timeline"][path][0][field] = value
        refuse(read_fixture(score), "SDK.INVALID_STRUCTURE", pointer)
    for key in ("tempoChanges", "meterChanges"):
        score = deepcopy(baseline)
        points = score["timeline"][key]
        points[1]["at"] = points[0]["at"]
        refuse(read_fixture(score), "SDK.INVALID_STRUCTURE")
        score = deepcopy(baseline)
        score["timeline"][key][1:] = reversed(score["timeline"][key][1:])
        refuse(read_fixture(score), "SDK.INVALID_STRUCTURE")
    refuse(original, "SDK.RESOURCE_LIMIT", "/timeline", points=5)
    refuse(original, "SDK.RESOURCE_LIMIT", limit=len(original) - 1)
    refuse(original, "SDK.INVALID_ARGUMENT", points=True)
    refuse(original.replace(b'"5.4.0"', b'"5.0.0"'), "SDK.UNSUPPORTED_FORMAT")
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    legacy = json.loads((ROOT / "sdk/fixtures/lite-collapse-cases.json").read_bytes())["core"]
    native = json.loads((ROOT / "examples/sdk/composition-mixed-meter.ostf").read_bytes())
    original = verify_edition(legacy)
    verify_edition(native)
    print("Two Core editions, three sample rates, 48 exact positions, 18 inverse checks,"
          f" two high-precision BPM checks and {verify_refusals(original)} refusals")
