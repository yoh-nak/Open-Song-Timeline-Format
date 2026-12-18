"""Measure vowel-to-nasal joins against actual glottal phase increments."""
import base64
from pathlib import Path
import struct
import sys
import tempfile
from unittest.mock import patch

import continuous
from check_join import rms
from check_legato import matched
from check_melisma import pitch
from check_nasal_blend import BLEND
from check_nasal_n import longer_phrase
from check_voice_choices import encode
from negotiate import run
from reuse import previous

CLOSE = BLEND + ["--nasal-closure"]
TIMES = list(range(-35, 16, 5))


def probe(job, states, i, vowel):
    start, boundary, stop = (s["frame"] for s in states[i:i+3])
    left, nasal = job["phonemes"][i:i+2]
    shape = dict(job["pcm"], startFrame=start, frameCount=stop-start)
    part = dict(job, pcm=shape, resume=states[i], phonemes=[dict(left, symbol=vowel), nasal])
    phases = []
    pulse = continuous.glottal_pulse

    def observe(phase, *args):
        phases.append(phase)
        return pulse(phase, *args)

    with patch.object(continuous, "glottal_pulse", observe):
        result = continuous.render(part, job["capabilities"], continuous.EXTENDED)
    raw = base64.b64decode(result["audio"])
    x = struct.unpack(f"<{len(raw)//2}h", raw)
    centers = [boundary-start+t*48 for t in TIMES]
    source = [48000*((phases[k]-phases[k-1]) % 1) for k in centers]
    errors = [pitch(x, k-424, 720)-hz for k, hz in zip(centers, source)]
    levels = [rms(x[k:k+240]) for k in centers]
    return dict(sourceHz=source, errorHz=errors, peakHz=max(map(abs, errors)),
                floorRatio=min(levels)/min(levels[0], levels[-1])), raw


def verify(root):
    data = encode(longer_phrase())
    (root / "name.ostf").write_bytes(data)

    def save(label, source=data, engine=CLOSE, prior=None):
        return run(source, root / label, BLEND, routes={"voice.lead": engine}, strict=True, mix=True,
                   reuse=root / prior if prior else None)

    save("sweep", engine=BLEND)
    modes = save("close", prior="sweep")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    old, new = matched(root, ("sweep", "close")).values()
    job, pcm, states = previous(root / "close", 0)
    control, _, original = previous(root / "sweep", 0)
    assert previous(root / "sweep", 1)[1] == previous(root / "close", 1)[1]
    for key in ("pcm", "phonemes", "pitchCurves", "notes", "tempos"):
        assert job[key] == control[key]
    origin = job["pcm"]["startFrame"]
    cut = states[3]["frame"]-origin-continuous.NASAL_FRAMES
    assert old[:cut] == new[:cut] and old[cut:cut+1152] != new[cut:cut+1152]
    results = dict(ms=TIMES)
    for i in (2, 4):
        left, nasal = job["phonemes"][i:i+2]
        reference, _ = probe(control, original, i, left["symbol"])
        probes = {}
        for vowel in "aiueo":
            measurement, raw = probe(job, states, i, vowel)
            assert measurement["sourceHz"] == reference["sourceHz"]
            assert measurement["floorRatio"] > .8 and measurement["peakHz"] < 6
            probes[vowel] = measurement
            if vowel == left["symbol"]:
                begin = 2*(left["startFrame"]-origin)
                size = 2*(nasal["startFrame"]-left["startFrame"]+1440)
                assert raw[:size] == pcm[begin:begin+size]
                assert measurement["peakHz"] < .65*reference["peakHz"]
                print(vowel, nasal["symbol"], reference["peakHz"], measurement["peakHz"], flush=True)
        results[nasal["symbol"]] = dict(control=reference, probes=probes)
    (root / "measurements.json").write_bytes(encode(results))
    score = longer_phrase()
    clip = score["tracks"][0]["clips"][0]
    unit = score["lyrics"]["units"][3]
    unit.update(text="な", pronunciation="ナ")
    unit["phonetics"][0]["symbols"][0] = "n"
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "ねえ、ななえ"
    clip["vocalPerformances"][0]["phonemeEvents"][5]["symbol"] = "n"
    changed = encode(score)
    edits = save("partial", changed, prior="close")
    # Both voices reference the edited unit, even though only the lead
    # articulates its nasal. Verify both resumed jobs against fresh renders.
    assert [r["mode"] for r in edits] == ["partial", "partial"]
    save("fresh", changed)
    for voice in (0, 1):
        assert previous(root / "partial", voice) == previous(root / "fresh", voice)
    assert previous(root / "partial", 1)[1] == previous(root / "close", 1)[1]
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    print("Ten joins, identical source pitch, lower PCM and exact partial mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
