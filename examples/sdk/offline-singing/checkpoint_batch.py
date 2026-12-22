"""Verify DAW selections, optionally sharing already required render contexts."""
import argparse
import json
from pathlib import Path

from checkpoint_excerpt import plan, save, _context_audio
from negotiate import _wire, exchange
from reuse import previous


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


def contexts(job,states,unions,share):
    # Keep only a single pending request. Each replacement must itself be
    # required by a selection. Never extend a render across an unrequested gap.
    pending=None
    indices=[]
    for start,stop,selected in unions:
        request=plan(job,states,start,stop)
        pcm=request["pcm"]
        begin=pcm["startFrame"]
        end=begin+pcm["frameCount"]
        if pending is not None:
            if share and first<=begin and end<=last:
                indices.extend(selected)
                continue
            if share and begin<=first and last<=end:
                indices.extend(selected)
            else:
                yield pending,indices
                indices=list(selected)
        else:
            indices=list(selected)
        pending,first,last=request,begin,end
    if pending is not None:
        yield pending,indices


def batch(folder,index,ranges,command,*,share_context=False,empty_exit_code=None):
    if type(index) is not int or index<0:
        raise ValueError("expected a nonnegative stem index")
    job,saved,states=previous(folder,index)
    shape=job["pcm"]
    unions=groups(ranges,shape)
    caps=exchange(command,dict(protocol=job["protocol"],operation="capabilities"))
    if _wire(caps)!=_wire(job["capabilities"]):
        raise ValueError("engine capabilities changed")
    result=[None]*len(ranges)
    for request,indices in contexts(job,states,unions,share_context):
        audio,info=_context_audio(command,request,job,saved,states,empty_exit_code,exchange)
        for i in indices:
            a,b=ranges[i]
            offset=2*(a-request["pcm"]["startFrame"])
            pos=2*(a-shape["startFrame"])
            size=2*(b-a)
            clip=audio[offset:offset+size]
            if len(clip)!=size or clip!=saved[pos:pos+size]:
                raise ValueError("batch differs from the verified stem")
            report=dict(requestId=job["requestId"],**info,
                        contextPcm=request["pcm"],pcm=dict(shape,startFrame=a,frameCount=b-a),
                        voiceId=job["voice"]["id"])
            result[i]=(clip,report)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--share-context",action="store_true",
                        help="reuse a containing render within one stem and batch")
    parser.add_argument("--empty-exit-code",type=int,choices=range(1,126),metavar="N",
                        help="trusted adapter refusal code for empty leading contexts only")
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
    clips=batch(args.folder,args.index,ranges,args.engine,share_context=args.share_context,
                empty_exit_code=args.empty_exit_code)
    args.dest.mkdir(parents=True)
    for i,(clip,report) in enumerate(clips):
        save(args.dest/str(i),clip,report)
