"""Morning Sea: an independent Japanese/Spanish duet with authored soft notes."""
from fractions import Fraction
import json
from pathlib import Path
import sys

from check_restart_batch import duet, engine, previous, read, route, run
from check_step_i_entry import SINGERS, encode, samples
from restart_host import batch, joined_score
from velocity_host import apply as velocity_only

TEXT = ("あさのうみ", "あおいそら", "Mira esa arena")
WORDS = "あ さ の う み あ お い そ ら Mi ra e sa a re na".split()
IPA = "a sa no ɯ mi a o i so ɾa mi ɾa e sa a ɾe na".split()
STARTS = (0,480,960,1440,2160,3840,4320,4800,5280,6000,7680,8160,8640,9120,9600,10080,10560)
LEAD = (62,65,67,69,65,69,70,72,69,67,65,67,69,67,65,64,62)
LOWER = (53,57,58,60,57,60,62,65,64,60,57,60,62,60,57,55,53)
TARGETS = (("voice.lead","lead.7.0"),("voice.lower","lower.12.0"))


def score():
    # Keep the container and voice identifiers, replace all musical bindings.
    data = json.loads(duet())
    data["song"]["title"] = "朝の海 · Mira esa arena"
    data["timeline"].update(tempoChanges=[dict(at=a,bpm=b) for a,b in
        ((0,112),(5280,124),(5856,108),(8640,116),(10740,104))],
        sections=[dict(id="sea",name="Morning Sea",start=0,duration=15360)])
    data["harmony"] = dict(scales=[],chords=[dict(id=f"sea.c{i}",start=a,duration=b-a,label=c)
        for i,(a,b,c) in enumerate(((0,4800,"Dm"),(4800,8640,"F"),(8640,10560,"C"),(10560,15360,"Dm")))])
    lyrics = data["lyrics"]
    lyrics.update(phrases=[dict(id=f"sea.{i}",documentId="lite.lyrics",text=text)
                           for i,text in enumerate(TEXT)],units=[],alignments=[])
    for i,(word,ipa) in enumerate(zip(WORDS,IPA,strict=True)):
        language = "ja" if i<10 else "es"
        lyrics["units"].append(dict(id=f"syllable.{i}",phraseId=f"sea.{min(i//5,2)}",
            text=word,pronunciation=word.lower(),phonetics=[
                dict(language=language,alphabet="ipa",symbols=list(ipa))]))
    for track,pitches in zip(data["tracks"],(LEAD,LOWER),strict=True):
        part = track["id"]
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        notes,phones,ids = [],[],[]
        for i,(at,midi,ipa) in enumerate(zip(STARTS,pitches,IPA,strict=True)):
            key = f"{part}.{i}"
            unit = f"syllable.{i}"
            ids.append(key)
            lyrics["alignments"].append(dict(id=f"bind.{key}",voiceId=perf["voiceId"],
                                              noteIds=[key],unitIds=[unit]))
            end = (STARTS+(11520,))[i+1] - {4:480,9:480,6:32,11:24,13:24}.get(i,0)
            note = dict(id=key,start=at,duration=end-at,pitch=midi)
            if i in (7,12):
                note["velocity"] = 64 if i==7 else 72
            notes.append(note)
            advance = 96 if len(ipa)>1 else 0
            if advance and i not in (5,10):
                phones[-1]["duration"] -= advance
            for k,symbol in enumerate(ipa):
                pre = k==0 and advance
                phones.append(dict(id=f"{key}.{k}",noteId=key,unitId=unit,alphabet="ipa",
                                   symbol=symbol,start=at-advance if pre else at,
                                   duration=advance if pre else end-at))
        clip["notes"] = notes
        perf.update(noteIds=ids,phonemeEvents=phones,pitchCurves=[
            dict(id=f"{part}.arc",targetNoteId=f"{part}.4",unit="cents",interpolation="linear",
                 points=[dict(at=t,value=v) for t,v in ((2160,0),(2520,32),(2880,0))])])
    return encode(data)


def render(root):
    from ostf_sdk import validate_core_vocal_references
    data = score()
    validate_core_vocal_references(data,1048576)
    (root/"morning-sea.ostf").write_bytes(data)
    for singer in SINGERS:
        dry = root/f"{singer}-dry"
        routes = {"voice.lower":route(singer)}
        run(data,dry,engine(True),routes=routes,strict=True,mix=True)
        print(dry.name,flush=True)
        for voice,event in TARGETS:
            ref,_ = joined_score(data,voice,event)
            path = root/f"{event}.ostf"
            if not path.exists():
                path.write_bytes(ref)
            assert path.read_bytes() == ref
            reports = run(ref,root/f"{singer}-{event}",engine(True),routes=routes,
                          strict=True,mix=True,reuse=dry)
            print(singer,event,[r["mode"] for r in reports],flush=True)
        velocity_only(data,dry,root/f"{singer}-base")


def references(root,singer):
    return [(v,e,(root/f"{e}.ostf").read_bytes(),root/f"{singer}-{e}") for v,e in TARGETS]


def process(root):
    for singer in SINGERS:
        for wet,mode in ((False,"matched"),(True,"revised")):
            report = batch(score(),root/f"{singer}-dry",root/f"{singer}-{mode}",
                           references(root,singer),recover=True,velocity=wet)
            if wet:
                for row in report["changes"]:
                    print(singer,row["eventId"],row["beforeDb"],row["afterDb"],flush=True)


