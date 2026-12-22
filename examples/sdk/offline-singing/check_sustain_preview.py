"""Cross-check explicit cents against voiced PCM, using different singers per part."""
import json
from pathlib import Path
import struct
import sys
import wave

from check_approach import pitch
from check_parallel_vowels import rms
from check_pitch_dependency import read
from make_transfer import encode
from negotiate import run
from sustain_preview import HERE,previews


def at(points,frame):
    for p,q in zip(points,points[1:]):
        if p["frame"]<=frame<=q["frame"]:
            f=(frame-p["frame"])/(q["frame"]-p["frame"])
            return p["value"]+f*(q["value"]-p["value"])
    raise AssertionError(frame)


def check(root):
    plain,moving=[(root/(s+".ostf")).read_bytes() for s in ("plain","moving")]
    assert previews((root/"source.ostf").read_bytes())==(plain,moving)
    assert previews(moving)==(moving,moving)
    a,b=map(json.loads,(plain,moving))
    for t,u in zip(a["tracks"],b["tracks"],strict=True):
        x=t["clips"][0]["vocalPerformances"][0].pop("pitchCurves")
        y=u["clips"][0]["vocalPerformances"][0].pop("pitchCurves")
        assert x[0]==y[0] and len(y)==5
        for old in x[1:]:
            curve,=[c for c in y if c["targetNoteId"]==old["targetNoteId"]]
            assert curve["points"][-9:]==old["points"][1:]
    assert a==b
    policy=json.loads((HERE/"compact.json").read_bytes())
    policy["engines"]["formants-compact-parallel-steady-entry/1"]=policy["engines"].pop("formants-compact/1")
    mapping=encode(policy)
    (root/"map.json").write_bytes(mapping)
    for tag,cast in (("A",("extended","compact")),("B",("compact","extended"))):
        folder=root/tag
        def host(label,source,prior=None):
            commands=[[sys.executable,str(HERE/"parallel_vowels.py"),"--singer",s,"--steady-entry"] for s in cast]
            dest=folder/label
            reports=run(source,dest,commands[0],routes={"voice.lower":commands[1]},
                        strict=True,mix=True,reuse=prior,ipa_map=mapping)
            return {r["voiceId"]:(r,read(dest/f"{i}.wav"),json.loads((dest/f"{i}.request.json").read_bytes()))
                    for i,r in enumerate(reports)}
        base=host("plain",plain)
        edit=host("moving",moving,folder/"plain")
        full=host("full",moving)
        for key,(r,x,j) in edit.items():
            y=base[key][1]
            assert x==full[key][1] and r["checkpoints"]==full[key][0]["checkpoints"]
            assert r["mode"]=="partial" and r["outputPcm"]["startFrame"]==33600
            assert len(x)==len(y)==248019 and x[:84022-33600]==y[:84022-33600]
            assert not any(x[215685-33600:228776-33600])
            assert j["phonemes"]==base[key][2]["phonemes"] and j["notes"]==base[key][2]["notes"]
            errors=[]
            for note in j["notes"][1:]:
                curve,=[c for c in j["pitchCurves"] if c["targetNoteId"]==note["id"]]
                actual=[]
                for delta in range(14400,28801,1200):
                    frame=note["startFrame"]+delta
                    value=pitch(x,frame-33600,note["midi"])
                    actual.append(value)
                    errors.append(abs(value-at(curve["points"],frame)))
                assert max(actual)-min(actual)>12
            print(tag,key,r["resumedAt"],len(errors),round(max(errors),3),round(sum(errors)/len(errors),3),flush=True)
            assert max(errors)<6
        assert (folder/"moving/mix.wav").read_bytes()==(folder/"full/mix.wav").read_bytes()
        for label in ("plain","moving"):
            mix=read(folder/label/"mix.wav")
            gain=2048/rms(mix)
            data=[round(x*gain) for x in mix]
            assert max(map(abs,data))<32768 and abs(rms(data)-2048)<.1
            with wave.open(str(folder/(label+".wav")),"wb") as out:
                out.setparams((1,2,48000,0,"NONE","NONE"))
                out.writeframes(struct.pack(f"<{len(data)}h",*data))


if __name__=="__main__":
    check(Path(sys.argv[1]))
