"""Choose among complete renders of an identical score at 48 kHz, mono s16."""
import math


def rms(values):
    return math.sqrt(sum(v*v for v in values)/len(values))


def change(x,edge):
    levels=[20*math.log10(rms(x[i:i+288])+1e-8) for i in range(edge-720,edge+241,48)]
    return max(abs(a-b) for a,b in zip(levels,levels[4:]))

def select(pcms, edges):
    """Choose one whole take. Caller provides aligned mono s16 samples in priority order."""
    if (not pcms or not edges or any(len(x)!=len(pcms[0]) for x in pcms)
            or any(type(n) is not int or n<720 or n+528>len(pcms[0]) for n in edges)):
        raise ValueError("expected aligned takes and complete gate windows")
    costs = [[change(x,n) for n in edges] for x in pcms]
    # No splicing between incompatible gain states. Keep the first take on ties.
    def comparable(x):
        for n in edges:
            ref = rms(pcms[0][n-720:n+528])
            power = rms(x[n-720:n+528])
            if not ref or not 10**(-3/20) <= power/ref <= 10**(3/20):
                return False
        return True
    allowed = [0]+[i for i,row in enumerate(costs) if i and comparable(pcms[i])
                   and all(a<=b for a,b in zip(row,costs[0]))]
    return min(allowed,key=lambda i:sum(costs[i])),costs


def plan_gates(takes, event_ids):
    """Propose per-event modes from verified (job, PCM bytes, states) triples.

    Takes are ordered off, gate, cycle. Re-render the candidate and call select
    again before publishing a whole take. Earlier releases can affect later gates.
    """
    import struct
    if len(takes)!=3 or not event_ids or len(set(event_ids))!=len(event_ids):
        raise ValueError("expected three renders and distinct event IDs")
    base = takes[0][0]
    def fixed(job):
        return {k:v for k,v in job.items() if k not in ("capabilities","requestId")}
    common = {k:v for k,v in base["capabilities"].items() if k!="engineId"}
    pcm = base["pcm"]
    if (pcm["rateHz"],pcm["channels"],pcm["format"])!=(48000,1,"s16le"):
        raise ValueError("unsupported gate PCM")
    audio = []
    for i,(job,raw,_) in enumerate(takes):
        caps = job["capabilities"]
        shared = {k:v for k,v in caps.items() if k not in ("engineId","gateSRelease","cycleSRelease")}
        suffix = ("","-gatesrelease/1","-gatesrelease/1-cyclesrelease/1")[i]
        if (fixed(job)!=fixed(base) or "sGatePlan" in caps or shared!=common
                or caps["engineId"]!=base["capabilities"]["engineId"]+suffix
                or caps.get("gateSRelease",False)!=(i>0) or caps.get("cycleSRelease",False)!=(i==2)
                or len(raw)!=2*(pcm["frameCount"]+caps["timing"]["tailFrames"])):
            raise ValueError("incompatible gate takes")
        audio.append(struct.unpack(f"<{len(raw)//2}h",raw))
    events = base["phonemes"]
    notes = {n["id"]:n for n in base["notes"]}
    edges,plan = [],{}
    for key in event_ids:
        indices = [i for i,e in enumerate(events) if e["id"]==key]
        if len(indices)!=1 or not indices[0]:
            raise ValueError("missing or ambiguous s gate")
        i = indices[0]
        left,right = events[i-1:i+1]
        edge = right["startFrame"]
        if (right["symbol"]!="s" or left["unit_id"]!=right["unit_id"]
                or any(e["alphabet"]!="ipa" or e.get("namespace") is not None for e in (left,right))
                or left["endFrame"]!=edge or notes[left["resolvedNoteId"]]["endFrame"]!=edge
                or notes[right["resolvedNoteId"]]["startFrame"]!=edge):
            raise ValueError("not a contiguous IPA s gate")
        edges.append(edge-pcm["startFrame"])
        best,_ = select(audio,edges[-1:])
        plan[key] = ("off","gate","cycle")[best]
    return plan,edges
