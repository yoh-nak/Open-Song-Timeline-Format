"""Compare restarted and joined vowels without changing either score or the engine."""
import json
from pathlib import Path
import sys

from restart_host import match_contour

from check_restart_host import (SINGERS, apply, digest, engine, excerpt, match, packs, phrase,
                                pitch, previous, probe, read, route, run, verify_time)
from check_step_i_entry import encode, levels


def render(root):
    for singer in SINGERS:
        for gap in (0,48):
            name = f"{singer}-68"
            mode = "dry" if gap else "joined"
            data = phrase(gap,midi=68)
            (root/f"{name}-{mode}.ostf").write_bytes(data)
            reports = run(data,root/f"{name}-{mode}",engine(True),
                          routes={"voice.lower":route(singer)},strict=True,mix=True,
                          reuse=root/f"{name}-joined" if gap else None)
            print(name,mode,[r["mode"] for r in reports],flush=True)
        apply(phrase(48,midi=68),phrase(0,midi=68),root/f"{name}-dry",root/f"{name}-joined",
              root/f"{name}-base","voice.lower","lower.12.p1")


def scan(root):
    rows = []
    for singer in SINGERS:
        caps = previous(root/f"{singer}-68-dry",1)[0]["capabilities"]
        for midi in (57,60,62,64,66,68,70,72,74):
            ref,edge = probe(caps,singer,0,midi)
            for gap in (4,16,48):
                raw,pos = probe(caps,singer,gap,midi)
                assert edge == pos
                legacy,old = match(raw,ref,pos)
                wet,new = match_contour(raw,ref,pos,7050)
                assert raw[:2*(pos+480)] == wet[:2*(pos+480)]
                assert raw[2*(pos+4320):] == wet[2*(pos+4320):]
                assert match_contour(raw,ref,pos,4704) == (legacy,old)
                assert abs(new["peakGainDb"]) <= 2.400001
                if "contour" in new:
                    assert abs(new["afterDb"]) < abs(old["afterDb"])
                    assert all(abs(b) <= abs(a) for a,b in zip(new["contour"]["beforeDb"],
                                                               new["contour"]["afterDb"]))
                else:
                    assert wet == legacy and new == old
                rows.append(dict(singer=singer,midi=midi,gapTicks=gap,
                                 legacy=old["afterDb"],result=new["afterDb"],active="contour" in new))
            print(singer,midi,round(old["afterDb"],3),round(new["afterDb"],3),flush=True)
    (root/"scan.json").write_bytes(encode(rows))


def controls():
    import struct
    def take(a,b,c):
        values = [0]*480+[a]*720+[b]*1200+[c]*1920+[0]*480
        return struct.pack("<4800h",*values)
    dry = take(6000,5000,4000)
    for ref in (take(5000,5500,3000),take(7000,4000,3000),take(5000,4500,0)):
        assert match_contour(dry,ref,0,6000) == match(dry,ref,0)
    for tail,end in ((4400,2400),(3400,4320)):
        ref = take(5000,4100,tail)
        wet,row = match_contour(dry,ref,0,6000)
        assert row["contour"]["endOffsetFrames"] == end
        assert wet[:960] == dry[:960] and wet[2*end:] == dry[2*end:]
        assert all(0 <= y <= x for x,y in zip(struct.unpack("<4800h",dry),
                                              struct.unpack("<4800h",wet)))
    assert match_contour(dry,dry,0,6000) == match(dry,dry,0)


def verify(root):
    controls()
    trials,rows = [],[]
    for singer in SINGERS:
        name = f"{singer}-68"
        dry,joined,base,new = [root/f"{name}-{k}" for k in ("dry","joined","base","revised")]
        source = (root/f"{name}-dry.ostf").read_bytes()
        ref = (root/f"{name}-joined.ostf").read_bytes()
        assert source == phrase(48,midi=68) and ref == phrase(0,midi=68)
        if not new.exists():
            apply(source,ref,dry,joined,new,"voice.lower","lower.12.p1",contour=True)
        report = json.loads((new/"restart.json").read_bytes())
        job,x,_ = previous(dry,1)
        lead,main,_ = previous(dry,0)
        ctrl,y,_ = previous(joined,1)
        for j,data,i in ((job,source,1),(lead,source,0),(ctrl,ref,1)):
            verify_time(j,json.loads(data),i,vowel="a")
        assert job["pcm"] == lead["pcm"] == ctrl["pcm"]
        assert read(new/"0.wav") == read(base/"0.wav") == main
        edge = job["phonemes"][24]["startFrame"]
        duration = job["phonemes"][24]["endFrame"]-edge
        pos = edge-job["pcm"]["startFrame"]
        assert duration == 7050 and edge-job["phonemes"][23]["endFrame"] == 900
        assert (report["startFrame"],report["endFrame"]) == (edge+480,edge+4320)
        z,metrics = match_contour(x,y,pos,duration)
        old,_ = match(x,y,pos)
        assert old == read(base/"1.wav") and z == read(new/"1.wav")
        assert all(report[k] == v for k,v in metrics.items())
        assert digest(read(new/"mix.wav")) == report["mixPcmSha256"]
        assert not any(z[2*(pos-900):2*pos])
        assert x[:2*(pos+480)] == z[:2*(pos+480)] and x[2*(pos+4320):] == z[2*(pos+4320):]
        target,before,after = [levels(raw,pos) for raw in (y,old,z)]
        for k in (1,2,3,4):
            assert abs(after[k]-target[k]) < abs(before[k]-target[k])
        tones = [pitch(raw,pos,68) for raw in (old,z)]
        assert max(abs(a-b) for a,b in zip(*tones)) < .1
        # Resume both sources. Retain the analysis window even for an inner crop.
        block,_ = excerpt(dry,1,edge,edge+4320,route(singer))
        control,_ = excerpt(joined,1,edge,edge+4320,route(singer))
        piece,local = match_contour(block,control,0,duration)
        assert local == metrics and piece == z[2*pos:2*(pos+4320)]
        rows.append(dict(singer=singer,pitchCents=tones,target=target,before=before,after=after))
        print(rows[-1],flush=True)
        trials.extend([(name,"lower"),(name,"duet")])
    (root/"levels.json").write_bytes(encode(rows))
    packs(root,trials,len(z)//2,pos)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    render(root)
    scan(root)
    verify(root)
