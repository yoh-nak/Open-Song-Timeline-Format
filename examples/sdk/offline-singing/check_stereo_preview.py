"""Read exported stereo WAVs and verify folding, clocks and nasal entry levels."""
import json
import math
from pathlib import Path
from statistics import mean
import struct
import sys
import wave

from check_join import rms
from check_sung_n import WORDS
from duet_preview import read_stem
from first_hearing import previous
from octave_preview import save
from stereo_preview import channels


def stereo(path, frames):
    with wave.open(str(path), "rb") as f:
        assert f.getparams()[:4] == (2, 2, 48000, frames)
        return struct.unpack(f"<{2*frames}h", f.readframes(frames))


def step(x, edge, count):
    levels = []
    for start in range(edge-240, edge+1920, 240):
        block = x[start*count:(start+240)*count]
        levels.append(20*math.log10(rms(block)))
    return max(abs(a-b) for a, b in zip(levels, levels[1:]))


def guards():
    for width in (-.1, 1.1, float("nan"), float("inf")):
        try:
            channels([1], [2], width)
        except ValueError:
            continue
        raise AssertionError("invalid width accepted")
    for x in (-32768, -1, 0, 1, 32767):
        for y in (-32768, -1, 0, 1, 32767):
            for width in (0., .5, 1.):
                left, right = channels([x], [y], width)
                assert min(x, y) <= min(left, right) <= max(left, right) <= max(x, y)
                assert left+right == 2*((x+y)//2)
                assert channels([y], [x], width) == [right, left]
                if not width:
                    assert left == right
                if width == 1:
                    assert abs(left-x) <= 1 and abs(right-y) <= 1


def verify(root, output):
    guards()
    output.mkdir(parents=True, exist_ok=False)
    rows, changed = [], []
    for i in range(len(WORDS)):
        for name in ("compact", "extended"):
            label = f"{i}-{name}"
            base, alt, dest = root/label, root/(label+"-shift"), output/label
            save(base, alt, dest, harmony=True, nasal_focus=True, stereo_width=.5)
            report = json.loads((dest/"selection.json").read_bytes())
            info = report["stereo"]
            assert info["mono"] == "nasal.wav" and info["width"] == .5
            assert info["startFrame"] == report["startFrame"] == 21600
            assert info["frameCount"] == report["frameCount"] == 65280
            mono = read_stem(root/(label+"-preview")/"nasal.wav")
            assert mono == read_stem(dest/info["mono"])
            wide = stereo(dest/info["file"], 65280)
            assert all(l+r == 2*m for l, r, m in zip(wide[::2], wide[1::2], mono, strict=True))
            pair = stereo(dest/info["comparison"], 154560)
            assert pair[:130560:2] == pair[1:130560:2] == mono
            assert not any(pair[130560:-130560])
            assert abs(rms(pair[:130560])-rms(pair[-130560:])) < 1
            assert 0 < info["comparisonGain"] < 1
            modified = {y["phonemeId"] for x, y in zip(report["leadFocus"], report["nasalFocus"], strict=True)
                        if x != y}
            job = previous(base, 0)[0]
            for p, vowel in zip(job["phonemes"][::2], job["phonemes"][1::2], strict=True):
                if p["symbol"] == "n":
                    edge = vowel["startFrame"]-info["startFrame"]
                    row = (step(mono, edge, 1), step(wide, edge, 2))
                    rows.append(row)
                    if vowel["id"] in modified:
                        changed.append(row)
    for group in (rows, changed):
        print(len(group), list(map(mean, zip(*group))), sum(a > b for a, b in group))
    assert len(rows) == 28 and len(changed) == 11
    assert all(b < a for a, b in changed)


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
