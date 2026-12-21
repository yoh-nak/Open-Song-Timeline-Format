"""Stepped mid vowels following a rest in a two-voice score."""
from pathlib import Path
import sys

from check_rest_m_opening import check, save, COMPACT, EXTENDED, listen


def generate(folder,name,cmd,v,enabled,gap=120,reuse=None):
    flags=["--phrase-dynamics","--vowel-entry","--rest-entry","--breath-variation",
           "--rest-air-span","--nasal-blend","--nasal-reentry","--nasal-balance",
           "--oral-opening","--mid-front-opening","--nasal-n","--rest-n-opening",
           "--nasal-closure","--nasal-n-support","--nasal-support","--nasal-register","--n-fundamental",
           "--high-rest-n","--mid-vowel-balance","--mid-vowel-curve"]
    if enabled:
        flags.append("--mid-vowel-step")
    save(folder,name,cmd,v,True,gap=gap,reuse=reuse,extra=flags,nasal_ticks=72,nasal="n",
         last_midi=81 if v=="e" else 78,bend=400,stepped=True)


def sweep(folder,label):
    import base64
    import math
    import struct
    from check_rest_m_opening import previous,continuous
    job,raw,states=previous(folder/"base",0)
    m,v=job["phonemes"][3:]
    a,b=m["startFrame"],v["startFrame"]
    shape=dict(job["pcm"],startFrame=a,frameCount=v["endFrame"]-a)
    curve,=job["pitchCurves"]
    assert [p["frame"]-b for p in curve["points"]]==[0,4850,9650,14400]
    assert curve["interpolation"]=="step"
    rows=[]
    for depth in (400,-400,200,-200,50,0,None):
        points=[dict(p,value=depth if i==1 else 0) for i,p in enumerate(curve["points"])]
        curves=[] if depth is None else [dict(curve,points=points)]
        part=dict(job,pitchCurves=curves,pcm=shape,resume=states[3],phonemes=[m,v])
        spans=[]
        for on in (False,True):
            caps=dict(job["capabilities"],midVowelStep=on)
            out=continuous.render(part,caps,continuous.PROFILES[label])
            audio=base64.b64decode(out["audio"])
            if not on:
                original=out
            else:
                assert original["checkpoints"]==out["checkpoints"]
                assert audio[:2*(b-a+4850)]==base64.b64decode(original["audio"])[:2*(b-a+4850)]
                if depth in (None,0,50):
                    assert original["audio"]==out["audio"]
            vals=struct.unpack_from("<14400h",audio,2*(b-a))
            db=[10*math.log10(sum(x*x for x in vals[i:i+960])/960/32768**2)
                for i in range(2400,11041,240)]
            spans.append(max(db)-min(db))
        print(folder.parent.name,label,depth,*spans,flush=True)
        if depth is not None and abs(depth)>=200:
            assert spans[1]<spans[0]
        rows.append(f"{depth}\t{spans[0]:.5f}\t{spans[1]:.5f}\n")
    (folder/"levels.tsv").write_text("cents\tbefore_dB\tafter_dB\n"+"".join(rows),encoding="utf8")


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for v in "eo":
        for label,cmd in (("compact",COMPACT),("extended",EXTENDED)):
            folder=root/v/label
            folder.mkdir(parents=True)
            generate(folder,"base",cmd,v,False)
            generate(folder,"revised",cmd,v,True)
            generate(folder,"long",cmd,v,True,gap=720,reuse=folder/"revised")
            generate(folder,"fresh",cmd,v,True,gap=720)
            check(folder,label,"n",changed_frames=0)
            sweep(folder,label)
        listen(root/v,frames=43200)
