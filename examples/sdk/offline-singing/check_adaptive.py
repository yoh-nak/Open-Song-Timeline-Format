"""Independent PCM checks called by check_transport.py."""
from itertools import pairwise
import sys


def peak(samples):
    return max(abs(a-b) for a,b in pairwise(samples))


def compare(run, spans, merged, raw, faded):
    for cast in (("extended","compact"),("compact","extended")):
        prefix = cast[0]
        if prefix=="compact":
            raw,_ = run(prefix+"-dry",spans,cast=cast)
            faded,_ = run(prefix+"-fixed",spans,96,cast)
        actual,visits = run(prefix+"-adaptive",spans,96,cast,adaptive=True)
        assert actual == run(prefix+"-merged",merged,96,cast,adaptive=True)[0]
        if prefix=="extended":
            assert actual == run("adaptive-resume",merged,96,cast,sys.executable,adaptive=True)[0]
        widths = {v["outputStartFrame"]:v["fadeFramesPerSide"] for v in visits if v["jump"]}
        assert len(widths)==5 and set(widths.values()) <= set(range(24,97,12))
        changed = {i for p,n in widths.items() for i in range(p-n,p+n)}
        for j,(dry,fixed,output) in enumerate(zip(raw,faded,actual,strict=True)):
            assert all(a==b for i,(a,b) in enumerate(zip(dry,output)) if i not in changed)
            for p in widths:
                assert output[p-1] == output[p] == 0
                for lo,hi in ((p-97,p),(p,p+97)):
                    assert peak(output[lo:hi]) <= max(peak(dry[lo:hi]),peak(fixed[lo:hi]))
                    if j<2:
                        assert all(abs(b)<=abs(c)<=abs(a) for a,b,c in
                                   zip(dry[lo:hi],fixed[lo:hi],output[lo:hi]))
        for p in (109800,138649):
            assert sum(v*v for v in actual[0][p:p+240]) > sum(v*v for v in faded[0][p:p+240])
        print(prefix,"adaptive widths",list(widths.values()))
        guarded,rows = run(prefix+"-guarded",spans,96,cast,adaptive="curvature")
        assert guarded == run(prefix+"-guarded-merged",merged,96,cast,adaptive="curvature")[0]
        for row in rows:
            if not row["jump"]:
                continue
            p = row["outputStartFrame"]
            assert widths[p] <= row["fadeFramesPerSide"] <= 96
            for dry,ref,out in zip(raw,faded,guarded,strict=True):
                assert out[p-1] == out[p] == 0
                for indices in (range(p-1,p-99,-1),range(p,p+98)):
                    def curvature(track):
                        side = [track[i] for i in indices]
                        if track is not dry:
                            side.insert(0,0)
                        return peak([b-a for a,b in pairwise(side)])
                    assert curvature(out) <= max(curvature(dry),curvature(ref))
        print(prefix,"curvature widths",[r["fadeFramesPerSide"] for r in rows if r["jump"]])
