"""Measure controlled attenuation in a voiced stem, including a note join."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
from unittest.mock import patch

from check_mapping import COMPACT
from check_melisma import POLICY
from check_negotiation import node
from check_pitch_plan import ramp_score
from check_voice_choices import encode
from check_vowel_gaps import LEAD
from negotiate import exchange, run
from reuse import previous_by_voice
from vowel_gaps import inspect_render, inspect_stem

DIPS = [(29760, 30240, 24), (59520, 60480, 30), (96000, 96480, 12)]


def attenuate(command, job):
    reply = exchange(command, job)
    if job["operation"] == "render" and job["voice"]["id"] == LEAD:
        raw = bytearray(base64.b64decode(reply["audio"]))
        offset = reply["timing"]["latencyFrames"] - job["pcm"]["startFrame"]
        for start, end, db in DIPS:
            gain = 10 ** (-db/20)
            for i in range(start + offset, end + offset):
                value, = struct.unpack_from("<h", raw, 2*i)
                struct.pack_into("<h", raw, 2*i, round(value * gain))
        raw[2*(offset+120000):2*(offset+120480)] = bytes(960)
        reply["audio"] = base64.b64encode(raw).decode()
    return reply


def verify(root):
    data = encode(ramp_score())
    (root / "ramp.ostf").write_bytes(data)
    options = dict(routes={LEAD: node}, ipa_choices=POLICY, mix=True)
    clean, changed = root / "clean", root / "attenuated"
    run(data, clean, COMPACT, **options)
    assert not any(v["levelDips"] for v in inspect_render(clean, True)["voices"])
    with patch("negotiate.exchange", side_effect=attenuate):
        run(data, changed, COMPACT, **options)
    report = inspect_render(changed, level_dips=True)
    (root / "levels.json").write_bytes(encode(report))
    lead, lower = report["voices"]
    assert not lower["levelDips"] and not lower["gaps"]
    assert [(g["startFrame"], g["endFrame"]) for g in lead["gaps"]] == [(120000, 120480)]
    assert [g["eventId"] for g in lead["unsupported"]] == ["attack"]
    for dip, (a, b, db) in zip(lead["levelDips"], DIPS[:2], strict=True):
        print(a, b, "applied", db, "measured", round(dip["dropDb"], 2))
        assert (dip["startFrame"], dip["endFrame"]) == (a, b)
        assert dip["wavStartFrame"] == a - 21000 and dip["frameCount"] == b-a
        assert abs(dip["dropDb"] - db) < 3
        assert abs(dip["referenceDbfs"] - dip["peakBlockRmsDbfs"] - dip["dropDb"]) < 1e-8
    assert [e["noteId"] for e in lead["levelDips"][1]["events"]] == ["lead.0", "lead.1"]
    plain = deepcopy(report)
    del plain["levelDipSettings"]
    for voice in plain["voices"]:
        del voice["levelDips"]
    assert inspect_render(changed) == plain
    command = [sys.executable, str(Path(__file__).with_name("vowel_gaps.py")), "--level-dips", str(changed)]
    assert json.loads(subprocess.check_output(command, timeout=30)) == report

    job, pcm, _ = previous_by_voice(clean)[LEAD]

    def probe(levels, dc=0, edited=job, silence=False):
        raw = bytearray(pcm)
        # Use an exactly periodic signal with a 240-frame block RMS equal to level.
        for i in range(550):
            level = levels(i)
            start = 3000 + i*240
            raw[2*start:2*(start+240)] = struct.pack("<240h", *([dc+level, dc-level]*120))
        if silence:
            # An exact 2 ms gap inside an otherwise quiet 5 ms block wins.
            pos = 3000 + 100*240 + 72
            raw[2*pos:2*(pos+96)] = bytes(192)
        return inspect_stem(edited, raw, True)

    overlap = probe(lambda i: 100 if i == 100 else 5000, silence=True)
    assert not overlap["levelDips"] and overlap["gaps"][0]["frameCount"] == 96

    for duration in (1, 8, 9):
        test = probe(lambda i: 500 if 100 <= i < 100+duration else 5000, dc=9000)
        assert len(test["levelDips"]) == int(duration <= 8)
        if duration <= 8:
            assert abs(test["levelDips"][0]["dropDb"] - 20) < 1e-8
    assert not probe(lambda i: 5 if i == 100 else 50)["levelDips"]
    assert not probe(lambda i: max(100, 6000 - 15*i))["levelDips"]
    assert not probe(lambda i: 100 if i < 5 or i >= 545 else 5000)["levelDips"]
    split = deepcopy(job)
    split["phonemes"][2]["unit_id"] = "new-unit"
    assert not probe(lambda i: 100 if 148 <= i < 152 else 5000, edited=split)["levelDips"]
    print("10 and 20 ms dips, 12 dB control, exact silence, DC, low level, fade and unit boundary verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
