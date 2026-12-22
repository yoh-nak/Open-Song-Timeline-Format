"""Measure connected vowel releases, tempo changes, singer switching and reuse."""
import json
import math
from pathlib import Path
import struct
import sys
import wave

from connected_si import encode,host,phrase,read,rms
from check_approach import pitch


def drop(x,a,w):
 def db(t):
    return 20*math.log10(max(1,rms(x[t:t+w])))
 return max(db(k)-db(k+w) for k in range(a-(1920//w)*w,a,w))


def check(root):
    root.mkdir()
    source=phrase()
    (root/"connected.ostf").write_bytes(source)
    alternate=json.loads(source)
    alternate["tracks"][0]["clips"][0]["notes"][8]["pitch"]+=2
    before=encode(alternate)
    (root/"prior.ostf").write_bytes(before)
    for singer in ("compact","extended"):
        folder=root/singer
        folder.mkdir()
        dry=host(source,folder/"dry",singer)
        mode="connected-s"
        base=host(before,folder/"base",singer,mode)
        edit=host(source,folder/"edit",singer,mode,folder/"base")
        full=host(source,folder/"full",singer,mode)
        for key,(r,y,j) in edit.items():
            assert y==full[key][1] and r["checkpoints"]==full[key][0]["checkpoints"]
            assert j["phonemes"]==dry[key][2]["phonemes"]
            assert j["capabilities"]["engineId"]==f"formants-{singer}-parallel-connected-s/1"
            assert r["outputPcm"]["startFrame"]==28800 and len(y)==162480
        assert (folder/"edit/mix.wav").read_bytes()==(folder/"full/mix.wav").read_bytes()
        assert edit["voice.lower"][0]["mode"]=="reused"
        assert edit["voice.lower"][1]==base["voice.lower"][1]==dry["voice.lower"][1]
        r,y,j=edit["voice.lead"]
        assert r["mode"]=="partial"
        x=dry["voice.lead"][1]
        print(singer,"resumed",r["resumedAt"],flush=True)
        prev=0
        errors=[]
        for i in range(5):
            p,s,q=j["phonemes"][3*i:3*i+3]
            a=s["startFrame"]-28800
            b=q["startFrame"]-28800
            assert b==[14400,43200,72000,108000,144000][i]
            assert p["endFrame"]==s["startFrame"] and s["endFrame"]==q["startFrame"]
            assert x[prev:a-1920]==y[prev:a-1920] and x[a-1920:a]!=y[a-1920:a]
            assert all(abs(u)<=abs(v) for u,v in zip(y[a-1920:a],x[a-1920:a]))
            prev=a-48
            differences=[(drop(x,a,w),drop(y,a,w)) for w in (240,480,720)]
            print(p["symbol"],[(round(u,3),round(v,3)) for u,v in differences],flush=True)
            assert differences[1][1]<differences[1][0] and differences[2][1]<differences[2][0]
            for t in (4800,7200):
                errors.append(abs(pitch(y,b+t,48)))
        assert x[prev:]==y[prev:]
        print("pitch",max(errors),flush=True)
        assert max(errors)<2
        for name,raw in (("prior",x),("connected",y)):
            scale=2048/rms(raw)
            data=[round(v*scale) for v in raw]
            assert max(map(abs,data))<32768 and abs(rms(data)-2048)<.1
            with wave.open(str(folder/(name+".wav")),"wb") as stream:
                stream.setparams((1,2,48000,0,"NONE","NONE"))
                stream.writeframes(struct.pack(f"<{len(data)}h",*data))
            assert read(folder/(name+".wav"))==data


if __name__=="__main__":
    check(Path(sys.argv[1]))
