"""Measure aligned nasal entrances and repeat selection after a pitch edit."""
from copy import deepcopy
import math
from pathlib import Path
import sys

from check_duet_bursts import prepare
from check_harmony_phase import harmony
from check_moon import take
from check_palatal_flow import compare
from duet_preview import nasal_preview, read_stem, save
from reuse import previous


def minimum(left, right, mix, a, b):
    values = []
    for start in range(a, b-959, 240):
        block = slice(start, start+960)
        target = sum(x*x+y*y for x, y in zip(left[block], right[block]))/4
        values.append(10*math.log10(sum(v*v for v in mix[block])/target))
    return min(values)


def verify(root):
    assert (root / "harmony.ostf").read_bytes() == harmony()
    for name in ("extended", "compact"):
        folder = root / name
        jobs = [previous(folder, i)[0] for i in range(2)]
        left, right, dry = (take(folder, part) for part in ("lead", "lower", "duet"))
        assert jobs[0]["pcm"]["startFrame"] == 21600 and len(dry) == 211680
        assert [t["bpm"] for t in jobs[0]["tempos"]] == [120, 100, 80]
        wet, changes = nasal_preview(left, right, jobs)
        assert wet == save(folder, nasal_entries=True)
        assert tuple(wet) == read_stem(folder / "nasals.wav")
        expected = [0, 6000, 120480] + ([129120] if name == "extended" else [])
        assert [a for _, a, _, _ in changes] == expected
        stops = save(folder, stop_bursts=True)
        both = save(folder, nasal_entries=True, stop_bursts=True)
        assert both == [x+y-z for x, y, z in zip(wet, stops, dry, strict=True)]
        cursor = 0
        for symbol, a, b, gain in changes:
            assert tuple(wet[cursor:a+1]) == dry[cursor:a+1]
            cursor = b-1
            before, after = [minimum(left, right, mix, a, b) for mix in (dry, wet)]
            print(name, symbol, a, round(before, 4), round(after, 4))
            assert before <= -1 and before < after < 0 and 0 < gain <= 3
            if a == 0:
                assert 2.9 < after-before < 3.01
        assert tuple(wet[cursor:]) == dry[cursor:]
        compare(root / (name+".wav"), [dry, wet])
        compare(root / (name+"-combined.wav"), [dry, both])
        # Both receipts must agree. Neither unknown phones nor a changed onset qualify.
        for change in (dict(startFrame=21601), dict(namespace="private"), dict(symbol="m")):
            altered = deepcopy(jobs)
            altered[1]["phonemes"][0].update(change)
            result, picked = nasal_preview(left, right, altered)
            assert picked == changes[1:] and tuple(result[:2400]) == dry[:2400]
        assert not nasal_preview(left, left, jobs)[1]
        x, y = [0]*len(left), [0]*len(right)
        x[:2400], y[:2400] = [1000]*2400, [-1000]*2400
        assert not nasal_preview(x, y, jobs)[1]
        y[:2400] = [-800]*2400
        x[1200] = y[1200] = 32767
        assert not nasal_preview(x, y, jobs)[1]
    for i in range(2):
        assert previous(root / "edit", i) == previous(root / "fresh", i)
    for include_stops in (False, True):
        edited = save(root / "edit", nasal_entries=True, stop_bursts=include_stops)
        assert edited == save(root / "fresh", nasal_entries=True, stop_bursts=include_stops)
        original = both if include_stops else wet
        assert edited[:120480] == original[:120480]
        assert edited[120480:124800] != original[120480:124800]
        assert tuple(edited[120480:124800]) == take(root / "edit", "duet")[120480:124800]


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    prepare(destination, note_index=12)
    verify(destination)
