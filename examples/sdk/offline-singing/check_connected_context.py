"""Observe the prior phase correction on naturally inherited state."""
import math
from pathlib import Path
from statistics import pstdev
import sys

from connected_si import host,phrase,read,rms


def check(root):
    source=phrase()
    assert source==(root/"connected.ostf").read_bytes()
    for singer in ("compact","extended"):
        folder=root/singer
        _,x,j=host(source,folder/"cycle",singer,"cycle-si")["voice.lead"]
        y=read(folder/"dry/0.wav")
        z=read(folder/"edit/0.wav")
        starts=[p["endFrame"]-j["pcm"]["startFrame"] for p in j["phonemes"] if p["symbol"]=="s"]
        assert len(starts)==5
        for n in (192,round(48000/(440*2**((48-69)/12)))):
            values=[[20*math.log10(rms(samples[b:b+n])) for b in starts] for samples in (x,y,z)]
            assert values[1]==values[2]
            print(singer,n,*[round(pstdev(row),3) for row in values])


if __name__=="__main__":
    check(Path(sys.argv[1]))
