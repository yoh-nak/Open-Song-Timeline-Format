"""Check an early end to the voiced release before a gate-aligned s."""
from check_gate_s import GATE, LOCAL, template, sequence, synth, rms, math, json, Path, sys
from statistics import median
from gate_release import change, select

CYCLE = GATE+["--cycle-s-release"]


def sweep(root):
    rows=[]
    for name in ("compact","extended"):
        source=template(root,name,LOCAL)
        modes=[source["capabilities"]]+[template(root,name,flags)["capabilities"]
                                        for flags in (GATE,CYCLE)]
        for midi in (52,56,60,63,65,68,71,76):
            for ticks in (22,28):
                for bend in (-60,0,60):
                    job=sequence(source,"isa",(ticks,20,48),midi)
                    for curve in job["pitchCurves"]:
                        for pt in curve["points"]:
                            pt["value"]=bend*min(1,(pt["frame"]-60000)/(50*ticks))
                    audio=[synth(job,caps,name)[0] for caps in modes]
                    assert audio[0][:25*ticks]==audio[1][:25*ticks]==audio[2][:25*ticks]
                    best,costs=select(audio,[50*ticks])
                    assert costs[best][0]<=costs[0][0]
                    rows.append((name,midi,ticks,bend,*[v[0] for v in costs],best))
    for k in (4,5,6):
        print(k,median(r[k] for r in rows),sum(r[k]>r[4] for r in rows),max(r[k]-r[4] for r in rows))
    return rows


def fast(root):
    from check_vowel_vibrato import fixture, run, encode, BASE, FLAGS, COMPACT, EXTENDED
    root.mkdir(parents=True,exist_ok=True)
    song = json.loads(fixture())
    song["lyrics"]["phrases"][0]["text"] = "いさい"
    unit = song["lyrics"]["units"][0]
    unit.update(text="いさい",pronunciation="イサイ")
    unit["phonetics"][0]["symbols"] = ["i","s","a","i"]
    clip = song["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    events = perf["phonemeEvents"]
    consonant = events.pop(0)
    song["timeline"]["tempoChanges"][1]["at"]=960
    events[0].update(symbol="i",duration=24)
    consonant.update(symbol="s",start=24,duration=16,noteId="lead.1")
    events.insert(1,consonant)
    for i,(start,length) in enumerate(((0,24),(24,64),(88,2792))):
        clip["notes"][i].update(start=start,duration=length,pitch=64)
        skip = 16 if i==1 else 0
        if i:
            events[i+1].update(start=start+skip,duration=length-skip)
        perf["pitchCurves"][i]["points"] = [
            dict(at=start+t,value=25*math.sin(math.tau*5*(start+t)/960))
            for t in [*range(0,length,8),length]]
    raw = encode(song)
    (root/"fast.ostf").write_bytes(raw)
    for name,cmd in (("compact",COMPACT),("extended",EXTENDED)):
        for label,flags in (("base",LOCAL),("gate",GATE),("cycle",CYCLE)):
            run(raw,root/(name+"-"+label),EXTENDED+BASE,
                routes={"voice.lead":cmd+FLAGS+["--short-vowels"]+flags},strict=True,mix=True)
        print(name,flush=True)

def verify(root):
    from check_gate_s import previous, matrix
    from check_palatal_flow import compare, samples
    for name in ("compact","extended"):
        dirs=[root/(name+"-"+key) for key in ("base","gate","cycle")]
        takes=[previous(p,0) for p in dirs]
        job,pcm,states=takes[2]
        for other,_,_ in takes:
            for key in ("sourceSha256","pcm","voice","pitchCurves","phonemes","notes"):
                assert other[key]==job[key]
        assert all(previous(p,1)[1]==previous(dirs[0],1)[1] for p in dirs)
        audio=[samples(t[1]) for t in takes]
        origin=job["pcm"]["startFrame"]
        n=job["phonemes"][1]["startFrame"]-origin
        assert n==1200
        best,costs=select(audio,[n])
        print(name,best,costs,flush=True)
        assert costs[best][0]<=costs[0][0]
        (root/(name+"-selection.json")).write_text(json.dumps(
            dict(take=dirs[best].name,frame=origin+n,costs=costs)),encoding="utf8")
        compare(root/(name+"-ab.wav"),audio[1:])
        for i in (1,2,3):
            start=job["phonemes"][i]["startFrame"]
            shape=dict(job["pcm"],startFrame=start,frameCount=job["pcm"]["frameCount"]-start+origin)
            z,rs=synth(dict(job,pcm=shape,phonemes=job["phonemes"][i:],resume=states[i]),job["capabilities"],name)
            assert z==audio[2][start-origin:] and rs==states[i:]
    test = [3000]*720+[1000]*720
    smooth = [2000]*1440
    assert select([test,[0]*1440],[720])[0]==0
    assert select([test+smooth,smooth+test],[720,2160])[0]==0
    assert select([test+smooth,smooth+smooth],[720,2160])[0]==1
    rows=matrix(root,CYCLE)
    print("original",len(rows),sum(r[5]<r[4] for r in rows),median(r[5] for r in rows),flush=True)
    assert len(rows)==90 and all(r[5]<r[4] for r in rows)
    extra=sweep(root)
    assert len(extra)==96
    (root/"measurements.json").write_text(json.dumps(dict(original=rows,extra=extra)),encoding="utf8")


if __name__=="__main__":
    root=Path(sys.argv[1])
    fast(root)
    verify(root)
