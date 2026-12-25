"""Short bilabial fricatives with unchanged vowel timing and restart state."""
from math import log10
from pathlib import Path
import base64, json, subprocess, struct, sys
from check_air_valley import HOST, events, preview, rms, samples, transcribe, render as host
from reuse import previous
from continuous import PROFILES, render


def sample(template, singer, ms, symbol, enabled):
    phone,vowel=template["phonemes"][:2]
    start=vowel["startFrame"]-ms*48
    end=vowel["startFrame"]+4800
    job=dict(template,notes=[dict(template["notes"][0],endFrame=end)],pitchCurves=[],
             phonemes=[dict(phone,startFrame=start),dict(vowel,endFrame=end,symbol=symbol)],
             pcm=dict(template["pcm"],startFrame=start,frameCount=end-start))
    caps=dict(job["capabilities"],briefLip=enabled)
    result=render(job,caps,PROFILES[singer])
    assert not result["diagnostics"]
    data=base64.b64decode(result["audio"])
    return struct.unpack(f"<{len(data)//2}h",data),result["checkpoints"]


def db(x):
    return 20*log10(max(1,rms(x)))


def probes(root,singer):
    template=json.loads((root/singer/"0.request.json").read_bytes())
    rows=[]
    demos=[[],[]]
    for ms in (6,8,10,14,15,20,24,25,29,30,40,60):
        for v in "aiɯeo":
            x,a=sample(template,singer,ms,v,False)
            y,b=sample(template,singer,ms,v,True)
            n=ms*12
            assert x[2*n:]==y[2*n:] and a==b and max(map(abs,y))<32767
            rise=db(y[:n])-db(x[:n])
            change=db(y[:4*n])-db(x[:4*n])
            if 8<ms<30:
                assert 0<rise<7 and 0<change<1.5
            else:
                assert x==y
            if ms in (15,20,25):
                for demo,pcm in zip(demos,(x,y)):
                    demo.extend(pcm)
                    demo.extend([0]*4800)
            rows.append(dict(singer=singer,ms=ms,vowel=v,firstQuarterDb=rise,gateDb=change))
    for label,demo in zip(("before","after"),demos):
        preview(root/(singer+"-"+label+".wav"),demo)
    return rows


def check(root):
    cmd=[sys.executable,"-B",str(HOST/"continuous.py")]
    bad=subprocess.run(cmd+["--brief-lip"],input=b"",capture_output=True)
    assert bad.returncode==2 and b"--brief-lip requires --bilabial" in bad.stderr
    routes={"voice.lower":cmd+["--singer","extended"]}
    score=json.loads((HOST/"mixed.ostf").read_bytes())
    lead=events(score)
    lead[0].update(symbol="ɸ",start=-40,duration=40)
    lead[3].update(symbol="ɸ",start=1900,duration=20)
    xs,issues=transcribe(score,[u["id"] for u in score["lyrics"]["units"]],"ipa","xsampa")
    assert not issues
    source=json.dumps(xs).encode()
    rows=[]
    opts="--glottal --bilabial --quick-voicing --air-level --settle-entry --air-handoff --air-onset-level --air-valley".split()
    for singer in ("extended","compact-wide"):
        before,after=root/(singer+"-base"),root/singer
        base=cmd+["--singer",singer]+opts
        trial=base+["--brief-lip"]
        host(source,before,base,routes)
        reports,_=host(source,after,trial,routes,reuse=before)
        assert [r["mode"] for r in reports]==["full","reused"]
        x,y=samples(before),samples(after)
        job=json.loads((after/"0.request.json").read_bytes())
        pos=0
        for i in (0,3):
            phone=job["phonemes"][i]
            left=phone["startFrame"]-job["pcm"]["startFrame"]
            assert phone["endFrame"]-phone["startFrame"]==1000
            assert x[pos:left]==y[pos:left] and x[left:left+500]!=y[left:left+500]
            pos=left+500
        assert x[pos:]==y[pos:]
        rows.extend(probes(root,singer))
        print(singer,"PASS",flush=True)
    (root/"levels.json").write_text(json.dumps(rows,indent=2),encoding="utf8")
    events(xs)[4]["symbol"]="a"
    edit=json.dumps(xs).encode()
    reports,_=host(edit,root/"partial",trial,routes,reuse=after)
    assert [r["mode"] for r in reports]==["partial","reused"]
    host(edit,root/"fresh",trial,routes)
    assert previous(root/"partial",0)==previous(root/"fresh",0)
    assert (root/"partial/mix.wav").read_bytes()==(root/"fresh/mix.wav").read_bytes()
    print("partial PASS",flush=True)


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
