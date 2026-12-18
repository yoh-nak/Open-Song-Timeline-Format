"""Measure a rising and falling held vowel after switching singers."""
from copy import deepcopy
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

from check_mapping import COMPACT, EXTENDED
from check_melisma import POLICY, SOURCE, pitch
from check_voice_choices import encode
from negotiate import _pitch_plan, run
from ostf_sdk._singing_preflight import _SelectionError
from reuse import previous


def ramp_score():
    score = json.loads(SOURCE)
    curves = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"]
    curves[0].update(interpolation="linear", points=[dict(at=0, value=0), dict(at=960, value=200)])
    curves[1].update(interpolation="linear", points=[dict(at=960, value=50), dict(at=1920, value=-50)])
    return score


def verify(root):
    score = ramp_score()
    data = encode(score)
    alt = json.loads(POLICY)
    alt["choices"][0]["symbols"] = ["s", "ɑ"]
    alternate = encode(alt)
    (root / "ramp.ostf").write_bytes(data)
    (root / "alternate.json").write_bytes(alternate)

    def save(label, source=data, engine=COMPACT, policy=alternate, **kwargs):
        return run(source, root / label, COMPACT, routes={"voice.lead": engine},
                   ipa_choices=policy, mix=True, pitch_plan=True, **kwargs)

    def select(issue):
        return encode(dict(format="offline-selection/1", selections=[
            dict(voiceId="voice.lead", unitId="unit.sa", selectionId=issue["selectionId"], symbols=["s", "a"])]))

    save("before", engine=EXTENDED, strict=True)
    selected = select(save("dry", inspect_only=True)[0]["phonemeIssues"][0])
    (root / "selected.json").write_bytes(selected)
    plans = save("dry", inspect_only=True, strict=True, apply_ipa=selected)
    assert not (root / "dry").exists()
    (root / "plans.json").write_bytes(encode(plans))
    cli = [sys.executable, str(Path(__file__).with_name("negotiate.py")), "--strict", "--inspect",
           "--pitch-plan", "--mix", "--ipa-choices", str(root / "alternate.json"),
           "--apply-ipa", str(root / "selected.json"), str(root / "ramp.ostf"), str(root / "cli"), *COMPACT]
    reply = subprocess.run(cli, capture_output=True, timeout=30, check=True)
    assert json.loads(reply.stdout) == plans and not (root / "cli").exists()
    plan = plans[0]["pitchPlan"]
    assert plan["format"] == "offline-pitch-plan/1"
    assert plan["pitchCurves"][0]["points"][1] == dict(at=480, frame=36000, value=100, derived=True)
    assert [e["symbol"] for e in plan["phonemes"]] == ["s", "a", "a", "a"]
    assert [e["startFrame"] for e in plan["phonemes"]] == [21000, 24000, 60000, 108000]
    a, b, c = plan["notes"]
    assert a["segments"] == [
        dict(startFrame=24000, endFrame=36000, firstCents=0, lastCents=100*11999/12000),
        dict(startFrame=36000, endFrame=60000, firstCents=100, lastCents=100+100*23999/24000)]
    assert abs(b["segments"][0]["lastCents"] - (-50 + 100/48000)) < 1e-9
    assert c["segments"][0]["firstCents"] == c["segments"][0]["lastCents"] == -25
    flat = plans[1]["pitchPlan"]["notes"][0]
    assert flat["curveId"] is None and flat["segments"][0]["lastCents"] == 0
    reports = save("after", strict=True, apply_ipa=selected, reuse=root / "before")
    assert reports[1]["mode"] == "reused"
    assert [r["pitchPlan"] for r in reports] == [p["pitchPlan"] for p in plans]
    run(data, root / "control", COMPACT, ipa_choices=POLICY, strict=True, mix=True)
    assert (root / "control/mix.wav").read_bytes() == (root / "after/mix.wav").read_bytes()
    job, pcm, _ = previous(root / "after", 0)
    assert job["pitchCurves"] == plan["pitchCurves"] and "pitchPlan" not in job
    samples = struct.unpack("<135480h", pcm)
    measured = []
    # The existing estimator compares two 4800-frame windows a period apart.
    # Use the midpoint of both windows, and independent tick-to-time slopes.
    for frame, midi, cents in [(30000, 62, 50), (42000, 62, 125), (54000, 62, 175),
                               (72000, 65, 25), (96000, 65, -25), (120000, 69, -25)]:
        expected = 440 * 2 ** ((midi - 69 + cents/100) / 12)
        hz = pitch(samples, frame - 21000 - 2400 - round(24000 / expected))
        measured.append(dict(frame=frame, expectedHz=round(expected, 2), measuredHz=round(hz, 2)))
        print(measured[-1])
        assert abs(hz - expected) < .25
    (root / "measured.json").write_bytes(encode(measured))

    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"][1]["points"][1]["value"] = -100
    edited = encode(score)
    try:
        save("bad", source=edited, apply_ipa=selected)
    except _SelectionError as exc:
        issue, = exc.report["recovery"]["voices"][0]["phonemeIssues"]
        refreshed = select(issue)
    else:
        raise AssertionError("old pitch accepted")
    assert not (root / "bad").exists()
    changed = save("edited", source=edited, strict=True, reuse=root / "after", apply_ipa=refreshed)
    assert [r["mode"] for r in changed] == ["partial", "reused"]
    save("fresh", source=edited, strict=True, policy=POLICY)
    assert (root / "edited/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    assert previous(root / "edited", 0)[1] != pcm
    # A step holds to the exclusive boundary. A single-frame gate has one value.
    probe = deepcopy(job)
    probe["pitchCurves"][0]["interpolation"] = "step"
    probe["notes"][1]["endFrame"] = 60001
    first, second, _ = _pitch_plan(probe)["notes"]
    assert [s["lastCents"] for s in first["segments"]] == [0, 100]
    assert second["segments"][0]["firstCents"] == second["segments"][0]["lastCents"] == 50
    probe["pitchCurves"].append(probe["pitchCurves"][0])
    try:
        _pitch_plan(probe)
    except ValueError as exc:
        assert "single curve" in str(exc)
    else:
        raise AssertionError("ambiguous pitch accepted")
    print("Inspection, stale pitch rejection, incremental render and both control WAVs verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
