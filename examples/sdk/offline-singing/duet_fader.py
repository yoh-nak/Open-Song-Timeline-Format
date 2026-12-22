"""Calibrate the backing fader once, before applying performance automation."""
import math
from pathlib import Path
import struct
import sys
import wave

from duet_vowel_gain import rms,stems


def calibrate(pair):
    (lead,_,x),(lower,_,y)=pair
    if ([lead["voice"]["id"],lower["voice"]["id"]]!=["voice.lead","voice.lower"]
            or lead["pcm"]!=lower["pcm"] or len(x)!=len(y)
            or lead["pcm"]["rateHz"]!=48000):
        raise ValueError("expected aligned lead and lower stems at 48 kHz")
    origin=lead["pcm"]["startFrame"]
    envelope=[0.0]*len(x)
    previous=0
    last_db=0
    for index,(p,q) in enumerate(zip(lead["notes"],lower["notes"],strict=True)):
        a,b=p["startFrame"]-origin,p["endFrame"]-origin
        if (not previous<=a<b<=len(x) or b-a<28800
                or (a,b)!=(q["startFrame"]-origin,q["endFrame"]-origin)):
            raise ValueError("expected synchronous sustained duet gates")
        u,v=(rms(z[a+14400:a+24000]) for z in (x,y))
        db=min(0,max(-9,20*math.log10(u/v)-2)) if u and v else 0
        # Center a 200 ms smooth transition on shared boundaries. At rests
        # return to unity, with each side entirely inside its own note.
        left=a-4800 if a==previous and previous else a
        right=a+4800 if a==previous and previous else a+9600
        start=last_db if a==previous else 0
        for i in range(left,right):
            t=(i-left)/(right-left)
            envelope[i]=start+(db-start)*t*t*(3-2*t)
        connected=(index+1<len(lead["notes"]) and lead["notes"][index+1]["startFrame"]==p["endFrame"])
        for i in range(right,b):
            t=0 if connected else max(0,1-(b-i)/9600)
            envelope[i]=db*(1-t*t*(3-2*t))
        previous=b
        last_db=db
    return [10**(db/20) for db in envelope]


def apply(samples,gains):
    return [round(x*g) for x,g in zip(samples,gains,strict=True)]


def audition(root):
    for tag in "AB":
        folder=root/tag
        pair=list(stems(folder/"moving"))
        lead,lower=[p[2] for p in pair]
        backing=apply(lower,calibrate(pair))
        mix=[a+b for a,b in zip(lead,backing,strict=True)]
        scale=2048/rms(mix)
        data=[round(v*scale) for v in mix]
        with wave.open(str(folder/"focused.wav"),"wb") as out:
            out.setparams((1,2,48000,0,"NONE","NONE"))
            out.writeframes(struct.pack(f"<{len(data)}h",*data))


if __name__=="__main__":
    audition(Path(sys.argv[1]))
