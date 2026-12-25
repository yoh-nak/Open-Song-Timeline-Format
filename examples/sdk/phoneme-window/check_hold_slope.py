"""Measure near-flat pitch edits around the vibrato hold detector."""
import json
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
import wave

from check_hold_edge import FLAGS, MS, START, capabilities, db, held, rms, synth
from check_pitch_reader import samples_at
from check_vibrato_hold import duet
import continuous


def sloped(rate,vowel="i",midi=79):
    job=held(50*MS,vowel,midi)
    points=job["pitchCurves"][0]["points"]
    points[6]["value"]=30+rate*.05
    return job


def delta(x,y):
    return max(abs(a-b) for a,b in zip(db(x),db(y)))


def guards():
    for sign in (-1,1):
        prev=0.
        for k in range(1001):
            rate=sign*(10+k/100)
            curve=sloped(rate)["pitchCurves"][0]

            def weights():
                return {(a,b):w for a,b,w in continuous._vibrato_windows(curve,START,START+1000*MS)}

            before=weights()
            strength=max((w for (a,b),w in before.items() if a<=475*MS<b),default=0.)
            assert 0<=strength<=1 and -1e-10<=strength-prev<.005
            prev=strength
            curve["points"].insert(6,dict(frame=START+475*MS,value=30+rate*.025))
            after=weights()
            assert all(abs(before.get(key,0)-after.get(key,0))<1e-9 for key in before.keys()|after.keys()), (rate,before,after)
        assert prev==1.

def matrix(root):
    root.mkdir(exist_ok=True,parents=True)
    caps=capabilities(*FLAGS,"--score-vibrato-level")
    assert caps["engineId"].endswith("+score-vib/4")
    dry=capabilities(*FLAGS)
    rows=[]
    for v,midi in (("i",79),("ɯ",79),("e",84)):
        for sign in (-1,1):
            readings={}
            for rate in (9.99,10,10.01,15,20):
                job=sloped(sign*rate,v,midi)
                x,states=synth(job,caps)
                readings[rate]=x
                pcm=dict(job["pcm"],startFrame=START,frameCount=1000*MS)
                resumed,_=synth(dict(job,pcm=pcm,resume=states[1],phonemes=job["phonemes"][1:]),caps)
                assert resumed==x[START:]
                if rate==10:
                    raw,_=synth(job,dry)
                    assert x[START+450*MS:START+500*MS]==raw[START+450*MS:START+500*MS]
            for rate in (9.99,10.01):
                a,b=readings[10],readings[rate]
                assert a[:START+450*MS]==b[:START+450*MS]
                rows.append(dict(vowel=v,rate=sign*rate,db=delta(a,b)))
            print(v,sign,rows[-2:],flush=True)
    assert max(row["db"] for row in rows)<.001
    (root/"slopes.json").write_bytes(json.dumps(rows,ensure_ascii=False,indent=2).encode())



def compare(folder):
    a,b=[samples_at(folder,n+"/audio",0) for n in ("on","long")]
    # Stem starts at song frame 12000. The 50 ms drift starts at 129600.
    assert len(a)==len(b)==240480 and a!=b and a[:117600]==b[:117600]
    for name,signal in (("10",a),("10.01",b)):
        gain=2200/rms(signal)
        with wave.open(str(folder/(name+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack(f"<{len(signal)}h",*(round(v*gain) for v in signal)))


def check(root):
    guards()
    matrix(root)
    duet(root/"slope",extend_ticks=0,rates=(10,10.01))
    compare(root/"slope")
    print("hold slope PASS")


if __name__=="__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]).resolve())
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
