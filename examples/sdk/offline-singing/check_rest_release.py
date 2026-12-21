"""Measure release discontinuities and verify state and PCM past an internal rest."""
import base64
import json
from pathlib import Path
import sys
import struct
import wave

from check_parallel_vowels import rms,samples
from check_pitch_dependency import read
from continuous import PROFILES
from make_transfer import encode
from negotiate import run
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_mapping import _map_phones,_read_map
from ostf_sdk._singing_transport import _prepare
from parallel_vowels import capabilities,render_balanced

HERE=Path(__file__).resolve().parent


def fixture(path,gap):
    score=json.loads(path.read_bytes())
    clip=score["tracks"][0]["clips"][0]
    note=clip["notes"][3]
    phone=clip["vocalPerformances"][0]["phonemeEvents"][-2]
    assert note["id"]==phone["noteId"]=="lead.3"
    note["duration"]=phone["duration"]=240-gap
    return score


def check(path,root):
    root.mkdir()
    policy=json.loads((HERE/"compact.json").read_bytes())
    rows=policy["engines"].pop("formants-compact/1")
    modes=("graded-s","rest-release")
    policy["engines"]={f"formants-compact-parallel-{m}/1":rows for m in modes}
    mapping=encode(policy)
    (root/"map.json").write_bytes(mapping)
    rules=_read_map(mapping)
    for gap in (0,1,6,24,120):
        j,=[v for v in _requests(encode(fixture(path,gap))) if v["voice"]["id"]=="voice.lead"]
        end=j["phonemes"][-2]["endFrame"]-j["pcm"]["startFrame"]
        start=j["phonemes"][-1]["startFrame"]-j["pcm"]["startFrame"]
        assert start-end==gap*50
        for singer in ("extended","compact"):
            results=[]
            for mode in modes:
                caps=capabilities(singer,**{mode.replace("-","_"):True})
                job=_prepare(_map_phones(j,caps,rules)[0],caps,strict=True)
                reply=render_balanced(job,caps,PROFILES[singer])
                results.append((samples(base64.b64decode(reply["audio"])),reply["checkpoints"]))
            (a,old),(b,new)=results
            assert old==new and len(a)==len(b)
            if not gap:
                assert a==b
                continue
            assert a[:end-576]==b[:end-576] and a[end:]==b[end:] and not any(b[end:start])
            assert b[end-1]==0 and all(abs(y)<=abs(x) for x,y in zip(a,b))
            print(singer,gap,abs(a[end-1]),abs(b[end-1]),flush=True)
    score=fixture(path,24)
    before=encode(score)
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"].append(dict(
        id="curve.pickup",targetNoteId="lead.2",unit="cents",interpolation="linear",
        points=[dict(at=480,value=-200),dict(at=720,value=0)]))
    after=encode(score)
    (root/"before.ostf").write_bytes(before)
    (root/"after.ostf").write_bytes(after)
    for singer in ("compact","extended"):
        folder=root/singer
        def host(mode,label,source,prior=None):
            cmd=[sys.executable,str(HERE/"parallel_vowels.py"),"--singer",singer,"--"+mode]
            dest=folder/label
            reports=run(source,dest,cmd,strict=True,mix=True,reuse=prior,ipa_map=mapping)
            return {r["voiceId"]:(r,read(dest/f"{i}.wav")) for i,r in enumerate(reports)}
        dry=host("graded-s","dry",before)
        base=host("rest-release","base",before)
        assert dry["voice.lower"][1]==base["voice.lower"][1]
        edited=host("rest-release","edit",after,folder/"base")
        full=host("rest-release","full",after)
        for key,(r,x) in edited.items():
            prev,y=base[key]
            assert x==full[key][1] and r["checkpoints"]==full[key][0]["checkpoints"]
            if key=="voice.lower":
                assert r["mode"]=="reused" and x==y
                continue
            boundary=40560-r["outputPcm"]["startFrame"]
            assert r["mode"]=="partial" and r["pcmDifference"]["endFrame"]<=40560
            assert x[:boundary]!=y[:boundary] and x[boundary:]==y[boundary:]
            assert not any(x[boundary:boundary+1200]) and any(x[boundary+1200:])
            assert r["checkpoints"][-1]==prev["checkpoints"][-1]
            print(singer,r["pcmDifference"],flush=True)
        assert (folder/"edit/mix.wav").read_bytes()==(folder/"full/mix.wav").read_bytes()
        for label in ("dry","base"):
            mix=read(folder/label/"mix.wav")
            gain=2048/rms(mix)
            data=[round(x*gain) for x in mix]
            assert max(map(abs,data))<32768 and abs(rms(data)-2048)<.1
            with wave.open(str(folder/(label+".wav")),"wb") as out:
                out.setparams((1,2,48000,0,"NONE","NONE"))
                out.writeframes(struct.pack(f"<{len(data)}h",*data))


if __name__=="__main__":
    check(Path(sys.argv[1]),Path(sys.argv[2]))
