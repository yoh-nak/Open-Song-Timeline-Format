"""Level preservation over wide held /i/ glides in the two reference singers."""
import base64
import json
import math
from pathlib import Path
import struct
import sys

from check_wide_held_slide import save, previous, listen, continuous, COMPACT, EXTENDED


def dip(raw,at,length):
    # Independent 10 ms rectangular RMS windows every 2 ms.
    x=struct.unpack_from(f"<{length}h",raw,2*(at-length))
    def db(offset):
        return 10*math.log10(sum(v*v for v in x[offset:offset+480])/480)
    a,b=db(0),db(length-480)
    return max(a+(b-a)*k/(length-480)-db(k) for k in range(0,length-479,96))


def compare(folder,label,*,metric=dip):
    j,x,_=previous(folder/"base",0)
    job,y,states=previous(folder/"revised",0)
    hz=measure(folder/"base",label)
    assert hz==measure(folder/"revised",label)
    assert job["capabilities"]["timing"]==j["capabilities"]["timing"]
    assert job["capabilities"]["range"]==j["capabilities"]["range"]
    assert previous(folder/"base",1)[1]==previous(folder/"revised",1)[1]
    last=0
    for i,length in [(2,3000),(3,3456)]:
        start=job["phonemes"][i]["startFrame"]
        pos=start-job["pcm"]["startFrame"]
        before,after=[metric(raw,pos,length) for raw in (x,y)]
        print(label,i,before,after,flush=True)
        if metric is dip:
            assert after<before-2 and after<2.6
        else:
            assert after<before-.75 and after<1.9
        assert x[2*last:2*(pos-length+240)]==y[2*last:2*(pos-length+240)]
        last=pos-240
        angle=0.
        phase=[]
        for f in range(start-length,start):
            phase.append(angle)
            angle+=math.tau*hz[f]/48000
        shares=[harmonic_share(raw,pos,length,phase) for raw in (x,y)]
        shift=max(abs(u-v) for u,v in zip(*shares,strict=True))
        print("harmonic share change",shift,flush=True)
        assert shift<.01
        shape=dict(job["pcm"],startFrame=start,frameCount=job["pcm"]["frameCount"]-pos)
        suffix=dict(job,pcm=shape,resume=states[i],phonemes=job["phonemes"][i:])
        resumed=continuous.render(suffix,job["capabilities"],continuous.PROFILES[label])
        assert base64.b64decode(resumed["audio"])==y[2*pos:]
        assert resumed["checkpoints"]==states[i:]
    assert x[2*last:]==y[2*last:]
    assert max(map(abs,struct.unpack(f"<{len(y)//2}h",y)))<32767


def measure(folder,label):
    job,pcm,states=previous(folder,0)
    origin=job["pcm"]["startFrame"]
    profile=continuous.PROFILES[label]
    hz={}
    pulse=continuous.glottal_pulse
    def watch(*args,**kwargs):
        env=sys._getframe(1).f_locals
        hz[env["frame"]]=env["hz"]
        return pulse(*args,**kwargs)
    continuous.glottal_pulse=watch
    try:
        out=continuous.render(job,job["capabilities"],profile)
    finally:
        continuous.glottal_pulse=pulse
    assert base64.b64decode(out["audio"])==pcm
    return hz


def harmonic_share(raw,pos,length,phase):
    """Relative magnitudes of six harmonics, following oscillator phase."""
    import cmath
    x=struct.unpack_from(f"<{length}h",raw,2*(pos-length))
    window=[1-math.cos(math.tau*k/480) for k in range(480)]
    for off in range(0,length-479,240):
        weights=[v*w for v,w in zip(x[off:off+480],window)]
        amps=[abs(sum(v*cmath.exp(-1j*h*t) for v,t in zip(weights,phase[off:off+480])))
              for h in range(1,7)]
        yield from (v/sum(amps) for v in amps)


def controls():
    for peak,body in [(0,0),(80,10),(32767,2000),(-32768,2000),(4000,4000)]:
        raw=bytearray(struct.pack("<3000h",*([peak]*750+[body]*1500+[peak]*750)))
        original=bytes(raw)
        continuous._smooth_rise(raw,3000,3000,1.,support=True)
        assert raw==original


def verify(root):
    controls()
    for label in ("compact","extended"):
        folder=root/label
        compare(folder,label)
        for name in ("0.wav","1.wav","mix.wav"):
            assert (folder/"edit"/name).read_bytes()==(folder/"fresh"/name).read_bytes()
        assert (folder/"edit/0.wav").read_bytes()!=(folder/"revised/0.wav").read_bytes()
        modes=[json.loads((folder/"edit"/f"{i}.report.json").read_bytes())["mode"] for i in (0,1)]
        print(label,modes,flush=True)
        assert modes==["full","reused"]
    listen(root)


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for label,cmd in (("compact",COMPACT),("extended",EXTENDED)):
        folder=root/label
        folder.mkdir()
        save(folder,"base",cmd,True)
        save(folder,"revised",cmd,True,level=True)
        save(folder,"edit",cmd,True,middle=78,level=True,reuse=folder/"revised")
        save(folder,"fresh",cmd,True,middle=78,level=True)
    verify(root)
