"""Verify relative band changes, level matching, placement and untouched PCM."""
import hashlib
import json
import math
from pathlib import Path
import sys

from band_s import (balance, cases, connected_mix, friction_band, mixes, previous_by_voice,
                    rms, select, shape, support)
from connected_si import read
from short_s import cases as earlier_cases, compact_weight


def ratio(wave):
    high = friction_band(wave)
    return 10*math.log10(sum(x*x for x in high)*len(wave)/(sum(x*x for x in wave)*len(high)))


def check(root, earlier=False):
    stats = []
    for folder, source, cast in (earlier_cases(root) if earlier else cases(root)):
        takes = previous_by_voice(folder / "full")
        assert takes == previous_by_voice(folder / "edit")
        reports = [json.loads((folder / "edit" / f"{i}.report.json").read_bytes()) for i in (0, 1)]
        assert [r["mode"] for r in reports] == ["reused", "partial"]
        assert reports[1]["resumedAt"] == 100800
        lead = takes["voice.lead"][0]
        midi = 81 if earlier else int(folder.parts[-3])
        order = "oau" if earlier else folder.parts[-2]
        size = 600 if earlier and folder.parts[-3] == "16" else 300
        for i, symbol, frame in zip((7,8,9), order, (136800,141600,146400), strict=True):
            n = lead["notes"][i]
            assert (n["startFrame"], n["midi"]) == (frame, midi-2 if i == 8 else midi)
            s, v = [p for p in lead["phonemes"] if p["resolvedNoteId"] == n["id"]]
            assert (s["symbol"], v["symbol"]) == ("s",symbol)
            assert s["endFrame"] == v["startFrame"] == frame
            if i != 7:
                assert s["startFrame"] == frame-size
        for fader, spans, audio in mixes(takes, source, connect=connected_mix):
            path = folder / str(fader)
            joined = audio["joined"]
            rows, _ = support(lead, spans, audio["weighted"], joined)
            details, old, new = balance(28800, rows, joined)
            assert max(map(abs, new)) <= 32767
            if not earlier:
                report = json.loads((path / "band.json").read_bytes())
                assert report["sourceSha256"] == hashlib.sha256(source).hexdigest()
                assert report["rows"] == details and report["lowerDb"] == fader
                assert (report["startFrame"], report["frameCount"]) == (28800, 162480)
                for name, mix in (("joined", joined), ("inside", old), ("band", new)):
                    gain = report["gains"][name]
                    saved = read(path / (name + ".wav"))
                    assert gain == 2048 / rms(mix) and abs(rms(saved)-2048) < .1
                    assert saved == [round(v*gain) for v in mix]
            else:
                gain = 2048 / rms(old)
                assert read(path / "inside.wav") == [round(v*gain) for v in old]
            last = 0
            for row in details:
                a, b = row["startFrame"]-28800, row["endFrame"]-28800
                assert b-a == size and b in (112800,117600)
                assert joined[last:a+1] == new[last:a+1] and joined[b-1] == new[b-1]
                last = b
                if not row["requiredDb"]:
                    assert new[a:b] == joined[a:b]
                    continue
                assert abs(row["achievedDb"]-row["requiredDb"]) < .001
                assert row["peakDb"] <= 3 and (row["rampFrames"] == 40 or row["rampFrames"] >= 48)
                values = [ratio(w[a:b]) for w in (joined, old, new)]
                assert all(abs(u-v) < 1e-9 for u,v in zip(values,row["bandDb"],strict=True))
                x, y, z = values
                assert abs(z-x) <= abs(y-x) + 1e-9
                fast = shape(joined[a:b], row["requiredDb"], max_ramp=48)[0]
                stats.append((abs(y-x), abs(z-x), abs(ratio(fast)-x), row["rampFrames"]))
            assert joined[last:] == new[last:]
        print(folder.parts[-3:], len(stats), flush=True)
    print("count, improved, better than 48", len(stats), sum(y<x for x,y,_,_ in stats),
          sum(y<z for _,y,z,_ in stats))
    for col in list(zip(*stats))[:3]:
        print(sum(col)/len(col), max(col))
    print("ramps", sorted(set(r for *_,r in stats)))


if __name__ == "__main__":
    edge = [compact_weight(i) for i in range(41)]
    assert edge[0] == 0 and edge[-1] == 1
    assert all(0 <= 3*(y-x) < .1 for x,y in zip(edge, edge[1:]))
    assert select([0]*300, 2)[0] == [0]*300
    check(Path(sys.argv[1]))
    if len(sys.argv) > 2:
        check(Path(sys.argv[2]), earlier=True)
