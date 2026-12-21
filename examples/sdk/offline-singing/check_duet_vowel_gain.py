"""Compare complete and resumed renders after the optional vowel pass."""
import math
from pathlib import Path
import sys

from check_approach import pitch
from check_sustain_preview import at
from duet_vowel_gain import level,read,rms,stems


def check(root):
    for tag in "AB":
        folder=root/tag
        for label in ("original","leveled"):
            audio=read(folder/(label+".wav"))
            assert len(audio)==248019 and abs(rms(audio)-2048)<.1
            assert not any(audio[215685-33600:228776-33600])
        for (j,x,y),(_,_,z) in zip(stems(folder/"moving"),stems(folder/"full"),strict=True):
            assert y==z and len(y)==len(x)==248019
            assert max(map(abs,y))<32768
            levels=[[],[]]
            errors=[]
            last=0
            for p in j["phonemes"]:
                a,b=(p[k]-33600 for k in ("startFrame","endFrame"))
                assert x[last:a+3840]==y[last:a+3840] and x[b-2400:b]==y[b-2400:b]
                last=b
                if p["symbol"]=="s":
                    assert x[a:b]==y[a:b]
                    continue
                for data,values in zip((x,y),levels):
                    values.append(20*math.log10(rms(data[a+14400:a+24000])))
            assert x[last:]==y[last:]
            spreads=[max(s)-min(s) for s in levels]
            assert len(levels[0])==5 and spreads[1]<.6*spreads[0]
            for note in j["notes"][1:]:
                curve,=[c for c in j["pitchCurves"] if c["targetNoteId"]==note["id"]]
                for delta in range(14400,28801,1200):
                    frame=note["startFrame"]+delta
                    errors.append(abs(pitch(y,frame-33600,note["midi"])-at(curve["points"],frame)))
            print(tag,j["voice"]["id"],[round(v,3) for v in spreads],len(errors),max(errors),flush=True)
            assert max(errors)<1
            # A silent measurement window cannot justify a boost.
            assert level([0]*len(x),j)==[0]*len(x)


if __name__=="__main__":
    check(Path(sys.argv[1]))
