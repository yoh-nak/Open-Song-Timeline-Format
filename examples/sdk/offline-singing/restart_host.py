"""Match a short vowel restart to a trusted joined take from the same engine."""
import argparse
import json
import math
from pathlib import Path
import struct

from accent_host import digest, save
from negotiate import _mix_pcm, _mix_plan, _plan_voice
from ostf_sdk._offline_singing import _project_score
from ostf_sdk._singing_transport import _wire
from reuse import previous


def joined_score(source, voice_id, event_id):
    """Extend only the preceding note and its last vowel in a comparison copy."""
    requests, _ = _project_score(source)
    job, = [r for r in requests if r["voice"]["id"] == voice_id]
    phones = job["phonemes"]
    index, = [i for i,e in enumerate(phones) if e["id"] == event_id]
    if not index:
        raise ValueError("missing preceding vowel")
    left,right = phones[index-1:index+1]
    notes = {n["id"]: n for n in job["notes"]}
    a,b = (notes[e["resolvedNoteId"]] for e in (left,right))
    phrases = {u["id"]:u.get("phraseId") for u in job["units"]}
    gap = right["startFrame"]-left["endFrame"]
    if (not 0 < gap < 1440 or right["endFrame"]-right["startFrame"] < 2400
            or left["endFrame"] != a["endFrame"] or right["startFrame"] != b["startFrame"]
            or right["endFrame"] > b["endFrame"] or left["unit_id"] == right["unit_id"]
            or not phrases[left["unit_id"]] or phrases[left["unit_id"]] != phrases[right["unit_id"]]
            or any(e["alphabet"] != "ipa" or e.get("namespace") is not None
                   or e["symbol"] not in ("a","e","i","o","u","ɯ") for e in (left,right))
            or any(c["targetNoteId"] in (a["id"],b["id"]) for c in job["pitchCurves"])):
        raise ValueError("expected adjacent unbent vowels across a short same-phrase gap")
    data = json.loads(source)
    track, = [t for t in data["tracks"] if t["id"] == job["voice"]["trackId"]]
    clip, = track["clips"]
    perf, = clip["vocalPerformances"]
    note, = [n for n in clip["notes"] if n["id"] == a["id"]]
    phone, = [e for e in perf["phonemeEvents"] if e["id"] == left["id"]]
    delta = b["startTick"]-a["endTick"]
    if delta <= 0 or left["end_tick"] != a["endTick"] or right["start_tick"] != b["startTick"]:
        raise ValueError("tick boundaries disagree")
    note["duration"] += delta
    phone["duration"] += delta
    joined = _wire(data)
    _project_score(joined)
    return joined, right["startFrame"]


def match(pcm, reference, pos):
    """Change only 10–25 ms after the vowel starts, with smooth 5 ms shoulders."""
    offset = 2*(pos+480)
    x,y = (struct.unpack_from("<720h",raw,offset) for raw in (pcm,reference))
    def energy(v):
        return sum(t*t for t in v)
    a,b = energy(x),energy(y)
    if min(a,b) < 720*32768**2*.001:
        raise ValueError("insufficient vowel energy")
    def ease(i):
        t = min(i,719-i,240)/240
        return t*t*(3-2*t)
    weights = [ease(i) for i in range(720)]
    # Linear amplitude gain gives a quadratic in the desired window energy.
    linear = sum(2*v*v*w for v,w in zip(x,weights))
    square = sum(v*v*w*w for v,w in zip(x,weights))
    if not square:
        raise ValueError("no adjustable energy")
    depth = 0.95  # retain some of the contrast with a connected note
    target = a+depth*(b-a)
    disc = max(0.,linear**2+4*square*(target-a))
    scale = 2*(target-a)/(linear+math.sqrt(disc))
    ceiling = max(0.,32767/max(map(abs,x))-1)
    scale = min(ceiling,10**(.6/20)-1,max(10**(-.6/20)-1,scale))
    z = [round(v*(1+scale*w)) for v,w in zip(x,weights)]
    if abs(energy(z)-b) >= abs(a-b):
        z,scale = x,0.
    out = bytearray(pcm)
    struct.pack_into("<720h",out,offset,*z)
    return bytes(out),dict(peakGainDb=20*math.log10(1+scale),
                           beforeDb=10*math.log10(a/b),afterDb=10*math.log10(energy(z)/b))


def apply(source, reference, dry, joined, dest, voice_id, event_id):
    expected, edge = joined_score(source,voice_id,event_id)
    if _wire(json.loads(reference)) != expected:
        raise ValueError("reference must differ only by closing the selected gap")
    def verified(data, folder):
        requests, expansions = _project_score(data)
        for i,r in enumerate(requests):
            job,pcm,_ = previous(folder,i)
            check,_ = _plan_voice(r,job["capabilities"],{},{},expansions,False,False)
            if _wire(check) != _wire(job) or job["unsupported"]:
                raise ValueError("stale or unsupported render")
            yield job,pcm
    results = []
    for (job,x),(ref,y) in zip(verified(source,dry),verified(reference,joined),strict=True):
        if job["pcm"] != ref["pcm"] or job["capabilities"] != ref["capabilities"]:
            raise ValueError("engine or PCM layout changed")
        if job["voice"]["id"] == voice_id:
            z,report = match(x,y,edge-job["pcm"]["startFrame"])
            report.update(voiceId=voice_id,eventId=event_id,startFrame=edge+480,endFrame=edge+1200,
                          dryRequest=job["requestId"],joinedRequest=ref["requestId"],
                          dryPcm=digest(x),joinedPcm=digest(y))
        else:
            z = x
        results.append((job,None,z))
    layout = _mix_plan([(None,j) for j,_,_ in results])
    mix = _mix_pcm(layout,results)
    report.update(sourceSha256=digest(source),referenceSha256=digest(reference),pcm=layout["pcm"],
                  stemPcmSha256=[digest(v) for _,_,v in results],mixPcmSha256=digest(mix))
    dest.mkdir(parents=True,exist_ok=False)
    for i,(_,_,v) in enumerate(results):
        save(dest/f"{i}.wav",v)
    save(dest/"mix.wav",mix)
    (dest/"restart.json").write_bytes(_wire(report))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action",required=True)
    prepare = actions.add_parser("prepare",help="write a comparison score to a new file")
    render = actions.add_parser("apply",help="use corresponding trusted render directories")
    for action in (prepare,render):
        action.add_argument("score",type=Path)
        action.add_argument("reference",type=Path)
        if action is render:
            for name in ("dry","joined","output"):
                action.add_argument(name,type=Path)
        action.add_argument("voice")
        action.add_argument("event")
    args = parser.parse_args()
    source = args.score.read_bytes()
    if args.action == "prepare":
        comparison,_ = joined_score(source,args.voice,args.event)
        with args.reference.open("xb") as stream:
            stream.write(comparison)
    else:
        apply(source,args.reference.read_bytes(),args.dry,args.joined,args.output,args.voice,args.event)
