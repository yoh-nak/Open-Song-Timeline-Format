"""Probe short, tuned octave crossings on two closed vowels."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
import wave

from check_bound_singer import cast
from check_nasal_legato import rms
import continuous
import negotiate

MS = 48
EDGE = 100*MS


def caps(level):
    cmd = cast("extended")["default"]+["--legato","--held-offset-slide"]
    if level:
        cmd.append("--held-slide-level")
    return negotiate.exchange(cmd,dict(protocol=negotiate._VERSION,operation="capabilities"))


def pair(vowel,sign,length):
    notes,phones,curves = [],[],[]
    pitches = [(62,0),(75,50)][::sign]
    for i,(start,end) in enumerate(((EDGE-length,EDGE),(EDGE,EDGE+60*MS))):
        name = f"n{i}"
        midi,cents = pitches[i]
        notes.append(dict(id=name,midi=midi,startFrame=start,endFrame=end))
        phones.append(dict(id=f"p{i}",unit_id="u",resolvedNoteId=name,alphabet="ipa",
                           symbol=vowel,startFrame=start,endFrame=end))
        curves.append(dict(id=f"c{i}",targetNoteId=name,unit="cents",interpolation="step",
                           points=[dict(frame=start,value=cents)]))
    return dict(requestId="probe",voice=dict(id="voice.lead"),notes=notes,pitchCurves=curves,
                units=[dict(id="u",phraseId="p")],phonemes=phones,
                pcm=dict(startFrame=0,frameCount=EDGE+60*MS,rateHz=48000,channels=1,format="s16le"))


def synth(job,config):
    result = continuous.render(job,config,continuous.PROFILES["extended"])
    raw = base64.b64decode(result["audio"])
    return struct.unpack(f"<{len(raw)//2}h",raw),result["checkpoints"]


def levels(x,span):
    return [20*math.log10(rms(x[j:j+10*MS])) for j in range(EDGE-span,EDGE-10*MS+1,MS)]


def dip(x,span):
    db = levels(x,span)
    return max(db[0]+(db[-1]-db[0])*i/(len(db)-1)-value for i,value in enumerate(db))


def matrix(root):
    dry,wet = caps(False),caps(True)
    assert "heldoffsetfade" in wet["engineId"] and "heldoffsetslide" in dry["engineId"]
    rows = []
    for vowel in ("i","ɯ"):
        for sign in (-1,1):
            gains = []
            for length in (64*MS-2,64*MS,64*MS+2,72*MS,80*MS,88*MS,96*MS-2,96*MS,96*MS+2):
                job = pair(vowel,sign,length)
                x,old = synth(job,dry)
                y,states = synth(job,wet)
                span = length//2
                assert old==states and x[:EDGE-span]==y[:EDGE-span] and x[EDGE:]==y[EDGE:]
                assert max(map(abs,y))<32767
                shape = dict(job["pcm"],startFrame=EDGE,frameCount=60*MS)
                suffix,checkpoints = synth(dict(job,pcm=shape,phonemes=job["phonemes"][1:],
                                                 resume=states[1]),wet)
                assert suffix==y[EDGE:] and checkpoints==states[1:]
                if length<=64*MS:
                    assert x==y
                before,after = dip(x,span),dip(y,span)
                if length>=80*MS:
                    assert after<before
                # Keep identical RMS window positions for the two-frame edits.
                gain = max(abs(a-b) for a,b in zip(levels(x,48*MS),levels(y,48*MS)))
                gains.append(gain)
                rows.append(dict(vowel=vowel,sign=sign,frames=length,dryDip=before,wetDip=after,
                                 maxGainDb=gain))
            print(vowel,sign,gains,flush=True)
            assert max(gains[:3])<.001 and max(gains[-3:])-min(gains[-3:])<.08
    (root/"short.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2),"utf8")


def duet(root):
    from check_bound_singer import HOST
    from xsampa_host import render
    from check_held_offset_slide import trace_pcm
    score = json.loads((HOST/"melisma.ostf").read_bytes())
    score["timeline"]["tempoChanges"] = [dict(at=0,bpm=125),dict(at=1152,bpm=60)]
    unit = score["lyrics"]["units"][0]
    score["lyrics"]["phrases"][0]["text"] = "す"
    unit.update(text="す",pronunciation="ス",phonetics=[dict(alphabet="ipa",language="ja",symbols=["s","ɯ"])])
    for track in score["tracks"]:
        clip = track["clips"][0]
        clip["duration"] = 524
        perf = clip["vocalPerformances"][0]
        phones = perf["phonemeEvents"]
        if len(phones)==1:
            clip["notes"][0]["duration"] = 524
            phones[0].update(alphabet="xsampa",symbol="M",duration=524)
            continue
        for i,(start,length,midi) in enumerate(((0,192,62),(192,92,75),(284,240,62))):
            clip["notes"][i].update(start=start,duration=length,pitch=midi)
            phones[i+1].update(start=start,duration=length,alphabet="xsampa",symbol="M")
            perf["pitchCurves"][i]["points"][0].update(at=start,value=50 if i==1 else 0)
    source = json.dumps(score,ensure_ascii=False).encode()
    (root/"short.ostf").write_bytes(source)
    opts = cast("extended")
    opts["default"].extend(["--legato","--held-offset-slide"])
    opts["language_policies"] = {v:dict(singerBinding=pin,ipaByLanguage={"ja":["s","ɯ"]})
                                 for v,pin in opts["singer_bindings"].items()}
    for name in ("dry","wet","fresh"):
        if name=="wet":
            opts["default"].append("--held-slide-level")
        reports,audit = render(source,root/name,pitch_plan=True,**opts,
                               reuse=root/"dry" if name=="wet" else None)
        assert not audit["diagnostics"] and len(audit["conversions"])==4
        assert [e["startFrame"] for e in audit["eventLinks"]["voice.lead"]] == [20160,23040,27648,32248]
        if name=="wet":
            assert [r["mode"] for r in reports]==["full","reused"]
    for f in ("0.wav","1.wav","mix.wav"):
        data = (root/"wet"/f).read_bytes()
        assert data==(root/"fresh"/f).read_bytes()
        assert (data==(root/"dry"/f).read_bytes())==(f=="1.wav")
    dips = []
    for name in ("dry","wet"):
        with wave.open(str(root/name/"0.wav"),"rb") as w:
            frames = w.getnframes()
            x = struct.unpack(f"<{frames}h",w.readframes(frames))
        gain = 2200/rms(x)
        with wave.open(str(root/(name+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack(f"<{len(x)}h",*(round(v*gain) for v in x)))
        assert frames==24568
        for edge,span,direction in ((7488,2304,1),(12088,2300,-1)):
            hz = trace_pcm(x,edge,span)
            assert all((b-a)*direction>0 for a,b in zip(hz,hz[1:]))
            print(name,edge,hz,flush=True)
        dips.append([dip(x[edge-EDGE:],span) for edge,span in ((7488,2304),(12088,2300))])
        print(name,frames,dips[-1],flush=True)
    assert all(a-b>2 for a,b in zip(*dips))


def check(root):
    root.mkdir(parents=True,exist_ok=True)
    matrix(root)
    duet(root)
    print("short offset PASS")


if __name__=="__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]).resolve())
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
