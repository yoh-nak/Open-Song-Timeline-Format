"""Compare three adjacent engine requests with a continuous two-voice render."""
import argparse
import json
from pathlib import Path
import wave

from check_repeat_mi import PROFILES, command
from checkpoint_excerpt import excerpt, plan, save
from negotiate import _prepare, exchange
from reuse import previous, render


def boundaries(folder,cmd):
    job,pcm,points = previous(folder,0)
    caps = job["capabilities"]
    origin = job["pcm"]["startFrame"]
    end = origin+job["pcm"]["frameCount"]
    for states,start,stop in ((None,139000,160200),(points,origin-1,160200),
                              (points,139000,139000),(points,139001,139000),
                              (points,139000,end+1),(points,139000.0,160200)):
        try:
            plan(job,states,start,stop)
        except ValueError:
            continue
        raise AssertionError("invalid interval accepted")
    try:
        excerpt(folder,0,139000,160200,cmd[:-1])
    except ValueError as e:
        assert "capabilities changed" in str(e)
    else:
        raise AssertionError("incompatible engine accepted")
    last,report = excerpt(folder,0,end-1,end,cmd)
    assert report["pcm"]["frameCount"]==1 and last==pcm[2*(end-origin-1):2*(end-origin)]
    # Deliberately stop at /n/ instead of sending the following /o/.
    start,stop = 141120,160200
    ctx = plan(job,points,start,stop)
    phones = [p for p in ctx["phonemes"] if p["startFrame"]<stop]
    assert phones[-1]["symbol"]=="n" and phones[-1]["endFrame"]==stop
    cut = _prepare(dict(ctx,phonemes=phones,pcm=dict(ctx["pcm"],frameCount=stop-start)),caps)
    _,_,raw = render(cmd,cut,None,exchange)
    expected = pcm[2*(start-origin):2*(stop-origin)]
    first = next(i//2 for i,(a,b) in enumerate(zip(expected,raw)) if a!=b)
    assert phones[-1]["startFrame"]<=start+first<stop
    print("truncated context first differs",stop-start-first,"frames before cut",flush=True)


def verify(source,dest):
    dest.mkdir(parents=True)
    edges = (139000,149040,153000,160200)
    for name in PROFILES:
        folder = source/(name+"-revised")
        cmd = command(name,True)+["--low-i-body","--bend-i-body","--brief-mi-closure",
                                  "--extend-mi-closure","--slide-mi-closure"]
        boundaries(folder,cmd)
        for index in (0,1):
            job,pcm,_ = previous(folder,index)
            origin = job["pcm"]["startFrame"]
            assert job["capabilities"]["timing"]["lookaheadFrames"]==30480
            joined = bytearray()
            for k,(start,stop) in enumerate(zip(edges,edges[1:])):
                clip,report = excerpt(folder,index,start,stop,cmd)
                shape = report["contextPcm"]
                assert shape["startFrame"]==(129600,147600,151560)[k]
                assert shape["startFrame"]+shape["frameCount"]==(185040,185040,192240)[k]
                assert report["pcm"]["startFrame"]==start
                assert report["pcm"]["frameCount"]==stop-start==len(clip)//2
                target = dest/name/str(index)/str(k)
                save(target,clip,report)
                assert json.loads((target/"excerpt.json").read_bytes())==report
                with wave.open(str(target/"excerpt.wav"),"rb") as w:
                    assert w.getparams()[:4]==(1,2,48000,stop-start)
                    joined.extend(w.readframes(stop-start))
            assert joined==pcm[2*(edges[0]-origin):2*(edges[-1]-origin)]
            print(name,index,len(joined)//2,"frames identical",flush=True)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source",type=Path)
    parser.add_argument("dest",type=Path)
    args = parser.parse_args()
    verify(args.source,args.dest)
