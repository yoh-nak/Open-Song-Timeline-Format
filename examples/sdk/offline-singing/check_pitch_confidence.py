"""Distinguish unsupported IPA from weak or ambiguous period measurements."""
import json
import math
from pathlib import Path
import random
import struct
import subprocess
import sys
import tempfile

from check_mapping import COMPACT, EXTENDED
from check_melisma import POLICY
from check_pitch_comparison import FRAMES, LEAD
from check_pitch_plan import ramp_score
from check_voice_choices import encode
from compare_pitch import _estimate, compare
from negotiate import UnsupportedPhonemes, run
from reuse import previous_by_voice


def probes():
    def estimate(values, dc, target):
        pcm = struct.pack("<6000h", *(x + dc for x in values))
        return _estimate(pcm, 3000, target)

    rng = random.Random(441)
    noise = [rng.randint(-200, 200) for _ in range(6000)]
    results = []
    for dc in (0, 12000):
        assert estimate([0]*6000, dc, 300) == dict(status="flat")
        reply = estimate(noise, dc, 300)
        assert reply == dict(status="uncertain", reason="weak-periodicity")
        results.append(dict(signal="noise", dc=dc, **reply))
        for target in (250, 300, 359.46, 500):
            for multiple in (1, 2, 3):
                hz = target * multiple
                samples = [round(8000 * math.sin(2*math.pi*hz*i/48000)) for i in range(6000)]
                reply = estimate(samples, dc, target)
                if multiple == 1:
                    assert reply["status"] == "estimated" and abs(reply["measuredHz"] - hz) < .01
                else:
                    assert reply == dict(status="uncertain", reason="shorter-period", periodDivisor=multiple)
                results.append(dict(signal="sine", dc=dc, targetHz=target, inputHz=hz, **reply))
    # Many identical minima cannot identify a unique period.
    assert estimate([100, -100]*3000, 0, 310) == dict(status="uncertain", reason="ambiguous-minimum")
    return results


def verify(root):
    results = probes()
    (root / "probes.json").write_bytes(encode(results))
    data = encode(ramp_score())
    policy = json.loads(POLICY)
    policy["choices"][0]["symbols"] = ["s", "ɑ"]
    settings = encode(policy)
    (root / "ramp.ostf").write_bytes(data)
    (root / "alternate.json").write_bytes(settings)
    left, right = root / "extended", root / "compact"
    opts = dict(ipa_choices=settings, mix=True)
    run(data, left, EXTENDED, strict=True, **opts)
    try:
        run(data, root / "blocked", COMPACT, strict=True, **opts)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 3
        assert exc.report["voices"][0]["phonemeIssues"][0]["alternatives"] == [["s", "a"]]
    else:
        raise AssertionError("unsupported vowel accepted")
    assert not (root / "blocked").exists()
    run(data, right, COMPACT, **opts)
    jobs = previous_by_voice(right)
    job, pcm, _ = jobs[LEAD]
    assert [p["symbol"] for p in job["phonemes"]] == ["s", "ɑ", "ɑ", "ɑ"]
    assert job["pcm"]["startFrame"] == 21000 and any(pcm[:6000])
    assert not any(pcm[6000:270000]) and any(jobs["voice.lower"][1])
    report = compare(left, right, LEAD, FRAMES)
    (root / "comparison.json").write_bytes(encode(report))
    assert [u["eventId"] for u in report["right"]["unsupported"]] == ["held.0", "held.1", "held.2"]
    for row in report["measurements"]:
        assert row["left"]["status"] == "estimated"
        assert row["right"] == dict(wavFrame=row["frame"]-21000, status="unsupported")
        assert "rightMinusLeftCents" not in row
    cli = [sys.executable, str(Path(__file__).with_name("compare_pitch.py")),
           str(right), str(left), LEAD, "30000"]
    reversed_row, = json.loads(subprocess.check_output(cli, timeout=30))["measurements"]
    assert reversed_row["left"] == report["measurements"][0]["right"]
    assert reversed_row["right"] == report["measurements"][0]["left"]
    assert "rightMinusLeftCents" not in reversed_row
    print("8 targets estimated, 16 higher tones and 2 noise windows withheld")
    print("3 unsupported vowel events, 6 comparisons without false pitch differences, reverse CLI verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
