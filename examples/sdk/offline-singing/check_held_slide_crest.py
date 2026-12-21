"""Compare wide /me/ and /mo/ slides to their louder endpoint."""
import base64
import math
from pathlib import Path
import struct
import sys

from check_held_slide_level import (compare, previous, save, continuous, listen,
                                    COMPACT, EXTENDED)


def crest(raw,pos,length):
    x=struct.unpack_from(f"<{length}h",raw,2*(pos-length))
    def db(i):
        return 10*math.log10(sum(t*t for t in x[i:i+480])/480)
    return max(0.,max(db(k) for k in range(0,length-479,96))-max(db(0),db(length-480)))


def probe(folder,label):
    j,_,_=previous(folder,0)
    for v in continuous.PROFILES[label]:
        job=dict(j,phonemes=[j["phonemes"][0]]+[dict(p,symbol=v) for p in j["phonemes"][1:]])
        def audio(enabled):
            caps=dict(job["capabilities"],heldSlideCrest=enabled)
            return base64.b64decode(continuous.render(job,caps,continuous.PROFILES[label])["audio"])
        x,y=audio(False),audio(True)
        result=[]
        for i,length in [(2,3000),(3,3456)]:
            pos=j["phonemes"][i]["startFrame"]-j["pcm"]["startFrame"]
            result.append([round(crest(raw,pos,length),3) for raw in (x,y)])
        print(label,v,x==y,result,flush=True)
        if v in "aiuɯy":
            assert x==y
        assert all(after<=before+.01 for before,after in result)


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for vowel in ("e","o"):
        for label,cmd in (("compact",COMPACT),("extended",EXTENDED)):
            folder=root/vowel/label
            folder.mkdir(parents=True)
            for name,enabled in (("base",False),("revised",True)):
                save(folder,name,cmd,True,level=True,vowel=vowel,crest=enabled)
            compare(folder,label,metric=crest)
            if vowel=="e":
                probe(folder/"base",label)
        listen(root/vowel)
