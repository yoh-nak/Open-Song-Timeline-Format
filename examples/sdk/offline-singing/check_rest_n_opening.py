"""Pre-note /n/ in Japanese /me ne/ and /mo no/ across two rest lengths."""
from pathlib import Path
import sys

from check_rest_m_opening import check, controls, save, COMPACT, EXTENDED, listen


def generate(folder,name,cmd,v,enabled,gap=120,reuse=None):
    flags=["--phrase-dynamics","--vowel-entry","--rest-entry","--breath-variation",
           "--rest-air-span","--nasal-blend","--nasal-reentry","--nasal-balance",
           "--oral-opening","--mid-front-opening","--nasal-n"]
    if enabled:
        flags.append("--rest-n-opening")
    save(folder,name,cmd,v,True,gap=gap,reuse=reuse,extra=flags,nasal_ticks=72,nasal="n")


def register_probe(folder,label):
    from check_rest_m_opening import previous, continuous, rise
    import base64
    job,_,states=previous(folder/"base",0)
    m,v=job["phonemes"][3:]
    a,b=m["startFrame"],v["startFrame"]
    shape=dict(job["pcm"],startFrame=a,frameCount=v["endFrame"]-a)
    def sample(midi,enabled):
        notes=job["notes"][:2]+[dict(job["notes"][2],midi=midi)]
        part=dict(job,notes=notes,pcm=shape,resume=states[3],phonemes=[m,v])
        caps=dict(job["capabilities"],restNOpening=enabled)
        return base64.b64decode(continuous.render(part,caps,continuous.PROFILES[label])["audio"])
    for midi in (54,60,66,72,78,84):
        x,y=sample(midi,False),sample(midi,True)
        print(label,folder.parent.name,midi,round(rise(x,b-a),3),round(rise(y,b-a),3),flush=True)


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
            check(folder,label,"n")
            controls(folder,label,"n")
            register_probe(folder,label)
        listen(root/v,frames=43200)
