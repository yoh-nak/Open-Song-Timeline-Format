"""Measure phrase-level dynamics on an unchanged two-voice winter score."""
import json
import math
from pathlib import Path
import sys
import tempfile

from check_bilabial import LIPS, winter
from check_join import rms
from check_legato import matched
from check_melisma import pitch
from check_voice_choices import encode
from continuous import PHRASE_END
from negotiate import run
from reuse import previous

DYNAMIC = LIPS + ["--phrase-dynamics"]


def draw(root, old, new):
    """Plot 20 ms RMS before loudness matching, relative to full scale."""
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 235">',
             '<rect width="820" height="235" fill="#101c30"/>',
             '<g font-family="sans-serif" font-size="14" fill="#e8f0fa">',
             '<text x="12" y="20">dBFS</text>',
             '<text x="90" y="20" fill="#a7bddb">steady.wav</text>',
             '<text x="220" y="20" fill="#ffbd62">shaped.wav</text>']
    for db in (-10, -15, -20, -25, -30):
        y = 40 + (-10-db)*7
        lines.append(f'<path d="M50 {y}H800" stroke="#35465f"/><text x="12" y="{y+5}">{db}</text>')
    for ms in (0, 1000, 2000, 3000, 4000, 4800):
        lines.append(f'<text x="{50+ms*.15}" y="222" text-anchor="middle">{ms} ms</text>')
    for samples, colour in ((old, "#a7bddb"), (new, "#ffbd62")):
        points = []
        for start in range(0, len(samples)-959, 960):
            db = 20*math.log10(max(1, rms(samples[start:start+960]))/32768)
            points.append(f"{50+(start+480)/320:.1f},{min(201, 40+(-10-db)*7):.1f}")
        lines.append(f'<polyline points="{" ".join(points)}" stroke="{colour}" stroke-width="2" fill="none"/>')
    (root / "dynamics.svg").write_text("\n".join(lines + ["</g></svg>"])+"\n", encoding="utf8")


def verify(root):
    source = winter("ɸ")
    (root / "winter.ostf").write_bytes(source)

    def save(name, data=source, engine=DYNAMIC, prior=None, **options):
        return run(data, root / name, LIPS, routes={"voice.lead": engine}, strict=True, mix=True,
                   reuse=root / prior if prior else None, **options)

    save("steady", engine=LIPS)
    switched = save("shaped", prior="steady")
    assert [r["mode"] for r in switched] == ["full", "reused"]
    old, new = matched(root, ("steady", "shaped")).values()
    draw(root, old, new)
    job, pcm, points = previous(root / "shaped", 0)
    control = previous(root / "steady", 0)[0]
    for key in ("phonemes", "pitchCurves", "notes", "pcm", "tempos"):
        assert job[key] == control[key]
    assert previous(root / "steady", 1)[1] == previous(root / "shaped", 1)[1]
    assert job["capabilities"]["timing"]["lookaheadFrames"] == PHRASE_END
    origin = job["pcm"]["startFrame"]
    assert len(old) == len(new) == 231480
    windows = {}
    for label, frame in [("entry", 26400), ("crest", 42000), ("late", 209000),
                         ("sustain", 228000), ("release", 248400)]:
        start = frame - origin
        a, b = (rms(x[start:start+1920]) for x in (old, new))
        hz = [pitch(x, start, 1920) for x in (old, new)]
        delta = 1200*math.log2(hz[1]/hz[0])
        windows[label] = dict(frame=frame, deltaDb=20*math.log10(b/a), deltaCents=delta)
        print(label, windows[label])
        assert abs(delta) < 1
    db = {name: v["deltaDb"] for name, v in windows.items()}
    assert db["crest"] - db["entry"] > 2.5
    assert db["sustain"] - db["late"] > .6
    assert db["release"] - db["sustain"] < -6
    (root / "measurements.json").write_bytes(encode(windows))
    save("zero", start_frame=0)
    assert previous(root / "zero", 0)[1][2*origin:] == pcm
    edited = json.loads(source)
    clip = edited["tracks"][0]["clips"][0]
    clip["notes"][-1]["pitch"] += 2
    changed = encode(edited)
    reports = save("partial", changed, prior="shaped")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    assert reports[0]["replacedFrames"][0] == 204000-PHRASE_END
    save("fresh", changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    # A 100 ms rest should release the preceding vowel and reset phrase age.
    events = clip["vocalPerformances"][0]["phonemeEvents"]
    events[-2]["duration"] -= 96
    save("rest", encode(edited))
    reset = previous(root / "rest", 0)[2]
    assert reset[-1]["state"] == points[0]["state"] != points[-1]["state"]
    print("Matched leads, equal lower PCM, origin, rest reset and exact partial mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
