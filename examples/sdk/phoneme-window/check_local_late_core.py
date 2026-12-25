"""Check both margins independently of the central harmonic measurements."""
from pathlib import Path
from statistics import median
import json
import struct
import sys

from check_late_linked import LATE, fast, guards, matrix, verify, previous
from continuous import _add_local_core

LOCAL = LATE+["--local-late-core"]


def check(root):
    for delta in (1000,-1000):
        # The loudest sample constrains the whole change, including the quiet one.
        peak = 32267 if delta>0 else -32268
        buf = bytearray(struct.pack("<hhh",peak,0,17))
        _add_local_core(buf,[(0,delta),(2,200)])
        assert struct.unpack("<hhh",buf)==(peak+delta//2,100,17)
    verify(root)
    guards(root)
    for name in ("compact","extended"):
        base,local = [previous(root/(name+"-"+label),0)[1] for label in ("base","late")]
        job = previous(root/(name+"-late"),0)[0]
        assert job["capabilities"]["localLateCore"]
        vowel = job["phonemes"][2]
        start = vowel["startFrame"]-job["pcm"]["startFrame"]
        end = vowel["endFrame"]-job["pcm"]["startFrame"]
        assert base[:2*(start+288)]==local[:2*(start+288)]
        assert base[2*(end-288):]==local[2*(end-288):]
    rows = matrix(root,LOCAL)
    assert len(rows)==96
    assert all(a>b and d==0 and abs(g)<.7 and head==tail==0
               for _,_,_,_,a,b,d,g,head,tail in rows)
    print("median",*[median(row[i] for row in rows) for i in (4,5)])
    print("max",*[max(abs(row[i]) for row in rows) for i in (6,7,8,9)])
    (root/"measurements.json").write_text(json.dumps(rows,indent=2),encoding="utf8")


if __name__=="__main__":
    root = Path(sys.argv[1])
    fast(root,LOCAL)
    check(root)
