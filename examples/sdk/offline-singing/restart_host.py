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


def match_contour(pcm, reference, pos, duration, *, recover=False):
    """Match sustained levels only when all measured windows retain or improve balance."""
    base,metrics = match(pcm,reference,pos)
    direction = -1 if recover and metrics["beforeDb"] < 0 else 1
    if duration < 4800 or direction*metrics["beforeDb"] <= .6:
        return base,metrics
    start = 2*(pos+480)
    windows = ((0,720),(720,1920),(1920,3840))
    def powers(raw):
        x = struct.unpack_from("<3840h",raw,start)
        return [sum(v*v for v in x[a:b])/(b-a) for a,b in windows]
    target = powers(reference)
    dry = powers(pcm)
    if min(target+dry) < .001*32768**2:
        return base,metrics
    def differences(values):
        return [10*math.log10(a/b) for a,b in zip(values,target)]
    errors = differences(dry)
    delta = [direction*v for v in errors]
    if delta[1] <= 0:
        return base,metrics
    def ease(t):
        t = min(1.,max(0.,t))
        return t*t*(3-2*t)
    amount = (ease((delta[0]-.6)/.5)*ease(delta[1]/.5)
              *ease((duration-4800)/960))
    if not amount:
        return base,metrics
    # Fade from the original onset adjustment to a slower release. The
    # last shoulder reaches unity before the next phoneme or closure.
    attack = min(2.4,delta[0]*1.16)
    middle = min(2.4,delta[1])
    tail = min(middle,max(0.,delta[2]))
    stop = 3840 if tail else 1920
    knots = [(0,0.),(240,attack),(480,attack),(1296,middle)]
    if tail:
        knots.append((2496,tail))
    knots.append((stop-1,0.))
    gains = []
    for (a,u),(b,v) in zip(knots,knots[1:]):
        gains.extend(u+(v-u)*ease((i-a)/(b-a)) for i in range(a,b))
    gains.append(0.)
    original = struct.unpack_from(f"<{stop}h",pcm,start)
    legacy = struct.unpack_from(f"<{stop}h",base,start)
    if direction < 0:
        # Bound the entire envelope from the tightest sample, without clipping
        # individual peaks or exceeding the louder verified take in this span.
        control = struct.unpack_from(f"<{stop}h",reference,start)
        ceiling = min(32767,max(max(map(abs,control)),max(map(abs,legacy))))
        gains = [-g for g in gains]
        for x,y,g in zip(original,legacy,gains):
            room = ceiling-abs(y)
            extra = abs(x)*10**(-g/20)-abs(y)
            if room < 0:
                return base,metrics
            if extra > 0:
                amount = min(amount,room/extra)
        if amount <= 0:
            return base,metrics
    prior = differences(powers(base))
    for fraction in (amount,amount/2,amount/4):
        values = [round(y+fraction*(x*10**(-g/20)-y))
                  for x,y,g in zip(original,legacy,gains)]
        candidate = bytearray(base)
        struct.pack_into(f"<{stop}h",candidate,start,*values)
        residual = differences(powers(candidate))
        if (abs(residual[0]) < abs(prior[0]) and abs(residual[1]) < abs(prior[1])
                and abs(residual[2]) <= abs(prior[2])):
            extreme = max if direction < 0 else min
            peak = extreme((1-fraction)*10**(metrics["peakGainDb"]*w/20)
                       +fraction*10**(-g/20) for i,g in enumerate(gains)
                       for w in [ease(min(i,719-i)/240)])
            metrics.update(peakGainDb=20*math.log10(peak),afterDb=residual[0],
                           contour=dict(beforeDb=errors,afterDb=residual,
                                        fraction=fraction,endOffsetFrames=480+stop))
            if direction < 0:
                metrics["contour"].update(recovery=True,peakCeiling=ceiling)
            return bytes(candidate),metrics
    return base,metrics


def _verified(data, folder):
    requests, expansions = _project_score(data)
    for i,r in enumerate(requests):
        job,pcm,_ = previous(folder,i)
        check,_ = _plan_voice(r,job["capabilities"],{},{},expansions,False,False)
        if _wire(check) != _wire(job) or job["unsupported"]:
            raise ValueError("stale or unsupported render")
        yield job,pcm


def _adjust(source, originals, voice_id, event_id, reference, joined, contour, recover):
    expected, edge = joined_score(source,voice_id,event_id)
    if _wire(json.loads(reference)) != expected:
        raise ValueError("reference must differ only by closing the selected gap")
    selected = None
    for i,((job,x),(ref,y)) in enumerate(zip(originals,_verified(reference,joined),strict=True)):
        if job["pcm"] != ref["pcm"] or job["capabilities"] != ref["capabilities"]:
            raise ValueError("engine or PCM layout changed")
        if job["voice"]["id"] != voice_id:
            continue
        pos = edge-job["pcm"]["startFrame"]
        if contour or recover:
            event, = [e for e in job["phonemes"] if e["id"] == event_id]
            z,report = match_contour(x,y,pos,event["endFrame"]-edge,recover=recover)
        else:
            z,report = match(x,y,pos)
        end = edge+report.get("contour",{}).get("endOffsetFrames",1200)
        report.update(voiceId=voice_id,eventId=event_id,startFrame=edge+480,endFrame=end,
                      dryRequest=job["requestId"],joinedRequest=ref["requestId"],
                      dryPcm=digest(x),joinedPcm=digest(y),referenceSha256=digest(reference))
        a,b = 2*(pos+480),2*(end-job["pcm"]["startFrame"])
        selected = i,a,b,z[a:b],report
    if selected is None:
        raise ValueError("unknown voice")
    return selected


