"""Check nasal lead focus against the vowel-only mix, including short-window peaks."""
from copy import deepcopy
from pathlib import Path
from statistics import mean
import sys

from check_join import rms
from check_palatal_flow import samples
from check_repeated_s import db
from duet_preview import read_stem
from first_hearing import PHRASES, previous
from octave_preview import focus, save


def guards():
    # Independent gates exercise /n/ even though the measured phrases here use /m/.
    nasal = dict(id="n", alphabet="ipa", symbol="n", startFrame=0, endFrame=2400, resolvedNoteId="v")
    vowel = dict(nasal, id="i", symbol="i", startFrame=2400, endFrame=9600)
    job = dict(phonemes=[nasal, vowel], notes=[dict(id="v", startFrame=2400)],
               pcm=dict(startFrame=0, frameCount=9600), capabilities=dict(supportedIPA=["n", "m", "i"]))
    x, y = [2000]*9600, [4000]*9600
    normal = focus([job, job], x, y)
    linked = focus([job, job], x, y, nasals=True)
    assert linked[0][2399] < normal[0][2399]
    for change in (dict(symbol="m"), dict(namespace="private"), dict(endFrame=2399),
                   dict(startFrame=800), dict(resolvedNoteId="other")):
        other = deepcopy(job)
        other["phonemes"][0].update(change)
        assert focus([job, other], x, y, nasals=True) == normal
    soft = x[:2400]+y[2400:]
    assert focus([job, job], x, soft, nasals=True) == focus([job, job], x, soft)


def step(signal, edge, size):
    levels = [db(signal[j:j+size]) for j in range(edge-240, edge+1920, size)]
    return max(abs(a-b) for a, b in zip(levels, levels[1:]))


def verify(root, output):
    guards()
    output.mkdir(parents=True, exist_ok=False)
    rows = []
    for i in range(len(PHRASES)):
        for name in ("compact", "extended"):
            label = f"{i}-{name}"
            base, alt, dest = root/label, root/(label+"-shift"), output/label
            report = save(base, alt, dest, harmony=True, nasal_focus=True)
            folder = alt if report["selected"] else base
            a, b = [previous(folder, k) for k in (0, 1)]
            x, y = samples(a[1]), samples(b[1])
            before, after = [focus((a[0], b[0]), x, y, nasals=flag)[0] for flag in (False, True)]
            dry, wet = [read_stem(dest/file) for file in ("focused.wav", "nasal.wav")]
            assert len(wet) == len(dry) == 65280 and report["startFrame"] == 21600
            pair = read_stem(dest/"nasal-compare.wav")
            assert len(pair) == 154560 and not any(pair[65280:-65280])
            assert abs(rms(pair[:65280])-rms(pair[-65280:])) < 1
            assert all(v == (s+t)//2 for v, s, t in zip(wet, x, after, strict=True))
            cursor = 0
            for old, new in zip(report["leadFocus"], report["nasalFocus"], strict=True):
                if old == new:
                    continue
                edge = old["startFrame"]-21600-96
                assert new["startFrame"] == edge+21600-1680
                assert before[cursor:edge-1680] == after[cursor:edge-1680]
                assert dry[cursor:edge-1680] == wet[cursor:edge-1680]
                cursor = edge+576
                assert 0 < new["afterHeadDb"] < old["afterHeadDb"]
                row = [step(v, edge, n) for n in (48, 240) for v in (before, after, dry, wet)]
                assert row[5] < row[4] and row[7] <= row[6]+.001
                rows.append(row+[old["afterHeadDb"], new["afterHeadDb"]])
            assert before[cursor:] == after[cursor:] and dry[cursor:] == wet[cursor:]
    averages = list(map(mean, zip(*rows)))
    print(len(rows), averages)
    assert len(rows) == 11 and all(b < a for a, b in zip(averages[::2], averages[1::2]))


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
