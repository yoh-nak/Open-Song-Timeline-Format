"""Test three syllables, the second rest, common gain and friction-band levels."""
import hashlib
import json
import math
from pathlib import Path
import sys

from chain_s import cases, connected_mix, mixes, previous_by_voice, rms, support
from connected_si import read
from focus_s import prepare
from joined_s import connect
from paired_mix import friction_band


def db(x, y):
    return 20*math.log10(rms(x)/rms(y))


def check(root):
    changes, ratios, bands = [], [], []
    total = untouched = 0
    for folder, source, cast in cases(root):
        takes = previous_by_voice(folder / "full")
        assert takes == previous_by_voice(folder / "edit")
        reports = [json.loads((folder / "edit" / f"{i}.report.json").read_bytes()) for i in (0, 1)]
        assert [r["mode"] for r in reports] == ["reused", "partial"]
        assert reports[1]["resumedAt"] == 100800
        lead = takes["voice.lead"][0]
        stems, _, _ = prepare(takes, source)
        rest = folder.parts[-3] == "rest"
        delta = 1800 if rest else 0
        assert [n["startFrame"] for n in lead["notes"][7:]] == [136800, 141600, 146400+delta]
        assert [p["frame"] for p in lead["pitchCurves"][-1]["points"][:3]] == [
            146400+delta, 147150+delta, 148500+delta]
        for fader, spans, audio in mixes(takes, source, connect=connected_mix):
            path = folder / str(fader)
            report = json.loads((path / "supported.json").read_bytes())
            assert report["sourceSha256"] == hashlib.sha256(source).hexdigest()
            assert report["lowerDb"] == fader and report["spans"] == spans
            assert (report["startFrame"], report["frameCount"]) == (28800, 162480)
            assert [s["lead"] for s in spans] == ["v.lead.7", "v.lead.8", "v.lead.9"]
            x, y = audio["weighted"], audio["joined"]
            rows, z = support(lead, spans, x, y)
            assert rows == report["rows"] and len(rows) <= (1 if rest else 2)
            assert max(map(abs, z)) <= 32767
            lower = [round(v*10**(fader/20)) for v in stems["voice.lower"]]
            backing = connect(lead, lower, 28800, spans)
            last = 0
            for row in rows:
                total += 1
                a, b = row["startFrame"]-28800, row["endFrame"]-28800
                assert a in ([111900] if rest else [111900, 116700]) and b-a == 900
                assert y[last:a-479] == z[last:a-479]
                last = b+479
                gain = row["gainDb"]
                assert 0 <= gain <= 3
                assert z[a:b] == [round(v*10**(gain/20)) for v in y[a:b]]
                before, after = db(y[a:b], x[a:b]), db(z[a:b], x[a:b])
                assert after >= -3.002
                if gain:
                    assert before < -3 and abs(after+3) < .002
                    changes.append((before, after))
                    band = db(friction_band(z[a:b]), friction_band(y[a:b]))
                    assert abs(band-gain) < .02
                    bands.append(band)
                    # Isolated post-fader, pre-bus stems. A common gain leaves this ratio intact.
                    ratios.append(db(friction_band(stems["voice.lead"][a:b]),
                                     friction_band(backing[a:b])))
            assert y[last:] == z[last:]
            if rest:
                assert x[115800:119400] == y[115800:119400] == z[115800:119400]
            if y == z:
                untouched += 1
            audio["supported"] = z
            for name in ("weighted", "joined", "supported"):
                saved = read(path / (name + ".wav"))
                gain = report["gains"][name]
                assert gain == 2048 / rms(audio[name]) and abs(rms(saved)-2048) < .1
                assert saved == [round(v*gain) for v in audio[name]]
        print(folder.parts[-3:], total, len(changes), flush=True)
    print("transitions, corrected, unchanged mixes", total, len(changes), untouched)
    for series in (*zip(*changes), bands, ratios):
        print(min(series), max(series))
    assert changes and untouched and len(changes) < total


if __name__ == "__main__":
    check(Path(sys.argv[1]))
