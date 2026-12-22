"""Probe the negotiated /si/ engine with real score edits and resumable PCM."""
import json
from pathlib import Path
import struct
import sys
import wave

from check_approach import pitch
from check_duet_si import bands,delta
from check_parallel_vowels import rms
from check_pitch_dependency import read
from duet_si import soften
from make_transfer import encode
from negotiate import run

HERE=Path(__file__).resolve().parent


def score(offset,midi,ticks):
    song=json.loads((HERE/"mixed.ostf").read_bytes())
    for track in song["tracks"]:
        track["clips"][0]["start"]+=offset
    clip=song["tracks"][0]["clips"][0]
    clip["notes"][2]["pitch"]=midi
    events=clip["vocalPerformances"][0]["phonemeEvents"]
    events[2]["duration"]=960-ticks
    events[3].update(start=1920-ticks,duration=ticks)
    return encode(song)


def check(root):
    root.mkdir()
    policy=json.loads((HERE/"compact.json").read_bytes())
    for mode in ("steady-entry","soft-si"):
        policy["engines"][f"formants-compact-parallel-{mode}/1"]=policy["engines"]["formants-compact/1"]
    (root/"map.json").write_bytes(encode(policy))
    for singer,offset,midi,ticks in (("compact",0,60,72),("extended",240,76,120)):
        folder=root/singer
        folder.mkdir()
        short=score(offset,midi-2,48)
        before=score(offset,midi-2,ticks)
        (folder/"short.ostf").write_bytes(short)
        after=score(offset,midi,ticks)
        (folder/"before.ostf").write_bytes(before)
        (folder/"after.ostf").write_bytes(after)

        def host(label,source,mode="soft-si",prior=None):
            dest=folder/label
            command=[sys.executable,str(HERE/"parallel_vowels.py"),"--singer",singer,"--"+mode]
            reports=run(source,dest,command,strict=True,mix=True,reuse=prior,ipa_map=encode(policy))
            return {r["voiceId"]:(r,read(dest/f"{i}.wav"),json.loads((dest/f"{i}.request.json").read_bytes()))
                    for i,r in enumerate(reports)}

        first=host("short",short)
        base=host("base",before,prior=folder/"short")
        assert base["voice.lead"][0]["mode"]=="full"
        assert base["voice.lower"][0]["mode"]=="reused"
        assert first["voice.lower"][1]==base["voice.lower"][1]
        assert first["voice.lead"][1]==host("short-dry",short,"steady-entry")["voice.lead"][1]
        edit=host("edit",after,prior=folder/"base")
        full=host("full",after)
        dry=host("dry",after,"steady-entry")
        for key,(report,x,j) in edit.items():
            assert x==full[key][1] and report["checkpoints"]==full[key][0]["checkpoints"]
            assert j["capabilities"]["engineId"]==f"formants-{singer}-parallel-soft-si/1"
            assert j["capabilities"]["softSI"] and "softSI" not in dry[key][2]["capabilities"]
            assert j["phonemes"]==dry[key][2]["phonemes"]
            assert x==soften(j,dry[key][1])
        assert (folder/"edit/mix.wav").read_bytes()==(folder/"full/mix.wav").read_bytes()
        assert edit["voice.lower"][0]["mode"]=="reused"
        assert edit["voice.lower"][1]==base["voice.lower"][1]==dry["voice.lower"][1]
        r,y,j=edit["voice.lead"]
        x=dry["voice.lead"][1]
        assert r["mode"]=="partial" and j["notes"][2]["midi"]==midi
        b=36000+(2880+offset-1440)*50
        assert j["phonemes"][3]["startFrame"]==b-ticks*50 and j["phonemes"][4]["startFrame"]==b
        b-=j["pcm"]["startFrame"]
        assert y[:b-3600]==x[:b-3600] and y[b:]==x[b:]
        change=delta(bands(y,b-1200)[5],bands(x,b-1200)[5])
        print(singer,midi,ticks,r["resumedAt"],edit["voice.lower"][0]["mode"],change,flush=True)
        assert -5<change<-.5
        for name,audio in (("dry",x),("soft",y)):
            section=audio[b-14400:b+24000]
            scale=2048/rms(section)
            samples=[round(v*scale) for v in section]
            assert len(samples)==38400 and abs(rms(samples)-2048)<.1
            with wave.open(str(folder/(name+".wav")),"wb") as out:
                out.setparams((1,2,48000,0,"NONE","NONE"))
                out.writeframes(struct.pack("<38400h",*samples))
            saved=read(folder/(name+".wav"))
            assert saved==samples
            errors=[abs(pitch(saved,14400+i*2400,midi)) for i in range(2,9)]
            assert max(errors)<1
            print(singer,name,"peak cents",max(errors),flush=True)


if __name__=="__main__":
    check(Path(sys.argv[1]))
