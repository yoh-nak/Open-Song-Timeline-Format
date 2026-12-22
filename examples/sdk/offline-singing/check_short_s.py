"""Check short consonant edges, unchanged vowels, levels and partial renders."""
import hashlib
import json
import math
from pathlib import Path
import sys

from connected_si import read
from paired_mix import friction_band
from short_s import cases, connected_mix, inside, mixes, previous_by_voice, rms, shape, support


def probes():
    for src in ([0]*300, [900]*7, [32767]*600, [-32768]*300):
        assert shape(src, 2)[0] == src
    for n in (300, 600):
        wave = [10000]*n
        out, peak, ramp = shape(wave, 5)
        assert peak == 3 and out == out[::-1] and out[0] == wave[0]
        assert max(out) == round(10000*10**.15)
        wave[n//2] = -31000
        out, peak, ramp = shape(wave, 2)
        assert 0 < peak < 1 and min(out) == -32767
    try:
        inside(10, [dict(startFrame=9, endFrame=12)], [0]*10)
    except ValueError:
        pass
    else:
        raise AssertionError("accepted negative offset")


def check(root):
    stats = {300: [], 600: []}
    for folder, source, cast in cases(root):
        takes = previous_by_voice(folder / "full")
        assert takes == previous_by_voice(folder / "edit")
        reports = [json.loads((folder / "edit" / f"{i}.report.json").read_bytes()) for i in (0, 1)]
        assert [r["mode"] for r in reports] == ["reused", "partial"]
        assert reports[1]["resumedAt"] == 100800
        lead = takes["voice.lead"][0]
        length = int(folder.parts[-3])*75//2
        assert [n["startFrame"] for n in lead["notes"][7:]] == [136800, 141600, 146400]
        assert [p["frame"] for p in lead["pitchCurves"][-1]["points"][:3]] == [146400,147150,148500]
        for i, end in ((12, 141600), (14, 146400)):
            v, s, w = lead["phonemes"][i-1:i+2]
            assert s["symbol"] == "s" and v["endFrame"] == s["startFrame"] == end-length
            assert s["endFrame"] == w["startFrame"] == end
        for fader, spans, audio in mixes(takes, source, connect=connected_mix):
            path = folder / str(fader)
            report = json.loads((path / "inside.json").read_bytes())
            assert report["sourceSha256"] == hashlib.sha256(source).hexdigest()
            assert report["lowerDb"] == fader
            assert (report["startFrame"], report["frameCount"]) == (28800, 162480)
            x, y = audio["weighted"], audio["joined"]
            rows, old = support(lead, spans, x, y)
            details, z = inside(28800, rows, y)
            assert report["rows"] == details
            last = 0
            for row in details:
                a, b = row["startFrame"]-28800, row["endFrame"]-28800
                assert b in (112800,117600) and b-a == length
                assert y[last:a+1] == z[last:a+1] and y[b-1] == z[b-1]
                last = b
                assert 0 <= row["peakDb"] <= 3
                if row["requiredDb"] == 0:
                    assert y[a:b] == z[a:b]
                    continue
                spill = sum(old[i] != y[i] for i in (*range(a-480,a), *range(b,b+480)))
                loss = 20*math.log10(rms(x[a:b])/rms(z[a:b]))
                band = 20*math.log10(rms(friction_band(z[a:b]))/rms(friction_band(y[a:b])))
                assert spill and band > 0 and 0 < row["achievedDb"] <= 3.001
                assert abs(loss-3) < .002
                assert 48 <= row["rampFrames"] <= 96
                assert math.pi*row["peakDb"]/(2*row["rampFrames"]) < .1
                stats[length].append((spill, loss, band, row["peakDb"]))
            assert y[last:] == z[last:] and max(map(abs,z)) <= 32767
            audio.update(supported=old, inside=z)
            for name in ("joined", "supported", "inside"):
                saved = read(path / (name + ".wav"))
                gain = report["gains"][name]
                assert gain == 2048 / rms(audio[name]) and abs(rms(saved)-2048) < .1
                assert saved == [round(v*gain) for v in audio[name]]
        print(folder.parts[-3:], len(stats[length]), flush=True)
    for size, data in stats.items():
        print(size, len(data), sum(v[0] for v in data), [(min(s),max(s)) for s in zip(*data)])
        assert data


if __name__ == "__main__":
    probes()
    check(Path(sys.argv[1]))
