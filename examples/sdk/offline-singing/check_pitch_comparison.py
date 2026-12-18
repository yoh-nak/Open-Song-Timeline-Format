"""Exercise independent engines with different WAV origins, latency and tails."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import wave

from check_mapping import COMPACT
from check_melisma import POLICY
from check_negotiation import node
from check_pitch_plan import ramp_score
from check_voice_choices import encode
from compare_pitch import _estimate, compare
from negotiate import UnsupportedPhonemes, run
from reuse import previous_by_voice

LEAD = "voice.lead"
FRAMES = [30000, 42000, 54000, 72000, 96000, 120000]


def verify(root):
    data = encode(ramp_score())
    (root / "ramp.ostf").write_bytes(data)
    left, right = root / "python", root / "node"
    options = dict(ipa_choices=POLICY, mix=True, pitch_plan=True)
    run(data, left, COMPACT, strict=True, **options)
    try:
        run(data, root / "blocked", node, strict=True, **options)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 1
        assert exc.report["voices"][0]["unsupported"][0]["eventId"] == "attack"
    else:
        raise AssertionError("unsupported consonant rendered in strict mode")
    assert not (root / "blocked").exists()
    run(data, right, node, start_frame=0, **options)
    result = compare(left, right, LEAD, FRAMES)
    (root / "comparison.json").write_bytes(encode(result))
    assert result["right"]["unsupported"] == [dict(eventId="attack", alphabet="ipa", symbol="s")]
    assert result["left"]["unsupported"] == []
    assert [result[k]["timing"]["latencyFrames"] for k in ("left", "right")] == [0, 256]
    assert [result[k]["frameCount"] for k in ("left", "right")] == [135480, 156960]
    for row, (midi, cents) in zip(result["measurements"],
                                  [(62, 50), (62, 125), (62, 175), (65, 25), (65, -25), (69, -25)], strict=True):
        expected = 440 * 2 ** ((midi - 69 + cents/100) / 12)
        assert abs(row["targetHz"] - expected) < 1e-8
        assert row["left"]["wavFrame"] == row["frame"] - 21000
        assert row["right"]["wavFrame"] == row["frame"]
        print(row["frame"], *(round(row[k]["measuredHz"], 3) for k in ("left", "right")),
              round(row["rightMinusLeftCents"], 3))
        assert all(abs(row[k]["measuredHz"] - expected) < .25 for k in ("left", "right"))
    cmd = [sys.executable, str(Path(__file__).with_name("compare_pitch.py")), str(left), str(right),
           LEAD, *map(str, FRAMES)]
    assert json.loads(subprocess.check_output(cmd, timeout=30)) == result
    py, js = previous_by_voice(left), previous_by_voice(right)
    assert any(py[LEAD][1][:6000]) and not any(py["voice.lower"][1][:6000])
    for v in (LEAD, "voice.lower"):
        pcm = js[v][1]
        assert not any(pcm[:48000]) and any(pcm[48000:48002])
        assert any(py[v][1][6000:6020])
    # Reroute only the lead. Compare aligned stems with independent whole-song renders.
    mixed = root / "mixed"
    reports = run(data, mixed, COMPACT, routes={LEAD: node}, reuse=left, **options)
    assert [r["mode"] for r in reports] == ["full", "reused"]
    stems = previous_by_voice(mixed)
    assert stems[LEAD][1] == js[LEAD][1][42000:]
    assert stems["voice.lower"][1] == py["voice.lower"][1]
    with wave.open(str(mixed / "mix.wav"), "rb") as f:
        assert f.getnframes() == 135960
    assert _estimate(bytes(12000), 3000, 300)["status"] == "flat"
    assert _estimate(py[LEAD][1], 9000, 360)["status"] == "outside-search"
    # A different IPA choice must fail even with the same source bytes.
    variant = json.loads(POLICY)
    variant["choices"][0]["symbols"] = ["s", "ɑ"]
    run(data, root / "different", COMPACT, ipa_choices=encode(variant))
    altered = ramp_score()
    altered["tracks"][0]["clips"][0]["notes"][1]["pitch"] += 1
    run(encode(altered), root / "changed", COMPACT, **options)
    for folder, voice, frames in [(right, LEAD, [36000]), (right, LEAD, [22000]),
                                  (right, "missing", FRAMES), (root / "changed", LEAD, FRAMES),
                                  (root / "different", LEAD, FRAMES), (right, LEAD, [])]:
        try:
            compare(left, folder, voice, frames)
        except ValueError:
            continue
        raise AssertionError("invalid comparison accepted")
    print("Aligned Python/Node stems, strict refusal, mixed reuse and incompatible inputs verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
