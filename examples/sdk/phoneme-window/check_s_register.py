"""Offline s-vowel levels across registers, with independent waveform measurements."""
from pathlib import Path
import json
import math
import struct
import sys
from tempfile import TemporaryDirectory
import wave

from check_short_s_air import VOWELS, capabilities, pair, synth, rms

FLAGS = ("--s-air-overlap","--short-s-air")
NOTES = (48,55,60,65,69,74,79,84)
START = 960
MS = 48


def level(x,a,b):
    return 20*math.log10(rms(x[START+a*MS:START+b*MS])/rms(x[START+50*MS:START+80*MS]))


def pitch_error(x,midi):
    """Local autocorrelation near the known period, not an octave detector."""
    period=48000/(440*2**((midi-69)/12))
    def corr(lag):
        a=START+24*MS-720-lag//2
        l=x[a:a+1440]
        r=x[a+lag:a+lag+1440]
        return sum(u*v for u,v in zip(l,r))/math.sqrt(sum(u*u for u in l)*sum(v*v for v in r))
    first,last=math.floor(.91*period),math.ceil(1.09*period)
    scores={i:corr(i) for i in range(first,last+1)}
    k=max(scores,key=scores.get)
    assert first<k<last
    a,b,c=(scores[i] for i in (k-1,k,k+1))
    return 1200*math.log2(period/(k+.5*(a-c)/(a-2*b+c)))


def measure(root):
    root.mkdir(parents=True,exist_ok=True)
    old=capabilities(*FLAGS)
    new=capabilities(*FLAGS,"--s-vowel-level")
    assert old["singerBinding"]==new["singerBinding"] and old["engineId"]!=new["engineId"]
    data=[]
    for midi in NOTES:
        for v in VOWELS:
            job=pair(v,400,144*MS,midi=midi)
            x,states=synth(job,old)
            y,updated=synth(job,new)
            assert states==updated
            assert x[:START+3*MS]==y[:START+3*MS] and x[START+44*MS:]==y[START+44*MS:]
            assert max(map(abs,y))<32767
            a,b=level(x,4,24),level(y,4,24)
            assert abs(b)<=abs(a)+.001
            row=dict(midi=midi,vowel=v,before=a,after=b,changed=x!=y,
                     first10=[level(z,4,14) for z in (x,y)],sibilant=level(x,-6,-2))
            row["pitchError"]=[pitch_error(z,midi) for z in (x,y)]
            data.append(row)
            if x!=y:
                pcm=dict(job["pcm"],startFrame=START,frameCount=144*MS)
                resumed,_=synth(dict(job,pcm=pcm,resume=updated[1],phonemes=job["phonemes"][1:]),new)
                assert resumed==y[START:]
        print(midi,sum(r["changed"] for r in data if r["midi"]==midi),flush=True)
    (root/"levels.json").write_bytes(json.dumps(data,ensure_ascii=False,indent=2).encode())
    for k in ("before","after"):
        print(k,min(r[k] for r in data),max(r[k] for r in data))
    changed=sum(r["changed"] for r in data)
    assert len(data)==72 and changed==31
    assert min(r["after"] for r in data)>-1.91 and max(r["after"] for r in data)<1.25
    assert max(abs(r["pitchError"][0]-r["pitchError"][1]) for r in data)<.1
    print("changes",changed,flush=True)
    print("max pitch error",[max(abs(r["pitchError"][i]) for r in data) for i in (0,1)])
    print("max pitch change",max(abs(r["pitchError"][0]-r["pitchError"][1]) for r in data),flush=True)


def duet(root):
    from check_formant_bank import fixture,render,selection
    from check_pitch_reader import receive
    score=json.loads(fixture()[0])
    clip=score["tracks"][0]["clips"][0]
    clip["notes"][0]["pitch"]=65
    clip["notes"][2]["pitch"]=74
    clip["vocalPerformances"][0]["pitchCurves"]=[]
    source=json.dumps(score,ensure_ascii=False).encode()
    (root/"duet.ostf").open("xb").write(source)
    opts=selection()
    opts["default"].extend(FLAGS)
    for label in ("before","after"):
        if label=="after":
            opts["default"].append("--s-vowel-level")
        reports,audit=render(source,root/label,**opts,start_frame=12000,pitch_plan=True,
                             reuse=root/"before" if label=="after" else None)
        modes=[r["mode"] for r in reports]
        print(label,modes,flush=True)
        assert modes==(["full","full"] if label=="before" else ["full","reused"])
        packet=dict(bindings=opts["singer_bindings"],startFrame=12000,moves=[],pitchEdit=None,
                    audit=audit,report=dict(voices=reports))
        targets=receive(root,packet)
        if label=="before":
            original=targets
        else:
            assert targets==original


def compare(root):
    from check_pitch_reader import samples_at
    x,y=[samples_at(root,l,0) for l in ("before","after")]
    assert samples_at(root,"before",1)==samples_at(root,"after",1)
    assert x!=y and x[:12000+3*MS]==y[:12000+3*MS] and x[12000+44*MS:]==y[12000+44*MS:]
    for c in (12000,96000):
        print(c+12000,[level(z[c-START:],4,24) for z in (x,y)])
    for name,signal in (("before",x),("after",y)):
        gain=2200/rms(signal)
        with wave.open(str(root/(name+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack("<240480h",*(round(v*gain) for v in signal)))


def guards():
    old=capabilities(*FLAGS)
    new=capabilities(*FLAGS,"--s-vowel-level")
    for case in ("short","curve","gap","unit","no-s"):
        job=pair("i",600,(80 if case=="short" else 144)*MS,gap=int(case=="gap"),midi=74)
        if case=="curve":
            job["pitchCurves"]=[dict(id="c",targetNoteId="n",unit="cents",interpolation="linear",
                                      points=[dict(at=0,frame=960,value=0),dict(at=100,frame=5960,value=50)])]
        if case=="unit":
            job["units"].append(dict(id="other",phraseId="p"))
            job["phonemes"][0]["unit_id"]="other"
        if case=="no-s":
            job["phonemes"]=job["phonemes"][1:]
        assert synth(job,old)==synth(job,new),case


def check(root):
    guards()
    measure(root)
    duet(root)
    compare(root)


if __name__=="__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
