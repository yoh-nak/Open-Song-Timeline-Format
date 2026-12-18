"""Measure a sustained pitch after note-off and a separately timed final consonant."""
import json
from pathlib import Path
import struct
import sys
import tempfile
from unittest.mock import patch

from check_mapping import EXTENDED, refuse
from check_melisma import pitch
from check_negotiation import node, tone
from negotiate import exchange, run
from ostf_sdk._singing_transport import _place
from reuse import previous

HERE = Path(__file__).resolve().parent
SOURCE = (HERE / "coda.ostf").read_bytes()
MODE = "hold-last-frame/1"
ROUTES = {"voice.lower": node}


def verify(root):
    def save(name, data=SOURCE, hold=True, prior=None, inspect=False):
        return run(data, root / name, EXTENDED, routes=ROUTES, strict=True, voice_ends=True,
                   mix=True, hold_end_pitch=hold, reuse=root / prior if prior else None,
                   inspect_only=inspect)

    with patch("negotiate.exchange", wraps=exchange) as calls:
        refuse(run, SOURCE, root / "invalid", tone, hold_end_pitch=True)
        assert all(c.args[1]["operation"] == "capabilities" for c in calls.call_args_list)
        assert not (root / "invalid").exists()
    plan = save("dry", inspect=True)
    assert not (root / "dry").exists() and all(p["endPitch"] == MODE for p in plan)
    save("default", hold=False)
    held = save("held", prior="default")
    same = save("same", prior="held")
    assert all(r["mode"] == "full" and r["endPitch"] == MODE for r in held)
    assert all(r["mode"] == "reused" and r["endPitch"] == MODE for r in same)
    for i, midi in enumerate((69, 65)):
        job, pcm, _ = previous(root / "held", i)
        old, before, _ = previous(root / "default", i)
        assert job["endPitch"] == MODE and "endPitch" not in old
        for key in ("notes", "pitchCurves", "phonemes", "units", "sourceSha256", "pcm"):
            assert job[key] == old[key]
        assert held[i]["outputPcm"] == plan[i]["outputPcm"]
        assert job["pcm"]["startFrame"] == 21000 and job["notes"][0]["endFrame"] == 60000
        assert len(pcm) == 2 * (57480 if i == 0 else 51960)
        assert pcm == previous(root / "same", i)[1]
        # The independent limiter can inspect 64 samples into the future.
        limit = 39000 - (64 if i else 0)
        assert pcm[:2*limit] == before[:2*limit]
        for samples, note in [(before, midi), (pcm, midi+1)]:
            hz = pitch(struct.unpack(f"<{len(samples)//2}h", samples), 63000-21000)
            expected = 440 * 2 ** ((note-69)/12)
            print(job["voice"]["id"], "measured", round(hz, 2), "expected", round(expected, 2))
            assert abs(hz-expected) < .25
        cmd = EXTENDED if i == 0 else node
        reply = exchange(cmd, job)
        assert _place(job, reply) == pcm
        refuse(_place, job, dict(reply, endPitch="unexpected"))
        del reply["endPitch"]
        refuse(_place, job, reply)

    lead, audio, _ = previous(root / "held", 0)
    final = lead["phonemes"][-1]
    assert (final["id"], final["startFrame"], final["endFrame"]) == ("final.s", 72000, 78000)
    assert any(audio[2*53000:2*56000])
    probe = run(SOURCE, root / "probe", node, hold_end_pitch=True, voice_ends=True)
    assert [d["eventId"] for d in probe[0]["diagnostics"]] == ["s.lead", "final.s"]
    assert not any(previous(root / "probe", 0)[1][2*51000:2*57000])

    # A new phone starting at the boundary does not inherit the preceding curve.
    score = json.loads(SOURCE)
    for track in score["tracks"]:
        perf = track["clips"][0]["vocalPerformances"][0]
        next(e for e in perf["phonemeEvents"] if e["symbol"] == "a")["duration"] = 960
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][-1]["start"] = 960
    plain = run(json.dumps(score).encode(), root / "plain", tone, inspect_only=True, hold_end_pitch=True)
    assert all("endPitch" not in p for p in plain)

    # A point exactly at note-off is outside the half-open gate. Moving it must not change PCM.
    score = json.loads(SOURCE)
    curve = score["tracks"][1]["clips"][0]["vocalPerformances"][0]["pitchCurves"][0]
    curve["points"][-1]["value"] = 500
    edited = json.dumps(score).encode()
    updated = save("edit", edited, prior="held")
    assert [r["mode"] for r in updated] == ["reused", "partial"]
    assert updated[1]["endPitch"] == MODE and updated[1]["replacedFrames"] == [23936, 72960]
    save("fresh", edited)
    assert (root / "edit/mix.wav").read_bytes() == (root / "held/mix.wav").read_bytes()
    assert (root / "edit/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    # Independent equivalent lower note: extend the gate, omit the boundary step.
    lower = score["tracks"][1]["clips"][0]
    lower["notes"][0]["duration"] = 1200
    curve["points"].pop()
    reference = save("reference", json.dumps(score).encode())
    assert "endPitch" not in reference[1] and reference[0]["endPitch"] == MODE
    assert previous(root / "reference", 1)[1] == previous(root / "held", 1)[1]
    print("6000-frame final s, unsupported silence, mode binding and note-off step verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
