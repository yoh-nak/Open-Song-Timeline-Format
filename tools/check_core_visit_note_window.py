"""Exercise the installed Python binding with the shared Core fixtures."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from ostf_sdk import SdkError, describe_capabilities, read_core_visit_note_window

root = Path(__file__).resolve().parents[1]
fixture = json.loads((root / "sdk/fixtures/core-visit-note-window.json").read_bytes())
score = (root / fixture["source"]).read_bytes()
assert any(o["id"] == "core-visit-note-window" for o in json.loads(describe_capabilities())["offers"])
assert any(o["id"] == "core-visit-part-note-window" for o in json.loads(describe_capabilities())["offers"])
for test in fixture["cases"]:
    data = json.loads((root / test["source"]).read_bytes() if "source" in test else score)
    for path, value in test.get("patch", {}).items():
        *steps, key = path.split("/")
        owner = data
        for step in steps:
            owner = owner[int(step) if isinstance(owner, list) else step]
        owner[key] = value
    source = bytearray(json.dumps(data).encode())
    original = bytes(source)
    try:
        notes = read_core_visit_note_window(source, test.get("plan", "repeat"), *test["window"], test.get("bytes", len(source)),
                                      test.get("checks", 2000))
    except SdkError as exc:
        assert exc.diagnostic.code == test.get("error"), (test["name"], exc)
    else:
        assert "error" not in test, test["name"]
        assert [[v.visit_id,v.performance_start_tick,v.performance_end_tick,n.track_id,n.clip_id,n.id,n.start_tick,n.end_tick,n.pitch,n.sound_slot_id,n.velocity,n.probability]
                for v in notes for n in [v.note]] == [fixture["rows"][i] for i in test["rows"]], test["name"]
    assert source == original
print(f"Python: {len(fixture['cases'])} Core Visit note-window cases passed")
