"""Run with sdk/python/src on PYTHONPATH. Optional output directory for audition."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import wave

HERE = Path(__file__).resolve().parent
HOST = HERE.parent / "offline-singing"
sys.path.insert(0, str(HOST))
from xsampa_host import prepare, render
from negotiate import run, UnsupportedPhonemes


def events(score):
    return [e for t in score["tracks"] for c in t["clips"]
            for p in c["vocalPerformances"] for e in p["phonemeEvents"]]


def verify(root):
    raw = (HOST / "mixed.ostf").read_bytes()
    assert prepare(raw)[0] == raw
    score = json.loads(raw)
    for event, symbol in zip(events(score), "sMAsiyEMAiyE", strict=True):
        event.update(alphabet="xsampa", symbol=symbol)
    source = json.dumps(score).encode()
    data, audit = prepare(source)
    assert json.loads(data) == json.loads(raw) and len(audit["conversions"]) == 12
    assert audit["sourceSha256"] == sha256(source).hexdigest()
    assert audit["renderSourceSha256"] == sha256(data).hexdigest()
    cmd = [sys.executable, "-B", str(HOST / "continuous.py"), "--singer"]
    lead = cmd + ["extended"]
    routes = {"voice.lower": cmd + ["compact-wide"]}
    events(score)[0].update(alphabet="ipa")
    mixed = json.dumps(score).encode()
    assert json.loads(prepare(mixed)[0]) == json.loads(raw)
    events(score)[1].update(symbol="unknown")
    result, error = render(json.dumps(score).encode(), root/"bad", [], routes)
    assert result is None and not error["conversions"] and not (root/"bad").exists()
    issue, = error["diagnostics"]
    assert issue["eventId"] == "a.lead" and issue["code"] == "unmapped-token"
    try:
        render(source, root/"compact", cmd + ["compact"], inspect_only=True)
    except UnsupportedPhonemes:
        assert not (root/"compact").exists()
    else:
        raise AssertionError("missing singer inventory accepted")
    original = run(raw, root/"ipa", lead, routes, strict=True, mix=True)
    reports, saved = render(source, root/"xs", lead, routes)
    assert audit == saved == json.loads((root/"xs/notation.json").read_bytes())
    for i, (a, b) in enumerate(zip(original, reports, strict=True)):
        assert a["outputPcm"] == b["outputPcm"] and not b["diagnostics"]
        x, y = [json.loads((root/name/f"{i}.request.json").read_bytes()) for name in ("ipa", "xs")]
        assert y["sourceSha256"] == audit["renderSourceSha256"]
        for key in ("units", "notes", "phonemes", "pitchCurves", "pcm"):
            assert x[key] == y[key]
        print(b["voiceId"], b["outputPcm"])
    for name in ("0.wav", "1.wav", "mix.wav"):
        a, b = [(root/k/name).read_bytes() for k in ("ipa", "xs")]
        assert a == b
        with wave.open(str(root/"xs"/name)) as wav:
            assert any(wav.readframes(wav.getnframes()))
        print(name, sha256(b).hexdigest())
    cached, second = render(mixed, root/"mixed", lead, routes, reuse=root/"xs")
    assert [r["mode"] for r in cached] == ["reused", "reused"]
    assert second["sourceSha256"] != audit["sourceSha256"]
    assert second["renderSourceSha256"] == audit["renderSourceSha256"]
    assert len(second["conversions"]) == 11
    for name in ("0.wav", "1.wav", "mix.wav"):
        assert (root/"mixed"/name).read_bytes() == (root/"ipa"/name).read_bytes()
    assert (HOST/"mixed.ostf").read_bytes() == raw
    print("PASS 12 events, mixed notation, strict singer inventory and 3 matching WAV files")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        verify(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            verify(Path(tmp))
