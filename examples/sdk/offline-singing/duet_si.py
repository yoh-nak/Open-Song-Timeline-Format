"""Optional /s/ to /i/ spectral transition on the assembled duet lead."""
from pathlib import Path
import struct
import sys
import wave



def soften(request,x):
    if request["pcm"]["rateHz"]!=48000:
        raise ValueError("expected 48 kHz")
    origin=request["pcm"]["startFrame"]
    phones=request["phonemes"]
    y=x.copy()
    for p,q in zip(phones,phones[1:]):
        if (p["symbol"]!="s" or q["symbol"]!="i" or p["endFrame"]!=q["startFrame"]
                or any(f["alphabet"]!="ipa" or f.get("namespace") is not None for f in (p,q))
                or not p.get("resolvedNoteId") or p["resolvedNoteId"]!=q.get("resolvedNoteId")):
            continue
        a,b=p["startFrame"]-origin,p["endFrame"]-origin
        if not 0<=a<b<q["endFrame"]-origin<=len(x):
            raise ValueError("expected complete lead stem")
        # Short consonants retain their original articulation. Fade in eligibility
        # over 60–90 ms. A centered symmetric kernel adds no group delay.
        strength=min(1,max(0,(b-a-2880)/1440))
        if not strength:
            continue
        for i in range(max(a+2,b-3600),b-2):
            t=min(1,(i-a-2)/1440,(i-b+3600)/2400,(b-3-i)/192)
            w=.85*strength*t*t*(3-2*t)
            smooth=(x[i-2]+4*x[i-1]+6*x[i]+4*x[i+1]+x[i+2])/16
            y[i]=round(x[i]+w*(smooth-x[i]))
    return y


def audition(root):
    from duet_fader import apply,calibrate,rms,stems
    for tag in "AB":
        folder=root/tag
        pair=list(stems(folder/"moving"))
        lead=soften(pair[0][0],pair[0][2])
        lower=apply(pair[1][2],calibrate(pair))
        mix=[a+b for a,b in zip(lead,lower,strict=True)]
        scale=2048/rms(mix)
        data=[round(x*scale) for x in mix]
        with wave.open(str(folder/"soft-si.wav"),"wb") as out:
            out.setparams((1,2,48000,0,"NONE","NONE"))
            out.writeframes(struct.pack(f"<{len(data)}h",*data))


if __name__=="__main__":
    audition(Path(sys.argv[1]))
