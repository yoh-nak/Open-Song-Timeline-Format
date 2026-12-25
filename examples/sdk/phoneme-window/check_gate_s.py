"""Release voicing before an IPA s that starts on a note gate."""
from check_late_linked import phrase, previous, template, synth, rms, Path, sys, math, json, deepcopy
from check_local_late_core import LOCAL
def sequence(source,phones,lengths,midi):
    job=phrase(source,phones,lengths,midi)
    a,b,c=lengths
    v,con,last=job["phonemes"]
    left,right=job["notes"]
    left.update(endFrame=v["endFrame"],endTick=v["end_tick"])
    right.update(startFrame=con["startFrame"],startTick=con["start_tick"])
    con.update(note_id=right["id"],resolvedNoteId=right["id"])
    for curve,t,n in zip(job["pitchCurves"],(0,a),(a,b+c)):
        curve["points"]=[dict(at=960+t+k,frame=60000+50*(t+k),value=25*math.sin(math.tau*5*(t+k)/960))
                         for k in [*range(0,n,8),n]]
    return job


GATE = LOCAL+["--gate-s-release"]


def matrix(root, flags=GATE):
    rows=[]
    for name in ("compact","extended"):
        source=template(root,name,LOCAL)
        off=source["capabilities"]
        on=template(root,name,flags)["capabilities"]
        for v in "aiueo":
            for lengths in ((24,16,48),(32,24,64),(40,36,32)):
                n,b,_=[50*k for k in lengths]
                for midi in (57,64,72):
                    job=sequence(source,v+"sa",lengths,midi)
                    x,_=synth(job,off,name)
                    y,states=synth(job,on,name)
                    assert x[:n//2]==y[:n//2]
                    def db(z):
                        return 20*math.log10(rms(z)+1e-8)
                    def jump(z):
                        levels=[db(z[i:i+288]) for i in range(n-720,n+241,48)]
                        return max(abs(a-b) for a,b in zip(levels,levels[4:]))
                    rows.append((name,v,lengths,midi,jump(x),jump(y),
                                 db(y[n:n+288])-db(x[n:n+288]),db(y[:n])-db(x[:n]),
                                 db(y[n+b:n+b+480])-db(x[n+b:n+b+480])))
    return rows

def fast(root):
    from check_vowel_vibrato import fixture, run, encode, BASE, FLAGS, COMPACT, EXTENDED
    root.mkdir(parents=True,exist_ok=True)
    song = json.loads(fixture())
    song["lyrics"]["phrases"][0]["text"] = "あさい"
    unit = song["lyrics"]["units"][0]
    unit.update(text="あさい",pronunciation="アサイ")
    unit["phonetics"][0]["symbols"] = ["a","s","a","i"]
    clip = song["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    events = perf["phonemeEvents"]
    consonant = events.pop(0)
    song["timeline"]["tempoChanges"][1]["at"]=960
    events[0].update(symbol="a",duration=32)
    consonant.update(symbol="s",start=32,duration=24,noteId="lead.1")
    events.insert(1,consonant)
    for i,(start,length) in enumerate(((0,32),(32,80),(112,2768))):
        clip["notes"][i].update(start=start,duration=length,pitch=64)
        skip = 24 if i==1 else 0
        if i:
            events[i+1].update(start=start+skip,duration=length-skip)
        perf["pitchCurves"][i]["points"] = [
            dict(at=start+t,value=25*math.sin(math.tau*5*(start+t)/960))
            for t in [*range(0,length,8),length]]
    raw = encode(song)
    (root/"fast.ostf").write_bytes(raw)
    for name,cmd in (("compact",COMPACT),("extended",EXTENDED)):
        for label,flags in (("base",LOCAL),("gate",GATE)):
            run(raw,root/(name+"-"+label),EXTENDED+BASE,
                routes={"voice.lead":cmd+FLAGS+["--short-vowels"]+flags},strict=True,mix=True)
        print(name,flush=True)

def verify(root):
    from check_palatal_flow import compare,samples
    from statistics import median
    for name in ("compact","extended"):
        old,raw,_ = previous(root/(name+"-base"),0)
        job,pcm,states = previous(root/(name+"-gate"),0)
        assert job["phonemes"]==old["phonemes"] and job["pitchCurves"]==old["pitchCurves"]
        assert [e["symbol"] for e in job["phonemes"]]==["a","s","a","i"]
        assert previous(root/(name+"-base"),1)[1]==previous(root/(name+"-gate"),1)[1]
        origin=job["pcm"]["startFrame"]
        n=job["phonemes"][1]["startFrame"]-origin
        x,y=samples(raw),samples(pcm)
        assert x[:n//2]==y[:n//2] and x!=y
        compare(root/(name+"-ab.wav"),(x,y))
        for i in (1,2,3):
            start=job["phonemes"][i]["startFrame"]
            shape=dict(job["pcm"],startFrame=start,frameCount=job["pcm"]["frameCount"]-start+origin)
            z,rs=synth(dict(job,pcm=shape,phonemes=job["phonemes"][i:],resume=states[i]),job["capabilities"],name)
            assert z==y[start-origin:] and rs==states[i:]
        for case in ("nasal","different","brief","gap","namespace"):
            test=sequence(old,"ama" if case=="nasal" else "asa",
                          (32,7 if case=="brief" else 24,64),64)
            if case=="different":
                test["phonemes"][1]["unit_id"]="other"
            if case=="gap":
                test["phonemes"][0]["endFrame"]-=1
            if case=="namespace":
                test["phonemes"][1]["namespace"]="other"
            assert synth(test,old["capabilities"],name)==synth(test,job["capabilities"],name),case
        print(name,"resumes and bypasses PASS",flush=True)
    rows=matrix(root)
    improved=sum(r[5]<r[4] for r in rows)
    assert len(rows)==90 and improved>=88 and max(r[5]-r[4] for r in rows)<.35
    assert all(-4<r[6]<0 and abs(r[7])<1.2 and abs(r[8])<1 for r in rows)
    print(improved,[median(r[i] for r in rows) for i in range(4,9)])
    (root/"measurements.json").write_text(json.dumps(rows,indent=2),encoding="utf8")


if __name__=="__main__":
    root=Path(sys.argv[1])
    fast(root)
    verify(root)
