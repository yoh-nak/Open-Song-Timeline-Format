"""Hold score timing constant and calibrate the pitch window independently."""
import json
import math
from pathlib import Path
import sys

from check_approach import pitch
from check_s_vowels import check
from connected_si import read
from register_sa import compare,phrase,rms,score
from rotate_s import adaptive,previous_by_voice


def reference(midi,sign,offset):
    # Independent integration of the fixture's four control points.
    values=[]
    phase=offset
    for start,end,left,right in ((0,900,-50,55),(900,1860,55,0),(1860,2880,0,-90)):
        for t in range(start,end):
            cents=sign*(left+(right-left)*(t-start)/(end-start))
            values.append(round(8000*math.sin(phase)))
            phase+=math.tau*440*2**((midi-69)/12)*2**(cents/1200)/48000
    return values


def verify(root):
    for midi in (57,69,81):
        source=score(midi)
        song=json.loads(source)
        for track in song["tracks"]:
            note=track["clips"][0]["notes"][3]
            assert note["pitch"]==midi
            note["pitch"]=57
        assert song==json.loads(phrase())
        rows=[]
        for label in ("original","reverse"):
            folder=root/str(midi)/label
            assert (folder/"paired.ostf").read_bytes()==source
            for key,(job,_,_) in previous_by_voice(folder/"edit").items():
                n=job["notes"][3]
                assert n["midi"]==midi and n["endFrame"]-n["startFrame"]==2880
                start=72000 if key=="voice.lead" else 73440
                assert n["startFrame"]==start
                sign=1 if key=="voice.lead" else -1
                pts=job["pitchCurves"][0]["points"]
                assert [(p["frame"]-start,p["value"]*sign) for p in pts]==[
                    (0,-50),(900,55),(1860,0),(2880,-90)]
            original=compare(previous_by_voice(folder/"full"),source)[2]
            gain=2048/rms(original)
            assert read(folder/"original.wav")==[round(v*gain) for v in original]
            group=check(folder,selector=adaptive,expected=source)
            rows.extend(r for r in group if r[0]=="a")
        assert len(rows)==4
        controls=[sign*pitch(reference(midi,sign,math.tau*j/8),900,midi)
                  for sign in (-1,1) for j in range(8)]
        assert all(35<p<43 for p in controls)
        phase=[rms([r[3][i] for r in rows]) for i in range(3)]
        peaks=[55-sum(r[4][i] for r in rows)/4 for i in range(3)]
        print(midi,phase,peaks,[r[1] for r in rows],min(controls),max(controls))
        assert phase[2]<phase[0]
    for label in ("original","reverse"):
        for mode in ("original","fixed","selected"):
            reel=read(root/(label+"-"+mode+".wav"))
            assert len(reel)==144000
            for j,midi in enumerate((57,69,81)):
                part=reel[48000*j:48000*(j+1)]
                assert part[0]==0 and not any(part[28800:])
                assert abs(rms(part[:28800])-2048)<.1
                raw=read(root/str(midi)/label/(mode+".wav"))[28800:57600]
                # Outside the fade, only a constant gain may change the excerpt.
                k=max(range(480,len(raw)),key=lambda i:abs(raw[i]))
                scale=part[k]/raw[k]
                assert max(abs(b-scale*a) for a,b in zip(raw[480:],part[480:]))<=1.01


if __name__=="__main__":
    verify(Path(sys.argv[1]))
