"""Compare actual glottal phase and PCM around a gate inside an IPA nasal."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
import wave

from check_nasal_legato import CASES, MELODY, sources, samples, rms
from check_nasal_range import HOST
from check_nasal_slope import local_pitch, phase_pitch
from check_stop_ending import suffix
import continuous
from negotiate import run
from reuse import previous
from xsampa_host import render


def generate(root):
    (ipa,xs),times = sources()
    root.mkdir(exist_ok=True,parents=True)
    (root/"ipa.ostf").write_bytes(ipa)
    (root/"xsampa.ostf").write_bytes(xs)
    for name in ("extended","compact-wide"):
        cmd = [sys.executable,"-B",str(HOST/"continuous.py"),"--glottal","--nasal-m",
               "--nasal-n","--singer",name,"--delayed-vowel-balance","--delayed-nasal-release",
               "--nasal-slide"]
        folder = root/name
        run(ipa,folder/"before",cmd,strict=True,start_frame=0)
        cmd.append("--cross-note-nasal")
        run(ipa,folder/"after",cmd,strict=True,start_frame=0)
        reports,audit = render(xs,folder/"xsampa",cmd,start_frame=0)
        assert reports and len(audit["conversions"]) == 2*len(CASES)
        print(name,"rendered",flush=True)
    return times


def trace(folder,name):
    job,pcm,states = previous(folder,0)
    phases = []
    pulse = continuous.glottal_pulse
    def observe(t,*args):
        phases.append(t)
        return pulse(t,*args)
    with patch.object(continuous,"glottal_pulse",observe):
        result = continuous.render(job,job["capabilities"],continuous.PROFILES[name])
    assert base64.b64decode(result["audio"]) == pcm and result["checkpoints"] == states
    return job,phases


def guards(job):
    notes = {n["id"]:n for n in job["notes"]}
    left,right = job["phonemes"][1:3]
    first,last = left["resolvedNoteId"],right["resolvedNoteId"]
    offset = continuous._cross_note_nasal
    assert offset(left,right,notes,{}) == -400
    for key in (first,last):
        assert not offset(left,right,notes,{key:{"points":[]}})
    for change in (dict(namespace="other"),dict(alphabet="xsampa"),dict(unit_id=left["unit_id"]),
                   dict(startFrame=right["startFrame"]+1),dict(endFrame=notes[last]["startFrame"]),
                   dict(endFrame=right["startFrame"]+1100),dict(endFrame=right["startFrame"]+4400)):
        assert not offset(left,dict(right,**change),notes,{})
    for change in (dict(midi=68),dict(startFrame=notes[last]["startFrame"]+1)):
        assert not offset(left,right,{**notes,last:dict(notes[last],**change)},{})


def compare(root,times):
    for name in ("extended","compact-wide"):
        folder = root/name
        raw,old = trace(folder/"before",name)
        job,new = trace(folder/"after",name)
        guards(job)
        _,pcm,states = previous(folder/"after",0)
        other,audio,saved = previous(folder/"xsampa",0)
        assert pcm == audio and states == saved and len(pcm) == 2*290520
        assert raw["capabilities"]["engineId"] != job["capabilities"]["engineId"]
        for field in ("notes","units","phonemes","pcm","pitchCurves"):
            assert raw[field] == job[field] == other[field]
        a,b = [samples(folder/m) for m in ("before","after")]
        cursor = 0
        rows = []
        for i,(start,note,edge,end,gate) in enumerate(times):
            key,c = CASES[i]
            onset,vowel = job["phonemes"][2*i:2*i+2]
            assert (onset["startFrame"],vowel["startFrame"],vowel["endFrame"]) == (start,edge,end)
            assert (job["notes"][i]["startFrame"],job["notes"][i]["endFrame"]) == (note,gate)
            # No glottal pulse calls are made during the gap between lines.
            at = cursor
            cursor += end-start
            if i%len(MELODY) == 0:
                assert old[at:cursor] == new[at:cursor] and a[start:end] == b[start:end]
                continue
            origin = CASES[i-1][0]*100
            target = key*100
            last = at+edge-start
            assert abs(phase_pitch(old,at)-target) < 1e-6
            assert abs(phase_pitch(old,at-1)-origin) < 1e-6
            pitch = [phase_pitch(new,k) for k in range(at-1,last+1)]
            assert abs(pitch[0]-origin) < 1e-6 and abs(pitch[1]-origin) < 1e-6
            assert max(abs(v-target) for v in pitch[-385:]) < 1e-6
            steps = [y-x for x,y in zip(pitch,pitch[1:])]
            assert all(d*(target-origin) >= -1e-6 for d in steps)
            assert max(map(abs,steps)) < .48
            measurements = {}
            for t in (-10,-5,0,5,10,60):
                source = phase_pitch(new,last+48*t)
                estimate = local_pitch(b,edge+48*t,key)
                if t >= 5:
                    assert estimate is not None and abs(estimate-source) < {5:8,10:1,60:1}[t]
                measurements[str(t)] = dict(source=source,pcm=estimate)
            rows.append(dict(index=i,phone=c,fromMidi=origin//100,toMidi=key,
                             beforeStep=abs(target-origin),afterStep=max(map(abs,steps)),
                             cents=measurements))
        assert cursor+480 == len(old) == len(new)
        assert len(rows) == 22
        for idx in (36,37,42):
            frame = states[idx]["frame"]
            part = suffix(job,states[idx],idx)
            result = continuous.render(part,job["capabilities"],continuous.PROFILES[name])
            assert base64.b64decode(result["audio"]) == pcm[2*frame:]
            assert result["checkpoints"] == states[idx:]
        (folder/"pitch.json").write_text(json.dumps(rows,indent=2),"utf8")
        for mode,data in (("before",a),("after",b)):
            gain = 2200/rms(data)
            with wave.open(str(folder/(mode+"-matched.wav")),"wb") as w:
                w.setparams((1,2,48000,0,"NONE","NONE"))
                w.writeframes(struct.pack(f"<{len(data)}h",*(round(v*gain) for v in data)))
        print(name,len(rows),max(r["afterStep"] for r in rows),flush=True)


def check(root):
    compare(root,generate(root))


if __name__ == "__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
