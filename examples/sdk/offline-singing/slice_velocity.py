"""Send one absolute half-open range of a trusted paired-velocity/1 transfer."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import wave


def digest(data):
    return hashlib.sha256(data).hexdigest()


def cut(folder,pin,start,end,mode,dest):
    parent=(folder/"plan.json").read_bytes()
    if digest(parent)!=pin:
        raise ValueError("stale parent")
    plan=json.loads(parent)
    layout=plan["pcm"]
    if (plan["format"]!="paired-velocity/1" or
            layout!=dict(startFrame=28800,frameCount=162480,rateHz=48000,channels=1,format="s16le")):
        raise ValueError("unsupported parent")
    if type(start)!=int or type(end)!=int or not 28800<=start<end<=191280:
        raise ValueError("invalid absolute frame range")

    def asset(name):
        data=(folder/name).read_bytes()
        if digest(data)!=plan["sha256"][name]:
            raise ValueError("stale "+name)
        return data

    def extract(data):
        if len(data)!=2*layout["frameCount"]:
            raise ValueError("wrong PCM length")
        return data[2*(start-28800):2*(end-28800)]

    with wave.open(io.BytesIO(asset("stored.wav")),"rb") as wav:
        if wav.getparams()[:4]!=(1,2,48000,162480):
            raise ValueError("wrong monitor layout")
        full=wav.readframes(wav.getnframes())
    if digest(full)!=plan["monitorSha256"]:
        raise ValueError("stale monitor")
    samples=extract(full)
    files={"parent.json":parent}
    if mode=="stored":
        stream=io.BytesIO()
        with wave.open(stream,"wb") as wav:
            wav.setparams((1,2,48000,0,"NONE","NONE"))
            wav.writeframes(samples)
        files["stored.wav"]=stream.getvalue()
    elif mode=="replay":
        files["edited.ostf"]=asset("edited.ostf")
        for name in ("base.pcm","lead.pcm"):
            files[name]=extract(asset(name))
    else:
        raise ValueError("unsupported mode")
    manifest=dict(format="paired-velocity-range/1",mode=mode,
                  pcm=dict(layout,startFrame=start,frameCount=end-start),
                  sha256={name:digest(data) for name,data in files.items()},
                  monitorSha256=digest(samples))
    encoded=(json.dumps(manifest,indent=2)+"\n").encode()
    dest.mkdir()
    for name,data in files.items():
        (dest/name).write_bytes(data)
    (dest/"plan.json").write_bytes(encoded)
    return digest(encoded)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("pin")
    parser.add_argument("start",type=int)
    parser.add_argument("end",type=int)
    parser.add_argument("mode",choices=["stored","replay"])
    parser.add_argument("dest",type=Path)
    print(cut(**vars(parser.parse_args())))
