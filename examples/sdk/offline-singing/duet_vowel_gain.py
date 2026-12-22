"""Optional offline audition pass for the two sustain_preview casts only."""
import json
import math
from pathlib import Path
import struct
import sys
import wave

from check_parallel_vowels import rms
from check_pitch_dependency import read


def level(samples,request):
    origin=request["pcm"]["startFrame"]
    result=samples.copy()
    end=0
    for phone in request["phonemes"]:
        a,b=(phone[k]-origin for k in ("startFrame","endFrame"))
        if not end<=a<b<=len(samples):
            raise ValueError("expected ordered nonoverlapping phones on the whole stem")
        end=b
        if phone["alphabet"]!="ipa" or phone["symbol"] not in set("ɯɑiyɛuae") or b-a<28800:
            continue
        body=rms(samples[a+14400:a+24000])
        if not body:
            continue
        # Half the dB error toward a fixed s16 reference, independent of other notes.
        db=max(-4,min(4,10*math.log10(6300/body)))
        peak=max(map(abs,samples[a:b]))
        gain=min(10**(db/20),max(1,32767/peak))
        for i in range(a+3840,b-2400):
            t=min(1,(i-a-3840)/9600,(b-2400-i)/9600)
            result[i]=round(samples[i]*(1+(gain-1)*t*t*(3-2*t)))
    return result


def stems(folder):
    for i in range(2):
        request=json.loads((folder/f"{i}.request.json").read_bytes())
        x=read(folder/f"{i}.wav")
        yield request,x,level(x,request)


def audition(root):
    for tag in ("A","B"):
        folder=root/tag
        pair=list(stems(folder/"moving"))
        if pair[0][0]["pcm"]!=pair[1][0]["pcm"]:
            raise ValueError("expected aligned duet")
        for index,name in ((1,"original"),(2,"leveled")):
            mix=[a+b for a,b in zip(pair[0][index],pair[1][index],strict=True)]
            scale=2048/rms(mix)
            data=[round(v*scale) for v in mix]
            with wave.open(str(folder/(name+".wav")),"wb") as out:
                out.setparams((1,2,48000,0,"NONE","NONE"))
                out.writeframes(struct.pack(f"<{len(data)}h",*data))


if __name__=="__main__":
    audition(Path(sys.argv[1]))
