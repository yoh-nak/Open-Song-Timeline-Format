"""Pre-note /n/ in Japanese /me ne/ and /mo no/ across two rest lengths."""
from pathlib import Path
import sys

from check_rest_m_opening import check, save, COMPACT, EXTENDED, listen


def generate(folder,name,cmd,v,enabled,gap=120,reuse=None):
    flags=["--phrase-dynamics","--vowel-entry","--rest-entry","--breath-variation",
           "--rest-air-span","--nasal-blend","--nasal-reentry","--nasal-balance",
           "--oral-opening","--mid-front-opening","--nasal-n","--rest-n-opening",
           "--nasal-closure","--nasal-n-support","--nasal-support","--nasal-register","--n-fundamental"]
    if enabled:
        flags.append("--high-rest-n")
    save(folder,name,cmd,v,True,gap=gap,reuse=reuse,extra=flags,nasal_ticks=72,nasal="n",last_midi=84)


def register_probe(folder,label):
    from check_rest_m_opening import previous, continuous
    import base64
    job,_,states=previous(folder/"base",0)
    m,v=job["phonemes"][3:]
    a,b=m["startFrame"],v["startFrame"]
    shape=dict(job["pcm"],startFrame=a,frameCount=v["endFrame"]-a)
    def sample(midi,enabled):
        notes=job["notes"][:2]+[dict(job["notes"][2],midi=midi)]
        part=dict(job,notes=notes,pcm=shape,resume=states[3],phonemes=[m,v])
        caps=dict(job["capabilities"],highRestN=enabled)
        return base64.b64decode(continuous.render(part,caps,continuous.PROFILES[label])["audio"])
    for midi in (54,60,66,72,78,84):
        x,y=sample(midi,False),sample(midi,True)
        if midi<=78:
            assert x==y
        else:
            import math,struct
            def level(raw,start,count):
                values=struct.unpack_from("<%dh"%count,raw,2*start)
                return 10*math.log10(sum(i*i for i in values)/count/32768**2)
            levels=[level(raw,960,480) for raw in (x,y)]
            assert levels[1]-levels[0]>4
            delta=abs(level(x,b-a+2400,2400)-level(y,b-a+2400,2400))
            print("vowel delta",delta,flush=True)
            assert delta<.1
            print(label,folder.parent.name,levels,level(y,b-a+2400,2400),flush=True)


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
            check(folder,label,"n",changed_frames=3600)
            register_probe(folder,label)
        listen(root/v,frames=43200)
