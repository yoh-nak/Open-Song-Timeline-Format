"""Separate source phase from short-window PCM period during nasal release."""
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
from check_nasal_n import longer_phrase
from check_nasal_slide import SLIDE
from check_voice_choices import encode
from negotiate import run
from reuse import previous

BLEND = SLIDE + ["--nasal-blend"]


def probe(job, states, index, vowel):
    # Preserve the full vowel duration because phrase dynamics depend on it.
    start = states[index]["frame"]
    nasal, following = job["phonemes"][index:index+2]
    shape = dict(job["pcm"], startFrame=start, frameCount=following["endFrame"]-start)
    part = dict(job, pcm=shape, resume=states[index],
                phonemes=[nasal, dict(following, symbol=vowel)])
    phases = []
    pulse = continuous.glottal_pulse

    def observe(phase, *args):
        phases.append(phase)
        return pulse(phase, *args)

    with patch.object(continuous, "glottal_pulse", observe):
        result = continuous.render(part, job["capabilities"], continuous.EXTENDED)
    raw = base64.b64decode(result["audio"])
    samples = struct.unpack(f"<{len(raw)//2}h", raw)
    source = [((phases[k]-phases[k-1]) % 1)*48000 for k in range(4321, 6721)]
    assert max(source)-min(source) < 1e-7
    levels = [rms(samples[t*48:t*48+240]) for t in range(95, 136, 5)]
    return source[0], min(levels)/levels[0], raw


def verify(root):
    data = encode(longer_phrase())
    (root / "name.ostf").write_bytes(data)

    def save(label, source=data, engine=BLEND, prior=None):
        return run(source, root / label, SLIDE, routes={"voice.lead": engine}, strict=True, mix=True,
                   reuse=root / prior if prior else None)

    save("sweep", engine=SLIDE)
    modes = save("blend", prior="sweep")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    old, new = matched(root, ("sweep", "blend")).values()
    job, pcm, states = previous(root / "blend", 0)
    control, _, original = previous(root / "sweep", 0)
    assert previous(root / "sweep", 1)[1] == previous(root / "blend", 1)[1]
    assert job["pcm"] == control["pcm"] and job["phonemes"] == control["phonemes"]
    origin = job["pcm"]["startFrame"]
    results = {}
    for i in (3, 5):
        symbol = job["phonemes"][i]["symbol"]
        offset = states[i]["frame"]-origin
        target = probe(control, original, i, "a")[0]
        floors = {}
        for vowel in "aiueo":
            hz, floor, raw = probe(job, states, i, vowel)
            assert abs(hz-target) < 1e-7 and floor > .8
            floors[vowel] = floor
            if vowel == "a":
                assert raw[:14400] == pcm[2*offset:2*offset+14400]
        times = list(range(90, 141, 5))
        before, after = ([pitch(x, offset+t*48-424, 720) for t in times] for x in (old, new))
        def peak(values):
            return max(abs(v-target) for v in values)
        print(symbol, target, peak(before), peak(after), before[4], after[4], min(floors.values()), flush=True)
        assert peak(after) < min(4, peak(before)/4)
        results[symbol] = dict(sourceHz=target, ms=times, sweepHz=before, blendHz=after,
                               minRelativeRms=floors)
    (root / "measurements.json").write_bytes(encode(results))
    score = longer_phrase()
    score["tracks"][0]["clips"][0]["notes"][3]["pitch"] += 2
    changed = encode(score)
    edits = save("partial", changed, prior="blend")
    assert [r["mode"] for r in edits] == ["partial", "reused"]
    save("fresh", changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    print("Source phase, ten vowel probes, lower PCM, checkpoints and exact partial mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
