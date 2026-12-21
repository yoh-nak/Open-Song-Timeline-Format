"""Compare fixed and whole-period RMS windows on 60 ms vowels at six pitches."""
from math import log10
from pathlib import Path
import sys

from check_brief_vowels import check, probe, reversal, rms, samples


def synced(raw,midi):
    period=48000/(440*2**((midi-69)/12))
    size=round(max(1,round(576/period))*period)
    x=samples(raw)
    # Same five centers as the fixed test, omitting the initial attack.
    windows=[x[k-size//2:k-size//2+size] for k in range(2880-2016,2880+576,576)]
    assert len(windows)==5 and all(len(w)==size for w in windows)
    return reversal([0]+[20*log10(rms(w)/32768) for w in windows])


def compare(job):
    for midi in (48,55,59,64,69,76):
        rows=[]
        for rapid in (False,True):
            pairs=list(probe(job,not rapid,rapid=rapid,midi=midi,gates=(60,)))
            assert len(pairs)==16
            fixed=[reversal(x) for _,(x,raw) in pairs]
            aligned=[synced(raw,midi) for _,(x,raw) in pairs]
            rows.append((sum(fixed)/16,max(fixed),sum(aligned)/16,max(aligned)))
        print(midi,[[round(x,4) for x in row] for row in rows],flush=True)
        assert rows[1][2]<rows[0][2] and rows[1][3]<rows[0][3]
        if midi!=48:
            assert rows[1][0]<rows[0][0]


if __name__=="__main__":
    check(Path(sys.argv[1]),rapid=compare)