def _write(source, originals, edits, dest, *, single=False, velocity=False):
    # Always measure from the dry take. Merge only the verified windows,
    # allowing simultaneous edits on different voices.
    stems = [bytearray(x) for _,x in originals]
    previous_end = [0]*len(stems)
    rows = []
    for i,a,b,patch,row in sorted(edits,key=lambda e:(e[0],e[1])):
        if not previous_end[i] <= a < b <= len(stems[i]) or len(patch) != b-a:
            raise ValueError("overlapping or invalid restart windows")
        stems[i][a:b] = patch
        previous_end[i] = b
        rows.append(row)
    report = rows[0] if single else dict(changes=rows)
    if velocity:
        from velocity_host import soften
        # Compare dry voices first. A deliberate soft note must retain its
        # attenuation even if the comparison take has a louder onset.
        tracks = {t["id"]: t for t in json.loads(source)["tracks"]}
        report["velocityStems"] = []
        for i,(job,_) in enumerate(originals):
            clip, = tracks[job["voice"]["trackId"]]["clips"]
            notes = {n["id"]: n for n in clip["notes"]}
            before = digest(stems[i])
            stems[i],changes = soften(job,notes,stems[i])
            report["velocityStems"].append(dict(voiceId=job["voice"]["id"],
                matchedPcmSha256=before,changes=changes))
    results = [(job,None,pcm) for (job,_),pcm in zip(originals,stems,strict=True)]
    layout = _mix_plan([(None,j) for j,_,_ in results])
    mix = _mix_pcm(layout,results)
    report.update(sourceSha256=digest(source),pcm=layout["pcm"],
                  stemPcmSha256=[digest(v) for _,_,v in results],mixPcmSha256=digest(mix))
    dest.mkdir(parents=True,exist_ok=False)
    for i,(_,_,v) in enumerate(results):
        save(dest/f"{i}.wav",v)
    save(dest/"mix.wav",mix)
    (dest/"restart.json").write_bytes(_wire(report))
    return report


def apply(source, reference, dry, joined, dest, voice_id, event_id, *, contour=False, recover=False, velocity=False):
    originals = list(_verified(source,dry))
    edit = _adjust(source,originals,voice_id,event_id,reference,joined,contour,recover)
    return _write(source,originals,[edit],dest,single=True,velocity=velocity)


def batch(source, dry, dest, targets, *, contour=False, recover=False, velocity=False):
    """Each (voice, event, reference bytes, directory) closes just one gap."""
    originals = list(_verified(source,dry))
    seen, edits = set(), []
    for voice,event,reference,folder in targets:
        if (voice,event) in seen:
            raise ValueError("duplicate restart target")
        seen.add((voice,event))
        edits.append(_adjust(source,originals,voice,event,reference,folder,contour,recover))
    if not edits:
        raise ValueError("select at least one restart")
    return _write(source,originals,edits,dest,velocity=velocity)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action",required=True)
    prepare = actions.add_parser("prepare",help="write a comparison score to a new file")
    render = actions.add_parser("apply",help="use corresponding trusted render directories")
    render.add_argument("--contour",action="store_true",help="ease sustained excess up to 90 ms")
    for action in (prepare,render):
        action.add_argument("score",type=Path)
        action.add_argument("reference",type=Path)
        if action is render:
            for name in ("dry","joined","output"):
                action.add_argument(name,type=Path)
        action.add_argument("voice")
        action.add_argument("event")
    group = actions.add_parser("batch",help="match multiple independent references")
    for name in ("score","dry","output"):
        group.add_argument(name,type=Path)
    group.add_argument("--contour",action="store_true")
    group.add_argument("--target",nargs=4,action="append",required=True,
                       metavar=("VOICE","EVENT","REFERENCE","JOINED"))
    for action in (render,group):
        action.add_argument("--velocity",action="store_true",
                            help="apply authored soft note velocities on all voices after matching")
        action.add_argument("--recover",action="store_true",
                            help="include contour matching and restore weak entries with peak protection")
    args = parser.parse_args()
    source = args.score.read_bytes()
    if args.action == "prepare":
        comparison,_ = joined_score(source,args.voice,args.event)
        with args.reference.open("xb") as stream:
            stream.write(comparison)
    elif args.action == "batch":
        targets = ((v,e,Path(r).read_bytes(),Path(j)) for v,e,r,j in args.target)
        batch(source,args.dry,args.output,targets,contour=args.contour,recover=args.recover,velocity=args.velocity)
    else:
        apply(source,args.reference.read_bytes(),args.dry,args.joined,args.output,args.voice,args.event,contour=args.contour,recover=args.recover,velocity=args.velocity)
