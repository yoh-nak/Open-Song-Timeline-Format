"""Exercise the installed Python binding with the shared Core fixtures."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from ostf_sdk import SdkError, describe_capabilities, read_core_lyric_window

root = Path(__file__).resolve().parents[1]
fixture = json.loads((root / "sdk/fixtures/core-lyric-window.json").read_bytes())
score = (root / fixture["source"]).read_bytes()
assert any(o["id"] == "core-lyric-window" for o in json.loads(describe_capabilities())["offers"])
for test in fixture["cases"]:
    data = json.loads((root / test["source"]).read_bytes() if "source" in test else score)
    for path, value in test.get("patch", {}).items():
        *steps, key = path.split("/")
        owner = data
        for step in steps:
            owner = owner[int(step) if isinstance(owner, list) else step]
        owner[key] = value
    source = bytearray(json.dumps(data, ensure_ascii=False).encode())
    original = bytes(source)
    try:
        result = read_core_lyric_window(source, test.get("track", "lead"), *test["window"],
                                        test.get("bytes", len(source)), test.get("checks", 2000))
    except SdkError as error:
        assert error.diagnostic.code == test.get("error"), (test["name"], error)
    else:
        assert "error" not in test, test["name"]
        assert [[n.id, n.start_tick, n.end_tick, n.pitch] for n in result.notes] == [
            next(row for row in fixture["rows"] if row[0] == key) for key in test["notes"]], test["name"]
        group = fixture["alignment"]
        units = test.get("units", group["unitIds"])
        assert [(a.id, list(a.unit_ids), list(a.note_ids), a.voice_id) for a in result.alignments] == (
            [(group["id"], units, group["noteIds"], group["voiceId"])] if test["groups"] else []), test["name"]
        assert result.unit_text == ({k: fixture["text"][k] for k in units} if test["groups"] else {}), test["name"]
    assert source == original
print(f"Python: {len(fixture['cases'])} Core lyric-window cases passed")
