"""Remix verified reference stems for a velocity edit without an engine process."""
import argparse
import hashlib
import json
from pathlib import Path
import struct

from connected_si import encode
from negotiate import _pcm_difference,_plan_voice,_project_score,_read_map
from reuse import _wire,previous_by_voice,receipt,render
from support_si import mix,rms,save


def no_engine(*args):
    raise ValueError("edit requires engine rendering")


def project(source,takes):
    requests,expansions=_project_score(source,(),None,True)
    rules=_read_map(Path(__file__).with_name("compact.json").read_bytes())
    jobs={}
    for request in requests:
        key=request["voice"]["id"]
        caps=takes[key][0]["capabilities"]
        job,_=_plan_voice(request,caps,{},rules,expansions,True,False)
        if key in jobs or job["unsupported"]:
            raise ValueError("duplicate voice or unsupported pronunciation")
        jobs[key]=job
    if jobs.keys()!=takes.keys():
        raise ValueError("incomplete stem set")
    return jobs


def update(folder,track_id,clip_id,note_id,velocity,dest):
    if type(velocity) is not int or not 1<=velocity<=127:
        raise ValueError("velocity must be 1..127")
    original=(folder/"paired.ostf").read_bytes()
    score=json.loads(original)
    if encode(score)!=original:
        raise ValueError("expected the reference score encoding")
    track,=[t for t in score["tracks"] if t["id"]==track_id]
    clip,=[c for c in track["clips"] if c["id"]==clip_id]
    note,=[n for n in clip["notes"] if n["id"]==note_id]
    old=note.get("velocity")
    if old==velocity:
        raise ValueError("velocity unchanged")
    note["velocity"]=velocity
    source=encode(score)
    takes=previous_by_voice(folder/"edit")
    prior=project(original,takes)
    current=project(source,takes)
    rebound={}
    bindings=[]
    for key,(job,pcm,points) in takes.items():
        if _wire(job)!=_wire(prior[key]):
            raise ValueError("stored request does not match original score")
        new=current[key]
        if _wire(dict(new,requestId=job["requestId"],sourceSha256=job["sourceSha256"]))!=_wire(job):
            raise ValueError("engine inputs changed")
        _,report,data=render(None,new,takes[key],no_engine)
        if report["mode"]!="reused" or data!=pcm:
            raise ValueError("expected unchanged engine PCM")
        rebound[key]=(new,data,points)
        bindings.append(dict(voiceId=key,previousRequestId=job["requestId"],requestId=new["requestId"],
                             previousRender=receipt(job,pcm,points),render=report["renderSha256"]))
    _,_,before=mix(takes,source=original)
    info,_,after=mix(rebound,source=source)
    def pack(data):
        return struct.pack(f"<{len(data)}h",*data)
    diff=_pcm_difference(pack(before),pack(after),info["pcm"]["startFrame"])
    if not diff["changedFrameCount"]:
        raise ValueError("velocity edit produced no audible sample change")
    info.update(previousSourceSha256=hashlib.sha256(original).hexdigest(),bindings=bindings,
                edit=dict(trackId=track_id,clipId=clip_id,noteId=note_id,previous=old,velocity=velocity),
                pcmDifference=diff,monitorSha256=hashlib.sha256(pack(after)).hexdigest())
    dest.mkdir()
    (dest/"edited.ostf").write_bytes(source)
    (dest/"remix.json").write_bytes(encode(info))
    save(dest/"monitor.wav",after)
    for label,samples in (("before",before),("after",after)):
        gain=2048/rms(samples)
        save(dest/(label+".wav"),[round(v*gain) for v in samples])
    print(diff)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    for name in ("track_id","clip_id","note_id"):
        parser.add_argument(name)
    parser.add_argument("velocity",type=int)
    parser.add_argument("dest",type=Path)
    update(**vars(parser.parse_args()))
