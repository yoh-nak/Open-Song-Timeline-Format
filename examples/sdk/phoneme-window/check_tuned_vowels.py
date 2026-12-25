"""Inspect adjacent vowel nuclei with explicit note-onset tuning."""
from copy import deepcopy
from pathlib import Path
import json
import math
import struct
import sys
from tempfile import TemporaryDirectory
import wave

from check_short_offset import MS, cast, negotiate, synth, rms


def caps(enabled=False):
    cmd = cast("extended")["default"]+["--vowel-blend","--short-vowels","--vowel-level"]
    if enabled:
        cmd.append("--tuned-vowel-level")
    return negotiate.exchange(cmd,dict(protocol=negotiate._VERSION,operation="capabilities"))


def phrase(text,midi,ms,cents):
    n = ms*MS
    notes,phones,curves,units = [],[],[],[]
    for i,v in enumerate(text):
        start,end = n*i,n*(i+1)
        name = f"n{i}"
        notes.append(dict(id=name,midi=midi,startFrame=start,endFrame=end))
        units.append(dict(id=name,phraseId="p"))
        phones.append(dict(id=f"p{i}",unit_id=name,resolvedNoteId=name,alphabet="ipa",
                           symbol=v,startFrame=start,endFrame=end))
        if cents is not None:
            curves.append(dict(id=f"c{i}",targetNoteId=name,unit="cents",interpolation="step",
                               points=[dict(frame=start,value=cents)]))
    return dict(requestId="probe",voice=dict(id="voice.lead"),notes=notes,pitchCurves=curves,
                units=units,phonemes=phones,
                pcm=dict(startFrame=0,frameCount=len(text)*n,rateHz=48000,channels=1,format="s16le"))


def levels(x,edge):
    return [20*math.log10(rms(x[k:k+10*MS])) for k in range(edge-30*MS,edge-10*MS+1,MS)]


def wobble(db):
    return max(abs(v-(db[0]+(db[-1]-db[0])*i/(len(db)-1))) for i,v in enumerate(db))


def harmonic_shape(x,hz):
    # Relative power of the first six harmonics in the outgoing 30 ms.
    window = [a*(1-math.cos(math.tau*i/len(x))) for i,a in enumerate(x)]
    powers = []
    for k in range(1,7):
        omega = math.tau*hz*k/48000
        c = sum(v*math.cos(omega*i) for i,v in enumerate(window))
        s = sum(v*math.sin(omega*i) for i,v in enumerate(window))
        powers.append(c*c+s*s)
    return [p/sum(powers) for p in powers]


def guards():
    dry,wet = caps(),caps(True)
    for case in ("plain","moving","late","gap","same"):
        j = phrase("oa" if case!="same" else "oo",76,64,25)
        if case=="plain":
            j["pitchCurves"]=[]
        if case=="moving":
            j["pitchCurves"][0]["points"].append(dict(frame=48*MS,value=35))
        if case=="late":
            j["pitchCurves"][1]["points"][0]["frame"]+=1
        if case=="gap":
            j["phonemes"][0]["endFrame"]-=1
        assert synth(j,dry)==synth(j,wet),case
    print("five guards PASS",flush=True)


