"""Check both casts, frozen calibration, timing and independent gain changes."""
from copy import deepcopy
import math
from pathlib import Path
import sys

from duet_fader import apply,calibrate,rms,stems
from duet_vowel_gain import read


def db(x,y):
    return 20*math.log10(rms(x)/rms(y))


def check(root):
    for tag in "AB":
        folder=root/tag
        pair=list(stems(folder/"moving"))
        full=list(stems(folder/"full"))
        gain=calibrate(pair)
        assert gain==calibrate(full)
        assert min(gain)>=10**(-9/20) and max(gain)==1
        assert max(abs(a-b) for a,b in zip(gain,gain[1:]))<.0002
        lead,lower=[p[2] for p in pair]
        y=apply(lower,gain)
        assert y==apply(full[1][2],gain) and lead==full[0][2]
        assert y[:4800]==lower[:4800] and y[-480:]==lower[-480:]
        assert all(v==1 for v in gain[215685-33600:228776-33600])
        assert y==apply(lower[:99001],gain[:99001])+apply(lower[99001:],gain[99001:])
        # Inject alternating fader moves after calibration, without remeasuring.
        errors=[]
        unseen=[]
        for i,n in enumerate(pair[0][0]["notes"]):
            a=n["startFrame"]-33600+14400
            region=slice(a,a+9600)
            before=db(lead[region],lower[region])
            after=db(lead[region],y[region])
            assert abs(after-2)<.002
            for offset in (220,520):
                t=a-14400+offset*48
                unseen.append(db(lead[t:t+2400],y[t:t+2400]))
            delta=(-3,3)[i%2]
            moved=[round(v*10**(delta/20)) for v in lower[region]]
            assert max(map(abs,moved))<32768
            measured=db(apply(moved,gain[region]),y[region])
            errors.append(abs(measured-delta))
            print(tag,n["id"],round(before,3),round(after,4),round(measured,5))
        assert max(errors)<.002
        mix=read(folder/"focused.wav")
        print("held out",min(unseen),max(unseen))
        raw=[a+b for a,b in zip(lead,y,strict=True)]
        scale=2048/rms(raw)
        assert mix==[round(v*scale) for v in raw]
        assert min(unseen)>0
        assert len(mix)==248019 and abs(rms(mix)-2048)<.1
        assert not any(mix[215685-33600:228776-33600])
        bad=deepcopy(pair[1][0])
        bad["notes"][1]["startFrame"]+=1
        try:
            calibrate([pair[0],(bad,None,lower)])
        except ValueError:
            pass
        else:
            raise AssertionError("accepted shifted gate")


if __name__=="__main__":
    check(Path(sys.argv[1]))
