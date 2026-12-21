"""Probe the /i/ attack in isolation with a saved /s/ checkpoint."""
import base64
from pathlib import Path
import sys

from check_mixed_si import rise,previous
import continuous


def controls():
    import struct
    ms=continuous.RATE//1000
    def shape(samples,duration=100,friction=60):
        raw=bytearray(struct.pack("<%dh"%len(samples),*samples))
        continuous._spread_s_i_attack(raw,0,duration*ms,friction*ms)
        return struct.unpack("<%dh"%len(samples),raw)
    ramp=(500,)*(4*ms)+(5000,)*(14*ms)
    spike=(500,)*(4*ms)+(5000,)*(2*ms)+(500,)*(12*ms)
    for values in (spike,(500,)*(18*ms),(0,)*(18*ms)):
        assert shape(values)==values
    assert shape(ramp,duration=60)==shape(ramp,friction=30)==ramp
    y=shape(ramp)
    assert y!=ramp and y[:ms]==ramp[:ms] and y[-1]==ramp[-1]
    assert all(.707*a<=b<=a for a,b in zip(ramp,y))


def probe(folder,profile):
    job,_,states=previous(folder/"base",0)
    vowel=job["phonemes"][4]
    a,b=vowel["startFrame"],vowel["endFrame"]
    shape=dict(job["pcm"],startFrame=a,frameCount=b-a)
    part=dict(job,pcm=shape,resume=states[4],phonemes=[vowel])
    for midi in (57,60,64,67,69,72,76,79,81,84,None):
        notes=job["notes"].copy()
        notes[2]=dict(notes[2],midi=midi or 72)
        curves=list(job["pitchCurves"])
        if midi is None:
            curves.append(dict(id="probe",targetNoteId=notes[2]["id"],unit="cents",
                               interpolation="linear",points=[dict(frame=a,value=0),dict(frame=b,value=100)]))
        request=dict(part,notes=notes,pitchCurves=curves)
        def render(on):
            caps=dict(job["capabilities"],sIRise=on)
            out=continuous.render(request,caps,continuous.PROFILES[profile])
            return base64.b64decode(out["audio"]),out["checkpoints"]
        x,s=render(False)
        y,t=render(True)
        assert x[:96]==y[:96] and x[1728:]==y[1728:] and s==t
        if midi is None:
            assert x==y
        print(profile,midi,rise(x,0),rise(y,0),flush=True)


if __name__=="__main__":
    controls()
    root=Path(sys.argv[1])
    for profile in ("extended","compact-wide","compact"):
        probe(root/profile if profile!="compact" else root/"mapped",profile)
