"""Check the listening pack and the direction of the PCM fundamental peak."""
import json
import math
from pathlib import Path
import sys

from check_blind_phrase import check_pack
from check_blind_turn import check_page
from linked_nasal import CASES, DIRECTIONS, PROFILES, phrase, previous, samples, take


def ridge(x,low,high):
    # Search the expected register with a margin on each side, independent
    # of glide direction. A short window can bias absolute estimates.
    win=[v*(.5-.5*math.cos(math.tau*i/(len(x)-1))) for i,v in enumerate(x)]
    def power(f):
        factor=2*math.cos(math.tau*f/48000)
        a=b=0.
        for v in win:
            a,b=v+factor*a-b,a
        return a*a+b*b-factor*a*b
    return max(range(int(.84*low),int(1.17*high)),key=power)


def verify(root):
    check_pack(root,CASES,reader=take,frames=51680)
    check_page(root,CASES,frames=51680)
    rows = json.loads((root/"measurements.json").read_bytes())
    assert len(rows)==8
    for direction in DIRECTIONS:
        assert (root/(direction+".ostf")).read_bytes()==phrase(direction)
        for name in PROFILES:
            for voice in (0,1):
                job,pcm,states = previous(root/f"{name}-{direction}-revised",voice)
                low,high = sorted(440*2**((n["midi"]-69)/12) for n in job["notes"][1:3])
                x = samples(pcm)
                start,end = [s["frame"]-job["pcm"]["startFrame"] for s in states[4:6]]
                assert (start,end)==(6200,7800)
                peaks = [ridge(x[t:t+672],low,high) for t in (start,(start+end-672)//2,end-672)]
                assert peaks[0]<peaks[1]<peaks[2] if direction=="up" else peaks[0]>peaks[1]>peaks[2]
                row, = [r for r in rows if (r["name"],r["direction"],r["voice"])==(name,direction,voice)]
                if direction=="up" and voice==0:
                    assert row["after"]["nasalVsVowelDb"]>row["before"]["nasalVsVowelDb"]
                print(name,direction,voice,peaks)
    print("8 matched pairs checked. No listening answers collected.")


if __name__=="__main__":
    verify(Path(sys.argv[1]))
