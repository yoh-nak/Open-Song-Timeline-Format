"""Run the same authored MIDI lanes against the installed Python package."""
from dataclasses import asdict
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from ostf_sdk import SdkError, describe_capabilities, read_core_midi_event_window

root = Path(__file__).resolve().parents[1]
fixture = json.loads((root / "sdk/fixtures/core-midi-event-window.json").read_bytes())
score = json.loads((root / fixture["source"]).read_bytes())
track = next(t for t in score["tracks"] if t["id"] == fixture["trackId"])
clip = next(c for c in track["clips"] if c["id"] == fixture["clipId"])
original = clip["midiEvents"]
profile = json.loads(describe_capabilities())
assert any(c["id"] == "core-midi-event-window" and c["module"] == "midi" for c in profile["claims"])
assert any("core-midi-event-window" in offer["claimIds"] for offer in profile["offers"])


def run(test, events, window, expected, error=None):
    clip["midiEvents"] = events
    source = bytearray(json.dumps(score).encode())
    before = bytes(source)
    try:
        rows = read_core_midi_event_window(source, test.get("track", track["id"]), test.get("clip", clip["id"]),
                                         *window, test.get("bytes", len(source)), test.get("checks", 2000))
    except SdkError as exc:
        assert exc.diagnostic.code == error, (test["name"], exc)
    else:
        assert error is None, test["name"]
        assert [[row.id, row.start_tick] for row in rows] == expected, test["name"]
        for row in rows:
            fields = {k: v for k, v in asdict(row).items() if v is not None}
            assert fields.pop("start_tick") == clip["start"] + row.clip_offset_tick
            fields["start"] = fields.pop("clip_offset_tick")
            if "target_note_id" in fields:
                fields["targetNoteId"] = fields.pop("target_note_id")
            assert fields == next(e for e in events if e["id"] == row.id), test["name"]
    assert source == before


for test in fixture["shapeCases"]:
    event = test["event"]
    run(test, [event], [0, 8000], [[event["id"], clip["start"] + event["start"]]],
        None if test["valid"] else "SDK.INVALID_STRUCTURE")
for test in fixture["windows"]:
    run(test, test.get("events", original), test["range"], test["points"])
for test in fixture["diagnostics"]:
    if test.get("clipChoices"):
        score["clipChoices"] = {}
    events = [original[0], original[0]] if test.get("duplicate") else [test["event"]] if "event" in test else original
    run(test, events, test.get("window", [0, 8000]), [], test["error"])
    score.pop("clipChoices", None)
print("Python Core MIDI message cases passed:", sum(len(fixture[k]) for k in ("shapeCases", "windows", "diagnostics")))
