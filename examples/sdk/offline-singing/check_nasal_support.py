"""Check the low m resonance against the sung register of そのままに."""
import base64
from copy import deepcopy
from math import log10
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

import continuous
from check_join import rms
from check_melisma import pitch
from check_nasal_entry import difference, phrase
from check_nasal_flow import verify_edits
from check_palatal_flow import compare, samples
from check_tap_curve import BENT, SMOOTH
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def drops(job, audio):
    x = samples(audio)
    assert max(map(abs, x)) < 32767
    levels = []
    for i in (4, 6):
        p = job["phonemes"][i]["startFrame"]-job["pcm"]["startFrame"]
        levels.append(20*log10(rms(x[p-480:p])/rms(x[p:p+480])))
    return levels


def source_phases(job, name, pcm):
    phases = []
    pulse = continuous.glottal_pulse

    def observe(phase, *args):
        phases.append(phase)
        return pulse(phase, *args)

    with patch.object(continuous, "glottal_pulse", observe):
        reply = render(job, job["capabilities"], PROFILES[name])
    assert base64.b64decode(reply["audio"]) == pcm
    assert len(phases) == len(pcm)//2
    return phases


def check(root):
    verify(root, phrase(), "m", "--nasal-support")


def verify(root, data, nasal, flag):
    (root / "support.ostf").write_bytes(data)

    def save(label, name, source=data, prior=None):
        cmd = [name if arg == "extended" else arg for arg in BENT + ["--nasal-curve"]]
        if not label.endswith("-control"):
            cmd.append(flag)
        return run(source, root / label, SMOOTH, routes={"voice.lead": cmd}, strict=True, mix=True,
                   reuse=root / prior if prior else None)

    results = {}
    for name, label in (("extended", "after"), ("compact-wide", "wide")):
        save(label+"-control", name)
        modes = save(label, name, prior=label+"-control")
        assert [r["mode"] for r in modes] == ["full", "reused"]
        old, raw, _ = previous(root / (label+"-control"), 0)
        job, pcm, states = previous(root / label, 0)
        assert previous(root / label, 1)[1] == previous(root / "after-control", 1)[1]
        for key in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "pcm", "tempos"):
            assert old[key] == job[key]
        compare(root / (name+"-ab.wav"), (samples(raw), samples(pcm)))
        results[name] = dict(before=drops(old, raw), after=drops(job, pcm), sweep=[])
        assert source_phases(old, name, raw) == source_phases(job, name, pcm)
        # The probe consonant lies between two A4s.
        assert job["phonemes"][4]["symbol"] == job["phonemes"][6]["symbol"] == nasal
        cut = job["phonemes"][4]["startFrame"]-job["pcm"]["startFrame"]
        x = samples(pcm)
        estimates = [pitch(x, cut+k, 384) for k in (0, 96, 192, 288)]
        assert max(abs(f-440) for f in estimates) < 1.
        results[name][f"first{nasal.upper()}PitchHz"] = estimates
        for midi in (55, 60, 64, 67, 69, 71, 74, 76, 79):
            pair = []
            for source in (old, job):
                variant = deepcopy(source)
                for note in variant["notes"][1:3]:
                    note["midi"] = midi
                reply = render(variant, variant["capabilities"], PROFILES[name])
                pair.append(base64.b64decode(reply["audio"]))
            before, after = [drops(job, x) for x in pair]
            print(name, midi, [round(v, 2) for v in before+after], flush=True)
            if midi <= 64:
                assert pair[0] == pair[1]
            else:
                assert 0 < after[0] < min(10, before[0])
                assert -1 < after[1] < 10
            results[name]["sweep"].append(dict(midi=midi, before=before, after=after))
        for i in (3, 4, 5, 6, 7):
            start = states[i]["frame"]
            offset = start-job["pcm"]["startFrame"]
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, job["capabilities"], PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        for i in (3, 5):
            delta = difference(job, name, i, 960)
            assert delta["relative"] < .015 and delta["db"] < .10
    verify_edits(root, data, save)
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
