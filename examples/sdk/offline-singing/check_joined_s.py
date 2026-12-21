"""Check connected fades, the rest boundary, placement and resumed renders."""
import hashlib
import json
import math
from pathlib import Path
import sys

from connected_si import read
from joined_s import cases, connect, connected_mix, focus, mixes, previous_by_voice, rms, transitions


def check(root):
    changed = skipped = rests = 0
    for folder, source, cast in cases(root):
        full = previous_by_voice(folder / "full")
        assert full == previous_by_voice(folder / "edit")
        reports = [json.loads((folder / "edit" / f"{i}.report.json").read_bytes()) for i in (0, 1)]
        assert [r["mode"] for r in reports] == ["reused", "partial"]
        assert reports[1]["resumedAt"] == 100800
        lead = full["voice.lead"][0]
        rest = folder.parts[-3] == "rest"
        delta = 1800 if rest else 0
        v, s, w = lead["phonemes"][11:14]
        assert [(p["symbol"], p["startFrame"], p["endFrame"]) for p in (v, s, w)] == [
            ("o", 136800, 140700), ("s", 140700+delta, 141600+delta),
            ("a", 141600+delta, 146400+delta)]
        for db, spans, audio in mixes(full, source, connect=connected_mix):
            path = folder / str(db)
            report = json.loads((path / "joined.json").read_bytes())
            assert report["sourceSha256"] == hashlib.sha256(source).hexdigest()
            assert report["lowerDb"] == db and report["spans"] == spans
            assert (report["startFrame"], report["frameCount"]) == (28800, 162480)
            left, right = spans
            assert left["lower"] == right["lower"] == "v.lower.6"
            assert not list(transitions(lead, [left, dict(right, lower="different")]))
            segments = list(transitions(lead, spans))
            assert report["transitions"] == segments
            x, y = audio["weighted"], audio["joined"]
            if rest or not min(left["depthDb"], right["depthDb"]):
                assert not segments and x == y
                rests += int(rest)
                skipped += int(not rest)
            else:
                segment, = segments
                a, b = segment["startFrame"]-28800, segment["endFrame"]-28800
                assert (a, b) == (110687, 113953)
                assert x[:a+1] == y[:a+1] and x[b-1:] == y[b-1:] and x != y
                # Use a constant probe to separate gain oscillation from natural PCM cycles.
                probe = [20000] * len(x)
                before = focus(probe, 28800, spans)[a:b]
                after = connect(lead, probe, 28800, spans)[a:b]
                assert before[0] == after[0] and before[-1] == after[-1]
                assert max(before) == 20000 and max(after) < 20000
                assert sum(abs(i-j) for i,j in zip(after, after[1:])) == abs(after[0]-after[-1])
                change = 20*math.log10(rms(y[111900:112800])/rms(x[111900:112800]))
                print(folder.parts[-2], cast, db, round(change, 3), flush=True)
                changed += 1
            for name in ("weighted", "joined"):
                saved = read(path / (name + ".wav"))
                gain = report["gains"][name]
                assert gain == 2048 / rms(audio[name]) and abs(rms(saved)-2048) < .1
                assert saved == [round(v*gain) for v in audio[name]]
    print("joined", changed, "skipped", skipped, "rests", rests)
    assert changed and skipped and changed + skipped == rests == 12


if __name__ == "__main__":
    check(Path(sys.argv[1]))
