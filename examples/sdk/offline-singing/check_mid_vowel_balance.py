"""Sustained mid vowels in two registers and a semitone sweep."""
from pathlib import Path
import sys

from check_rest_m_opening import check, save, COMPACT, EXTENDED, listen


def generate(folder,name,cmd,v,enabled,gap=120,reuse=None):
    flags=["--phrase-dynamics","--vowel-entry","--rest-entry","--breath-variation",
           "--rest-air-span","--nasal-blend","--nasal-reentry","--nasal-balance",
           "--oral-opening","--mid-front-opening","--nasal-n","--rest-n-opening",
           "--nasal-closure","--nasal-n-support","--nasal-support","--nasal-register","--n-fundamental",
           "--high-rest-n"]
    if enabled:
        flags.append("--mid-vowel-balance")
    save(folder,name,cmd,v,True,gap=gap,reuse=reuse,extra=flags,nasal_ticks=72,nasal="n",last_midi=81 if v=="e" else 78)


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
        caps=dict(job["capabilities"],midVowelBalance=enabled)
        return base64.b64decode(continuous.render(part,caps,continuous.PROFILES[label])["audio"])
    import math,struct
    def level(raw):
        values=struct.unpack_from("<2400h",raw,2*(b-a+2400))
        return 10*math.log10(sum(i*i for i in values)/len(values)/32768**2)
    assert sample(66,False)==sample(66,True)
    rows=[]
    for midi in range(77,91):
        x,y=sample(midi,False),sample(midi,True)
        assert x[:2*(b-a+1)]==y[:2*(b-a+1)]
        assert x[2*(v["endFrame"]-a-1):]==y[2*(v["endFrame"]-a-1):]
        rows.append((level(x),level(y)))
    spans=[max(z)-min(z) for z in zip(*rows)]
    print(folder.parent.name,label,spans,flush=True)
    assert spans[1]<spans[0]-3
    (folder/"levels.tsv").write_text("midi\tbefore_dBFS\tafter_dBFS\n"+"".join(
        f"{i}\t{x:.5f}\t{y:.5f}\n" for i,(x,y) in enumerate(rows,77)),encoding="utf8")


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
            register_probe(folder,label)
        listen(root/v,frames=43200)
