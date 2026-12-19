"""Check coincident IPA stop releases without changing authored timing."""
from copy import deepcopy
import json
import math
from pathlib import Path
import sys

from check_harmony_phase import harmony
from check_moon import encode, lead_choices, take
from check_palatal_flow import compare
from check_pulse_phase import save
from duet_preview import read_stem, save as preview, stop_preview
from reuse import previous


def prepare(root, note_index=-1):
    root.mkdir(parents=True, exist_ok=False)
    source = harmony()
    (root / "harmony.ostf").write_bytes(source)
    (root / "lead.json").write_bytes(lead_choices(source))
    for name, prior in (("extended", None), ("compact", "extended")):
        modes = save(root, name, name, 0, prior, source)
        assert modes == ["full", "reused" if prior else "full"]
    data = json.loads(source)
    data["tracks"][1]["clips"][0]["notes"][note_index]["pitch"] += 2
    edit = encode(data)
    (root / "edit.ostf").write_bytes(edit)
    for label, prior in (("edit", "compact"), ("fresh", None)):
        modes = save(root, label, "compact", 0, prior, edit)
        assert modes == (["reused", "partial"] if prior else ["full", "full"])


def excerpts(signal, changes):
    # Half a second per release, preserving its preceding vowel and closure.
    result = []
    for _, at, _ in changes:
        clip = list(signal[at-9600:at+14400])
        for i in range(240):
            for j in (i, -1-i):
                clip[j] = round(clip[j]*i/239)
        result.extend(clip)
        result.extend([0]*4800)
    return result[:-4800]


def verify(root):
    assert (root / "harmony.ostf").read_bytes() == harmony()
    for name in ("extended", "compact"):
        folder = root / name
        jobs = [previous(folder, i)[0] for i in range(2)]
        left, right, dry = (take(folder, part) for part in ("lead", "lower", "duet"))
        wet, changes = stop_preview(left, right, jobs)
        assert wet == preview(folder, stop_bursts=True)
        assert tuple(wet) == read_stem(folder / "bursts.wav")
        assert [t["bpm"] for t in jobs[0]["tempos"]] == [120, 100, 80]
        assert jobs[0]["pcm"]["startFrame"] == 21600 and len(wet) == 211680
        assert [(s, a) for s, a, _ in changes] == [("k", 65761), ("t", 165145), ("k", 173665)]
        cursor = 0
        for symbol, start, lift in changes:
            assert tuple(wet[cursor:start+1]) == dry[cursor:start+1]
            cursor = start+383
            block = slice(start, start+240)
            target = sum(x*x+y*y for x, y in zip(left[block], right[block]))/4
            before, after = [10*math.log10(sum(v*v for v in signal[block])/target)
                             for signal in (dry, wet)]
            assert before < -.5 and abs(after) < .002 and 0 < lift <= 2.00001
            print(name, symbol, start, round(before, 4), round(after, 4))
        assert tuple(wet[cursor:]) == dry[cursor:]
        assert max(map(abs, wet)) < 32767
        compare(root / (name+".wav"), [dry, wet])
        compare(root / (name+"-detail.wav"), [excerpts(x, changes) for x in (dry, wet)])
        # Force a deep cancellation, a full-scale peak and complete cancellation.
        x, y = [0]*len(left), [0]*len(right)
        a = changes[0][1]
        x[a:a+384], y[a:a+384] = [8000]*384, [-6000]*384
        limited, picked = stop_preview(x, y, jobs)
        assert len(picked) == 1 and abs(picked[0][2]-2) < .0001 and max(limited) == 1259
        x[a+40] = y[a+40] = 32767
        assert not stop_preview(x, y, jobs)[1]
        assert not stop_preview(x, [-v for v in x], jobs)[1]
        # A single altered gate must stay dry without disabling other events.
        for change in (dict(startFrame=85921), dict(namespace="private"), dict(symbol="t")):
            altered = deepcopy(jobs)
            altered[1]["phonemes"][12].update(change)
            result, picked = stop_preview(left, right, altered)
            assert picked == changes[1:] and tuple(result[:70000]) == dry[:70000]
        assert not stop_preview(left, left, jobs)[1]
        assert not stop_preview(left, right[48:]+(0,)*48, jobs)[1]
    for i in range(2):
        assert previous(root / "edit", i) == previous(root / "fresh", i)
    changed = preview(root / "edit", stop_bursts=True)
    assert changed == preview(root / "fresh", stop_bursts=True)
    assert changed != wet and changed[:173665] == wet[:173665]


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    prepare(destination)
    verify(destination)
