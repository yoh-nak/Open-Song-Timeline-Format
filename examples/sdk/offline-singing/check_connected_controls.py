"""Negative controls and RMS-matched duet playback for check_connected_si.py."""
import base64
import json
from pathlib import Path
import struct
import sys
import wave

from check_connected_si import drop,read,rms
from parallel_vowels import capabilities,render_balanced,PROFILES


def check(root):
    for singer in ("compact","extended"):
        folder=root/singer
        j=json.loads((folder/"edit/0.request.json").read_bytes())
        p,s,q=j["phonemes"][6:9]
        a=s["startFrame"]
        for gap,length,friction in ((480,7200,3600),(0,2400,3600),(0,7200,576)):
            first=a-gap-length
            stop=a+friction+4800
            events=[dict(p,startFrame=first,endFrame=a-gap),dict(s,endFrame=a+friction),
                    dict(q,startFrame=a+friction,endFrame=stop)]
            pcm=dict(j["pcm"],startFrame=first,frameCount=stop-first)
            def render(mode):
                caps=capabilities(singer,**{mode:True})
                job=dict(j,capabilities=caps,pcm=pcm,phonemes=events)
                return base64.b64decode(render_balanced(job,caps,PROFILES[singer])["audio"])
            raw=render("connected_s")
            assert raw==render("phase_si")
            assert not any(raw[2*length:2*(length+gap)])
        for label,source in (("prior","dry"),("connected","edit")):
            mix=read(folder/source/"mix.wav")
            scale=2048/rms(mix)
            data=[round(x*scale) for x in mix]
            assert len(data)==162480 and max(map(abs,data))<32768 and abs(rms(data)-2048)<.1
            dest=folder/(label+"-duet.wav")
            with wave.open(str(dest),"wb") as out:
                out.setparams((1,2,48000,0,"NONE","NONE"))
                out.writeframes(struct.pack(f"<{len(data)}h",*data))
            assert read(dest)==data
            print(singer,label,[round(drop(data,p["startFrame"]-28800,480),2)
                                for p in j["phonemes"] if p["symbol"]=="s"])


if __name__=="__main__":
    check(Path(sys.argv[1]))
