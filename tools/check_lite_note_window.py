"""Exercise the public Python binding against the same cases as the JavaScript binding."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from ostf_sdk import SdkError, check_implementation_offer, describe_capabilities, read_lite_note_window

profile = describe_capabilities()
requirement = dict(module="lite", action="read", family="OSTF-Lite", version="1.0.0",
                   featureIds=["org.ostf.sdk.lite-note-window.v1"])
def assess(family):
    return check_implementation_offer(profile, len(profile), "lite-note-window",
                                      {"requirements": [{**requirement, "family": family}]})
assert [f["code"] for f in assess("OSTF-Lite")["findings"]] == ["bounded-claim-scope", "feature-semantics-unchecked"]
assert assess("OSTF")["status"] == "unsupported"

path = Path(__file__).resolve().parents[1] / "sdk/fixtures/lite-note-window.json"
fixture = json.loads(path.read_bytes())
original = (path.parent / fixture["source"]).read_bytes()
for case in fixture["cases"]:
    source = json.dumps(case["input"]).encode() if "input" in case else original
    data = bytearray(source)
    try:
        notes = read_lite_note_window(data, *case["range"], case.get("bytes", len(data)), case.get("events", 7))
    except SdkError as exc:
        assert exc.diagnostic.code == case.get("error"), (case, exc)
    else:
        assert [[n.id, n.clip_id, n.start_tick, n.end_tick, n.pitch, n.velocity] for n in notes] == [
            fixture["rows"][i] for i in case["rows"]
        ], case
    assert data == source
print(f"Python: {len(fixture['cases'])} Lite note-window cases passed")
