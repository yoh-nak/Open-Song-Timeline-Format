"""Switch host-selected singers on one mixed-language, two-voice score."""
from pathlib import Path
import json
import math
import statistics
import struct
import sys
import wave

from check_formant_bank import BANK, HOST, PIN, TABLE, cast, render
from bank_route import registered_bank_route
from check_nasal_release_pitch import matched, rms, local_pitch
from timed_notation import transcribe


def score():
    doc=json.loads((HOST/"mixed.ostf").read_bytes())
    doc["timeline"]["tempoChanges"]=[dict(at=0,bpm=125),dict(at=3840,bpm=60)]
    lyrics=doc["lyrics"]
    units,links=[],[]
    phrase=lyrics["phrases"][0]
    for i in range(21):
        c="mn"[(i//2)%2] if i else ""
        v="aieoɯ"[i%5]
        kana={"":"", "m":"まみめもむ","n":"なにねのぬ"}
        text=kana[c][i%5] if c else "あ"
        lang="ja"
        if c+v=="mi":
            lang,text=("en","me") if i==1 else ("es","mi")
        if c+v=="no":
            lang,text="es","no"
        reading=chr(ord(text)+96) if lang=="ja" else text
        units.append(dict(id=f"unit.{i}",phraseId=phrase["id"],text=text,pronunciation=reading,
                          phonetics=[dict(alphabet="ipa",language=lang,symbols=list(c+v))]))
    phrase["text"]=" ".join(u["text"] for u in units)
    lyrics.update(units=units,alignments=links)
    for track in doc["tracks"]:
        clip=track["clips"][0]
        perf=clip["vocalPerformances"][0]
        notes,events,curves=[],[],[]
        at=0
        for i,u in enumerate(units):
            length=480 if i<6 else 240
            name=track["id"]+f".{i}"
            key=(74 if i%2 else 69)-(0 if track["id"]=="lead" else 12)
            notes.append(dict(id=name,start=at,duration=length,pitch=key))
            links.append(dict(id="link."+name,voiceId=perf["voiceId"],noteIds=[name],unitIds=[u["id"]]))
            symbols=u["phonetics"][0]["symbols"]
            common=dict(alphabet="ipa",unitId=u["id"],noteId=name)
            delay=0
            if i:
                # One step of 12.5 ms spans 25 ticks before the tempo change and 12 after.
                steps=(i-1)%3+1
                lead=steps*(25 if i<=6 else 12)
                delay=(4-steps)*(25 if i<6 else 12)
                events[-1]["duration"]-=lead
                events.append(dict(common,id="pre."+name,symbol=symbols[0],start=at-lead,duration=lead+delay))
            events.append(dict(common,id="p."+name,symbol=symbols[-1],start=at+delay,duration=length-delay))
            value=50 if i%2 else -50
            curves.append(dict(id="c."+name,targetNoteId=name,unit="cents",interpolation="linear",
                               points=[dict(at=at,value=value),dict(at=at+length,value=-value)]))
            at+=length
        clip.update(notes=notes,duration=at)
        perf.update(phonemeEvents=events,pitchCurves=curves)
    return doc


def bank_selection():
    # The session stores only identities. The host owns the local file registry.
    return dict(format="offline-singer/1",
                singer=dict(id="alto.demo",version="1",sha256=TABLE), model=None,
                voicebank=dict(id="local.formants.alto",version="1",sha256=PIN))


def reject():
    for component in ("singer","voicebank"):
        for field in ("id","version","sha256"):
            request=bank_selection()
            request[component][field]="0"*64 if field=="sha256" else "stale"
            try:
                registered_bank_route(request,{PIN:BANK})
            except ValueError as exc:
                expected=("voicebank not registered" if (component,field)==("voicebank","sha256")
                          else "registered singer identity mismatch")
                assert str(exc)==expected
            else:
                raise AssertionError((component,field))
    for field,value in (("path","untrusted.json"),("model",{"id":"unavailable"})):
        try:
            registered_bank_route(dict(bank_selection(),**{field:value}),{PIN:BANK})
        except ValueError as exc:
            assert str(exc)=="registered singer identity mismatch"
        else:
            raise AssertionError(field)


def route(singer,blend):
    if singer=="alto.demo":
        options=cast("extended")
        command,identity=registered_bank_route(bank_selection(),{PIN:BANK})
        options["default"]=command
        options["singer_bindings"]["voice.lead"]=identity
    else:
        options=cast(singer)
    flags=["--nasal-m","--nasal-n","--nasal-slide","--nasal-curve",
           "--cross-note-nasal","--cross-note-bend","--bent-nasal-body","--nasal-gate-line"]
    options["default"].extend(flags+(["--nasal-blend"] if blend else []))
    options["routes"]["voice.lower"].extend(flags+["--nasal-blend"])
    return options


def measurements(folder, links):
    with wave.open(str(folder/"0.wav"),"rb") as w:
        assert w.getparams()[:4]==(1,2,48000,249600)
        x=struct.unpack("<249600h",w.readframes(249600))
    matched(folder/"matched.wav",x)
    rows=[]
    for i,e in enumerate(links[1::2],1):
        gate=23040+min(i,6)*11520+max(i-6,0)*12000
        lead=600*((i-1)%3+1)
        assert (e["startFrame"],e["endFrame"])==(gate-lead,gate-lead+2400)
        end=e["endFrame"]-23040
        bend=50 if i%2 else -50
        cents=(7400 if i%2 else 6900)+bend*(1-2*(2400-lead-384)/(11520 if i<6 else 12000))
        pitch=local_pitch(x,end-384,cents/100)
        contrast=abs(20*math.log10(rms(x[end:end+288])/rms(x[end-288:end])))
        rows.append(dict(i=i,expected=cents,error=None if pitch is None else abs(pitch-cents),
                         contrast=contrast))
    return rows


def check(root):
    reject()
    doc=score()
    xs,issues=transcribe(doc,[u["id"] for u in doc["lyrics"]["units"]],"ipa","xsampa")
    assert not issues
    data=json.dumps(xs,ensure_ascii=False).encode()
    root.mkdir(parents=True)
    (root/"mixed.ostf").write_bytes(data)
    assert transcribe(xs,[u["id"] for u in doc["lyrics"]["units"]],"xsampa","ipa")==(doc,[])
    previous=None
    reference=None
    table={}
    for singer in ("extended","compact-wide","alto.demo"):
        table[singer]={}
        for mode in ("sweep","blend"):
            folder=root/(singer+"-"+mode)
            opts=route(singer,mode=="blend")
            reports,audit=render(data,folder,pitch_plan=True,reuse=previous,**opts)
            assert len(audit["conversions"])==82 and not audit["diagnostics"]
            assert audit["singerBindings"]==opts["singer_bindings"]
            assert [r["mode"] for r in reports]==["full","reused" if previous else "full"]
            if previous:
                assert (previous/"1.wav").read_bytes()==(folder/"1.wav").read_bytes()
                assert (previous/"0.wav").read_bytes()!=(folder/"0.wav").read_bytes()
            if reference is None:
                reference=audit["eventLinks"]
            assert audit["eventLinks"]==reference
            for r in reports:
                assert r["outputPcm"]==dict(startFrame=23040,frameCount=249600,rateHz=48000,
                                             format="s16le",channels=1)
                assert r["singerBinding"]==opts["singer_bindings"][r["voiceId"]]
            rows=measurements(folder,reference["voice.lead"])
            table[singer][mode]=rows
            valid=[r["error"] for r in rows if r["error"] is not None]
            print(singer,mode,len(valid),statistics.median(valid),max(valid),
                  statistics.median(r["contrast"] for r in rows),flush=True)
            previous=folder
    for modes in table.values():
        pairs=[(a["error"],b["error"]) for a,b in zip(modes["sweep"],modes["blend"],strict=True)
               if a["error"] is not None]
        assert all(r["error"] is not None and r["error"]<10 for r in modes["blend"])
        assert len(pairs)>=15 and sum(b<a for a,b in pairs)>=15
    # Change only the singer, keeping all synthesis options and the score identical.
    for singer in ("extended","compact-wide","alto.demo"):
        dest=root/("switch-"+singer)
        reports,audit=render(data,dest,pitch_plan=True,reuse=previous,**route(singer,True))
        assert [r["mode"] for r in reports]==["full","reused"]
        assert audit["eventLinks"]==reference
        for name in ("0.wav","1.wav","mix.wav"):
            audio=(dest/name).read_bytes()
            assert audio==(root/(singer+"-blend")/name).read_bytes()
            assert (audio==(previous/name).read_bytes())==(name=="1.wav")
        previous=dest
        print(singer,"switch PASS",flush=True)
    (root/"comparison.json").write_text(json.dumps(table,indent=2),"utf8")
    for singer in ("alto.demo","extended","compact-wide"):
        dest=root/("fresh-"+singer)
        reports,audit=render(json.dumps(doc,ensure_ascii=False).encode(),dest,pitch_plan=True,
                             **route(singer,True))
        assert not audit["conversions"]
        for name in ("0.wav","1.wav","mix.wav"):
            assert (dest/name).read_bytes()==(root/(singer+"-blend")/name).read_bytes()
        print(singer,"fresh IPA PASS",flush=True)


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
