"""Measure /mi/ pickup continuity around a 100 ms rest using the Morning Sea score."""
import base64
import json
from pathlib import Path
import sys

from check_step_i_entry import continuous, db
from morning_sea import encode, previous, samples


from morning_sea import engine, read, route, run, score, velocity_only
from check_step_i_entry import excerpt
from check_pickup_mi import listening, measure


def commands(i, smooth):
    cmd = route("extended") if i else engine(True)
    return cmd+["--settled-release","--pickup-mi"]+(["--smooth-pickup-mi"] if smooth else [])


def render(root):
    data = json.loads(score())
    for track in data["tracks"]:
        clip = track["clips"][0]
        clip["notes"][9]["duration"] += 213
        clip["vocalPerformances"][0]["phonemeEvents"][14]["duration"] += 213
    source = encode(data)
    (root/"shorter-rest.ostf").write_bytes(source)
    for smooth,mode in enumerate(("base","revised")):
        dest = root/f"{mode}-dry"
        run(source,dest,commands(0,smooth),routes={"voice.lower":commands(1,smooth)},
            strict=True,mix=True)
        velocity_only(source,dest,root/f"extended-{mode}")
        print(mode,flush=True)


def probe(job, profile, gap, midi, enabled):
    # In-process frame probe. Keep the onset and score clocks of Mira fixed.
    a,m,v = job["phonemes"][14:17]
    onset = m["startFrame"]
    end = onset-gap
    start = end-1440
    phones = [dict(a,startFrame=start,endFrame=end),m,v]
    notes = [dict(n,midi=midi) if n["id"] == m["resolvedNoteId"] else
             dict(n,startFrame=start,endFrame=end) if n["id"] == a["resolvedNoteId"] else n
             for n in job["notes"]]
    caps = dict(job["capabilities"],smoothPickupMi=enabled)
    part = dict(job,capabilities=caps,phonemes=phones,notes=notes,
                pcm=dict(job["pcm"],startFrame=start,frameCount=v["endFrame"]-start))
    out = continuous.render(part,caps,continuous.PROFILES[profile])
    raw = base64.b64decode(out["audio"])
    return raw[2*(onset-start):],out

def sweep(prior,root):
    rows = []
    for index,profile in enumerate(("compact-unrounded","extended")):
        j,x,t = previous(prior/"extended-dry",index)
        for midi in (53,57,61,65,69,73,76):
            levels = []
            for gap in (4799,4800,3600,3900,4200,4500,4752):
                raw,out = probe(j,profile,gap,midi,True)
                before,old = probe(j,profile,gap,midi,False)
                assert old["checkpoints"] == out["checkpoints"]
                assert before[:288] == raw[:288] and before[4320:] == raw[4320:]
                if gap in (3600,4800):
                    assert before == raw
                levels.append([gap,db(samples(before)[480:1200]),db(samples(raw)[480:1200])])
            print(profile,midi,[[g,round(a,3),round(b,3)] for g,a,b in levels],flush=True)
            rows.append(dict(profile=profile,midi=midi,levels=sorted(levels)))
            (root/"sweep.json").write_bytes(encode(rows))
    return rows


def verify(root,rows):
    assert len(rows) == 14
    for r in rows:
        levels = r["levels"]
        assert [p[0] for p in levels] == [3600,3900,4200,4500,4752,4799,4800]
        assert abs(levels[-1][2]-levels[-2][2]) < .00001
        assert all(-.001 <= b[2]-a[2] < .66 for a,b in zip(levels,levels[1:]))
    assert max(r["levels"][-1][1]-r["levels"][-2][1] for r in rows) > 1.86
    for i in range(2):
        j,x,t = previous(root/"base-dry",i)
        k,y,u = previous(root/"revised-dry",i)
        assert t == u and k["capabilities"]["smoothPickupMi"]
        assert {field for field in j if j[field] != k[field]} == {"requestId","capabilities"}
        a,m,v = k["phonemes"][14:17]
        onset = m["startFrame"]
        assert onset == 230031 and onset-a["endFrame"] == 4750
        assert m["endFrame"] == v["startFrame"] == onset+2666
        origin = k["pcm"]["startFrame"]
        pos = onset-origin
        assert not any(y[2*(pos-4750):2*pos])
        for l,r in ((x,y),tuple(read(root/f"extended-{mode}"/f"{i}.wav")
                               for mode in ("base","revised"))):
            assert l[:2*(pos+144)] == r[:2*(pos+144)]
            assert l[2*(pos+2160):] == r[2*(pos+2160):]
            assert (l == r) == bool(i)
        before,after = [measure(raw,pos,57 if i else 65) for raw in (x,y)]
        print(i,before,after,flush=True)
        if not i:
            assert 1.8 < after["early"]-before["early"] < 1.87
        cuts = (onset-480,onset,onset+960,onset+2666,onset+4100)
        parts = [excerpt(root/"revised-dry",i,l,r,commands(i,True))[0]
                 for l,r in zip(cuts,cuts[1:])]
        assert b"".join(parts) == y[2*(cuts[0]-origin):2*(cuts[-1]-origin)]
    left,right,mix = [samples(read(root/"extended-revised"/f"{name}.wav"))
                      for name in ("0","1","mix")]
    assert all((l+r)//2 == m for l,r,m in zip(left,right,mix,strict=True))
    listening(root,len(mix),pos)


if __name__ == "__main__":
    prior,root = map(Path,sys.argv[1:])
    root.mkdir(parents=True)
    rows = sweep(prior,root)
    render(root)
    verify(root,rows)
