"""Verify adjacent or overlapping DAW selections with one render per union."""
import argparse
import json
from pathlib import Path

from checkpoint_excerpt import plan, save
from negotiate import _wire, exchange
from reuse import previous, render


def groups(ranges,shape):
    origin=shape["startFrame"]
    end=origin+shape["frameCount"]
    if not isinstance(ranges,list) or not ranges:
        raise ValueError("expected a nonempty list of frame pairs")
    ordered=[]
    for i,pair in enumerate(ranges):
        if (not isinstance(pair,(list,tuple)) or len(pair)!=2
                or any(type(x) is not int for x in pair)
                or not origin<=pair[0]<pair[1]<=end):
            raise ValueError(f"invalid body interval at index {i}")
        ordered.append((*pair,i))
    merged=[]
    for a,b,i in sorted(ordered):
        if merged and a<=merged[-1][1]:
            merged[-1][1]=max(b,merged[-1][1])
            merged[-1][2].append(i)
        else:
            merged.append([a,b,[i]])
    return merged


def batch(folder,index,ranges,command):
    if type(index) is not int or index<0:
        raise ValueError("expected a nonnegative stem index")
    job,saved,states=previous(folder,index)
    shape=job["pcm"]
    unions=groups(ranges,shape)
    caps=exchange(command,dict(protocol=job["protocol"],operation="capabilities"))
    if _wire(caps)!=_wire(job["capabilities"]):
        raise ValueError("engine capabilities changed")
    result=[None]*len(ranges)
    for start,stop,indices in unions:
        # Plan from the earliest checkpoint, retaining the full lookahead of
        # the last selection. Never return the extra context as selected PCM.
        request=plan(job,states,start,stop)
        _,reply,audio=render(command,request,None,exchange)
        offset=2*(start-request["pcm"]["startFrame"])
        pos=2*(start-shape["startFrame"])
        size=2*(stop-start)
        block=audio[offset:offset+size]
        if len(block)!=size or block!=saved[pos:pos+size]:
            raise ValueError("batch differs from the verified stem")
        for i in indices:
            a,b=ranges[i]
            report=dict(requestId=job["requestId"],contextRequestId=reply["requestId"],
                        contextPcm=request["pcm"],pcm=dict(shape,startFrame=a,frameCount=b-a),
                        voiceId=job["voice"]["id"],diagnostics=reply["diagnostics"])
            result[i]=(block[2*(a-start):2*(b-start)],report)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("index",type=int)
    parser.add_argument("ranges",type=Path)
    parser.add_argument("dest",type=Path)
    parser.add_argument("engine",nargs=argparse.REMAINDER)
    args=parser.parse_args()
    if not args.engine:
        parser.error("supply the trusted engine command after the destination")
    if args.dest.exists():
        parser.error("destination already exists")
    ranges=json.loads(args.ranges.read_bytes())
    clips=batch(args.folder,args.index,ranges,args.engine)
    args.dest.mkdir(parents=True)
    for i,(clip,report) in enumerate(clips):
        save(args.dest/str(i),clip,report)
