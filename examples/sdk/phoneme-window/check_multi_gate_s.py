"""Compare global and per-event releases on one contiguous /isasa/ score."""
from check_cycle_s import LOCAL, GATE, CYCLE, Path, json, sys, synth
from check_gate_s import previous
from check_vowel_vibrato import fixture, run, encode, BASE, FLAGS, COMPACT, EXTENDED
from check_palatal_flow import compare,samples
from gate_release import select


def score():
    song = json.loads(fixture())
    song["lyrics"]["phrases"][0]["text"] = "いささ"
    unit = song["lyrics"]["units"][0]
    unit.update(text="いささ",pronunciation="イササ")
    unit["phonetics"][0]["symbols"] = ["i","s","a","s","a"]
    clip = song["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    events = perf["phonemeEvents"]
    consonant = events.pop(0)
    song["timeline"]["tempoChanges"][1]["at"]=960
    events[0].update(symbol="i",duration=24)
    consonant.update(symbol="s",start=24,duration=16,noteId="lead.1")
    events.insert(1,consonant)
    events.insert(3,dict(consonant,id="s.last",start=88,duration=20,noteId="lead.2"))
    events[-1]["symbol"]="a"
    import math
    for i,(start,length,skip) in enumerate(((0,24,0),(24,64,16),(88,2792,20))):
        clip["notes"][i].update(start=start,duration=length,pitch=64)
        events[2*i].update(start=start+skip,duration=length-skip)
        perf["pitchCurves"][i]["points"] = [
            dict(at=start+t,value=25*math.sin(math.tau*5*(start+t)/960))
            for t in [*range(0,length,8),length]]
    return encode(song)


def save(root,name,cmd,label,flags):
    return run((root/"fast.ostf").read_bytes(),root/(name+"-"+label),EXTENDED+BASE,
               routes={"voice.lead":cmd+FLAGS+["--short-vowels"]+flags},strict=True,mix=True)


def initial(root):
    root.mkdir(parents=True)
    (root/"fast.ostf").write_bytes(score())
    for name,cmd in (("compact",COMPACT),("extended",EXTENDED)):
        for label,flags in (("off",LOCAL),("gate",GATE),("cycle",CYCLE)):
            save(root,name,cmd,label,flags)
            print(name,label,flush=True)

def evaluate(root, *, render_mixed=True):
    from gate_release import plan_gates
    for name,cmd in (("compact",COMPACT),("extended",EXTENDED)):
        dirs=[root/(name+"-"+key) for key in ("off","gate","cycle","mixed")]
        takes=[previous(p,0) for p in dirs[:3]]
        ids=["s.lead","s.last"]
        plan,edges=plan_gates(takes,ids)
        assert plan=={"s.lead":"cycle","s.last":"gate"} and edges==[1200,4400]
        if render_mixed:
            save(root,name,cmd,"mixed",GATE+["--s-gate="+k+"="+v for k,v in plan.items()])
        takes.append(previous(dirs[-1],0))
        job,pcm,states=takes[-1]
        assert job["capabilities"]["sGatePlan"]==plan
        assert all(previous(p,1)[1]==previous(dirs[0],1)[1] for p in dirs[1:])
        for t,_,_ in takes[:3]:
            assert all(t[k]==job[k] for k in job if k not in ("capabilities","requestId"))
        audio=[samples(t[1]) for t in takes]
        best,costs=select(audio,edges)
        assert best==(3 if name=="compact" else 1)
        assert costs[3][1]!=costs[1][1] and costs[3][0]==costs[2][0]
        assert all(a<=b for a,b in zip(costs[best],costs[0]))
        result=dict(take=dirs[best].name,requestId=takes[best][0]["requestId"],costs=costs,
                    eventIds=ids,offsets=edges,proposed=plan)
        (root/(name+"-selection.json")).write_text(json.dumps(result,indent=2),encoding="utf8")
        compare(root/(name+"-ab.wav"),(audio[0],audio[best]))
        print(name,best,costs,flush=True)
        origin=job["pcm"]["startFrame"]
        for i,event in enumerate(job["phonemes"][1:],1):
            start=event["startFrame"]
            shape=dict(job["pcm"],startFrame=start,frameCount=job["pcm"]["frameCount"]-start+origin)
            z,rs=synth(dict(job,pcm=shape,phonemes=job["phonemes"][i:],resume=states[i]),
                       job["capabilities"],name)
            assert z==audio[-1][start-origin:] and rs==states[i:]
        for req,keys in ((takes[:3],["vowel.1"]),(takes[:3],ids*2),
                         (takes[1:],ids),([takes[0],takes[2],takes[1]],ids),
                         ([takes[0],takes[1],(takes[2][0],b"",[])],ids)):
            try:
                plan_gates(req,keys)
            except ValueError:
                continue
            raise AssertionError("accepted incompatible input")
        bad=dict(job["capabilities"],sGatePlan={"missing":"cycle"})
        try:
            synth(job,bad,name)
        except ValueError as exc:
            assert "unmatched s gate" in str(exc)
        else:
            raise AssertionError("stale event ID")


if __name__=="__main__":
    root=Path(sys.argv[1])
    initial(root)
    evaluate(root)
