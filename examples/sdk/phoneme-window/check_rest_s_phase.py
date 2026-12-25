"""Measure 1 ms /s/ edits at a reset and check actual two-voice restarts."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys

from check_short_flat_entry import (FLAGS, HOST, cast, previous, probe, render, PROFILES,
                                    bounce, samples, preview, suffix, level, _period)


def check(root):
    root.mkdir(parents=True)
    source = json.loads((HOST/"mixed.ostf").read_bytes())
    source["timeline"]["tempoChanges"][1]["at"] = 2700
    clip = source["tracks"][0]["clips"][0]
    clip["notes"][2]["pitch"] = 52
    perf = clip["vocalPerformances"][0]
    perf["phonemeEvents"][3].update(start=1910,duration=10)
    raw = json.dumps(source,ensure_ascii=False).encode()
    rows = []
    for singer in ("extended","compact-wide"):
        options = cast(singer)
        options["default"].extend(FLAGS+["--s-i-cycle-crest","--s-i-bend-crest",
                                         "--s-i-offset-crest","--s-flat-entry","--brief-s"])
        folder = root/singer
        for name in ("before","after"):
            if name=="after":
                options["default"].append("--rest-s-phase")
            reports,audit = bounce(raw,folder/name,start_frame=12000,**options,
                                   reuse=folder/"before" if name=="after" else None)
            assert reports,audit
            if name=="after":
                assert [r["mode"] for r in reports]==["full","reused"]
            preview(folder/(name+".wav"), samples(folder/name))
        job,pcm,points = previous(folder/"after",0)
        old,dry,_ = previous(folder/"before",0)
        a,b = old["capabilities"],job["capabilities"]
        assert a["timing"]==b["timing"] and b["restSPhase"]
        assert previous(folder/"after",1)==previous(folder/"before",1)
        start,edge = [points[i]["frame"]-job["pcm"]["startFrame"] for i in (3,4)]
        assert edge-start==500 and pcm[2*start:2*edge]==dry[2*start:2*edge]
        assert pcm[2*edge:]!=dry[2*edge:]
        for idx in (3,4):
            pos = points[idx]["frame"]-job["pcm"]["startFrame"]
            answer = render(suffix(job,points[idx],idx),b,PROFILES[singer])
            assert base64.b64decode(answer["audio"])==pcm[2*pos:]
            assert answer["checkpoints"]==points[idx:]
        for name in ("before","after"):
            x = samples(folder/name)
            obs = _period(x[edge+1920:edge+4800])
            cents = 1200*math.log2(obs["measuredHz"]/440)+1700
            print(singer,name,"cents",round(cents,3),flush=True)
            assert abs(cents)<2
        # Retain a live incoming oscillator for a connected /s/.
        linked = deepcopy(job)
        linked["phonemes"] = linked["phonemes"][2:5]
        linked["phonemes"][0]["endFrame"] = linked["phonemes"][1]["startFrame"]
        linked["pcm"].update(startFrame=48000,frameCount=76500)
        assert render(linked,a,PROFILES[singer])["audio"]==render(linked,b,PROFILES[singer])["audio"]
        for pitch in (52,60,72):
            for vowel in "ai":
                req=deepcopy(job)
                req["phonemes"][4]["symbol"]=vowel
                levels=[]
                for caps in (a,b):
                    sequence=[]
                    for ms in range(1,14):
                        x=probe(req,pitch,48*ms,caps,singer,bend=0)
                        sequence.append(level(x[:288])-level(x[1920:4800]))
                    levels.append(sequence)
                rows.append([singer,pitch,vowel,*levels])
    (root/"levels.json").write_text(json.dumps(rows,indent=2),encoding="utf8")
    verify_levels(rows)


def verify_levels(rows):
    assert len(rows) == 12
    def steps(values):
        assert len(values) == 13
        return [abs(u-v) for u,v in zip(values,values[1:])]
    for singer,pitch,vowel,old,new in rows:
        assert sum(steps(new)) < sum(steps(old)), (singer,pitch,vowel)
    for index in (3,4):
        changes = [step for row in rows for step in steps(row[index])]
        print("mean and max dB",sum(changes)/len(changes),max(changes))


if __name__ == "__main__":
    check(Path(sys.argv[1]))
