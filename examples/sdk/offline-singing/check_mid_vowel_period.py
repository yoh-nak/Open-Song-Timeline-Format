"""Check local waveform periods under the gain adjustment, near the scored F0."""
from pathlib import Path
import math
import struct
import sys

from check_rest_m_opening import previous


def period(raw,offset,midi):
    samples=struct.unpack_from("<4800h",raw,2*offset)
    nominal=48000/(440*2**((midi-69)/12))
    def correlation(lag):
        a=samples[:4600]
        b=samples[lag:lag+4600]
        return sum(x*y for x,y in zip(a,b))/math.sqrt(sum(x*x for x in a)*sum(y*y for y in b))
    best=max(range(round(nominal)-4,round(nominal)+5),key=correlation)
    assert correlation(best)>.8
    return best


if __name__=="__main__":
    for vowel in "eo":
        for profile in ("compact","extended"):
            folder=Path(sys.argv[1])/vowel/profile
            lags=[]
            for name in ("base","revised","long","fresh"):
                job,raw,_=previous(folder/name,0)
                note=job["notes"][-1]
                start=note["startFrame"]-job["pcm"]["startFrame"]+2400
                lags.append(period(raw,start,note["midi"]))
            print(vowel,profile,lags)
            assert lags[0]==lags[1] and lags[2]==lags[3]
