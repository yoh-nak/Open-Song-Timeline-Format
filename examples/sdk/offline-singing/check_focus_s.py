"""Compare resumed mixes with full renders and measure both staggered onsets."""
import hashlib
import json
import math
from pathlib import Path
import sys

from connected_si import read
from focus_s import focus, previous_by_voice, render, rms, score, windows


def contrast(clips, onset):
    a = onset - 28800 + 1680
    weak, strong = (rms(c[a:a+480]) for c in clips)
    return 20 * math.log10(strong / weak)


def check(root, dest, label):
    old, new = [], []
    for velocity in (24, 80):
        folder = root / str(velocity) / label
        path = dest / str(velocity) / label
        report = json.loads((path / "focus.json").read_bytes())
        source = score(velocity)
        assert report["sourceSha256"] == hashlib.sha256(source).hexdigest()
        full = previous_by_voice(folder / "full")
        assert full == previous_by_voice(folder / "edit")
        lead, lower = (full[k][0] for k in ("voice.lead", "voice.lower"))
        assert not list(windows(lead, lead))
        assert not list(windows(lead, dict(lower, phonemes=[
            dict(p, alphabet="other") for p in lower["phonemes"]])))
        spans, before, after = render(full, source)
        assert report["spans"] == spans == [dict(lead="v.lead.7", lower="v.lower.6",
                                                  startFrame=136800, endFrame=140400)]
        assert report["startFrame"] == 28800
        assert len(before) == len(after) == report["frameCount"] == 162480
        a, b = 136800 - 28800, 140400 - 28800
        assert before[:a+1] == after[:a+1] and before[b-1:] == after[b-1:]
        assert before[a:b] != after[a:b]
        probe = focus([10000] * (b-a), 136800, spans)
        assert probe == probe[::-1] and probe[0] == 10000
        assert probe[1152:-1152] == [5012] * (b-a-2304)
        assert max(abs(x-y) for x,y in zip(probe, probe[1:])) <= 8
        assert read(folder / "local.wav") == read(path / "local.wav")
        for name, mix in (("local", before), ("focus", after)):
            gain = report["gains"][name]
            audio = read(path / (name + ".wav"))
            assert gain == 2048 / rms(mix) and abs(rms(audio)-2048) < .1
            assert audio == [round(v*gain) for v in mix]
        old.append(before)
        new.append(after)
    reel = read(dest / (label + "-levels.wav"))
    gain = 24000 / max(max(map(abs, clip)) for clip in new)
    assert reel == [round(v*gain) for v in new[0]] + [0]*24000 + [round(v*gain) for v in new[1]]
    for onset in (136800, 141300):
        x, y = contrast(old, onset), contrast(new, onset)
        print(label, onset, x, y, flush=True)
        if onset == 136800:
            assert x < y < 7.02
        else:
            assert x == y and abs(y-7) < .02


if __name__ == "__main__":
    for cast in ("original", "reverse"):
        check(Path(sys.argv[1]), Path(sys.argv[2]), cast)
