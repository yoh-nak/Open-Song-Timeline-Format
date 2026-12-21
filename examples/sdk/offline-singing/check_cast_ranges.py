"""Swap the two singers and check the exact interval affected by each IPA mapping."""
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
import wave
import zipfile

from check_stored_ranges import pcm
from check_stored_ticks import frame
from make_transfer import build


def compare(root):
    root.mkdir()
    src=root/"voices.ostfp"
    pin=build(src,mixed=True,fractional=True,ppq=960)
    (root/"pin.txt").write_text(pin,encoding="ascii")
    with zipfile.ZipFile(src) as z:
        score=json.loads(z.read("score.ostf"))
        originals={(v,s):pcm(z.read(f"assets/voice.{v}.{s}.wav"))
                   for v in ("lead","lower") for s in ("extended","compact")}
    cuts=[840,960,1440,2760,2880,3840,4560,4800,5760]
    pairs=list(zip(cuts,cuts[1:]))
    path=root/"ranges.json"
    path.write_text(json.dumps(dict(unit="tick",ppq=960,ranges=pairs)),encoding="ascii")
    origin=frame(cuts[0],score)
    for name,cast in [("A",("compact","extended")),("B",("extended","compact"))]:
        cmd=["node",Path(__file__).with_name("stored_ranges.mjs"),src,pin,*cast]
        denied=root/(name+"-denied")
        res=subprocess.run([*cmd,"exact",path,denied],capture_output=True)
        assert res.returncode and b"IPA approval required" in res.stderr and not denied.exists()
        for suffix,args in [("-stored",[]),("",["--require-fresh",sys.executable])]:
            subprocess.run([*cmd,"allow-approximation",path,root/(name+suffix),*args],check=True)
        mix=[]
        for i,(a,b) in enumerate(pairs):
            folder=root/name/str(i)
            saved=root/(name+"-stored")/str(i)
            report=json.loads((folder/"selection.json").read_bytes())
            other=json.loads((saved/"selection.json").read_bytes())
            assert report["route"]=="resynthesized" and other["route"]=="stored"
            assert report["stems"]==other["stems"] and len(report["stems"])==2
            start,end=frame(a,score),frame(b,score)
            fmt=f"<{end-start}h"
            channels=[]
            for v,s,stem in zip(("lead","lower"),cast,report["stems"]):
                assert stem["singer"]==s and stem["voiceId"]=="voice."+v
                gates=[("ja","ɯ","u",960,1920),("en","ɑ","a",1920,2760 if v=="lead" else 2880),
                       ("zh","y","i",3840,4560),("fr","ɛ","e",4800,5760)] if s=="compact" else []
                assert len(stem["approximations"])==len(gates)
                expected=[(lang,x,y,frame(max(a,l),score)-start,frame(min(b,r),score)-frame(max(a,l),score))
                          for lang,x,y,l,r in gates if a<r and l<b]
                actual=[(g["language"],g["source"],g["requested"],g["offsetFrames"],g["frameCount"])
                        for g in stem["selectionApproximations"]]
                assert actual==expected,(name,i,v,actual,expected)
                raw=pcm((folder/(v+".wav")).read_bytes())
                assert raw==originals[v,s][2*(start-origin):2*(end-origin)]
                channels.append(struct.unpack(fmt,raw))
            samples=[(x+y)//2 for x,y in zip(*channels)]
            assert pcm((folder/"mix.wav").read_bytes())==struct.pack(fmt,*samples)
            mix.extend(samples)
        rms=lambda data:math.sqrt(sum(x*x for x in data)/len(data))
        gain=2048/rms(mix)
        matched=[round(x*gain) for x in mix]
        assert len(matched)==148104 and max(map(abs,matched))<32768 and abs(rms(matched)-2048)<0.1
        with wave.open(str(root/(name+".wav")),"wb") as out:
            out.setparams((1,2,48000,0,"NONE","not compressed"))
            out.writeframes(struct.pack(f"<{len(matched)}h",*matched))
        print(name,len(matched),rms(matched),max(map(abs,matched)),flush=True)


if __name__=="__main__":
    compare(Path(sys.argv[1]))
