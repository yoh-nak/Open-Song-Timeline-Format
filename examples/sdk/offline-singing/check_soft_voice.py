"""Compare vowel harmonics and pitch on the same bilingual duet."""
import cmath
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from blue_sky import engine
from check_bend_turn import reprise
from check_inhale_preview import FLAGS
from check_palatal_flow import compare, samples
from duet_preview import read_stem
from negotiate import run
from reuse import previous


def measure(signal, midi):
    # Search around the written pitch, then interpolate the period minimum.
    period = 48000/(440*2**((midi-69)/12))
    def error(lag):
        return sum((x-y)**2 for x, y in zip(signal[:3360], signal[lag:]))
    lags = range(round(.91*period), round(1.09*period)+1)
    best = min(lags, key=error)
    assert lags[0] < best < lags[-1]
    a, b, c = (error(i) for i in (best-1, best, best+1))
    hz = 48000/(best+.5*(a-c)/(a-2*b+c))
    window = [x*(.5-.5*math.cos(math.tau*i/(len(signal)-1))) for i, x in enumerate(signal)]
    def power(h):
        step = -1j*math.tau*h*hz/48000
        return abs(sum(x*cmath.exp(step*i) for i, x in enumerate(window)))**2
    upper = sum(power(h) for h in range(5, 13))
    lower = sum(power(h) for h in range(1, 5))
    return hz, 10*math.log10(upper/lower), 10*math.log10(sum(x*x for x in signal)/len(signal)/32768**2)


def metrics(folder, v, label="on"):
    job, dry, _ = previous(folder/"off", v)
    soft, wet, _ = previous(folder/label, v)
    for key in ("notes", "pcm", "phonemes", "pitchCurves", "tempos", "units"):
        assert job[key] == soft[key]
    assert len(dry) == len(wet) and dry != wet
    pair = samples(dry), samples(wet)
    rows = []
    for i, p in enumerate(job["phonemes"]):
        if p["symbol"] not in ("a", "i", "o"):
            continue
        note = next(n for n in job["notes"] if n["id"] == p["resolvedNoteId"])
        a = (p["startFrame"]+p["endFrame"])//2-job["pcm"]["startFrame"]-1920
        (f, h, r), (g, k, s) = [measure(x[a:a+3840], note["midi"]) for x in pair]
        rows.append((i, p["symbol"], 1200*math.log2(g/f), k-h, s-r))
    return rows


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    (output/"reprise.ostf").write_bytes(reprise())
    with TemporaryDirectory() as temp:
        folder = Path(temp)
        for label, prior in (("off", None), ("mid", "off"), ("on", "mid"), ("edit", "on"), ("fresh", None)):
            flags = FLAGS+["--soft-voice", {"off": "0", "mid": "0.5"}.get(label, "1")]
            reports = run(reprise(label in ("edit", "fresh")), folder/label, engine("compact")+flags,
                          routes={"voice.lower": engine("extended")+flags}, strict=True, mix=True,
                          reuse=folder/prior if prior else None)
            modes = [r["mode"] for r in reports]
            print(label, modes, flush=True)
            assert modes == (["partial", "reused"] if label == "edit" else ["full", "full"])
        for v in (0, 1):
            assert previous(folder/"edit", v) == previous(folder/"fresh", v)
            rows = metrics(folder, v)
            mid = metrics(folder, v, "mid")
            assert len(rows) == len(mid) == 12
            assert all(a[3] < b[3] < 0 and abs(b[2]) < .5 for a, b in zip(rows, mid))
            print(v, "midpoint mean change (dB)", sum(r[3] for r in mid)/len(mid))
            assert all(abs(cents) < .5 and tilt < -2 and abs(level) < .5
                       for _, _, cents, tilt, level in rows)
            print(v, "mean H5-12/H1-4 change (dB)", sum(r[3] for r in rows)/len(rows),
                  "max absolute cents", max(abs(r[2]) for r in rows))
        assert (folder/"edit/mix.wav").read_bytes() == (folder/"fresh/mix.wav").read_bytes()
        assert (folder/"edit/mix.wav").read_bytes() != (folder/"on/mix.wav").read_bytes()
        for label, filename in (("lead", "0.wav"), ("lower", "1.wav"), ("duet", "mix.wav")):
            compare(output/(label+".wav"), [read_stem(folder/k/filename) for k in ("off", "on")])


if __name__ == "__main__":
    check(Path(sys.argv[1]))
