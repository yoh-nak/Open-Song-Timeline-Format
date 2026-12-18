"""Inject known PCM zeros before placement, then scan the placed stems and compare pitch."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch

from check_mapping import COMPACT
from check_melisma import POLICY
from check_negotiation import node
from check_pitch_plan import ramp_score
from check_voice_choices import encode
from compare_pitch import compare
from negotiate import exchange, run
from reuse import previous_by_voice
from vowel_gaps import inspect_render, inspect_stem

LEAD = "voice.lead"
CUTS = [(29952, 30048), (42000, 42095), (59952, 60048), (95000, 95480)]


def inject(command, job):
    reply = exchange(command, job)
    if job["operation"] == "render" and job["voice"]["id"] == LEAD:
        raw = bytearray(base64.b64decode(reply["audio"]))
        offset = reply["timing"]["latencyFrames"] - job["pcm"]["startFrame"]
        for a, b in CUTS:
            raw[2*(a+offset):2*(b+offset)] = bytes(2*(b-a))
        reply["audio"] = base64.b64encode(raw).decode()
    return reply


def verify(root):
    source = encode(ramp_score())
    (root / "ramp.ostf").write_bytes(source)
    clean, altered = root / "clean", root / "injected"
    options = dict(routes={LEAD: node}, ipa_choices=POLICY, mix=True)
    run(source, clean, COMPACT, start_frame=0, **options)
    baseline = inspect_render(clean)
    assert not any(v["gaps"] for v in baseline["voices"])
    with patch("negotiate.exchange", side_effect=inject):
        run(source, altered, COMPACT, **options)
    report = inspect_render(altered)
    (root / "gaps.json").write_bytes(encode(report))
    lead, lower = report["voices"]
    assert lead["checkedVowelFrames"] == lower["checkedVowelFrames"] == 132000
    assert [e["eventId"] for e in lead["unsupported"]] == ["attack"]
    assert not lower["gaps"] and not lower["unsupported"]
    assert [(g["startFrame"], g["endFrame"]) for g in lead["gaps"]] == [CUTS[i] for i in (0, 2, 3)]
    for gap in lead["gaps"]:
        assert gap["kind"] == "internal" and gap["frameCount"] == gap["endFrame"] - gap["startFrame"]
        assert gap["wavStartFrame"] == gap["startFrame"] - 21000
        assert gap["wavEndFrame"] == gap["endFrame"] - 21000
    assert lead["gaps"][1]["events"] == [
        dict(eventId="held.0", noteId="lead.0"), dict(eventId="held.1", noteId="lead.1")]
    command = [sys.executable, str(Path(__file__).with_name("vowel_gaps.py")), str(altered)]
    assert json.loads(subprocess.check_output(command, timeout=30)) == report

    result = compare(clean, altered, LEAD, [30000, 54000, 96000])
    (root / "comparison.json").write_bytes(encode(result))
    for row, i in zip(result["measurements"], (0, None, 2), strict=True):
        assert row["left"]["status"] == "estimated"
        if i is None:
            assert row["rightMinusLeftCents"] == 0
        else:
            assert row["right"]["reason"] == "vowel-silence"
            assert row["right"]["gaps"] == [lead["gaps"][i]]
            assert "rightMinusLeftCents" not in row and "measuredHz" not in row["right"]

    job, pcm, _ = previous_by_voice(clean)[LEAD]
    edges = bytearray(pcm)
    edges[2*24000:2*24240] = bytes(480)
    edges[2*155760:2*156000] = bytes(480)
    assert [g["kind"] for g in inspect_stem(job, edges)["gaps"]] == ["leading", "trailing"]
    whole, = inspect_stem(job, bytes(len(pcm)))["gaps"]
    assert whole["kind"] == "whole" and whole["frameCount"] == 132000
    # Never combine a sub-threshold run across distinct units or a scheduled rest.
    split = deepcopy(job)
    split["phonemes"][2]["unit_id"] = "other"
    join = bytearray(pcm)
    join[2*59952:2*60048] = bytes(192)
    assert not inspect_stem(split, join)["gaps"]
    split["phonemes"][2]["unit_id"] = "unit.sa"
    split["phonemes"][2]["startFrame"] += 1
    assert not inspect_stem(split, join)["gaps"]

    variant = json.loads(POLICY)
    variant["choices"][0]["symbols"] = ["s", "ɑ"]
    run(source, root / "unsupported", COMPACT, ipa_choices=encode(variant))
    silent = inspect_render(root / "unsupported")["voices"][0]
    assert silent["checkedVowelFrames"] == 0 and not silent["gaps"] and len(silent["unsupported"]) == 3
    print("96 / 96 / 480 frames detected, 95 ignored, two pitch estimates withheld")
    print("256-frame latency, pre-roll, note join, edges, rests and unsupported vowels verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
