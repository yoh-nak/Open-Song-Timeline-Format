"""Reduce time shifts locally where the harmonic limit would be exceeded."""
import math
from pathlib import Path
import sys

from high_s import align,audition,sliding
from length_s import orders,score


def limited(wave,note,curve):
    """Return PCM, minimum time-shift scale and maximum harmonic change in dB."""
    original=sliding(wave,note,curve)
    scale=[1.]*1440
    width=180
    for _ in range(33):
        out=align(wave,note,curve,scale=scale)
        if out==wave:
            return wave,0.,0.
        levels=sliding(out,note,curve)
        diff=[abs(a-b) for a,b in zip(original,levels)]
        worst=max(diff)
        if worst<=.5:
            return out,min(scale),worst
        # Four consecutive bands, each with centers 120 through 1560.
        center=120+diff.index(worst)%1441
        for i in range(max(180,center-width),min(1440,center+width+1)):
            scale[i]*=1-(1+math.cos(math.pi*(i-center)/width))/16
    return wave,0.,0.


if __name__=="__main__":
    root=Path(sys.argv[1])
    for ticks in (64,128,320):
        for order in orders():
            for label in ("original","reverse"):
                audition(root/str(ticks)/order/label,score(order,ticks),dense=True,local=limited)
