"""Compare /si/ vowel attack dynamics and seek at the first voiced frame in a fresh process."""
import base64
import json
from pathlib import Path
import struct
import subprocess
import sys
import wave

from check_engine_si import HERE,encode,pitch,read,rms,run,score
from ostf_sdk._singing_transport import _prepare


def check(root,mode="cycle-si",previous="ease-si",names=("eased","cycle"),span=5760):
    root.mkdir()
    policy=json.loads((HERE/"compact.json").read_bytes())
    for engine in (previous,mode):
        policy["engines"][f"formants-compact-parallel-{engine}/1"]=policy["engines"]["formants-compact/1"]
    (root/"map.json").write_bytes(encode(policy))
    for singer,offset,midi,ticks in (("compact",0,46,72),("extended",240,48,120)):
        folder=root/singer
        folder.mkdir()
        command=[sys.executable,str(HERE/"parallel_vowels.py"),"--singer",singer]
        def host(label,source,option=mode,prior=None):
            dest=folder/label
            reports=run(source,dest,command+["--"+option],strict=True,mix=True,reuse=prior,ipa_map=encode(policy))
            return {r["voiceId"]:(r,read(dest/f"{i}.wav"),json.loads((dest/f"{i}.request.json").read_bytes()))
                    for i,r in enumerate(reports)}

        after=score(offset,midi,ticks)
        (folder/"after.ostf").write_bytes(after)
        base=host("base",score(offset,midi-2,ticks))
        edit=host("edit",after,prior=folder/"base")
        full=host("full",after)
        dry=host("dry",after,previous)
        for key,(r,x,j) in edit.items():
            assert x==full[key][1] and r["checkpoints"]==full[key][0]["checkpoints"]
            assert j["capabilities"]["engineId"]==f"formants-{singer}-parallel-{mode}/1"
            assert j["phonemes"]==dry[key][2]["phonemes"]
        assert (folder/"edit/mix.wav").read_bytes()==(folder/"full/mix.wav").read_bytes()
        assert edit["voice.lower"][0]["mode"]=="reused"
        assert edit["voice.lower"][1]==dry["voice.lower"][1]==base["voice.lower"][1]
        r,y,j=edit["voice.lead"]
        assert r["mode"]=="partial"
        x=dry["voice.lead"][1]
        start=j["phonemes"][4]["startFrame"]
        b=start-j["pcm"]["startFrame"]
        assert x[:b+24]==y[:b+24] and x[b+span:]==y[b+span:]
        assert max(map(abs,y))<32767
        # Explicitly exclude all preceding PCM and phones, including the /s/.
        pcm=dict(j["pcm"],startFrame=start,frameCount=j["pcm"]["frameCount"]-b)
        seek=_prepare(dict(j,pcm=pcm,phonemes=j["phonemes"][4:],resume=r["checkpoints"][4]),j["capabilities"])
        reply=json.loads(subprocess.check_output(command+["--"+mode],input=encode(seek)))
        assert base64.b64decode(reply["audio"])==struct.pack(f"<{len(y)-b}h",*y[b:])
        assert reply["checkpoints"]==r["checkpoints"][4:]
        before,joined=[rms(z[b-24:b+24]) for z in (x,y)]
        assert before==joined and x!=y
        print(singer,r["resumedAt"],start,round(before),round(joined),flush=True)
        for name,audio in zip(names,(x,y),strict=True):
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
            print(singer,name,max(errors),flush=True)


if __name__=="__main__":
    check(Path(sys.argv[1]))
