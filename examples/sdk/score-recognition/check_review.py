"""Verify engine replay, partial review, corrected preview and CLI output."""
from hashlib import sha256
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

from replay import capture, HERE, SOURCES, example, bridge, review

CASES = HERE / "review-cases"
EXPECTED = ["layout.ambiguous", "meter.ambiguous", "key.low-confidence",
            "beam.ambiguous", "measure.unread", "voice.ambiguous",
            "repeat.unsupported", "event.ambiguous"]


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError("accepted invalid review")


def check(kind, name):
    src = HERE/name
    path = CASES/(kind+".json")
    changes = CASES/(kind+".fixes.json")
    raw = path.read_bytes()
    fixes = bridge.parse(changes.read_bytes())
    req = review.request(src.read_bytes(), kind, 2)
    observed = capture(src.read_bytes(), kind)
    observed_report, data = review.review(req,bridge.dump(observed).encode())
    assert data is None and len(observed_report["diagnostics"]) == 10
    assert example(kind) == (raw, fixes)
    first, data = review.review(req, raw)
    assert first == review.review(req, raw)[0]
    assert not first["canStage"] and data is None and first["candidate"] is None
    issues = first["diagnostics"]
    assert [d["code"] for d in issues] == EXPECTED
    for d in issues:
        item = next(c for c in first["items"] if c["id"] == d["id"])
        assert item["needsReview"] and d["box"] == item["box"] and d["page"] == 1
    partial = dict(fixes, edits={k:v for k,v in fixes["edits"].items() if k not in ("m2.measure","m2.voice")})
    mid, data = review.review(req, raw, partial)
    assert mid["diagnostics"] == issues[4:6] and data is None
    final, data = review.review(req, raw, fixes)
    assert final["canStage"] and not final["diagnostics"]
    assert sum(i["corrected"] for i in final["items"]) == 8
    assert [r.get("pitch") for r in final["candidate"]["rows"]] == [66,66,None,66,65,70,71,67]
    assert sha256(data).hexdigest() == "f7ffeb6a4071fdf4f0a18386170921bb8fa051d0840b0658aacefebb15e0cf8d"
    for key, value in [("meter","3/4"),("key","+2"),("layout","two-systems"),
                       ("m2.voice","split"),("m1.beam","joined"),("m2.repeat","end")]:
        invalid = dict(fixes, edits={**fixes["edits"],key:value})
        report, blocked = review.review(req, raw, invalid)
        assert blocked is None and report["diagnostics"][0]["id"] == key
    reject(review.review, req, raw+b" ", fixes)
    reject(review.review, dict(req, sourceType="other"), raw)
    bad = bridge.parse(raw)
    bad["marks"]["m2.voice"]["box"] = [0,1,1,0]
    reject(review.review, req, bridge.dump(bad).encode())
    with TemporaryDirectory() as tmp:
        approval = Path(tmp)/"review.json"
        def call(op, *paths, ok=True):
            proc = run([sys.executable,review.__file__,op,src,kind,"2",path,*paths],capture_output=True)
            assert (proc.returncode==0)==ok, proc.stderr
            return proc.stdout
        approval.write_bytes(call("inspect"))
        assert bridge.parse(approval.read_bytes()) == first
        assert call("stage",changes,approval,ok=False) == b""
        approval.write_bytes(call("correct",changes))
        assert bridge.parse(approval.read_bytes()) == final
        assert call("stage",changes,approval) == data
    print(kind, "8 -> 2 -> 0, stage OK", flush=True)


if __name__ == "__main__":
    from PIL import Image
    from io import BytesIO
    empty = BytesIO()
    Image.new("L", (240,100),255).save(empty,"PNG")
    broken = capture(empty.getvalue(), "scan-png")
    blocked, data = review.review(broken["request"],bridge.dump(broken).encode())
    assert data is None and len(blocked["diagnostics"]) == 19
    assert all(d["box"] == [0,0,1,1] for d in blocked["diagnostics"])
    for kind, name in SOURCES.items():
        check(kind, name)
