"""Exercise the installed Python binding with the shared Core fixtures."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from ostf_sdk import SdkError, describe_capabilities, read_core_phoneme_window

root = Path(__file__).resolve().parents[1]
fixture = json.loads((root / "sdk/fixtures/core-phoneme-window.json").read_bytes())
score = (root / fixture["source"]).read_bytes()
assert any(o["id"] == "core-phoneme-window" for o in json.loads(describe_capabilities())["offers"])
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
        result = read_core_phoneme_window(source, test.get("voice", "voice.lead"), test.get("clip", "chorus"), *test["window"],
                                        test.get("bytes", len(source)), test.get("checks", 2000))
    except SdkError as error:
        assert error.diagnostic.code == test.get("error"), (test["name"], error)
    else:
        assert "error" not in test, test["name"]
        assert [[e.id, e.unit_id, e.note_id, e.alphabet, e.namespace, e.symbol, e.clip_offset_tick,
                 e.start_tick, e.end_tick, e.order] for e in result] == test["rows"], test["name"]
    assert source == original
print(f"Python: {len(fixture['cases'])} Core phoneme-window cases passed")
