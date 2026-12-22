"""Compare the Node playback-only receiver with the original ZIP members."""
import hashlib
import io
import json
from pathlib import Path
import struct
import subprocess
import sys
import wave
import zipfile


def digest(data):
    return hashlib.sha256(data).hexdigest()


def pcm(data):
    with wave.open(io.BytesIO(data),"rb") as stream:
        assert stream.getparams()[:3]==(1,2,48000)
        return stream.readframes(stream.getnframes())


def check(src,pin,root):
    root.mkdir()
    script=Path(__file__).with_name("stored_ranges.mjs")
    with zipfile.ZipFile(src) as z:
        members={n:z.read(n) for n in z.namelist()}
    ranges=[[204000,220000],[21000,24000],[23999,24001],[59999,60001],
            [192000,204000],[251760,252480],[252000,252480],[21000,24000]]
    def run(name,cast,policy,items=ranges,archive=src,key=pin,fail=False):
        path=root/(name+".json")
        path.write_text(json.dumps(items),encoding="utf8")
        dest=root/name
        result=subprocess.run(["node",script,archive,key,*cast,policy,path,dest],
                              stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        if fail:
            assert result.returncode and not dest.exists(),name
            return
        assert not result.returncode,result.stderr
        for i,(start,end) in enumerate(items):
            folder=dest/str(i)
            info=json.loads((folder/"selection.json").read_bytes())
            assert info["route"]=="stored" and info["packageSha256"]==pin
            assert info["sourceSha256"]==digest(members["score.ostf"])
            assert info["policy"]==policy and info["pcm"]==dict(startFrame=start,frameCount=end-start,
                rateHz=48000,channels=1,format="s16le")
            assert info["tailFrames"]==max(0,end-max(start,252000))
            channels=[]
            for voice,singer,stem in zip(("lead","lower"),cast,info["stems"],strict=True):
                source=pcm(members[f"assets/voice.{voice}.{singer}.wav"])
                raw=pcm((folder/(voice+".wav")).read_bytes())
                assert raw==source[2*(start-21000):2*(end-21000)]
                assert stem["voiceId"]=="voice."+voice and stem["singer"]==singer
                assert digest(raw)==stem["pcmSha256"]
                assert bool(stem["approximations"])==(singer=="compact")
                channels.append(raw)
            if start==21000:
                assert any(channels[0]) and not any(channels[1])
            if start==192000:
                assert not any(channels[0]) and not any(channels[1])
            fmt=f"<{end-start}h"
            expected=struct.pack(fmt,*[(a+b)//2 for a,b in zip(*(struct.unpack(fmt,x) for x in channels))])
            assert pcm((folder/"mix.wav").read_bytes())==expected
            assert digest(expected)==info["mix"]["pcmSha256"]
    exact=["extended","extended"]
    mixed=["extended","compact"]
    run("exact",exact,"exact")
    run("mixed",mixed,"allow-approximation")
    run("policy",mixed,"exact",fail=True)
    run("missing",["unknown","extended"],"exact",fail=True)
    run("pin",exact,"exact",key="0"*64,fail=True)
    for i,pair in enumerate(([20999,21001],[252000,252481],[22000,22000],[22000,22000.5])):
        run(f"bounds{i}",exact,"exact",items=[ranges[0],pair],fail=True)
    changed=root/"changed.ostfp"
    with zipfile.ZipFile(changed,"x") as z:
        for name,data in members.items():
            if name=="assets/voice.lower.extended.wav":
                data=data[:-1]+bytes([data[-1]^1])
            z.writestr(name,data)
    run("changed",exact,"exact",archive=changed,key=digest(changed.read_bytes()),fail=True)
    print("16 selections, 32 stems, 16 mixes and 8 rejections verified")


if __name__=="__main__":
    check(Path(sys.argv[1]),sys.argv[2],Path(sys.argv[3]))
