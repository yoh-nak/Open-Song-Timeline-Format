"""Measure /s/ energy and vowel entry separately. Compare full and resumed voices."""
import base64
import cmath
import json
import math
from pathlib import Path
import struct
import sys
import wave

from check_parallel_vowels import rms,samples
from continuous import PROFILES, render
from make_transfer import encode
from negotiate import exchange
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_mapping import _map_phones,_read_map
from ostf_sdk._singing_transport import _prepare
from parallel_vowels import capabilities
from reuse import render as receive

HERE=Path(__file__).resolve().parent


def fraction(x):
    # Hann-windowed 5 ms of friction, 200 Hz bins at 48 kHz.
    start=(len(x)-240)//2
    w=[v*(.5-.5*math.cos(math.tau*i/239)) for i,v in enumerate(x[start:start+240])]
    bins=[abs(sum(v*cmath.exp(-1j*math.tau*i*k/240) for i,v in enumerate(w)))**2
          for k in range(1,121)]
    return sum(bins[19:59])/sum(bins)


def db(x):
    return 20*math.log10(rms(x)/32768)


def probe(j):
    for n in (360,720,1500,2880):
        stats=[]
        for name in ("extended","compact"):
            for vowel in "aiu":
                for length in (2880,12000):
                    notes=[dict(j["notes"][0],startFrame=n,endFrame=n+length)]
                    phones=[dict(p,symbol=s,startFrame=a,endFrame=b)
                            for p,s,a,b in zip(j["phonemes"],"s"+vowel,(0,n),(n,n+length))]
                    row=[]
                    for mode in ("adaptive","sibilant"):
                        caps=capabilities(name,**{mode:True})
                        job=dict(j,protocol=caps["protocol"],operation="render",capabilities=caps,
                                 pcm=dict(j["pcm"],startFrame=0,frameCount=n+length),
                                 notes=notes,phonemes=phones,pitchCurves=[],unsupported=[])
                        raw=render(job,caps,PROFILES[name])["audio"]
                        x=samples(base64.b64decode(raw))
                        row.append((fraction(x[:n]),db(x[:n]),db(x[n:n+96]),db(x[n+960:n+1920])))
                    a,b=row
                    assert b[2]<a[2] and b[0]>a[0] and b[1]>-35 and abs(a[3]-b[3])<.2,(name,n,vowel,row)
                    stats.append(row)
        print(n,[[round(sum(r[i][k] for r in stats)/len(stats),3) for k in range(4)]
                 for i in (0,1)],flush=True)


def check(score_path,root):
    root.mkdir()
    source=score_path.read_bytes()
    jobs=list(_requests(source))
    lead,=[v for v in jobs if v["voice"]["id"]=="voice.lead"]
    probe(lead)
    audition(source,root,("adaptive","sibilant"))


def audition(source,root,modes):
    jobs=list(_requests(source))
    score=json.loads(source)
    edits=[]
    for index in (2,3):
        note=score["tracks"][0]["clips"][0]["notes"][index]
        note["pitch"]+=1
        edit,=[v for v in _requests(encode(score)) if v["voice"]["id"]=="voice.lead"]
        edits.append(edit)
        note["pitch"]-=1
    policy=json.loads((HERE/"compact.json").read_bytes())
    rows=policy["engines"].pop("formants-compact/1")
    policy["engines"]={f"formants-compact-parallel-{m}/1":rows for m in modes}
    (root/"map.json").write_bytes(encode(policy))
    rules=_read_map(encode(policy))
    phases={}
    original={}
    for tag,cast in [("A",("extended","compact")),("B",("compact","extended"))]:
        for mode in modes:
            voices=[]
            for j in jobs:
                key=j["voice"]["id"]
                singer=cast[0 if key=="voice.lead" else 1]
                cmd=[sys.executable,str(HERE/"parallel_vowels.py"),"--singer",singer,"--"+mode]
                caps=exchange(cmd,dict(protocol="offline-singing/0.2",operation="capabilities"))
                def prepare(request):
                    return _prepare(_map_phones(request,caps,rules)[0],caps,strict=True)
                job=prepare(j)
                _,reply,raw=receive(cmd,job,None,exchange)
                phases_now=[(p["frame"],struct.unpack_from("<d",base64.b64decode(p["state"]))[0])
                            for p in reply["checkpoints"]]
                assert phases.setdefault((key,singer),phases_now)==phases_now
                voices.append(samples(raw))
                if mode==modes[0]:
                    original[key,singer]=raw
                else:
                    assert (original[key,singer]==raw)==(key=="voice.lower")
                if mode in ("balanced","graded-s"):
                    last=0
                    for e in j["phonemes"]:
                        if e["symbol"]=="s":
                            a=2*(e["startFrame"]-j["pcm"]["startFrame"])
                            b=2*(e["endFrame"]-j["pcm"]["startFrame"])
                            assert raw[last:a+2]==original[key,singer][last:a+2]
                            print(tag,e["startFrame"],db(samples(original[key,singer][a:b])),db(samples(raw[a:b])),flush=True)
                            last=b-2
                    assert raw[last:]==original[key,singer][last:]
                if key=="voice.lead":
                    for edit,expected in zip(edits,(24000,26880)):
                        changed=prepare(edit)
                        _,part,updated=receive(cmd,changed,(job,raw,reply["checkpoints"]),exchange)
                        _,full,reference=receive(cmd,changed,None,exchange)
                        print(tag,mode,part["mode"],part.get("resumedAt"),flush=True)
                        assert part["mode"]=="partial" and updated==reference and updated!=raw
                        assert part["checkpoints"]==full["checkpoints"]
                        if mode not in ("balanced","graded-s"):
                            assert part["resumedAt"]==expected
            mix=[(a+b)//2 for a,b in zip(*voices,strict=True)]
            gain=2048/rms(mix)
            data=[round(x*gain) for x in mix]
            assert abs(rms(data)-2048)<.1 and max(map(abs,data))<32768
            with wave.open(str(root/f"{tag}-{mode}.wav"),"wb") as out:
                out.setparams((1,2,48000,0,"NONE","NONE"))
                out.writeframes(struct.pack(f"<{len(data)}h",*data))


if __name__=="__main__":
    check(Path(sys.argv[1]),Path(sys.argv[2]))
