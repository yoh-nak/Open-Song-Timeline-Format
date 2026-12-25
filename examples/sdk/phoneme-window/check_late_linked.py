"""Short IPA vowels after an onset inside the same note, with unequal gates."""
from check_linked_vowels import (LINK, template, previous, synth, difference, edge, rms,
                                 deepcopy, Path, sys, math, json)

LATE = LINK + ["--late-linked-core"]


def phrase(source,phones,lengths,midi):
    job = deepcopy(source)
    job["pcm"].update(startFrame=60000,frameCount=sum(lengths)*50)
    job["notes"] = job["notes"][-2:]
    job["phonemes"] = job["phonemes"][-3:]
    job["pitchCurves"] = job["pitchCurves"][-2:]
    onset,vowel,last = lengths
    for i,(offset,size) in enumerate(((0,onset+vowel),(onset+vowel,last))):
        start = 60000+50*offset
        job["notes"][i].update(midi=midi,startFrame=start,endFrame=start+50*size,
                               startTick=1920+offset,endTick=1920+offset+size)
        job["pitchCurves"][i]["points"] = [
            dict(at=960+offset+t,frame=start+50*t,
                 value=25*math.sin(math.tau*5*(offset+t)/960)) for t in [*range(0,size,8),size]]
    offset = 0
    for i,(symbol,size) in enumerate(zip(phones,lengths,strict=True)):
        note = job["notes"][int(i==2)]["id"]
        job["phonemes"][i].update(symbol=symbol,startFrame=60000+50*offset,
            endFrame=60000+50*(offset+size),start_tick=1920+offset,end_tick=1920+offset+size,
            clip_offset_tick=960+offset,note_id=note,resolvedNoteId=note)
        offset += size
    return job


def matrix(root, enabled=LATE):
    rows = []
    for name in ("compact","extended"):
        source = template(root,name,LINK)
        off = source["capabilities"]
        on = template(root,name,enabled)["capabilities"]
        for phones in ("mai","mie","mou","sai","sue","seo"):
            for lengths in ((12,24,48),(24,32,20),(36,40,24),(16,28,64)):
                p,n,_ = [50*v for v in lengths]
                for midi in (57,64):
                    job = phrase(source,phones,lengths,midi)
                    x,old = synth(job,off,name)
                    y,states = synth(job,on,name)
                    assert old==states
                    assert x[:p]==y[:p] and x[p+n:]==y[p+n:]
                    margins = [max(abs(a-b) for a,b in zip(x[k:k+288],y[k:k+288]))
                               for k in (p,p+n-288)]
                    hold = deepcopy(job)
                    hold["phonemes"][-1]["symbol"] = phones[1]
                    ref,_ = synth(hold,off,name)
                    a,b = [difference(w[p:],n,midi,ref[p:]) for w in (x,y)]
                    rows.append((name,phones,lengths,midi,a,b,edge(y,p+n)-edge(x,p+n),
                                 20*math.log10(rms(y[p:p+n])/rms(x[p:p+n])),*margins))
    return rows

def fast(root, enabled=LATE):
    from check_vowel_vibrato import fixture, run, encode, BASE, FLAGS, COMPACT, EXTENDED
    root.mkdir(parents=True,exist_ok=True)
    song = json.loads(fixture())
    song["lyrics"]["phrases"][0]["text"] = "いまい"
    unit = song["lyrics"]["units"][0]
    unit.update(text="いまい",pronunciation="イマイ")
    unit["phonetics"][0]["symbols"] = ["i","m","a","i"]
    clip = song["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    events = perf["phonemeEvents"]
    consonant = events.pop(0)
    consonant.update(start=960,duration=24,noteId="lead.1")
    events.insert(1,consonant)
    for i,(start,length) in enumerate(((960,56),(1016,1864)),1):
        clip["notes"][i].update(start=start,duration=length,pitch=64)
        skip = 24 if i==1 else 0
        events[i+1].update(start=start+skip,duration=length-skip)
        perf["pitchCurves"][i]["points"] = [
            dict(at=start+t,value=25*math.sin(math.tau*5*(start+t-960)/960))
            for t in [*range(0,length,8),length]]
    perf["pitchCurves"][0]["points"][-1]["value"] = 0
    raw = encode(song)
    (root/"fast.ostf").write_bytes(raw)
    for name,cmd in (("compact",COMPACT),("extended",EXTENDED)):
        for label,flags in (("base",LINK),("late",enabled)):
            run(raw,root/(name+"-"+label),EXTENDED+BASE,
                routes={"voice.lead":cmd+FLAGS+["--short-vowels"]+flags},strict=True,mix=True)
        print(name,flush=True)

def verify(root):
    from check_palatal_flow import compare, samples
    for name in ("compact","extended"):
        before,after = [root/(name+"-"+label) for label in ("base","late")]
        old,raw,prior = previous(before,0)
        job,pcm,states = previous(after,0)
        assert prior==states and previous(before,1)[1]==previous(after,1)[1]
        assert [ev["symbol"] for ev in job["phonemes"]]==["i","m","a","i"]
        origin = job["pcm"]["startFrame"]
        x,y = samples(raw),samples(pcm)
        start,end = 61200-origin,62800-origin
        assert x!=y and x[:start]==y[:start] and x[end:]==y[end:]
        compare(root/(name+"-ab.wav"),(x,y))
        for i,frame in enumerate((60000,61200,62800),1):
            shape = dict(job["pcm"],startFrame=frame,frameCount=job["pcm"]["frameCount"]-frame+origin)
            resumed = dict(job,resume=states[i],pcm=shape,phonemes=job["phonemes"][i:])
            z,rs = synth(resumed,job["capabilities"],name)
            assert z==y[frame-origin:] and rs==states[i:]
        print(name,"three resumes PASS",flush=True)


def guards(root):
    for name in ("compact","extended"):
        old = previous(root/(name+"-base"),0)[0]
        new = previous(root/(name+"-late"),0)[0]
        for case in ("same","step","jump","unassigned","onGate","long"):
            job = phrase(old,"mai",(24,64 if case=="long" else 32,24),64)
            vowel = job["phonemes"][1]
            if case=="same":
                job["phonemes"][-1]["symbol"]="a"
            elif case=="step":
                job["pitchCurves"][0]["interpolation"]="step"
            elif case=="jump":
                job["pitchCurves"][1]["points"][0]["value"]+=1
            elif case=="unassigned":
                vowel["note_id"]=None
            elif case=="onGate":
                job["phonemes"].pop(0)
                vowel.update(startFrame=60000,start_tick=1920,clip_offset_tick=960)
            assert synth(job,old["capabilities"],name)==synth(job,new["capabilities"],name),case


def report(root):
    from statistics import median
    rows = matrix(root)
    assert len(rows)==96
    assert all(a>b and abs(d)<.1 and abs(g)<.7 and head<=2
               for _,_,_,_,a,b,d,g,head,tail in rows)
    print("median",*[median(row[i] for row in rows) for i in (4,5)])
    print("max",*[max(abs(row[i]) for row in rows) for i in (6,7,8,9)])
    print("margin differences",sum(any(row[8:]) for row in rows))
    (root/"measurements.json").write_text(json.dumps(rows,indent=2),encoding="utf8")


if __name__=="__main__":
    root = Path(sys.argv[1])
    fast(root)
    verify(root)
    guards(root)
    report(root)
