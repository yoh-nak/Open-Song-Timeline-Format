"""Describe reusable 5 ms monitor blocks for a new velocity-only mix."""
import argparse
import json
from pathlib import Path

from slice_velocity import digest


def parent(folder,pin):
    data=(folder/"plan.json").read_bytes()
    if digest(data)!=pin:
        raise ValueError("wrong parent pin")
    plan=json.loads(data)
    if (plan["format"]!="paired-velocity/1" or
            plan["pcm"]!=dict(startFrame=28800,frameCount=162480,rateHz=48000,channels=1,format="s16le")):
        raise ValueError("unsupported parent")
    return plan


def refresh(before,old_pin,after,new_pin,dest):
    old=parent(before,old_pin)
    new=parent(after,new_pin)
    if any(old["sha256"][k]!=new["sha256"][k] for k in ("lead.pcm","base.pcm")):
        raise ValueError("different underlying audio")
    wav=(after/"stored.wav").read_bytes()
    pcm=wav[44:]
    if (len(pcm)!=324960 or digest(wav)!=new["sha256"]["stored.wav"] or
            digest(pcm)!=new["monitorSha256"]):
        raise ValueError("wrong target monitor")
    index=dict(format="paired-velocity-blocks/1",previous=old_pin,target=new_pin,
               blockFrames=240,monitorSha256=new["monitorSha256"],
               blocks=[digest(pcm[i:i+480]) for i in range(0,len(pcm),480)])
    data=(json.dumps(index,indent=2)+"\n").encode()
    with dest.open("xb") as stream:
        stream.write(data)
    return digest(data)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before",type=Path)
    parser.add_argument("old_pin")
    parser.add_argument("after",type=Path)
    parser.add_argument("new_pin")
    parser.add_argument("dest",type=Path)
    print(refresh(**vars(parser.parse_args())))
