"""Joint timing and pitch preview across a tempo change, with fixed output placement."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_pitch_pickup_edit import inputs, previous, proposal, command, render, run

CASES = (("extended",6,6,0),("compact-wide",18,-24,-48))


def changes(raw,i,begin,finish):
    edit = proposal(raw,i)
    tick = edit["at"]-24
    moves = [dict(voiceId=edit["voiceId"],left=f"v{i-1}.1",right=f"s{i}",
                  fromTick=tick,toTick=tick+begin)]
    if finish:
        moves.append(dict(voiceId=edit["voiceId"],left=f"s{i}",right=f"v{i}.1",
                          fromTick=tick+84,toTick=tick+84+finish))
    return dict(version=2,startFrame=0,sourceSha256=edit["sourceSha256"],moves=moves),edit


def reference(ipa,i,begin,finish):
    doc = json.loads(ipa)
    perf = doc["tracks"][0]["clips"][0]["vocalPerformances"][0]
    left,nasal,vowel = perf["phonemeEvents"][2*i-1:2*i+2]
    left["duration"] += begin
    nasal["start"] += begin
    nasal["duration"] += finish-begin
    vowel["start"] += finish
    vowel["duration"] -= finish
    curve, = [c for c in perf["pitchCurves"] if c["id"] == f"bend.{i}"]
    curve["points"][0]["value"] = 48
    return json.dumps(doc,ensure_ascii=False).encode()


def generate(root):
    pair,times = inputs()
    for name,i,begin,finish in CASES:
        cmd = command(name)+["--shared-boundary-resume"]
        folder = root/name
        run(pair[0],folder/"original",cmd,strict=True,start_frame=0,pitch_plan=True,mix=True)
        run(reference(pair[0],i,begin,finish),folder/"full",cmd,strict=True,start_frame=0,
            pitch_plan=True,mix=True)
        for notation,raw in zip(("ipa","xsampa"),pair):
            edges,edit = changes(raw,i,begin,finish)
            reports,audit = render(raw,folder/notation,cmd,reuse=folder/"original",
                                   boundaries=edges,pitch_edit=edit)
            result, = reports
            print(name,notation,{k:result.get(k) for k in
                  ("mode","resumedAt","replacedFrames","verifiedOverlapFrames","pcmDifference")},flush=True)
    return times

def guards(old,job,states,i):
    from copy import deepcopy
    from ostf_sdk._singing_checkpoints import _resume
    from ostf_sdk._singing_range import _affected
    assert _affected(old,job) is None
    assert _resume(old,job,states) is not None
    for key in (None,"shared-edge/2"):
        a,b = deepcopy((old,job))
        for item in (a,b):
            policy = item["capabilities"]["range"]
            policy.pop("boundaryReuse")
            if key:
                policy["boundaryReuse"] = key
        assert _resume(a,b,states) is None
    for idx,field in [(0,"startFrame"),(-1,"endFrame"),(2*i,"startFrame"),
                      (2*i,"start_tick"),(2*i-1,"end_tick"),(2*i,"resolvedNoteId"),
                      (2*i,"unit_id"),(2*i,"note_id"),(2*i,"id")]:
        bad = deepcopy(job)
        phone = bad["phonemes"][idx]
        phone[field] = phone[field]+1 if isinstance(phone[field],int) else "other"
        assert _resume(old,bad,states) is None
    # Moving both ends of a rest together still changes an isolated boundary.
    bad = deepcopy(job)
    bad["phonemes"][23]["endFrame"] += 24
    bad["phonemes"][24]["startFrame"] += 24
    assert _resume(old,bad,states) is None
    # An edit to the very first shared edge has no earlier checkpoint.
    bad = deepcopy(old)
    bad["phonemes"][0]["endFrame"] += 20
    bad["phonemes"][1]["startFrame"] += 20
    bad["phonemes"][0]["end_tick"] += 1
    bad["phonemes"][1]["start_tick"] += 1
    assert _resume(old,bad,states) is None


def compare(root,times):
    for name,i,begin,finish in CASES:
        folder = root/name
        old,pcm,states = previous(folder/"original",0)
        truth = previous(folder/"full",0)
        guards(old,truth[0],states,i)
        for notation in ("ipa","xsampa"):
            dest = folder/notation
            actual = previous(dest,0)
            assert actual == truth
            job,audio,saved = actual
            assert (dest/"mix.wav").read_bytes() == (folder/"full/mix.wav").read_bytes()
            report = json.loads((dest/"0.report.json").read_bytes())
            audit = json.loads((dest/"notation.json").read_bytes())
            assert report["mode"] == "partial"
            assert report["pitchPlan"] == json.loads((folder/"full/0.report.json").read_bytes())["pitchPlan"]
            assert old["pcm"] == job["pcm"] and old["pcm"]["startFrame"] == 0
            assert job["notes"] == old["notes"] and job["units"] == old["units"]
            assert saved[:2*i-1] == states[:2*i-1]
            start,gate,edge,_,_ = times[i]
            onset = start+begin*24
            new_edge = edge if not finish else gate+12*24
            moves = audit["boundaryMoves"]
            assert moves[0]["fromFrame"] == start and moves[0]["toFrame"] == onset
            if finish:
                assert moves[1]["fromFrame"] == edge and moves[1]["toFrame"] == new_edge
            assert audit["pitchEdit"]["pointFrame"] == gate
            assert audit["pitchEdit"]["firstPhoneFrame"] == onset
            link = audit["eventLinks"]["voice.lead"][2*i]
            assert link["alphabet"] == notation and link["noteOffsetFrames"] == onset-gate
            assert link["startFrame"] == onset and link["endFrame"] == new_edge
            assert link["scorePitchSegments"][0]["firstCents"] == 48
            assert link["scorePitchSegments"][-1]["endFrame"] == new_edge
            left = times[i-1][2]-job["capabilities"]["timing"]["lookaheadFrames"]
            assert report["replacedFrames"] == [left,len(audio)//2]
            assert report["resumedAt"] == times[i-1][0]
            assert report["verifiedOverlapFrames"] == left-report["resumedAt"] == 576
            first = next(k//2 for k,(a,b) in enumerate(zip(pcm,audio)) if a != b)
            assert left <= first < min(start,onset) and first == report["pcmDifference"]["startFrame"]
        # Undo must be safe even when the earlier boundary is in the prior take.
        original = inputs()[0][0]
        undo,_ = render(original,folder/"undo",command(name)+["--shared-boundary-resume"],
                        reuse=folder/"xsampa",start_frame=0)
        assert undo[0]["mode"] == "partial" and previous(folder/"undo",0) == (old,pcm,states)
        print(name,"joint IPA, X-SAMPA and undo matched",flush=True)


def duet(root):
    from hashlib import sha256
    from check_pitch_pickup_edit import HOST

    doc = json.loads((HOST/"mixed.ostf").read_bytes())
    perf = doc["tracks"][0]["clips"][0]["vocalPerformances"][0]
    curve = dict(id="lead.bend2",targetNoteId="lead.2",unit="cents",interpolation="linear",
                 points=[dict(at=1920,value=0),dict(at=2400,value=45)])
    perf["pitchCurves"].append(curve)
    source = json.dumps(doc,ensure_ascii=False).encode()
    pin = sha256(source).hexdigest()
    edges = dict(version=2,sourceSha256=pin,startFrame=12000,moves=[
        dict(voiceId="voice.lead",left="s.lead.2",right="a.lead.2",fromTick=2880,toTick=2904)])
    edit = dict(version=1,sourceSha256=pin,clipId="clip.lead",voiceId="voice.lead",
                noteId="lead.2",curveId="lead.bend2",at=1920,expectedCents=0,cents=-35)
    cmd = [sys.executable,"-B",str(HOST/"continuous.py"),"--glottal","--shared-boundary-resume","--singer"]
    lead = cmd+["extended"]
    routes = {"voice.lower":cmd+["compact-wide"]}
    render(source,root/"duet-original",lead,routes,start_frame=12000)
    reports,audit = render(source,root/"duet-joint",lead,routes,reuse=root/"duet-original",
                           boundaries=edges,pitch_edit=edit)
    print("duet",[(r["mode"],r.get("replacedFrames")) for r in reports],flush=True)
    assert [r["mode"] for r in reports] == ["partial","reused"]
    assert audit["pitchEdit"]["songTick"] == 2880 and audit["pitchEdit"]["pointFrame"] == 108000
    assert audit["boundaryMoves"][0]["toFrame"] == 109200
    assert previous(root/"duet-joint",1)[1:] == previous(root/"duet-original",1)[1:]
    left,right = perf["phonemeEvents"][3:5]
    left["duration"] += 24
    right["start"] += 24
    right["duration"] -= 24
    curve["points"][0]["value"] = -35
    run(json.dumps(doc,ensure_ascii=False).encode(),root/"duet-full",lead,routes,strict=True,
        start_frame=12000,mix=True)
    for idx in (0,1):
        assert previous(root/"duet-joint",idx) == previous(root/"duet-full",idx)
    for file in ("0.wav","1.wav","mix.wav"):
        assert (root/"duet-joint"/file).read_bytes() == (root/"duet-full"/file).read_bytes()


def matched(root):
    import struct
    import wave
    from check_nasal_legato import rms
    for name,i,begin,finish in CASES:
        folder = root/name
        for label,mode in (("before","original"),("after","xsampa")):
            _,pcm,_ = previous(folder/mode,0)
            data = struct.unpack(f"<{len(pcm)//2}h",pcm)
            gain = 2200/rms(data)
            with wave.open(str(folder/(label+"-matched.wav")),"wb") as w:
                w.setparams((1,2,48000,0,"NONE","NONE"))
                w.writeframes(struct.pack(f"<{len(data)}h",*(round(v*gain) for v in data)))


def check(root):
    duet(root)
    compare(root,generate(root))
    matched(root)


if __name__ == "__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
