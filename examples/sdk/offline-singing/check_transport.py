"""Compare offline transport visits with direct addressing of confirmed source PCM."""
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from check_variant_edits import members
from make_transfer import HERE, digest


def check(root, package, pin):
    original = members(package)
    plan = json.loads((HERE/"transport.json").read_bytes())
    normal = ("extended","compact")

    def run(name, spans, fade=0, cast=normal, python=None, adaptive=False):
        data = dict(plan,spans=spans)
        src, dest = root/(name+".json"), root/name
        src.write_text(json.dumps(data),encoding="utf8")
        mode = "adaptive-"+adaptive if isinstance(adaptive,str) else "adaptive" if adaptive else None
        subprocess.run(["node",HERE/"transport.mjs",package,pin,src,dest,*cast,"allow-approximation",
                        str(fade),*(["--"+mode] if mode else []),*([python] if python else [])],check=True)
        report = json.loads((dest/"transport.json").read_bytes())
        assert report.get("fadeMode") == mode
        assert report["packageSha256"] == pin and report["planSha256"] == digest(src.read_bytes())
        size = sum(b-a for a,b in spans)
        assert report["output"]["frameCount"] == size
        frames = []
        for entry in report["outputs"]:
            path = dest/entry["file"]
            assert digest(path.read_bytes()) == entry["sha256"]
            with wave.open(str(path)) as stream:
                assert stream.getparams()[:4] == (1,2,48000,size)
                frames.append(struct.unpack(f"<{size}h",stream.readframes(size)))
        assert all((a+b)//2 == m for a,b,m in zip(*frames,strict=True))
        pos = 0
        for i, ((a,b),visit) in enumerate(zip(spans,report["visits"],strict=True)):
            assert visit["outputStartFrame"] == pos and visit["frameCount"] == b-a
            assert visit["jump"] == (i>0 and a!=spans[i-1][1])
            for j,row in enumerate(visit["stems"]):
                assert row["singer"] == cast[j]
                if not visit["overlap"]:
                    assert row["route"]=="silence" and not any(frames[j][pos:pos+b-a])
                else:
                    assert row["route"] == ("resynthesized" if python else "stored"),row
            pos += b-a
        if not fade:
            for j,voice in enumerate(("lead","lower")):
                raw = original[f"assets/voice.{voice}.{cast[j]}.wav"][44:]
                pcm = struct.unpack(f"<{len(raw)//2}h",raw)
                first = plan["origin"]+21000
                expected = tuple(pcm[t-first] if first<=t<first+len(pcm) else 0
                                 for a,b in spans for t in range(a,b))
                assert frames[j] == expected
        return frames,report["visits"]

    spans = plan["spans"]
    raw,visits = run("raw",spans)
    assert raw == run("resume",spans,python=sys.executable)[0]
    assert visits[2]["outputStartFrame"] == 80951
    for track in raw:
        assert track[80951:109800] == track[109800:138649]
    faded,edges = run("smooth",spans,96)
    jumps = [v["outputStartFrame"] for v in edges if v["jump"]]
    assert len(jumps)==5 and all(v["fadeFramesPerSide"]==96 for v in edges if v["jump"])
    affected = {i for p in jumps for i in range(p-96,p+96)}
    for before,after in zip(raw,faded,strict=True):
        assert all(after[p-1] == after[p] == 0 for p in jumps)
        assert all(x==y for i,(x,y) in enumerate(zip(before,after)) if i not in affected)
    merged = [[spans[0][0],spans[2][1]],*spans[3:]]
    assert run("merged",merged,96)[0] == faded
    from check_adaptive import compare
    compare(run,spans,merged,raw,faded)
    short = [[103188,103193],[112823,112826],[103188,103189]]
    _,tiny = run("tiny",short,96)
    assert [v.get("fadeFramesPerSide") for v in tiny] == [None,1,0]
    assert run("tiny-auto",short,96,adaptive=True)[1] == tiny
    tiny_pcm,split = run("tiny-split",short,96,adaptive="split")
    assert [(v["fadeOutFrames"],v["fadeInFrames"]) for v in split if v["jump"]] == [(1,1),(0,0)]
    assert tiny_pcm == run("tiny-ref",short,96)[0]
    run("swapped",[[103188,111003],[112823,125000],[103188,111003]],cast=normal[::-1],python=sys.executable)
    for changes in (dict(rateHz=44100),dict(spans=[]),dict(spans=[[1,1]]),
                    dict(spans=[[0,800000],[0,800000]]),dict(spans=[[1,2]]*33)):
        bad = root/"bad.json"
        bad.write_text(json.dumps(dict(plan,**changes)),encoding="utf8")
        out = root/"rejected"
        result = subprocess.run(["node",HERE/"transport.mjs",package,pin,bad,out,*normal,
                                 "allow-approximation","96"],capture_output=True)
        assert result.returncode and not out.exists()
    assert digest(package.read_bytes()) == pin
    print("8 visits, repeated PCM, two casts, 5 smoothed jumps, split invariance and 5 rejections passed")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        check(Path(tmp),Path(sys.argv[1]),sys.argv[2])
