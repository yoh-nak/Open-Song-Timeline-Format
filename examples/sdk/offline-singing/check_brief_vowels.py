"""Probe two contiguous vowel events at constant pitch and varying gate lengths."""
import base64
import json
from pathlib import Path
import sys
import zipfile

from check_parallel_vowels import rms,samples
from parallel_vowels import capabilities
from continuous import PROFILES,render
from math import log10


def levels(x,end):
    return [round(20*log10(rms(x[k:k+576])/32768),3) for k in range(end-2880,end+576,576)]


def probe(job,brief):
    for name in ("extended","compact"):
        caps=capabilities(name,brief)
        for ms in (60,72,84,95,96,160):
            for pair in ("ai","ia","ei","ie","ou","uo","ae","io"):
                n=ms*48
                notes=[dict(v,midi=59,startFrame=i*n,endFrame=(i+1)*n) for i,v in enumerate(job["notes"][:2])]
                phones=[dict(p,symbol=pair[i],startFrame=i*n,endFrame=(i+1)*n) for i,p in enumerate(job["phonemes"][:2])]
                j=dict(job,protocol=caps["protocol"],operation="render",capabilities=caps,unsupported=[],
                       pcm=dict(job["pcm"],startFrame=0,frameCount=2*n),notes=notes,phonemes=phones,pitchCurves=[])
                raw=base64.b64decode(render(j,caps,PROFILES[name])["audio"])
                yield (name,ms,pair), (levels(samples(raw),n),raw)

def reversal(x):
    # Exclude the attack. Count only motion opposite to the net level change.
    x=x[1:]
    return (sum(abs(a-b) for a,b in zip(x,x[1:]))-abs(x[0]-x[-1]))/2


def check(root):
    from ostf_sdk._offline_singing import _requests
    from ostf_sdk._singing_mapping import _map_phones,_read_map
    from ostf_sdk._singing_transport import _prepare
    from make_transfer import _fixture_ppq,encode
    from negotiate import exchange
    from reuse import render as receive
    import wave,struct

    here=Path(__file__).resolve().parent
    root.mkdir()
    score=json.loads((here/"mixed.ostf").read_bytes())
    _fixture_ppq(score,120)
    score["ppq"]=960
    score["timeline"]["tempoChanges"]=[dict(at=0,bpm=100),dict(at=360,bpm=125)]
    source=encode(score)
    (root/"short.ostf").write_bytes(source)
    jobs=_requests(source)
    job,=[j for j in jobs if j["voice"]["id"]=="voice.lower"]
    baseline=dict(probe(job,False))
    graded=dict(probe(job,True))
    assert len(graded)==len(baseline)==96
    for ms in (60,72,84,95,96,160):
        keys=[k for k in baseline if k[1]==ms]
        a,b=[[reversal(rows[k][0]) for k in keys] for rows in (baseline,graded)]
        print(ms,round(sum(a)/16,3),round(sum(b)/16,3),round(max(b),3),flush=True)
        if ms>=96:
            assert all(baseline[k][1]==graded[k][1] for k in keys)
        else:
            assert sum(b)<sum(a) and max(b)<max(a)
    score["tracks"][1]["clips"][0]["notes"][2]["pitch"]+=1
    edited=_requests(encode(score))
    policy=json.loads((here/"compact.json").read_bytes())
    rows=policy["engines"].pop("formants-compact/1")
    policy["engines"]={f"formants-compact-parallel{suffix}/1":rows for suffix in ("","-brief")}
    (root/"map.json").write_bytes(encode(policy))
    rules=_read_map(encode(policy))
    for label,flags in (("original",[]),("brief",["--brief"])):
        voices=[]
        for j in jobs:
            key=j["voice"]["id"]
            singer="compact" if key=="voice.lower" else "extended"
            cmd=[sys.executable,str(here/"parallel_vowels.py"),"--singer",singer,*flags]
            caps=exchange(cmd,dict(protocol="offline-singing/0.2",operation="capabilities"))
            def prepare(request):
                return _prepare(_map_phones(request,caps,rules)[0],caps,strict=True)
            prepared=prepare(j)
            _,reply,raw=receive(cmd,prepared,None,exchange)
            voices.append(samples(raw))
            if key=="voice.lower":
                changed=prepare(next(v for v in edited if v["voice"]["id"]==key))
                _,part,updated=receive(cmd,changed,(prepared,raw,reply["checkpoints"]),exchange)
                _,full,reference=receive(cmd,changed,None,exchange)
                print(label,part["mode"],part.get("resumedAt"),len(raw)//2,flush=True)
                assert part["mode"]=="partial" and updated==reference and raw!=updated
                assert part["checkpoints"]==full["checkpoints"]
        mix=[(a+b)//2 for a,b in zip(*voices,strict=True)]
        gain=2048/rms(mix)
        output=[round(x*gain) for x in mix]
        assert abs(rms(output)-2048)<.1 and max(map(abs,output))<32768
        with wave.open(str(root/(label+".wav")),"wb") as out:
            out.setparams((1,2,48000,0,"NONE","NONE"))
            out.writeframes(struct.pack(f"<{len(output)}h",*output))
    assert (root/"original.wav").read_bytes()!=(root/"brief.wav").read_bytes()


if __name__=="__main__":
    check(Path(sys.argv[1]))
