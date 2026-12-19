"""Verify short unison recovery on a bilingual duet, with and without voice exchange."""
import json
import math
from copy import deepcopy
from pathlib import Path
import sys
from unittest.mock import patch

from check_ma_release import generate, matched, previous, read_stem, samples, score
from check_oi_handoff import level
from check_mano import db
from duet_preview import save
from unison_balance import recover_unison


def check_edges(root, label, left, right, jobs, wet, regions):
    # Reproduce the original symmetric ramp while retaining the selected weights.
    def symmetric(left, right, a, b, margin, weight, original):
        return original, [1., 1.]

    with patch("unison_balance._shape_recovery", symmetric):
        old, _ = recover_unison(left, right, jobs)
    changed = bytearray(len(wet))
    origin = jobs[0]["pcm"]["startFrame"]
    improved = 0
    for row in regions:
        a, b = row["startFrame"]-origin, row["endFrame"]-origin
        m = row["marginFrames"]
        changed[a+144:a+m] = changed[b-m:b-144] = bytes([1])*(m-144)
        for start, end in ((a-240, a+m), (b-m-240, b)):
            # Check the delivered PCM independently with sample-wise Hann weights.
            peaks = [max(abs(level(z, t+240)-level(z, t)) for t in range(start, end, 48))
                     for z in (old, wet)]
            assert peaks[1] <= peaks[0]
            improved += peaks[1] < peaks[0]
            print(label, row["symbol"], *(round(p, 3) for p in peaks), flush=True)
        if row["symbol"] == "i":
            clips = [z[a-7200:b+7200] for z in (old, wet)]
            for z in clips:
                for i in range(240):
                    z[i] = round(z[i]*i/240)
                    z[-1-i] = round(z[-1-i]*i/240)
            matched(root/(label+"-oia-edges.wav"), clips)
    assert improved >= 3
    assert all(a == b or ok for a, b, ok in zip(old, wet, changed, strict=True))
    matched(root/(label+"-edges.wav"), [old, wet])


def verify(root, label):
    folder = root/label
    assert (root/"lines.ostf").read_bytes() == score()
    stems = [previous(folder, v) for v in (0, 1)]
    jobs = [stem[0] for stem in stems]
    left, right = [samples(stem[1]) for stem in stems]
    dry = read_stem(folder/"mix.wav")
    wet = save(folder, recover_unison=True)
    assert tuple(wet) == read_stem(folder/"unison-recovery.wav")
    assert tuple(wet) != dry == read_stem(folder/"mix.wav")
    assert stems == [previous(folder, v) for v in (0, 1)]
    report = json.loads((folder/"unison-recovery.json").read_bytes())
    assert report["requestIds"] == [job["requestId"] for job in jobs]
    origin = report["pcm"]["startFrame"]
    regions = [r for r in report["regions"] if r["mode"] == "recover"]
    assert [r["symbol"] for r in regions] == ["i", "o"]
    check_edges(root, label, left, right, jobs, wet, regions)
    mask = bytearray(len(wet))
    for row in regions:
        a, b = row["startFrame"]-origin, row["endFrame"]-origin
        mask[a+144:b-144] = bytes([1])*(b-a-288)
        assert row["beforeDb"] < row["afterDb"] <= 0
        assert row["afterBandDb"] <= row["beforeBandDb"]
        margin = row["marginFrames"]
        start, stop = a+margin, b-margin
        ref = sum(x*x+y*y for x, y in zip(left[start:stop], right[start:stop]))
        for signal, key in ((dry, "beforeDb"), (wet, "afterDb")):
            actual = 10*math.log10(4*sum(y*y for y in signal[start:stop])/ref)
            assert abs(actual-row[key]) < 1e-8
        print(label, row["symbol"], row["leadWeight"], round(row["beforeDb"], 3),
              round(row["afterDb"], 3), flush=True)
    assert all(a == b or ok for a, b, ok in zip(dry, wet, mask, strict=True))
    assert max(map(abs, wet)) < 32767
    phones = jobs[0]["phonemes"]
    def lines(signal):
        return [db(signal[phones[k]["startFrame"]-origin:phones[k+10]["endFrame"]-origin])
                for k in (0, 11, 22)]
    first, last = lines(dry), lines(wet)
    assert max(last)-min(last) < max(first)-min(first)
    print(label, "line spread", round(max(first)-min(first), 3), round(max(last)-min(last), 3))
    s = phones[18]
    a, b = s["startFrame"]-origin, s["endFrame"]-origin
    assert s["symbol"] == "s" and dry[a:b] == tuple(wet[a:b])
    matched(root/(label+"-duet.wav"), [dry, wet])
    start, stop = phones[17]["startFrame"]-origin, phones[21]["endFrame"]-origin
    clips = [list(z[start:stop]) for z in (dry, wet)]
    for z in clips:
        for i in range(240):
            z[i] = round(z[i]*i/240)
            z[-1-i] = round(z[-1-i]*i/240)
    matched(root/(label+"-sora.wav"), clips)
    # Do not turn a true null into a solo, reshape identical stems or raise silence.
    for x, y in ((left, left), (left, [-v for v in left]), ([0]*len(left), [0]*len(left))):
        result, _ = recover_unison(x, y, jobs)
        assert result == [(l+r)//2 for l, r in zip(x, y)]
    # Withdraw the /o/ from matching if either singer bends or changes pitch.
    a, b = (phones[19][key]-origin for key in ("startFrame", "endFrame"))
    for change in ("bend", "pitch"):
        other = deepcopy(jobs[1])
        note_id = other["phonemes"][19]["resolvedNoteId"]
        if change == "bend":
            other["pitchCurves"].append(dict(targetNoteId=note_id))
        else:
            next(n for n in other["notes"] if n["id"] == note_id)["midi"] += 1
        result, _ = recover_unison(left, right, (jobs[0], other))
        assert tuple(result[a:b]) == dry[a:b]
    alternating = list(right)
    alternating[a:a+1920] = left[a:a+1920]
    result, _ = recover_unison(left, alternating, jobs)
    assert result[a:b] == [(l+r)//2 for l, r in zip(left[a:b], alternating[a:b])]
    try:
        save(folder, short_unison=True, recover_unison=True)
    except ValueError as exc:
        assert "alone" in str(exc)
    else:
        raise AssertionError("mixed preview policies")


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if sys.argv[2:] != ["--verify"]:
        generate(target)
    for name in ("new", "new-swap"):
        verify(target, name)
    assert save(target/"partial", recover_unison=True) == save(target/"fresh", recover_unison=True)
