"""Compare disjoint DAW selections with verified two-voice stems."""
import json
from pathlib import Path
import sys
import wave
from unittest.mock import patch

import checkpoint_batch as host
import checkpoint_excerpt as backend
from check_repeat_fall import FULL, SMALL, FLAGS, lower


def ranges(delta):
    # Out of order, including an exact duplicate, consonant, rest and restart.
    return [[205000+delta,225000+delta],[24000,33000],[40000,48000],
            [104544,110000],[112000,117840],[150000+delta,151000+delta],
            [155040+delta,163000+delta],[202000+delta,203040+delta],[24000,33000]]


def check(folder,index,cmd,delta,baseline=False):
    job,saved,points=host.previous(folder,index)
    selected=ranges(delta)
    unions=host.groups(selected,job["pcm"])
    assert len(unions)==8
    plans=list(host.contexts(job,points,unions,False))
    original={p["requestId"] for p,_ in plans}
    shared=list(host.contexts(job,points,unions,True))
    assert 1<len(shared)<len(plans)
    assert all(p["requestId"] in original for p,_ in shared)
    if baseline:
        with patch.object(backend,"render",wraps=backend.render) as calls:
            separate=host.batch(folder,index,selected,cmd)
            assert calls.call_count==len(plans)
    with patch.object(backend,"render",wraps=backend.render) as calls:
        clips=host.batch(folder,index,selected,cmd,share_context=True)
        assert calls.call_count==len(shared)
    for i,((a,b),(clip,report)) in enumerate(zip(selected,clips,strict=True)):
        origin=job["pcm"]["startFrame"]
        assert report["pcm"]==dict(job["pcm"],startFrame=a,frameCount=b-a)
        assert report["requestId"]==job["requestId"] and report["voiceId"]==job["voice"]["id"]
        assert clip==saved[2*(a-origin):2*(b-origin)]
        if baseline:
            assert clip==separate[i][0]
    assert clips[1]==clips[-1] and not any(clips[5][0])
    if index==1:
        assert any(clips[6][0])
    counts=[sum(p["pcm"]["frameCount"] for p,_ in rows) for rows in (plans,shared)]
    print(folder.parent.name,folder.name,index,len(plans),len(shared),counts,flush=True)


def verify(root):
    for label,singer in (("extended",FULL),("compact",SMALL)):
        for name,delta in (("revised",0),("edit",160)):
            folder=root/label/name
            check(folder,1,lower(singer,True),delta,label=="extended" and not delta)
            # Both profiles route the lead to the same command and same score.
            if label=="extended":
                check(folder,0,FULL+FLAGS+["--rest-edge"],delta)


def cli(root,dest):
    import subprocess
    dest.mkdir()
    folder=root/"compact"/"edit"
    job,raw,_=host.previous(folder,1)
    selected=ranges(160)
    path=dest/"ranges.json"
    path.write_text(json.dumps(selected),encoding="utf8")
    output=dest/"clips"
    subprocess.run([sys.executable,"-B",str(Path(host.__file__)),"--share-context",
                    str(folder),"1",str(path),str(output),*lower(SMALL,True)],check=True)
    contexts=set()
    for i,(a,b) in enumerate(selected):
        base=output/str(i)
        report=json.loads((base/"excerpt.json").read_bytes())
        contexts.add(report["contextRequestId"])
        assert report["pcm"]==dict(job["pcm"],startFrame=a,frameCount=b-a)
        origin=job["pcm"]["startFrame"]
        with wave.open(str(base/"excerpt.wav")) as stream:
            assert stream.getparams()[:4]==(1,2,48000,b-a)
            assert stream.readframes(b-a)==raw[2*(a-origin):2*(b-origin)]
    print("CLI",len(contexts),"renders",len(selected),"clips",flush=True)


if __name__=="__main__":
    verify(Path(sys.argv[1]))
    cli(Path(sys.argv[1]),Path(sys.argv[2]))
