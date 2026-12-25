"""Frame-domain receiver probes for short, adjacent /s/ and vowel events."""
import base64
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from check_formant_bank import BANK, PIN, bank_route, load_bank
from check_nasal_legato import rms
import continuous

VOWELS, _ = load_bank(BANK,PIN)


def capabilities(*flags):
    cmd,_ = bank_route(BANK,PIN)
    msg = dict(protocol="offline-singing/0.2",operation="capabilities")
    return json.loads(subprocess.check_output(cmd+list(flags),input=json.dumps(msg).encode()))


def pair(vowel, left, right, gap=0, midi=69):
    # Fixed song frame for the junction. One more frame of gate must not
    # move the output origin or change the requested pitch.
    center = 960
    stop = center+gap+right
    note = dict(id="n",midi=midi,startFrame=center+gap,endFrame=stop)
    def phone(symbol,start,end):
        return dict(id=symbol,unit_id="u",resolvedNoteId="n",alphabet="ipa",
                    symbol=symbol,startFrame=start,endFrame=end)
    return dict(requestId="probe",voice=dict(id="voice.lead"),notes=[note],pitchCurves=[],
                units=[dict(id="u",phraseId="p")],
                pcm=dict(startFrame=0,frameCount=stop,rateHz=48000,channels=1,format="s16le"),
                phonemes=[phone("s",center-left,center),phone(vowel,center+gap,stop)])


def synth(job,caps):
    result=continuous.render(job,caps,VOWELS)
    data=base64.b64decode(result["audio"])
    return struct.unpack(f"<{len(data)//2}h",data),result["checkpoints"]


def duet(root):
    from check_formant_bank import fixture,render,selection
    score=json.loads(fixture()[0])
    events=score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[0].update(start=-16,duration=16)
    events[2].update(duration=952)
    events[3].update(start=1912,duration=8)
    source=json.dumps(score,ensure_ascii=False).encode()
    (root/"short.ostf").open("xb").write(source)
    opts=selection()
    opts["default"].append("--s-air-overlap")
    for name in ("before","after"):
        if name=="after":
            opts["default"].append("--short-s-air")
        reports,_=render(source,root/name,**opts,start_frame=12000,pitch_plan=True,
                         reuse=root/"before" if name=="after" else None)
        modes=[r["mode"] for r in reports]
        print(name,modes,flush=True)
        assert modes==(["full","full"] if name=="before" else ["full","reused"])


def matrix(root):
    old=capabilities("--s-air-overlap")
    new=capabilities("--s-air-overlap","--short-s-air")
    assert new["range"]["stateFormat"]=="glottal-state-le+sair/2"
    assert old["range"]["stateFormat"]=="glottal-state-le+sair/1"
    assert new["singerBinding"]==old["singerBinding"]
    rows=[]
    for v in VOWELS:
        for side in ("s","vowel"):
            for d in (240,288,289,336,384,432,479,480,528):
                job=pair(v,d,600) if side=="s" else pair(v,600,d)
                before,_=synth(job,old)
                after,states=synth(job,new)
                assert before[:864]==after[:864] and before[1104:]==after[1104:]
                assert max(map(abs,after))<32767
                if d<=288 or d>=480:
                    assert before==after
                if 336<=d<480:
                    assert before!=after
                cp=states[1]
                pcm=dict(job["pcm"],startFrame=960,frameCount=job["pcm"]["frameCount"]-960)
                resumed,_=synth(dict(job,pcm=pcm,resume=cp,phonemes=job["phonemes"][1:]),new)
                assert resumed==after[960:]
                rows.append(dict(vowel=v,side=side,frames=d,
                                 before=rms(before[912:1008]),after=rms(after[912:1008])))
        for guard in ("rest","unit","note","namespace"):
            job=pair(v,384,384,gap=int(guard=="rest"))
            left,right=job["phonemes"]
            if guard=="unit":
                job["units"].append(dict(id="other",phraseId="p"))
                left["unit_id"]="other"
            if guard=="note":
                job["notes"].append(dict(id="prev",startFrame=576,endFrame=960,midi=69))
                left["resolvedNoteId"]="prev"
            if guard=="namespace":
                right["namespace"]="local"
            assert synth(job,new)[0]==synth(job,old)[0]
        print(v,"ok",flush=True)
    (root/"matrix.json").write_bytes(json.dumps(rows,ensure_ascii=False,indent=2).encode())
    for side in ("s","vowel"):
        for k in ("before","after"):
            changes=[]
            for v in VOWELS:
                a,b=[r[k] for r in rows if r["vowel"]==v and r["side"]==side and r["frames"] in (479,480)]
                changes.append(abs(b-a))
            print(side,k,min(changes),max(changes))
            if k=="after":
                assert max(changes)<(150 if side=="s" else 1)
            else:
                assert min(changes)>500


def compare(root):
    from check_pitch_reader import samples_at
    x,y=[samples_at(root,label,0) for label in ("before","after")]
    assert samples_at(root,"before",1)==samples_at(root,"after",1)
    assert all(a==b or any(c-96<=i<c+144 for c in (12000,96000))
               for i,(a,b) in enumerate(zip(x,y)))
    for c in (12000,96000):
        levels=[rms(z[c-48:c+48]) for z in (x,y)]
        print("frame",c+12000,levels)
        assert levels[0]<levels[1]
    for name,signal in (("before",x),("after",y)):
        gain=2200/rms(signal)
        with wave.open(str(root/(name+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack("<240480h",*(round(v*gain) for v in signal)))


def check(root):
    root.mkdir(parents=True,exist_ok=True)
    duet(root)
    compare(root)
    matrix(root)


if __name__=="__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
