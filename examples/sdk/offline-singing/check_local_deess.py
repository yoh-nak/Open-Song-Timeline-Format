"""Check /s/ detector transitions and compare against the fixed detector."""
import math
from pathlib import Path
import sys

from check_paired_s import check
from paired_mix import reduce_local,reduce_pair


def tone(level,n=1920,phase=0):
    return [round(level*math.sin(math.tau*i/8+phase)) for i in range(n)]


def sweep(reduce):
    peaks=[]
    for level in range(108,270):
        x=tone(level)
        y=x.copy()
        reduce(x,x,y)
        peaks.append(max(y[480:-480]))
    return max(abs(a-b) for a,b in zip(peaks,peaks[1:]))


def controls():
    old,new=sweep(reduce_pair),sweep(reduce_local)
    print("largest peak step",old,new)
    assert old==40 and new<=2
    x=tone(6000)
    for n in (575,576,577,720,864,1151,1152,1920):
        z=x[:n]
        peak=reduce_local(x[:n],x[:n],z)
        assert 0<=peak<=.450001 and z[:9]==x[:9] and z[-9:]==x[n-9:n]
        assert (peak==0)==(n<=576)
        if n<=577:
            assert z==x[:n]
    for level in (0,1500,6000):
        for phase in (0,math.pi/2,math.pi):
            other=tone(level,phase=phase)
            z=[(a+b)//2 for a,b in zip(x,other)]
            before=z.copy()
            amount=reduce_local(x,other,z)
            if level==0 or phase==math.pi:
                assert z==before and amount<1e-9
            else:
                assert amount>0 and z!=before
    # One singer falls silent, then comes back in opposite polarity.
    other=x+[0]*1920+[-a for a in x]
    raw=[(a+b)//2 for a,b in zip(x*3,other)]
    fixed,local=raw.copy(),raw.copy()
    reduce_pair(x*3,other,fixed)
    reduce_local(x*3,other,local)
    assert local[:1600]!=raw[:1600]
    assert fixed[2240:3520]!=raw[2240:3520]==local[2240:3520]
    assert local[4160:]==raw[4160:]


if __name__=="__main__":
    controls()
    check(Path(sys.argv[1]),local=True)
