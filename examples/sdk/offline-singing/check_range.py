"""Compare incremental renders against independently requested whole stems."""
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

import negotiate
from negotiate import exchange, run
from ostf_sdk._singing_range import _window

HERE = Path(__file__).resolve().parent
SOURCE = (HERE / "phrase.ostf").read_bytes()
TONE = [sys.executable, str(HERE / "tone.py")]
ROUTES = {"voice.lower": ["node", str(HERE / "harmonic.mjs")]}


def wav(folder, index):
    return (folder / f"{index}.wav").read_bytes()


def verify(root):
    base = root / "original"
    run(SOURCE, base, TONE, ROUTES)
    with patch.object(negotiate, "exchange", wraps=exchange) as calls:
        reports = run(SOURCE, root / "unchanged", TONE, ROUTES, reuse=base)
        assert all(r["mode"] == "reused" for r in reports)
        assert all(c.args[1]["operation"] == "capabilities" for c in calls.call_args_list)

    def compare(label, score, modes, prior=base):
        source = json.dumps(score, ensure_ascii=False, indent=2).encode()
        (root / f"{label}.ostf").write_bytes(source)
        dest = root / label
        with patch.object(negotiate, "exchange", wraps=exchange) as calls:
            reports = run(source, dest, TONE, ROUTES, reuse=prior)
            jobs = [c.args[1] for c in calls.call_args_list if c.args[1]["operation"] == "render"]
        full = root / ("full-" + label)
        control = run(source, full, TONE, ROUTES)
        assert [r["mode"] for r in reports] == modes
        assert len(jobs) == sum(m != "reused" for m in modes)
        for i, r in enumerate(reports):
            assert wav(dest, i) == wav(full, i)
            assert r["diagnostics"] == control[i]["diagnostics"]
            assert r["renderSha256"] == control[i]["renderSha256"]
            if modes[i] == "partial":
                assert r["contextPcm"]["frameCount"] < r["pcm"]["frameCount"]
                assert any(j["requestId"] == r["contextRequestId"] for j in jobs)
            print(label, r["voiceId"], r["mode"], r.get("replacedFrames"),
                  r.get("contextPcm", {}).get("frameCount"), "WAV identical")
        return reports

    score = json.loads(SOURCE)
    lower = score["tracks"][1]["clips"][0]
    lower["notes"][2]["pitch"] += 4
    reports = compare("pitch", score, ["reused", "partial"])
    assert reports[1]["replacedFrames"] == [107936, 156000]
    assert wav(base, 1) != wav(root / "pitch", 1)
    lower["notes"][-1]["pitch"] -= 2
    reports = compare("release", score, ["reused", "partial"], root / "pitch")
    assert reports[1]["replacedFrames"] == [203936, 252960]
    assert wav(root / "pitch", 1)[-1920:] != wav(root / "release", 1)[-1920:]

    score = json.loads(SOURCE)
    unit = score["lyrics"]["units"][2]
    unit.update(text="は", pronunciation="ハ")
    unit["phonetics"][0]["symbols"][0] = "h"
    score["lyrics"]["phrases"][0]["text"] = "さあはああ"
    events = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    next(e for e in events if e["id"] == "s.lead.2")["symbol"] = "h"
    reports = compare("lyric", score, ["partial", "partial"])
    assert reports[0]["replacedFrames"] == [102000, 156000]
    assert reports[0]["diagnostics"][0]["symbol"] == "h"
    assert wav(base, 0) != wav(root / "lyric", 0)

    score = json.loads(SOURCE)
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"][0]["points"][1]["value"] = -50
    compare("curve", score, ["partial", "reused"])
    score["timeline"]["tempoChanges"][1]["bpm"] = 84
    compare("tempo", score, ["full", "full"])
    old = json.loads((base / "0.request.json").read_bytes())
    different = json.loads(json.dumps(old))
    different["capabilities"]["engineId"] = "changed-voice"
    assert _window(old, different) is None
    del old["capabilities"]["range"]
    assert _window(old, old) is None
    data = wav(base, 1)
    (base / "1.wav").write_bytes(data[:-1] + bytes([data[-1] ^ 1]))
    try:
        run(SOURCE, root / "invalid", TONE, ROUTES, reuse=base)
    except ValueError as exc:
        assert "stale singing PCM" in str(exc) and not (root / "invalid").exists()
    else:
        raise AssertionError("altered stem accepted")
    finally:
        (base / "1.wav").write_bytes(data)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        result = Path(sys.argv[1])
        result.mkdir(parents=True, exist_ok=False)
        verify(result)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            verify(Path(tmp))
