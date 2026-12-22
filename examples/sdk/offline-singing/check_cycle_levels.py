"""Compare adjacent RMS changes using both wall time and nominal pitch periods."""
import json
from pathlib import Path
from statistics import mean
import sys

from check_si_levels import gate,rise
from parallel_vowels import _si_period


def curves():
    note=dict(id="v",startFrame=900,endFrame=1200,midi=48)
    event=dict(startFrame=1000,resolvedNoteId="v")
    points=[dict(frame=900,value=-200),dict(frame=1100,value=0)]
    curve=dict(targetNoteId="v",interpolation="linear",points=points)
    job=dict(notes=[note],pitchCurves=[curve])
    for kind,midi in (("linear",47),("step",46)):
        curve["interpolation"]=kind
        assert abs(_si_period(job,event)-48000/(440*2**((midi-69)/12)))<1e-8


def check(root):
    curves()
    for group,placements in (("prior",((3600,0),(6000,8713))),("adjusted",((4416,3539),(5088,19189))),("held",((3360,993),(4032,9631),(4704,13855),(5616,22341)))):
        rows=[[],[],[],[]]
        for singer in ("compact","extended"):
            j=json.loads((root/singer/"edit/0.request.json").read_bytes())
            for length,offset in placements:
                for midi in range(41,53):
                    raw,old,new=[gate(j,singer,midi,mode,length,offset)
                                 for mode in ("join_si","ease_si","cycle_si")]
                    assert old[:length+24]==new[:length+24] and old[length+5760:]==new[length+5760:]
                    assert max(map(abs,new))<32767
                    if midi>=51:
                        assert old==new
                    period=round(48000/(440*2**((midi-69)/12)))
                    for row,width in zip(rows,(192,240,384,period)):
                        row.append(tuple(rise(z,length,width) for z in (raw,old,new)))
        for i,row in enumerate(rows):
            print(group,i,len(row),[round(mean(col),3) for col in zip(*row)],
                  "worst vs raw",round(max(c-a for a,b,c in row),3),
                  "worst vs ease",round(max(c-b for a,b,c in row),3),flush=True)
        assert mean(c for a,b,c in rows[-1])<mean(b for a,b,c in rows[-1])


if __name__=="__main__":
    check(Path(sys.argv[1]))
