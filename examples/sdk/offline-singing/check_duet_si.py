"""Independent narrow-band measurements, including the underlying vowel."""
from copy import deepcopy
from pathlib import Path
import sys

from duet_si import soften
from duet_fader import apply,calibrate,rms,stems
from duet_vowel_gain import read
import math

def spectrum(samples):
    # Hann window, 50 Hz bins at 48 kHz.
    assert len(samples)==960
    w=[x*(.5-.5*math.cos(math.tau*i/960)) for i,x in enumerate(samples)]
    bins=[]
    for k in range(1,201):
        c=2*math.cos(math.tau*k/960)
        u=v=0
        for x in w:
            u,v=x+c*u-v,u
        bins.append(max(0,u*u+v*v-c*u*v))
    return bins


def bands(x,start):
    bins=spectrum(x[start:start+960])
    return [sum(bins[a-1:b-1]) for a,b in [(1,10),(10,20),(20,40),(40,80),(80,120),(120,201)]]


def delta(u,v):
    return 10*math.log10(u/v)


def check(root):
    for tag in "AB":
        folder=root/tag
        pair=list(stems(folder/"moving"))
        j,_,x=pair[0]
        lower=apply(pair[1][2],calibrate(pair))
        y=soften(j,x)
        full=list(stems(folder/"full"))
        assert soften(full[0][0],full[0][2])==y
        assert apply(full[1][2],calibrate(full))==lower
        a,b=127385-33600,133032-33600
        assert x[:b-3600]==y[:b-3600] and x[b-3:]==y[b-3:]
        assert max(map(abs,y[a:b]))<=max(map(abs,x[a:b]))
        for key,val in (("namespace","other"),("alphabet","custom"),("startFrame",133033),
                        ("resolvedNoteId","other"),("symbol","u")):
            bad=deepcopy(j)
            bad["phonemes"][4][key]=val
            assert soften(bad,x)==x
        short=deepcopy(j)
        short["phonemes"][3]["startFrame"]=133032-2880
        assert soften(short,x)==x
        # 25 to 5 ms before the vowel, outside both tapers.
        t=b-1200
        u,v,w=[bands(z,t) for z in (x,y,lower)]
        print(tag,"/s/ change dB",*[round(delta(v[k],u[k]),3) for k in (3,4,5)])
        print("lead over backing dB",*[round(delta(v[k],w[k]),3) for k in (3,4,5)])
        assert -6<delta(v[5],u[5])<-2 and -1<delta(v[3],u[3])<0
        assert delta(v[4],w[4])>15 and delta(v[5],w[5])>15
        for p in j["phonemes"]:
            if p["symbol"]=="s":
                continue
            i=p["startFrame"]-33600+19200
            l,r=bands(y,i),bands(lower,i)
            print(tag,p["symbol"],*[round(delta(l[k],r[k]),2) for k in range(4)])
        mix=read(folder/"soft-si.wav")
        before=read(folder/"focused.wav")
        assert len(before)==len(mix) and abs(rms(before)-2048)<.1
        ref,baked=bands(before,t),bands(mix,t)
        print(tag,"WAV change",*[round(delta(baked[k],ref[k]),3) for k in (3,4,5)])
        assert -4.1<delta(baked[5],ref[5])<-3.8
        assert abs(delta(baked[3],ref[3]))<1
        raw=[a+b for a,b in zip(y,lower,strict=True)]
        scale=2048/rms(raw)
        assert mix==[round(v*scale) for v in raw]
        assert len(mix)==248019 and abs(rms(mix)-2048)<.1
        assert not any(mix[215685-33600:228776-33600])


if __name__=="__main__":
    check(Path(sys.argv[1]))
