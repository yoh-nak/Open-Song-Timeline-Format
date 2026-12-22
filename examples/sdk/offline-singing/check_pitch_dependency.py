"""A pitch-only edit can change PCM before the note. Check the saved host reports."""
import json
from pathlib import Path
import sys
import wave
import struct

from check_parallel_vowels import rms
from make_transfer import encode
from negotiate import _pcm_difference,run

HERE=Path(__file__).resolve().parent


def read(path):
    with wave.open(str(path),"rb") as stream:
        assert stream.getparams()[:3]==(1,2,48000)
        return [x[0] for x in struct.iter_unpack("<h",stream.readframes(stream.getnframes()))]


def check(path,root):
    root.mkdir()
    # A one-byte change in either half counts as one changed sample.
    assert _pcm_difference(bytes(8),bytes.fromhex("0001000001000000"),-1)==dict(
        startFrame=-1,endFrame=2,changedFrameCount=2)
    score=json.loads(path.read_bytes())
    clip=score["tracks"][0]["clips"][0]
    assert clip["notes"][2]["id"]=="lead.2"
    clip["notes"][2]["pitch"]=70
    before=encode(score)
    clip["vocalPerformances"][0]["pitchCurves"].append(dict(
        id="curve.pickup",targetNoteId="lead.2",unit="cents",interpolation="linear",
        points=[dict(at=480,value=-200),dict(at=720,value=0)]))
    after=encode(score)
    (root/"before.ostf").write_bytes(before)
    (root/"after.ostf").write_bytes(after)
    policy=json.loads((HERE/"compact.json").read_bytes())
    rows=policy["engines"].pop("formants-compact/1")
    policy["engines"]["formants-compact-parallel-graded-s/1"]=rows
    (root/"map.json").write_bytes(encode(policy))
    for singer in ("compact","extended"):
        folder=root/singer
        command=[sys.executable,str(HERE/"parallel_vowels.py"),"--singer",singer,"--graded-s"]
        def render(label,source,prior=None):
            dest=folder/label
            reports=run(source,dest,command,strict=True,mix=True,reuse=prior,ipa_map=encode(policy))
            result={}
            for i,r in enumerate(reports):
                assert r==json.loads((dest/f"{i}.report.json").read_bytes())
                if prior is None:
                    assert r["mode"]=="full" and "pcmDifference" not in r
                result[r["voiceId"]]=(r,read(dest/f"{i}.wav"))
            return result
        base=render("base",before)
        edited=render("edited",after,folder/"base")
        full=render("full",after)
        restored=render("restored",before,folder/"edited")
        for tag,previous,actual,ref in (("edited",base,edited,full),("restored",edited,restored,base)):
            for key,(report,x) in actual.items():
                y=previous[key][1]
                assert x==ref[key][1] and report["checkpoints"]==ref[key][0]["checkpoints"]
                origin=report["outputPcm"]["startFrame"]
                changed=[i for i,(a,b) in enumerate(zip(x,y,strict=True),origin) if a!=b]
                delta=report["pcmDifference"]
                assert delta==dict(startFrame=min(changed,default=None),
                                   endFrame=changed[-1]+1 if changed else None,changedFrameCount=len(changed))
                if key=="voice.lower":
                    assert not changed and report["mode"]=="reused"
                else:
                    assert report["mode"]=="partial" and 26520<changed[0]<26880
                    assert report["replacedFrames"][0]<=changed[0] and report["resumedAt"]<=26520
                    print(singer,tag,report["replacedFrames"],delta,flush=True)
            reference="full" if tag=="edited" else "base"
            assert (folder/tag/"mix.wav").read_bytes()==(folder/reference/"mix.wav").read_bytes()
        if singer=="compact":
            # At MIDI 69 both pickups meet the same level cap. Do not
            # equate a dependency or a replaced range with changed PCM.
            def control(data):
                obj=json.loads(data)
                obj["tracks"][0]["clips"][0]["notes"][2]["pitch"]=69
                return encode(obj)
            dry=render("control",control(before))
            wet=render("control-edit",control(after),folder/"control")
            check_full=render("control-full",control(after))
            report,x=wet["voice.lead"]
            assert x==check_full["voice.lead"][1] and report["mode"]=="partial"
            offset=26880-report["outputPcm"]["startFrame"]
            assert dry["voice.lead"][1][:offset]==x[:offset]
            assert report["pcmDifference"]["startFrame"]>=26880 and report["replacedFrames"][0]<26520
            print("unchanged pickup",report["pcmDifference"],flush=True)
        for label in ("base","edited"):
            mix=read(folder/label/"mix.wav")
            gain=2048/rms(mix)
            data=[round(x*gain) for x in mix]
            assert max(map(abs,data))<32768 and abs(rms(data)-2048)<.1
            with wave.open(str(folder/(label+".wav")),"wb") as f:
                f.setparams((1,2,48000,0,"NONE","NONE"))
                f.writeframes(struct.pack(f"<{len(data)}h",*data))


if __name__=="__main__":
    check(Path(sys.argv[1]),Path(sys.argv[2]))
