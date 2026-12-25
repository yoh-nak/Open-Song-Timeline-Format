"""Verify curve points and pickup slides on both sides of a note boundary."""
import base64
import json
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
import wave

from check_cross_note_nasal import (CASES, HOST, MELODY, continuous, local_pitch, phase_pitch,
                                    previous, render, rms, run, samples, sources, suffix, trace)
from check_nasal_range import validate_core_vocal_references


def inputs():
    pair,times = sources()
    raw = []
    for data in pair:
        doc = json.loads(data)
        clip = doc["tracks"][0]["clips"][0]
        curves = clip["vocalPerformances"][0]["pitchCurves"]
        for i,note in enumerate(clip["notes"]):
            if not i%len(MELODY):
                continue
            t = note["start"]
            kind = "linear" if i < len(MELODY) else "step"
            sign = 1 if i%2 else -1
            points = [dict(at=t+offset,value=sign*v) for offset,v in
                      ((0,32),(36,14),(96,-18),(336,8))]
            curves.append(dict(id=f"bend.{i}",targetNoteId=note["id"],unit="cents",
                               interpolation=kind,points=points))
        encoded = json.dumps(doc,ensure_ascii=False).encode()
        validate_core_vocal_references(encoded,len(encoded))
        raw.append(encoded)
    return raw,times


def generate(root):
    (ipa,xs),times = inputs()
    root.mkdir(exist_ok=True,parents=True)
    (root/"ipa.ostf").write_bytes(ipa)
    (root/"xsampa.ostf").write_bytes(xs)
    for name in ("extended","compact-wide"):
        cmd = [sys.executable,"-B",str(HOST/"continuous.py"),"--glottal","--nasal-m",
               "--nasal-n","--singer",name,"--nasal-slide","--nasal-curve","--cross-note-nasal"]
        folder = root/name
        run(ipa,folder/"before",cmd,strict=True,start_frame=0,pitch_plan=True)
        cmd.append("--cross-note-bend")
        run(ipa,folder/"after",cmd,strict=True,start_frame=0,pitch_plan=True)
        reports,audit = render(xs,folder/"xsampa",cmd,start_frame=0,pitch_plan=True)
        assert reports and len(audit["conversions"]) == 2*len(CASES)
        print(name,"rendered",flush=True)
    return times


def guards(job):
    notes = {n["id"]:n for n in job["notes"]}
    curves = {c["targetNoteId"]:c for c in job["pitchCurves"]}
    a,b = job["phonemes"][3:5]
    left,right = a["resolvedNoteId"],b["resolvedNoteId"]
    bend = continuous._cross_note_bend
    assert bend(a,b,notes,curves) == (-260.,-32.)
    for at in (b["startFrame"],b["startFrame"]+1):
        late = curves[left]["points"]+[dict(frame=at,value=10)]
        assert bend(a,b,notes,{**curves,left:dict(points=late)}) == (0.,0.)
    for offset,value in ((1,0),(0,450)):
        points = [dict(frame=notes[right]["startFrame"]+offset,value=value)]
        assert bend(a,b,notes,{**curves,right:dict(points=points)}) == (0.,0.)
    cut = notes[right]["startFrame"]-383
    assert bend(dict(a,endFrame=cut),dict(b,startFrame=cut),notes,curves) == (0.,0.)
    assert bend(a,b,notes,{left:curves[left]}) == (0.,0.)


