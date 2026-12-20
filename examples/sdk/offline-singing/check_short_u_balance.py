"""Matched /su/ renders and a controlled phone, register and duration sweep."""
import base64
from copy import deepcopy
import json
from pathlib import Path
from statistics import mean
import sys

from check_short_u import (compare, continuous, db, encode, flags, onset, previous,
                           read_stem, run, samples, song, suffix)


def phrase(midi, edit=False, rest=0):
    data = json.loads(song(edit,rest))
    data["tracks"][0]["clips"][0]["notes"][4]["pitch"] = midi
    return encode(data)


def sweep(root,name):
    # Engine-level probes only. Keep the start checkpoint and the next
    # vowel's clock fixed, borrowing duration from the intervening stop.
    jobs = [previous(root/(name+"-"+label),0) for label in ("dry","old","new")]
    job,_,states = jobs[-1]
    part = suffix(job,states[8],8)
    edge = states[9]["frame"]-states[8]["frame"]
    for left,right in (("s","k"),("s","t"),("t","k")):
        for midi in (60,62,64,65,67,69):
            for ticks in (72,80,96,112):
                request = deepcopy(part)
                request["notes"][4]["midi"] = midi
                request["phonemes"] = request["phonemes"][:3]
                first,u,last = request["phonemes"]
                first["symbol"],last["symbol"] = left,right
                size = 15*ticks
                last["startFrame"] = u["endFrame"] = u["startFrame"]+size
                last["start_tick"] = u["end_tick"] = u["start_tick"]+ticks
                last["clip_offset_tick"] = u["clip_offset_tick"]+ticks
                request["pcm"]["frameCount"] = last["endFrame"]-first["startFrame"]
                def emit(caps):
                    answer = continuous.render(dict(request,capabilities=caps),caps,continuous.PROFILES[name])
                    return samples(base64.b64decode(answer["audio"])),answer["checkpoints"]
                (dry,_),(a,st),(b,pts) = [emit(j["capabilities"]) for j,_,_ in jobs]
                end = edge+size
                assert st==pts and a[:edge+480]==b[:edge+480] and a[end:]==b[end:]
                assert max(map(abs,b))<32767
                if left=="t":
                    assert dry==a==b
                    continue
                reference = db(dry[edge:end])
                yield dict(singer=name,nextPhone=right,midi=midi,ticks=ticks,
                           before=db(a[edge:end])-reference,after=db(b[edge:end])-reference,
                           onsetBefore=onset(a,edge),onsetAfter=onset(b,edge))


def verify(root):
    root.mkdir(parents=True)
    results = []
    for name,midi in (("extended",64),("compact",65)):
        data = phrase(midi)
        (root/(name+".ostf")).write_bytes(data)
        cmd = flags(name)+["--short-s-curve","--short-u-resonance","--short-u-balance"]
        dry,old,new = [root/(name+"-"+s) for s in ("dry","old","new")]
        for folder,engine in ((dry,cmd[:-2]),(old,cmd[:-1]),(new,cmd)):
            run(data,folder,engine,strict=True,mix=True)
        for voice in (0,1):
            before,a,states = previous(old,voice)
            job,b,points = previous(new,voice)
            assert states==points and before["capabilities"]["engineId"]!=job["capabilities"]["engineId"]
            for key in ("notes","phonemes","pitchCurves","pcm","sourceSha256"):
                assert before[key]==job[key]
            edge = 36800-job["pcm"]["startFrame"]
            assert a[:2*(edge+480)]==b[:2*(edge+480)] and a[2*(edge+1200):]==b[2*(edge+1200):]
            assert (a==b)==(voice==1)
            part = suffix(job,points[9],9)
            answer = continuous.render(part,job["capabilities"],continuous.PROFILES[name])
            assert base64.b64decode(answer["audio"])==b[2*edge:] and answer["checkpoints"]==points[9:]
        for label,file in (("lead","0.wav"),("mix","mix.wav")):
            compare(root/f"{name}-{label}.wav",[read_stem(d/file) for d in (old,new)])
        if name=="extended":
            base = root/"rest"
            run(phrase(midi,rest=960),base,cmd,strict=True,mix=True)
            data = phrase(midi,True,960)
            report = run(data,root/"partial",cmd,strict=True,mix=True,reuse=base)
            assert [r["mode"] for r in report]==["partial","reused"]
            run(data,root/"fresh",cmd,strict=True,mix=True)
            for voice in (0,1):
                assert previous(root/"partial",voice)==previous(root/"fresh",voice)
            assert (root/"partial/mix.wav").read_bytes()==(root/"fresh/mix.wav").read_bytes()
        rows = list(sweep(root,name))
        assert len(rows)==48
        results.extend(rows)
        print(name,[(mean(abs(r[k]) for r in rows),max(abs(r[k]) for r in rows))
                    for k in ("before","after")],flush=True)
        assert mean(abs(r["after"]) for r in rows)<mean(abs(r["before"]) for r in rows)
    (root/"measurements.json").write_bytes(encode(results))


if __name__=="__main__":
    verify(Path(sys.argv[1]))
