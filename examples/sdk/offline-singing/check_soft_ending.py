"""Measure closure and aspiration separately from the phrase-level fade."""
import json
import math
from pathlib import Path
import struct
import sys
import tempfile
import wave

from check_bilabial import LIPS, winter
from check_dynamics import DYNAMIC
from check_join import rms
from check_legato import matched
from check_melisma import pitch
from check_nasal_n import amplitude
from check_voice_choices import encode
from continuous import PHRASE_END, glottal_pulse
from negotiate import run
from reuse import previous

SOFT_END = DYNAMIC + ["--soft-ending"]


def measure(samples, start):
    hz = pitch(samples, start, 1920)
    window = samples[start:start+1920]
    low = sum(amplitude(window, hz*n)**2 for n in range(1, 4))
    high = sum(amplitude(window, hz*n)**2 for n in range(4, 13))
    between = sum(amplitude(window, hz*(n+.5))**2 for n in range(1, 12))
    return dict(hz=hz, rms=rms(window), highDb=10*math.log10(high/low),
                betweenDb=10*math.log10(between/low))


def compare_endings(root, old, new, end):
    # Keep the same lead-in and silence between the two excerpts.
    clips = [x[end-28800:] for x in (old, new)]
    target = min(map(rms, clips))
    samples = []
    for clip in clips:
        scale = target / rms(clip)
        for i, value in enumerate(clip):
            samples.append(round(value*scale*min(1., i/480)))
        samples.extend([0]*14400)
    with wave.open(str(root / "ending-ab.wav"), "wb") as f:
        f.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        f.writeframes(struct.pack(f"<{len(samples)}h", *samples))


def verify(root):
    source = winter("ɸ")
    (root / "winter.ostf").write_bytes(source)

    def save(name, data=source, engine=SOFT_END, prior=None):
        return run(data, root / name, LIPS, routes={"voice.lead": engine}, strict=True, mix=True,
                   reuse=root / prior if prior else None)

    # Closure duration changes without introducing DC in the periodic source.
    for depth in (0., .25, .5, .75, 1.):
        assert abs(sum(glottal_pulse(i/16000, 0., depth) for i in range(16000))/16000) < 1e-6
    results = {}
    for vowel, text, kana in [("i", "い", "イ"), ("a", "あ", "ア"), ("e", "え", "エ")]:
        # a and e are isolated acoustic probes, not alternative readings of い.
        score = json.loads(source)
        if vowel != "i":
            score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "ふう、さむ"+text
            unit = score["lyrics"]["units"][-1]
            unit.update(text=text, pronunciation=kana)
            unit["phonetics"][0]["symbols"] = [vowel]
            for track in score["tracks"]:
                track["clips"][0]["vocalPerformances"][0]["phonemeEvents"][-1]["symbol"] = vowel
        data = encode(score)
        plain, soft = "plain-"+vowel, "soft-"+vowel
        save(plain, data, DYNAMIC)
        modes = save(soft, data, prior=plain)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        old, new = matched(root, (plain, soft)).values()
        job = previous(root / soft, 0)[0]
        end = job["phonemes"][-1]["endFrame"] - job["pcm"]["startFrame"]
        assert len(old) == len(new) and old[:end-PHRASE_END] == new[:end-PHRASE_END]
        assert previous(root / soft, 1)[1] == previous(root / plain, 1)[1]
        if vowel == "i":
            compare_endings(root, old, new, end)
        results[vowel] = {}
        for ms in (160, 75):
            a, b = (measure(x, end-48*ms) for x in (old, new))
            delta = dict(cents=1200*math.log2(b["hz"]/a["hz"]),
                         levelDb=20*math.log10(b["rms"]/a["rms"]),
                         highDb=b["highDb"]-a["highDb"], betweenDb=b["betweenDb"]-a["betweenDb"])
            print(vowel, ms, delta, flush=True)
            assert abs(delta["cents"]) < 1 and abs(delta["levelDb"]) < 1
            assert delta["highDb"] < -2 and delta["betweenDb"] > 3
            results[vowel][ms] = dict(control=a, soft=b, delta=delta)
    (root / "measurements.json").write_bytes(encode(results))
    edited = json.loads(source)
    edited["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 2
    changed = encode(edited)
    reports = save("partial", changed, prior="soft-i")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    save("fresh", changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    short = json.loads(source)
    short["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][-1]["duration"] = 72
    save("short", encode(short))
    save("short-control", encode(short), DYNAMIC)
    assert previous(root / "short", 0)[1] == previous(root / "short-control", 0)[1]
    print("Unchanged prefix, lower PCM and exact partial mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