def check_clock(job,data,index):
    clip = data["tracks"][index]["clips"][0]
    changes = data["timeline"]["tempoChanges"]
    def frame(tick):
        absolute = clip["start"]+tick
        total = Fraction(0)
        for k,change in enumerate(changes):
            limit = changes[k+1]["at"] if k+1 < len(changes) else absolute
            span = max(0,min(limit,absolute)-change["at"])
            total += Fraction(48000*60*span,data["ppq"]*change["bpm"])
        return round(total)
    perf = clip["vocalPerformances"][0]
    for original,rendered in ((clip["notes"],job["notes"]),(perf["phonemeEvents"],job["phonemes"])):
        for a,b in zip(original,rendered,strict=True):
            assert a["id"] == b["id"] and frame(a["start"]) == b["startFrame"]
            assert frame(a["start"]+a["duration"]) == b["endFrame"]
    for point in job["pitchCurves"][0]["points"]:
        assert frame(point["at"]) == point["frame"]


def verify(root):
    from check_falling_vowel_entry import pitch
    from check_step_i_entry import db, excerpt, packs
    from restart_host import digest, match_contour
    from velocity_host import soften
    data = json.loads(score())
    assert (root/"morning-sea.ostf").read_bytes() == score()
    trials,rows = [],[]
    for singer in SINGERS:
        dry,base,matched,new = [root/f"{singer}-{k}" for k in ("dry","base","matched","revised")]
        report = json.loads((new/"restart.json").read_bytes())
        control = json.loads((matched/"restart.json").read_bytes())
        assert control["changes"] == report["changes"] and "velocityStems" not in control
        assert report["sourceSha256"] == digest(score())
        for index,(voice,event) in enumerate(TARGETS):
            job,x,_ = previous(dry,index)
            check_clock(job,data,index)
            assert job["voice"]["id"] == voice and job["pcm"] == previous(dry,1-index)[0]["pcm"]
            origin = job["pcm"]["startFrame"]
            plain,y,z = [read(f/f"{index}.wav") for f in (base,matched,new)]
            stmt = report["velocityStems"][index]
            assert stmt["matchedPcmSha256"] == digest(y) and stmt["voiceId"] == voice
            assert report["stemPcmSha256"][index] == digest(z)
            notes = {n["id"]:n for n in data["tracks"][index]["clips"][0]["notes"]}
            assert soften(job,notes,y) == (z,stmt["changes"])
            assert [c["gainDb"] for c in stmt["changes"]] == [-4,-3]
            for c in stmt["changes"]:
                a,b = c["startFrame"]-origin+480,c["endFrame"]-origin-480
                assert abs(db(samples(z)[a:b])-db(samples(y)[a:b])-c["gainDb"]) < .001
            row = report["changes"][index]
            assert row["eventId"] == event and abs(row["afterDb"]) < abs(row["beforeDb"])
            a,b = [2*(row[k]-origin) for k in ("startFrame","endFrame")]
            assert plain[:a] == z[:a] and plain[b:] == z[b:]
            assert plain[a:b] != z[a:b]
            phones = job["phonemes"]
            gaps,consonants = [],[]
            for k,p in enumerate(phones):
                l,r = p["startFrame"]-origin,p["endFrame"]-origin
                if p["symbol"] in ("m","n","ɾ","s"):
                    assert p["endFrame"] == phones[k+1]["startFrame"]
                    assert p["endFrame"] == next(n["startFrame"] for n in job["notes"]
                                                 if n["id"] == p["resolvedNoteId"])
                    assert x[2*l:2*r] == z[2*l:2*r] and any(z[2*l:2*r])
                    consonants.append(dict(symbol=p["symbol"],frames=r-l,db=db(samples(z)[l:r])))
                if k and phones[k-1]["endFrame"] < p["startFrame"]:
                    last = phones[k-1]["endFrame"]-origin
                    assert not any(z[2*last:2*l])
                    gaps.append(l-last)
            assert len(consonants)==10 and gaps == [12857,774,10667,621,621]
            curve = job["pitchCurves"][0]["points"]
            cents = [pitch(z,q["frame"]-origin-1152,job["notes"][4]["midi"])[0] for q in curve[1:]]
            assert abs(cents[0]-32) < 2 and abs(cents[1]) < 2
            # Reapply the two stages to a resumed source, anchoring the
            # velocity envelope to the complete original vowel.
            phone, = [p for p in phones if p["id"] == event]
            edge,end = phone["startFrame"],phone["endFrame"]
            cmd = route(singer) if index else engine(True)
            raw,_ = excerpt(dry,index,edge,end,cmd)
            ref,_ = excerpt(root/f"{singer}-{event}",index,edge,end,cmd)
            restored,_ = match_contour(raw,ref,0,end-edge,recover=True)
            gate = [n for n in job["notes"] if n["id"] == phone["resolvedNoteId"]]
            partial = dict(job,notes=gate,phonemes=[phone],pcm=dict(job["pcm"],startFrame=edge,
                                                                    frameCount=end-edge))
            piece,_ = soften(partial,notes,restored)
            assert piece == z[2*(edge-origin):2*(end-origin)]
            rows.append(dict(singer=singer,voice=voice,event=event,cents=cents,gaps=gaps,
                             consonants=consonants,before=row["beforeDb"],after=row["afterDb"]))
            print(singer,event,cents,flush=True)
        u,v,mix = [samples(read(new/f"{k}.wav")) for k in (0,1,"mix")]
        assert all((l+r)//2 == m for l,r,m in zip(u,v,mix,strict=True))
        trials.extend([(singer,"lower"),(singer,"duet")])
    (root/"levels.json").write_bytes(encode(rows))
    packs(root,trials,len(mix),edge-origin)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    render(root)
    process(root)
    verify(root)