def compare(root,times):
    doc = json.loads((root/"ipa.ostf").read_bytes())
    authored = doc["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"]
    for name in ("extended","compact-wide"):
        folder = root/name
        dry,old = trace(folder/"before",name)
        job,new = trace(folder/"after",name)
        guards(job)
        _,pcm,states = previous(folder/"after",0)
        other,audio,saved = previous(folder/"xsampa",0)
        assert pcm == audio and states == saved and len(pcm)==290520*2
        assert dry["capabilities"]["engineId"] != job["capabilities"]["engineId"]
        for field in ("notes","units","phonemes","pcm","pitchCurves"):
            assert dry[field] == job[field] == other[field]
        plans = [json.loads((folder/m/"0.report.json").read_bytes())["pitchPlan"]
                 for m in ("before","after","xsampa")]
        assert plans[0] == plans[1] == plans[2]
        assert plans[1]["pitchCurves"] == job["pitchCurves"]
        curves = {c["targetNoteId"]:c for c in job["pitchCurves"]}
        assert len(curves) == len(authored) == 22
        for orig in authored:
            c = curves[orig["targetNoteId"]]
            assert c["interpolation"] == orig["interpolation"]
            assert [(p["at"],p["value"]) for p in c["points"] if not p.get("derived")] == [
                (p["at"],p["value"]) for p in orig["points"]]
        assert sum(p.get("derived",False) for c in curves.values() for p in c["points"]) == 3
        signal = samples(folder/"after")
        cursor = checked = 0
        rows = []
        for i,(start,gate,edge,end,_) in enumerate(times):
            key,phone = CASES[i]
            at = cursor
            cursor += end-start
            if not i%len(MELODY):
                assert old[at:cursor] == new[at:cursor]
                continue
            gate_at = at+gate-start
            curve = curves[job["notes"][i]["id"]]
            assert curve["points"][0]["frame"] == gate
            source = [phase_pitch(new,k) for k in range(at-1,gate_at+1)]
            delta = [b-a for a,b in zip(source,source[1:])]
            assert abs(delta[0]) < 1e-6 and max(map(abs,delta)) < 1.36
            assert all(v*(source[-1]-source[0]) >= -1e-6 for v in delta)
            # Compare every sounding frame after the gate, including step jumps.
            points = curve["points"]
            j = 0
            for frame in range(gate,end):
                while j+1<len(points) and points[j+1]["frame"] <= frame:
                    j += 1
                p = points[j]
                value = p["value"]
                if curve["interpolation"] == "linear" and j+1<len(points):
                    q = points[j+1]
                    value += (q["value"]-value)*(frame-p["frame"])/(q["frame"]-p["frame"])
                k = at+frame-start
                assert abs(phase_pitch(new,k)-100*key-value)<1e-6
                assert abs(phase_pitch(old,k)-phase_pitch(new,k))<1e-6
                checked += 1
            pcm_error = {}
            for ms in (10,60,100):
                pos = edge+48*ms
                estimate = local_pitch(signal,pos,key)
                assert estimate is not None
                error = abs(estimate-phase_pitch(new,at+pos-start))
                assert error < (4 if ms == 10 else 1)
                pcm_error[str(ms)] = error
            rows.append(dict(note=i,phone=phone,interpolation=curve["interpolation"],
                             pcmErrorCents=pcm_error,
                             oldStep=abs(phase_pitch(old,at)-phase_pitch(old,at-1)),
                             newStep=max(map(abs,delta)),pickupFrames=gate-start))
        assert len(rows)==22 and cursor+480==len(new)==len(old)
        for idx in (12,13,36,37):
            frame = states[idx]["frame"]
            part = suffix(job,states[idx],idx)
            result = continuous.render(part,job["capabilities"],continuous.PROFILES[name])
            assert base64.b64decode(result["audio"]) == pcm[2*frame:]
            assert result["checkpoints"] == states[idx:]
        (folder/"bends.json").write_text(json.dumps(rows,indent=2),"utf8")
        for mode in ("before","after"):
            data = samples(folder/mode)
            gain = 2200/rms(data)
            with wave.open(str(folder/(mode+"-matched.wav")),"wb") as w:
                w.setparams((1,2,48000,0,"NONE","NONE"))
                w.writeframes(struct.pack(f"<{len(data)}h",*(round(v*gain) for v in data)))
        print(name,checked,max(r["oldStep"] for r in rows),max(r["newStep"] for r in rows),flush=True)


def check(root):
    compare(root,generate(root))


if __name__ == "__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
