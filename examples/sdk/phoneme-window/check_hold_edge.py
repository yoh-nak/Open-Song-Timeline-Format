"""Check continuity across one-frame edits of a pitch hold."""
from pathlib import Path
import math
import json
import struct
import sys
import wave
from tempfile import TemporaryDirectory
from check_vibrato_hold import job_for, capabilities, FLAGS, MS, START, synth, rms


def held(frames,vowel="i",midi=79):
    job=job_for("pause",vowel,midi)
    job["pitchCurves"][0]["points"][6]["frame"]=START+450*MS+frames
    return job


def db(signal):
    return [20*math.log10(rms(signal[START+t*MS:START+(t+10)*MS])) for t in range(250,751,5)]


def matrix(root):
    root.mkdir(exist_ok=True,parents=True)
    caps=capabilities(*FLAGS,"--score-vibrato-level")
    assert caps["engineId"].endswith("+score-vib/4")
    dry_caps=capabilities(*FLAGS)
    rows=[]
    for v,midi in (("i",79),("ɯ",79),("e",84)):
        readings={}
        for n in (719,720,721,960,1199,1200,1201):
            job=held(n,v,midi)
            x,states=synth(job,caps)
            readings[n]=db(x)
            pcm=dict(job["pcm"],startFrame=START,frameCount=1000*MS)
            assert synth(dict(job,pcm=pcm,resume=states[1],phonemes=job["phonemes"][1:]),caps)[0]==x[START:]
            if n>=1200:
                dry,_=synth(job,dry_caps)
                p=START+450*MS
                assert x[p:p+n]==dry[p:p+n]
            print(v,n,flush=True)
        for threshold in (720,1200):
            for d in (-1,1):
                delta=max(abs(a-b) for a,b in zip(readings[threshold],readings[threshold+d]))
                assert delta<.004
                rows.append(dict(vowel=v,threshold=threshold,offset=d,maxDb=delta))
                print(v,threshold,d,delta,flush=True)
    (root/"edges.json").write_bytes(json.dumps(rows,ensure_ascii=False,indent=2).encode())


def guards():
    import continuous
    for n in range(720,1201):
        job=held(n)
        points=job["pitchCurves"][0]["points"]
        def weights():
            return list(continuous._vibrato_windows(job["pitchCurves"][0],START,START+48000))
        windows=weights()
        expected=continuous._ease((1200-n)/480)
        crossing=[w for a,b,w in windows if a<450*MS and b>450*MS+n]
        assert all(abs(w-expected)<1e-12 for w in crossing)
        assert bool(crossing)==(n<1200)
        points.insert(6,dict(frame=START+450*MS+n//2,value=30))
        assert windows==weights()
    print("481 hold lengths with inserted knots passed",flush=True)


def compare(root):
    from check_pitch_reader import samples_at
    before,after=[samples_at(root,label+"/audio",0) for label in ("on","long")]
    assert samples_at(root,"on/audio",1)==samples_at(root,"long/audio",1)
    start=108000-12000
    delta=max(abs(a-b) for a,b in zip(db(before[start-START:]),db(after[start-START:])))
    assert delta<.05
    print("one tick max dB",delta,flush=True)
    for label,signal in (("23",before),("24",after)):
        gain=2200/rms(signal)
        with wave.open(str(root/(label+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack(f"<{len(signal)}h",*(round(v*gain) for v in signal)))


def check(root):
    from check_vibrato_hold import duet
    guards()
    matrix(root)
    duet(root/"tick",23,1)
    compare(root/"tick")


if __name__=="__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
