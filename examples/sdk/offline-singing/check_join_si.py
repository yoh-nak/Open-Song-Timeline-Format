"""Measure /si/ continuity and seek at the first voiced frame in a fresh process."""
import base64
import json
from pathlib import Path
import struct
import subprocess
import sys
import wave

from check_engine_si import HERE,encode,pitch,read,rms,run,score
from ostf_sdk._singing_transport import _prepare


def controls(j,singer):
    from continuous import PROFILES
    from parallel_vowels import capabilities,render_balanced
    # Standalone engine jobs, retaining the actual PCM origin and a short tail.
    p,q=j["phonemes"][3:5]
    onset=q["startFrame"]
    for gap,symbol,duration in ((480,"i",3600),(0,"a",3600),(0,"i",576)):
        a=onset-gap-duration
        phones=[dict(p,startFrame=a,endFrame=onset-gap),dict(q,symbol=symbol,endFrame=onset+4800)]
        pcm=dict(j["pcm"],startFrame=a,frameCount=onset+4800-a)
        def audio(join):
            caps=capabilities(singer,soft_si=True,join_si=join)
            job=dict(j,phonemes=phones,pcm=pcm,capabilities=caps)
            return base64.b64decode(render_balanced(job,caps,PROFILES[singer])["audio"])
        original=audio(False)
        assert audio(True)==original
        if gap:
            assert not any(original[2*duration:2*(duration+gap)])


def check(root):
    root.mkdir()
    policy=json.loads((HERE/"compact.json").read_bytes())
    for mode in ("soft-si","join-si"):
        policy["engines"][f"formants-compact-parallel-{mode}/1"]=policy["engines"]["formants-compact/1"]
    (root/"map.json").write_bytes(encode(policy))
    for singer,offset,midi,ticks in (("compact",0,60,72),("extended",240,76,120)):
        folder=root/singer
        folder.mkdir()
        command=[sys.executable,str(HERE/"parallel_vowels.py"),"--singer",singer]
        def host(label,source,mode="join-si",prior=None):
            dest=folder/label
            reports=run(source,dest,command+["--"+mode],strict=True,mix=True,reuse=prior,ipa_map=encode(policy))
            return {r["voiceId"]:(r,read(dest/f"{i}.wav"),json.loads((dest/f"{i}.request.json").read_bytes()))
                    for i,r in enumerate(reports)}

        after=score(offset,midi,ticks)
        (folder/"after.ostf").write_bytes(after)
        base=host("base",score(offset,midi-2,ticks))
        edit=host("edit",after,prior=folder/"base")
        full=host("full",after)
        dry=host("dry",after,"soft-si")
        for key,(r,x,j) in edit.items():
            assert x==full[key][1] and r["checkpoints"]==full[key][0]["checkpoints"]
            assert j["capabilities"]["engineId"]==f"formants-{singer}-parallel-join-si/1"
            assert j["phonemes"]==dry[key][2]["phonemes"]
        assert (folder/"edit/mix.wav").read_bytes()==(folder/"full/mix.wav").read_bytes()
        assert edit["voice.lower"][0]["mode"]=="reused"
        assert edit["voice.lower"][1]==dry["voice.lower"][1]==base["voice.lower"][1]
        r,y,j=edit["voice.lead"]
        assert r["mode"]=="partial"
        controls(j,singer)
        x=dry["voice.lead"][1]
        start=j["phonemes"][4]["startFrame"]
        b=start-j["pcm"]["startFrame"]
        assert x[:b-144]==y[:b-144] and x[b+192:]==y[b+192:]
        assert max(map(abs,y))<32767
        # Explicitly exclude all preceding PCM and phones, including the /s/.
        pcm=dict(j["pcm"],startFrame=start,frameCount=j["pcm"]["frameCount"]-b)
        seek=_prepare(dict(j,pcm=pcm,phonemes=j["phonemes"][4:],resume=r["checkpoints"][4]),j["capabilities"])
        reply=json.loads(subprocess.check_output(command+["--join-si"],input=encode(seek)))
        assert base64.b64decode(reply["audio"])==struct.pack(f"<{len(y)-b}h",*y[b:])
        assert reply["checkpoints"]==r["checkpoints"][4:]
        before,joined=[rms(z[b-24:b+24]) for z in (x,y)]
        assert before<joined<rms(x[b-576:b-192])
        print(singer,r["resumedAt"],start,round(before),round(joined),flush=True)
        for name,audio in (("soft",x),("joined",y)):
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
