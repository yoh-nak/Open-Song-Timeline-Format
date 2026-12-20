"""Compare high /mi/ attacks in two voices with fixed onset and vowel timing."""
import json
from pathlib import Path
import sys

from check_pickup_ramp import probe
from check_falling_vowel_entry import pitch
from check_step_i_entry import db
from morning_sea import encode, previous, samples
from morning_sea import engine, read, route, run, score, velocity_only
from check_step_i_entry import excerpt
from check_pickup_mi import listening


def commands(i, smooth):
    cmd = route("extended") if i else engine(True)
    return cmd+["--settled-release","--pickup-mi","--smooth-pickup-mi"]+(["--upper-mi-body"] if smooth else [])


def render(root):
    data = json.loads(score())
    for track in data["tracks"]:
        clip = track["clips"][0]
        for note in clip["notes"][10:]:
            note["pitch"] += 12
    source = encode(data)
    (root/"high-phrase.ostf").write_bytes(source)
    for smooth,mode in enumerate(("base","revised")):
        dest = root/f"{mode}-dry"
        run(source,dest,commands(0,smooth),routes={"voice.lower":commands(1,smooth)},
            strict=True,mix=True)
        velocity_only(source,dest,root/f"extended-{mode}")
        print(mode,flush=True)


def levels(raw,midi):
    u = samples(raw)
    early = db(u[480:1200])
    vowel = db(u[5040:6480])
    return dict(early=early,vowel=vowel,gap=vowel-early,cents=pitch(raw,0,midi))


def sweep(root):
    rows = []
    for i,profile in enumerate(("compact-unrounded","extended")):
        j,_,_ = previous(root/"base-dry",i)
        for midi in (65,69,71,72,74,76,77,78,80,82,85):
            pair = []
            for enabled in (False,True):
                job = dict(j,capabilities=dict(j["capabilities"],upperMiBody=enabled))
                pair.append(probe(job,profile,4800,midi,True))
            (x,a),(y,b) = pair
            assert a["checkpoints"] == b["checkpoints"]
            assert x[:288] == y[:288] and x[2*(2666-96):] == y[2*(2666-96):]
            if midi <= 71 or midi >= 85:
                assert x == y
            before,after = levels(x,midi),levels(y,midi)
            lift = after["early"]-before["early"]
            print(profile,midi,round(lift,3),after["cents"],flush=True)
            assert -.001 <= lift <= 3.001
            assert before["vowel"] == after["vowel"]
            if midi == 76:
                assert 2.9 < lift and max(map(abs,after["cents"])) < 1.
            rows.append(dict(profile=profile,midi=midi,before=before,after=after))
    (root/"register.json").write_bytes(encode(rows))


def verify(root):
    for i in range(2):
        j,x,t = previous(root/"base-dry",i)
        k,y,u = previous(root/"revised-dry",i)
        assert t == u and k["capabilities"]["upperMiBody"]
        assert {field for field in j if j[field] != k[field]} == {"requestId","capabilities"}
        a,m,v = k["phonemes"][14:17]
        onset = m["startFrame"]
        assert onset == 230031 and onset-a["endFrame"] == 10667
        assert m["endFrame"] == v["startFrame"] == onset+2666
        origin = k["pcm"]["startFrame"]
        pos = onset-origin
        assert not any(y[2*(pos-10667):2*pos])
        for l,r in ((x,y),tuple(read(root/f"extended-{mode}"/f"{i}.wav")
                               for mode in ("base","revised"))):
            assert l[:2*(pos+144)] == r[:2*(pos+144)]
            assert l[2*(pos+2570):] == r[2*(pos+2570):]
            assert (l == r) == bool(i)
        before,after = [levels(raw[2*pos:],69 if i else 77) for raw in (x,y)]
        print(i,before,after,flush=True)
        if not i:
            assert 2.9 < after["early"]-before["early"] < 3.01
        cuts = (onset-480,onset,onset+960,onset+2666,onset+4100)
        parts = [excerpt(root/"revised-dry",i,l,r,commands(i,True))[0]
                 for l,r in zip(cuts,cuts[1:])]
        assert b"".join(parts) == y[2*(cuts[0]-origin):2*(cuts[-1]-origin)]
    left,right,mix = [samples(read(root/"extended-revised"/f"{name}.wav"))
                      for name in ("0","1","mix")]
    assert all((l+r)//2 == m for l,r,m in zip(left,right,mix,strict=True))
    listening(root,len(mix),pos)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    render(root)
    sweep(root)
    verify(root)