def matrix(root):
    dry,wet = caps(),caps(True)
    assert dry["timing"]==wet["timing"] and wet["tunedVowelLevel"]
    rows = []
    for midi in (60,69,76):
        for text in ("aiɯa","ieoa","ɯaie"):
            for ms in (48,64,96):
                for cents in (0,25):
                    job = phrase(text,midi,ms,cents)
                    x,old = synth(job,dry)
                    y,states = synth(job,wet)
                    assert old==states and max(map(abs,y))<32767
                    n = ms*MS
                    assert x[3*n:]==y[3*n:]
                    for i in (1,2,3):
                        edge = i*n
                        assert x[edge-n:edge-30*MS]==y[edge-n:edge-30*MS]
                        a,b = (wobble(levels(z,edge)) for z in (x,y))
                        assert b<=a+1e-5,(midi,text,ms,cents,i,a,b)
                        share = 0.
                        if a!=b:
                            h = [harmonic_shape(z[edge-30*MS:edge],440*2**((midi-69+cents/100)/12)) for z in (x,y)]
                            share = max(abs(u-v) for u,v in zip(*h))
                        rows.append(dict(midi=midi,text=text,ms=ms,cents=cents,index=i,dry=a,wet=b,shareDelta=share))
                    shape = dict(job["pcm"],startFrame=n,frameCount=3*n)
                    resumed,rs = synth(
                        dict(job,pcm=shape,resume=states[1],phonemes=job["phonemes"][1:]),wet)
                    assert resumed==y[n:] and rs==states[1:]
        print(midi,len(rows),sum(r["dry"]>r["wet"] for r in rows),flush=True)
    assert any(r["dry"]-r["wet"]>.5 for r in rows)
    (root/"joins.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2),"utf8")


def vowel_score():
    from check_bound_singer import HOST
    score = json.loads((HOST/"mixed.ostf").read_bytes())
    score["timeline"]["tempoChanges"] = [dict(at=0,bpm=125),dict(at=1216,bpm=60)]
    score["lyrics"]["phrases"][0]["text"] = "いえおあい"
    for unit,v,kana,reading in zip(score["lyrics"]["units"],"ieoai","いえおあい","イエオアイ",strict=True):
        unit.update(text=kana,pronunciation=reading,phonetics=[dict(alphabet="ipa",language="ja",symbols=[v])])
    for track,midi in zip(score["tracks"],(76,64),strict=True):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        perf["phonemeEvents"] = []
        perf["pitchCurves"] = []
        tick = 0
        for i,(note,v,length) in enumerate(zip(clip["notes"],"ieoai",(128,128,64,64,288),strict=True)):
            note.update(start=tick,duration=length,pitch=midi)
            perf["phonemeEvents"].append(dict(id="p."+note["id"],unitId=score["lyrics"]["units"][i]["id"],
                noteId=note["id"],alphabet="xsampa",symbol=v,start=tick,duration=length))
            perf["pitchCurves"].append(dict(id="c."+note["id"],targetNoteId=note["id"],
                unit="cents",interpolation="step",points=[dict(at=tick,value=25)]))
            tick += length
        clip["duration"] = tick
    return score


def duet(root):
    from xsampa_host import render
    score = vowel_score()
    source = json.dumps(score,ensure_ascii=False).encode()
    from timed_notation import transcribe
    ids = [u["id"] for u in score["lyrics"]["units"]]
    ipa, issues = transcribe(score,ids,"xsampa","ipa")
    assert not issues and transcribe(ipa,ids,"ipa","xsampa")==(score,[])
    (root/"vowels.ostf").write_bytes(source)
    opts = cast("extended")
    opts["default"].extend(["--vowel-blend","--short-vowels","--vowel-level"])
    for name in ("dry","wet","fresh"):
        if name=="wet":
            opts["default"].append("--tuned-vowel-level")
        data = json.dumps(ipa,ensure_ascii=False).encode() if name=="fresh" else source
        reports,audit = render(data,root/name,pitch_plan=True,**opts,
                               reuse=root/"dry" if name=="wet" else None)
        assert not audit["diagnostics"] and len(audit["conversions"])==(0 if name=="fresh" else 10)
        assert [e["startFrame"] for e in audit["eventLinks"]["voice.lead"]] == [23040,26112,29184,32384,35584]
        if name=="wet":
            assert [r["mode"] for r in reports]==["full","reused"]
    for f in ("0.wav","1.wav","mix.wav"):
        data = (root/"wet"/f).read_bytes()
        assert data==(root/"fresh"/f).read_bytes()
        assert (data==(root/"dry"/f).read_bytes())==(f=="1.wav")
    readings = []
    for name in ("dry","wet"):
        with wave.open(str(root/name/"0.wav"),"rb") as w:
            frames = w.getnframes()
            x = struct.unpack(f"<{frames}h",w.readframes(frames))
        gain = 2200/rms(x)
        with wave.open(str(root/(name+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack(f"<{len(x)}h",*(round(v*gain) for v in x)))
        readings.append([wobble(levels(x,k)) for k in (3072,6144,9344,12544)])
        print(name,frames,readings[-1],flush=True)
    assert all(a>b for a,b in zip(*readings))


def check(root):
    root.mkdir(parents=True,exist_ok=True)
    guards()
    matrix(root)
    duet(root)
    print("tuned vowels PASS")


if __name__=="__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]).resolve())
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
