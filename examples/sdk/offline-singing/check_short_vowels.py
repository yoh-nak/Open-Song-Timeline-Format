"""Check one-frame duration changes at both sides of an i to y transition."""
import base64
import json
from pathlib import Path
import struct
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_reentry_slide import phrase
from check_voice_choices import encode
from check_vowel_blend import BLEND, levels
from continuous import EXTENDED, render
from mixed_entries import FULL
from negotiate import run
from reuse import previous

SHORT = BLEND + ["--short-vowels"]


def brief(midi):
    score = json.loads(phrase(midi))
    events = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[5]["duration"] = 24
    return encode(score)


def probe(job, left, right):
    a, b = job["phonemes"][4:6]
    start = 153120
    phones = [dict(a, startFrame=start, endFrame=start+left),
              dict(b, startFrame=start+left, endFrame=start+left+right)]
    shape = dict(job["pcm"], startFrame=start, frameCount=left+right)
    trial = dict(job, phonemes=phones, pcm=shape)
    answer = render(trial, job["capabilities"], EXTENDED)
    return base64.b64decode(answer["audio"])


def change(job, side, length):
    def samples(n):
        raw = probe(job, n, 7200) if side == "left" else probe(job, 7200, n)
        return struct.unpack(f"<{len(raw)//2}h", raw)
    a, b = samples(length-1), samples(length)
    edge = length if side == "left" else 7200
    return rms([a[i]-b[i] for i in range(edge-1440, edge)])


def verify(root):
    def save(label, data, cmd=SHORT, prior=None):
        return run(data, root / label, FULL, routes={"voice.lead": cmd}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    data = brief(71)
    (root / "short.ostf").write_bytes(data)
    save("step", data, BLEND)
    modes = save("smooth", data, prior="step")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    a, b = matched(root, ("step", "smooth")).values()
    job, pcm, states = previous(root / "smooth", 0)
    old = previous(root / "step", 0)[0]
    assert previous(root / "step", 1)[1] == previous(root / "smooth", 1)[1]
    for key in ("sourceSha256", "notes", "phonemes", "units", "pitchCurves", "pcm", "tempos"):
        assert job[key] == old[key]
    origin = job["pcm"]["startFrame"]
    split = 156000-origin
    assert job["phonemes"][5]["endFrame"] == 157200
    assert a[:split-1440] == b[:split-1440] and a[split-1440:split] != b[split-1440:split]
    assert rms(b[split:split+1200]) > 100 and not any(b[split+1200:204000-origin])
    assert max(map(abs, b)) < 32767
    metrics = {"entry": [levels(x, split)["excessDb"] for x in (a, b)]}
    print("25 ms", metrics, flush=True)
    shape = dict(job["pcm"], startFrame=156000, frameCount=job["pcm"]["frameCount"]-split)
    suffix = dict(job, resume=states[5], pcm=shape, phonemes=job["phonemes"][5:])
    result = render(suffix, job["capabilities"], EXTENDED)
    assert base64.b64decode(result["audio"]) == pcm[2*split:]
    assert result["checkpoints"] == states[5:]
    for side, edge in (("left", 2880), ("right", 1440)):
        before = change(old, side, edge)
        values = {n: change(job, side, n) for n in
                  (edge//2, edge//2+1, edge*3//4, edge-1, edge, edge+1)}
        print(side, before, values, flush=True)
        assert before > 1000 and max(values.values()) < before*.03
        metrics[side] = dict(step=before, smooth=values)
    for left, right in ((1440, 7200), (7200, 720), (2880, 1440), (7200, 7200)):
        assert probe(job, left, right) == probe(old, left, right)
    modes = save("partial", brief(73), prior="smooth")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", brief(73))
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified both duration ramps, endpoints, gap, resume, lower voice and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
