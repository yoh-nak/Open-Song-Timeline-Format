"""Verify synchronized consonant pickup and leading audio before any checkpoint."""
import json
from pathlib import Path
import sys
from checkpoint_batch import batch
from checkpoint_excerpt import excerpt,plan,previous,save
from check_repeat_fall import FULL,SMALL,FLAGS,lower,repeated,run,encode


def delayed(root):
    data=json.loads(repeated(100))
    track,=[t for t in data["tracks"] if t["id"]=="lower"]
    clip=track["clips"][0]
    perf=clip["vocalPerformances"][0]
    del clip["notes"][:2]
    del perf["phonemeEvents"][:2]
    del perf["pitchCurves"]
    links=data["lyrics"]["alignments"]
    links[:]=[a for a in links if not set(a["noteIds"]).intersection(("lower.a","lower.1"))]
    score=encode(data)
    (root/"delayed.ostf").write_bytes(score)
    folder=root/"delayed"
    cmd=lower(FULL,True)
    run(score,folder,FULL+FLAGS+["--rest-edge"],routes={"voice.lower":cmd},strict=True,mix=True)
    job,raw,points=previous(folder,1)
    assert points[0]["frame"]==108000
    context=plan(job,points,21001,24000)
    assert "resume" not in context and context["phonemes"]==[]
    assert context["pcm"]["startFrame"]==21000 and context["pcm"]["frameCount"]==75000
    clip,report=excerpt(folder,1,21001,24000,cmd)
    assert clip==raw[2:6000]==bytes(5998)
    save(root/"early",clip,report)
    print("delayed",report["contextPcm"],flush=True)


def check(folder,singer,dest):
    bounds=[(21000,24000),(23999,24001),(24000,28800),(21480,22440),(21000,28800)]
    stems=[]
    for index,cmd in enumerate((FULL+FLAGS+["--rest-edge"],lower(singer,True))):
        job,saved,points=previous(folder,index)
        assert job["pcm"]["startFrame"]==21000
        assert points[0]["frame"]==(21000,24000)[index]
        if index==1:
            assert "resume" not in plan(job,points,23999,24001)
            assert plan(job,points,24000,24001)["resume"]==points[0]
            for a,b in ((20999,21000),(24000,24000),(21000,21000.5)):
                try:
                    plan(job,points,a,b)
                except ValueError:
                    continue
                raise AssertionError("invalid selection accepted")
            try:
                plan(dict(job,resume=points[0]),points,21000,22000)
            except ValueError as exc:
                assert "original render" in str(exc)
            else:
                raise AssertionError("used future state")
        clips=batch(folder,index,bounds,cmd,share_context=True)
        for (a,b),(clip,report) in zip(bounds,clips,strict=True):
            assert report["pcm"]==dict(job["pcm"],startFrame=a,frameCount=b-a)
            assert clip==saved[2*(a-21000):2*(b-21000)]
        assert clips[0][0]+clips[2][0]==clips[-1][0]
        # Exercise a separate request on either side of the checkpoint.
        left,_=excerpt(folder,index,21480,24000,cmd)
        right,_=excerpt(folder,index,24000,28800,cmd)
        assert left+right==clips[-1][0][960:]
        save(dest/str(index),*clips[-1])
        stems.append(clips[-1][0])
    assert any(stems[0][:6000]) and not any(stems[1][:6000])
    assert all(any(stem[6000:]) for stem in stems)
    print(folder.parent.name,folder.name,"aligned",flush=True)


def verify(source,root):
    for label,singer in (("extended",FULL),("compact",SMALL)):
        for name in ("revised","edit"):
            check(source/label/name,singer,root/label/name)


if __name__=="__main__":
    dest=Path(sys.argv[2])
    dest.mkdir()
    delayed(dest)
    verify(Path(sys.argv[1]),dest)
