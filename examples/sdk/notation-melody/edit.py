"""Run from a source checkout after compiling the TypeScript SDK."""
from dataclasses import replace
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import CoreNotePlacement, SdkError, read_core_note_window, stage_notation_melody


def check():
    blank = stage_notation_melody(2, []).copy_bytes()
    held = CoreNotePlacement("held", 1440, 2400, 61)
    pickup = CoreNotePlacement("pickup", 240, 480, 60)
    first = stage_notation_melody(2, [held, pickup], blank).copy_bytes()
    data = stage_notation_melody(2, [held], first).copy_bytes()
    with TemporaryDirectory() as folder:
        path = Path(folder) / "melody.ostf"
        chord_path = Path(folder) / "triad.ostf"
        subprocess.run(["node", str(HERE / "edit.mjs"), str(path), str(chord_path)], check=True)
        triad = [replace(held, id=name, pitch=pitch) for name, pitch in
                 [("fifth", 67), ("third", 64), ("root", 60)]]
        major = stage_notation_melody(2, triad, data, allow_chords=True).copy_bytes()
        assert chord_path.read_bytes() == major
        minor = [replace(n, pitch=63) if n.id == "third" else n for n in triad]
        changed = stage_notation_melody(2, minor, major, allow_chords=True).copy_bytes()
        assert [n.pitch for n in read_core_note_window(changed, 0, 3840, 1048576, 100000)] == [60, 63, 67]
        saved = path.read_bytes()
        assert saved == data
        assert stage_notation_melody(2, [held], saved).copy_bytes() == saved
    notes = read_core_note_window(data, 0, 3840, 1048576, 100000)
    assert [(n.id, n.start_tick, n.end_tick, n.pitch) for n in notes] == [("held", 1440, 2400, 61)]
    moved = replace(held, start_tick=0, end_tick_exclusive=480, pitch=64)
    result = json.loads(stage_notation_melody(2, [moved], data).copy_bytes())
    assert result["notation"]["events"][0]["writtenPitch"]["step"] == "E"
    assert result["notation"]["events"][-1]["fullMeasureRest"]
    assert result["notation"]["spans"] == []
    assert stage_notation_melody(2, [], data).copy_bytes() == blank
    for raw in [blank, first, data]:
        score = json.loads(raw)
        for measure in score["notation"]["measures"]:
            cursor = 0
            for event in score["notation"]["events"]:
                if event["measureId"] == measure["id"]:
                    assert Fraction(**event["offsetQuarter"]) == cursor
                    cursor += Fraction(**event["durationQuarter"])
            assert cursor == 4
    for batch, source, code in [
        ([held, replace(held, id="other")], data, "SDK.INVALID_ARGUMENT"),
        ([held, replace(pickup, id="held")], data, "SDK.INVALID_ARGUMENT"),
        ([replace(held, pitch=True)], data, "SDK.INVALID_ARGUMENT"),
        ([replace(held, start_tick=1)], data, "SDK.INVALID_ARGUMENT"),
        ([], data.replace(b'Melody', b'Manual'), "SDK.UNSUPPORTED_FORMAT"),
    ]:
        try:
            stage_notation_melody(2, batch, source)
        except SdkError as error:
            assert error.diagnostic.code == code
        else:
            raise AssertionError(code)
    print("OK: identical OSTF bytes, bar coverage, move, delete and refusal cases")


if __name__ == "__main__":
    check()
