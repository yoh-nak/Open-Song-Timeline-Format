"""Short /i y i/ and its mapped /i i i/ with consecutive reattacks."""
import base64
from pathlib import Path
import sys

from check_reattack_core import chain, FLAGS, MARK, FULL, SMALL, mapping, run, previous, suffix
from check_mixed_open_mid import level
import continuous


def save(root,label,singer,lights,*,prior=None,extra=(),final=75):
    cmd=singer+FLAGS+MARK+["--close-reattack","--brief-reattack","--reattack=a.lead.4","--reattack-core"]
    cmd+=["--light-reattack=a.lead."+str(i) for i in lights]+list(extra)
    policy=mapping(cmd)[1] if singer==SMALL else None
    reports=run(chain(final),root/label,FULL+FLAGS,routes={"voice.lead":cmd},
                ipa_map=policy,strict=True,mix=True,reuse=root/prior if prior else None)
    return [r["mode"] for r in reports]




def dips(raw,origin):
    middle=level(raw,113100-origin-240,480)
    result=[]
    for edge,reference in ((111600,110160),(114600,116040)):
        body=level(raw,reference-origin-240,480)
        low=level(raw,edge-origin-120,240)
        result.append((body+middle)/2-low)
    return result


def build(root):
    root.mkdir()
    (root/"chain.ostf").write_bytes(chain())
    for label,singer in (("extended",FULL),("compact",SMALL)):
        folder=root/label
        folder.mkdir()
        save(folder,"base",singer,[3,4])
        changes=dict(extra=["--brief-light"])
        assert save(folder,"revised",singer,[3,4],prior="base",**changes)==["full","reused"]
        edit=save(folder,"edit",singer,[3,4],prior="revised",final=74,**changes)
        assert edit==["partial","reused"]
        save(folder,"fresh",singer,[3,4],final=74,**changes)


def check(folder,label):
    original,x,states=previous(folder/"base",0)
    job,y,points=previous(folder/"revised",0)
    assert states==points and original["notes"]==job["notes"]
    assert previous(folder/"base",1)[1]==previous(folder/"revised",1)[1]
    assert job["capabilities"]["briefLight"]
    assert [p["symbol"] for p in job["phonemes"][4:]]==["i","i" if label=="compact" else "y","i"]
    assert [p["frame"] for p in points[4:7]]==[108000,111600,114600]
    origin=job["pcm"]["startFrame"]
    before,after=dips(x,origin),dips(y,origin)
    print(label,before,after,flush=True)
    assert all(3<new<6 and 1<old-new<2 for old,new in zip(before,after))
    # The central third of the 62.5 ms vowel stays untouched.
    mid=113100-origin
    assert x[2*(mid-500):2*(mid+500)]==y[2*(mid-500):2*(mid+500)]
    for i in (4,5,6):
        part=suffix(job,points[i],i)
        result=continuous.render(part,job["capabilities"],continuous.PROFILES[label])
        offset=points[i]["frame"]-origin
        assert base64.b64decode(result["audio"])==y[2*offset:]
        assert result["checkpoints"]==points[i:]
    assert previous(folder/"edit",0)==previous(folder/"fresh",0)
    for name in ("0.wav","1.wav","mix.wav"):
        assert (folder/"edit"/name).read_bytes()==(folder/"fresh"/name).read_bytes()
    assert (folder/"edit/mix.wav").read_bytes()!=(folder/"revised/mix.wav").read_bytes()


def verify(root):
    from check_held_slide_level import listen
    for label in ("extended","compact"):
        check(root/label,label)
    listen(root,frames=231480)


if __name__=="__main__":
    root=Path(sys.argv[1])
    build(root)
    verify(root)
