"""Cross all four vowels with four note positions, keeping singer routes paired."""
from collections import Counter
from pathlib import Path
import sys

from check_s_vowels import check
from rotate_s import adaptive,orders,rms,select


def report(rows):
    phase=[rms([r[3][i] for r in rows]) for i in range(3)]
    pitch=[sum(r[4][i] for r in rows)/len(rows) for i in range(3)]
    print(len(rows),phase,pitch,Counter(r[1] for r in rows))
    for col in (3,4):
        print("worse vs original/fixed",*[sum(r[col][2]>r[col][i] for r in rows) for i in (0,1)])
    return phase


if __name__=="__main__":
    rows=[]
    for order in orders():
        for label in ("original","reverse"):
            rows.extend(check(Path(sys.argv[1])/order/label,order=order,selector=adaptive))
    assert len(rows)==64
    phase=report(rows)
    assert phase[2]<phase[0]
    print("original sa")
    sa=report([r for r in rows[:16] if r[0]=="a"])
    assert sa[2]<sa[1]
    print("RMS",min(r[2] for r in rows),max(r[2] for r in rows))
    for symbol in "aeou":
        group=[r for r in rows if r[0]==symbol]
        assert len(group)==16
        print(symbol)
        report(group)
    curve=dict(points=[dict(frame=0,value=0),dict(frame=1440,value=0)])
    for midi in (54,55,96,97):
        assert select(dict(midi=midi,startFrame=0),curve,[0]*1440,[100]*1440)==0
