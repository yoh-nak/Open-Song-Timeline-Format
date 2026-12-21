"""Cross-check tick selections against rational time and original packaged WAVs."""
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys
import struct
import zipfile

from check_stored_ranges import pcm
from make_transfer import build


def frame(tick,score):
    total=Fraction()
    tempos=score["timeline"]["tempoChanges"]
    for i,t in enumerate(tempos):
        end=min(tick,tempos[i+1]["at"]) if i+1<len(tempos) else tick
        if end>t["at"]:
            total+=Fraction((end-t["at"])*48000*60,score["ppq"])/Fraction(str(t["bpm"]))
    return round(total)


def check(folder,ppq):
    folder.mkdir()
    src=folder/"voices.ostfp"
    pin=build(src,mixed=True,fractional=True,ppq=ppq)
    (folder/"pin.txt").write_text(pin,encoding="ascii")
    with zipfile.ZipFile(src) as z:
        score=json.loads(z.read("score.ostf"))
        original=[pcm(z.read(f"assets/voice.{name}.extended.wav")) for name in ("lead","lower")]
    scale=ppq//960
    cuts=[x*scale for x in (840,960,1111,1440,1920,2760,2832,2880,3840,4560,4800,5760)]
    frames=[frame(t,score) for t in cuts]
    assert frames[0]==19688 and frames[-1]==167792
    pairs=list(zip(cuts,cuts[1:]))
    data=dict(unit="tick",ppq=ppq,ranges=pairs)
    def run(name,selection,fail=False):
        path=folder/(name+".json")
        path.write_text(json.dumps(selection),encoding="utf8")
        dest=folder/name
        result=subprocess.run(["node",Path(__file__).with_name("stored_ranges.mjs"),src,pin,
                               "extended","extended","exact",path,dest],capture_output=True)
        if fail:
            assert result.returncode and not dest.exists(),name
        else:
            assert result.returncode==0,result.stderr
        return dest
    dest=run("ticks",data)
    joined=[bytearray(),bytearray()]
    for i,(a,b) in enumerate(pairs):
        part=dest/str(i)
        info=json.loads((part/"selection.json").read_bytes())
        assert info["ticks"]==dict(ppq=ppq,start=a,end=b) and info["tailFrames"]==0
        assert info["pcm"]["startFrame"]==frames[i]
        assert info["pcm"]["frameCount"]==frames[i+1]-frames[i]
        channels=[]
        for k,voice in enumerate(("lead","lower")):
            raw=pcm((part/(voice+".wav")).read_bytes())
            assert raw==original[k][2*(frames[i]-frames[0]):2*(frames[i+1]-frames[0])]
            joined[k].extend(raw)
            channels.append(raw)
        fmt=f"<{frames[i+1]-frames[i]}h"
        expected=struct.pack(fmt,*[(a+b)//2 for a,b in zip(*(struct.unpack(fmt,c) for c in channels))])
        assert pcm((part/"mix.wav").read_bytes())==expected
        if i==0:
            assert any(joined[0]) and not any(joined[1])
        if a==4560*scale:
            assert not any(channels[0]) and not any(channels[1])
    for k in range(2):
        assert joined[k]==original[k][:-960]  # 480 tail frames are outside the score.
    for name,invalid in (("ppq",dict(data,ppq=ppq-1)),("unit",dict(data,unit="beat")),
                         ("extra",dict(data,offset=1)),("empty",dict(data,ranges=[])),
                         ("fraction",dict(data,ranges=[[cuts[0]+.5,cuts[1]]])),
                         ("early",dict(data,ranges=[[cuts[0]-1,cuts[1]]])),
                         ("tail",dict(data,ranges=[pairs[0],[cuts[-1],cuts[-1]+1]]))):
        run(name,invalid,True)
    if scale==1000:
        assert frame(cuts[0]+1,score)==frames[0]
        run("collapsed",dict(data,ranges=[[cuts[0],cuts[0]+1]]),True)
    print(ppq,frames,flush=True)


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for ppq in (960,960000):
        check(root/str(ppq),ppq)
