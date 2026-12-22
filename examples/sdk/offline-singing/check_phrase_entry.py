"""Check dry and aspirated attacks, including restart on the first voiced frame."""
import base64
import json
from pathlib import Path
import struct
import sys
import wave

from check_parallel_vowels import rms,samples
from check_pitch_dependency import read
from check_sibilant_vowels import db
from continuous import PROFILES
from make_transfer import encode
from negotiate import run
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_transport import _prepare
from parallel_vowels import capabilities,render_balanced

HERE=Path(__file__).resolve().parent


def probes(source):
    j,=[v for v in _requests(source) if v["voice"]["id"]=="voice.lead"]
    for singer in ("compact","extended"):
        for pickup in (False,True):
            changes=[]
            for midi in (48,59,69,76):
                for vowel in "aiu":
                    for length in (2880,12000):
                        edge=1920
                        notes=[dict(j["notes"][0],midi=midi,startFrame=edge,endFrame=edge+length)]
                        phones=[dict(p,symbol=s,startFrame=a,endFrame=b)
                                for p,s,a,b in zip(j["phonemes"],"s"+vowel,(0,edge),(edge,edge+length))]
                        if not pickup:
                            phones=phones[1:]
                        outputs=[]
                        for mode in ("rest_release","phrase_entry"):
                            caps=capabilities(singer,**{mode:True})
                            job=dict(j,protocol=caps["protocol"],operation="render",capabilities=caps,
                                     pcm=dict(j["pcm"],startFrame=0,frameCount=edge+length),
                                     notes=notes,phonemes=phones,pitchCurves=[],unsupported=[])
                            result=render_balanced(job,caps,PROFILES[singer])
                            x=samples(base64.b64decode(result["audio"]))
                            outputs.append((x,result["checkpoints"]))
                        (a,old),(b,new)=outputs
                        assert old==new and a[:edge]==b[:edge] and a[edge+768:]==b[edge+768:]
                        assert (a==b)==pickup and max(map(abs,b[edge:edge+768]))<32767
                        changes.append(db(b[edge:edge+192])-db(a[edge:edge+192]))
            print(singer,pickup,len(changes),min(changes),max(changes),flush=True)
            assert max(changes)<=0


def check(path,root):
    root.mkdir()
    source=path.read_bytes()
    probes(source)
    audition(path,root,"rest-release","phrase-entry")


def audition(path,root,baseline,mode):
    source=path.read_bytes()
    policy=json.loads((HERE/"compact.json").read_bytes())
    rows=policy["engines"].pop("formants-compact/1")
    policy["engines"]={f"formants-compact-parallel-{mode}/1":rows
                       for mode in (baseline,mode)}
    mapping=encode(policy)
    (root/"map.json").write_bytes(mapping)
    for singer in ("compact","extended"):
        folder=root/singer
        def host(label,mode,score,prior=None):
            cmd=[sys.executable,str(HERE/"parallel_vowels.py"),"--singer",singer,"--"+mode]
            dest=folder/label
            reports=run(score,dest,cmd,strict=True,mix=True,reuse=prior,ipa_map=mapping)
            return {r["voiceId"]:(r,read(dest/f"{i}.wav"),json.loads((dest/f"{i}.request.json").read_bytes()))
                    for i,r in enumerate(reports)}
        dry=host("dry",baseline,source)
        wet=host("wet",mode,source)
        report,x,job=wet["voice.lead"]
        edge=41760-job["pcm"]["startFrame"]
        y=dry["voice.lead"][1]
        assert x[:edge]==y[:edge] and x[edge+768:]==y[edge+768:] and x!=y
        assert not any(x[edge-1200:edge])
        print(singer,[[round(db(s[edge+k:edge+k+96]),2) for k in (0,96,192,288,768)]
                      for s in (y,x)],flush=True)
        point=report["checkpoints"][-1]
        assert point["frame"]==41760
        shape=dict(job["pcm"],startFrame=41760,frameCount=job["pcm"]["frameCount"]-edge)
        caps=job["capabilities"]
        context=_prepare(dict(job,pcm=shape,resume=point,phonemes=job["phonemes"][-1:]),caps)
        resumed=render_balanced(context,caps,PROFILES[singer])
        assert samples(base64.b64decode(resumed["audio"]))==x[edge:]
        edited=host("edited",mode,(path.parent/"after.ostf").read_bytes(),folder/"wet")
        full=host("full",mode,(path.parent/"after.ostf").read_bytes())
        assert edited["voice.lead"][0]["mode"]=="partial" and edited["voice.lower"][0]["mode"]=="reused"
        for key,(r,data,_) in edited.items():
            assert data==full[key][1] and r["checkpoints"]==full[key][0]["checkpoints"]
        assert edited["voice.lead"][1][edge:]==x[edge:]
        for label in ("dry","wet"):
            mix=read(folder/label/"mix.wav")
            gain=2048/rms(mix)
            data=[round(v*gain) for v in mix]
            assert max(map(abs,data))<32768 and abs(rms(data)-2048)<.1
            with wave.open(str(folder/(label+".wav")),"wb") as out:
                out.setparams((1,2,48000,0,"NONE","NONE"))
                out.writeframes(struct.pack(f"<{len(data)}h",*data))


if __name__=="__main__":
    check(Path(sys.argv[1]),Path(sys.argv[2]))
