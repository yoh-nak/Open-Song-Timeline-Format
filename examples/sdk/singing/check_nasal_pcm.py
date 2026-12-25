"""Compare only the nasal level change on the existing 24 kHz regression score."""
from array import array
import math
from pathlib import Path
import struct
import sys
from unittest.mock import patch
import wave

from check_nasal_links import LINKS, OPTIONS, sea, pitch, rms
from ostf_sdk import _singing as engine


def previous(plan, cast):
    # The old renderer skipped level recovery on nasal joins only.
    joins = iter(row for row in plan["events"] if row.get("joinPrevious"))
    balance = engine._join_balance

    def without_nasal(*args):
        return None if next(joins).get("nasalLink") else balance(*args)

    with patch.object(engine, "_join_balance", without_nasal), patch.object(engine, "_nasal_opening_gains", return_value=None):
        pcm = engine._render(plan, cast)
    assert next(joins, None) is None
    return pcm


def matched(pcm):
    level = rms(pcm)
    result = array("h", (round(x * 3000 / level) for x in pcm))
    assert abs(rms(result)-3000) < .01
    return result


def check(archive=None):
    raw = sea()
    if archive:
        assert (archive/"sea.ostf").read_bytes() == raw
    plan = dict(engine._plan(raw, ["lead"], **OPTIONS, nasal_links=LINKS),
                independentAttacks=True)
    edges = [(r["start"], r["joinHalfFrames"]) for r in plan["events"] if r.get("nasalLink")]
    assert edges == [(60000,576),(75000,576)]
    for singer in ("warm","bright"):
        cast = {"lead":singer}
        old, new = previous(plan, cast), engine._render(plan, cast)
        assert len(old) == len(new) == 120000
        a, b = matched(old), matched(new)
        if archive:
            with wave.open(str(archive/(singer+"-after.wav"))) as w:
                assert (w.getnchannels(),w.getsampwidth(),w.getframerate(),w.getnframes()) == (1,2,24000,len(a))
                assert tuple(a) == struct.unpack("<120000h", w.readframes(len(a)))
        start = 0
        for edge, length in edges:
            left = edge-length
            assert old[start:left] == new[start:left]
            assert engine._render_frames(plan,cast,left-1,length+2) == new[left-1:edge+1]
            changes = [y-x for x,y in zip(old[left:edge],new[left:edge])]
            assert max(map(abs,changes)) > 1 and max(abs(changes[0]),abs(changes[-1])) <= 1
            center = slice(edge-384,edge-192)
            gain = 20*math.log10(rms(b[center])/rms(a[center]))
            cents = max(abs(pitch(a,edge+t)-pitch(b,edge+t))*100 for t in (-840,-288,360))
            print(singer,edge,"mid dB",round(gain,4),"pitch delta cents",round(cents,4),
                  "peak sample change",max(map(abs,changes)))
            assert 0 < gain <= 2.01
            assert cents < .1
            assert old[edge:edge+672] == new[edge:edge+672]
            assert engine._render_frames(plan,cast,edge+640,1100) == new[edge+640:edge+1740]
            def db(data):
                return [round(20*math.log10(rms(data[edge+i:edge+i+240])/3000),3)
                        for i in (480,720,960,1200,1440,1680)]
            print("opening", db(a), db(b))
            if singer == "bright" and edge == 75000:
                assert db(a)[2] < db(a)[0] - .8
                assert db(b)[0] < db(b)[2] < db(b)[-1]
            assert old[edge+1679] == new[edge+1679]
            assert max(abs(x) for x in new[edge:edge+1680]) < 30000
            start = edge+1680
        assert old[start:] == new[start:]
        with patch.object(engine, "_nasal_opening_gains", return_value=None):
            linked = engine._render(plan, cast)
        for edge, _ in edges:
            diff = [abs(pitch(linked, edge+t)-pitch(new, edge+t))*100
                    for t in range(672,1681,48)]
            assert max(diff) < .2
            print("opening pitch estimate change, cents",round(max(diff),3))


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
