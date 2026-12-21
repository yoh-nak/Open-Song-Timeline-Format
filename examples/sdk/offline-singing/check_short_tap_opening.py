"""Compare short IPA tap releases and vowel gates in the raised Morning Sea duet."""
import json
from pathlib import Path
import sys

from check_tap_opening import commands, encode, excerpt, read, run, velocity_only
from check_pickup_mi import listening
from check_tap_opening import previous, samples, db
from checkpoint_excerpt import plan
import continuous
import base64


def probe(j,t,profile,tap,vowel):
    # Frame-domain stress case. Hold the post-/i/ checkpoint and tap onset fixed.
    start = j["phonemes"][17]["startFrame"]
    part = plan(j,t,start,start+1)
    a,b = part["phonemes"][:2]
    edge = start+tap
    part["phonemes"] = [dict(a,endFrame=edge),dict(b,startFrame=edge,endFrame=edge+vowel)]
    part["notes"] = [dict(n,startFrame=edge,endFrame=edge+vowel)
                     if n["id"] == b["resolvedNoteId"] else n for n in part["notes"]]
    part["pcm"]["frameCount"] = tap+vowel
    out = continuous.render(part,j["capabilities"],continuous.PROFILES[profile])
    return base64.b64decode(out["audio"])[:2*(tap+vowel)]


def command(i,short):
    return commands(i,True)+["--tap-opening"]+(["--short-tap-opening"] if short else [])


def render(prior,root):
    data = json.loads((prior/"high-phrase.ostf").read_bytes())
    for track in data["tracks"]:
        clip = track["clips"][0]
        left,tap,vowel = clip["vocalPerformances"][0]["phonemeEvents"][16:19]
        assert [p["symbol"] for p in (left,tap,vowel)] == ["i","ɾ","a"]
        left["duration"] += 26
        tap["start"] += 26
        tap["duration"] -= 26
        clip["notes"][11]["duration"] = vowel["duration"] = 96
    source = encode(data)
    (root/"short-tap.ostf").write_bytes(source)
    for short,mode in enumerate(("base","revised")):
        dest = root/f"{mode}-dry"
        run(source,dest,command(0,short),routes={"voice.lower":command(1,short)},
            strict=True,mix=True)
        velocity_only(source,dest,root/f"extended-{mode}")
        print(mode,flush=True)


def sweep(root):
    rows = []
    for i,profile in enumerate(("compact-unrounded","extended")):
        j,_,t = previous(root/"base-dry",i)
        k,_,u = previous(root/"revised-dry",i)
        def compare(tap,vowel):
            x = probe(j,t,profile,tap,vowel)
            y = probe(k,u,profile,tap,vowel)
            assert x[:2*(tap-432)] == y[:2*(tap-432)] and x[2*(tap+960):] == y[2*(tap+960):]
            if tap <= 28*48 or vowel <= 38*48 or (tap >= 44*48 and vowel >= 100*48):
                assert x == y
            a,b = [db(samples(z)[tap:tap+288]) for z in (x,y)]
            rows.append(dict(profile=profile,tap=tap,vowel=vowel,before=a,after=b))
            return a,b
        levels = [compare(52*48,b*48) for b in (50,52,55,60,65,70,80,90,100)]
        if not i:
            spread = [max(col)-min(col) for col in zip(*levels)]
            print("spread",spread,flush=True)
            assert spread[0] > 1.9 and spread[1] < .4
        for a in (28,34,38,42,44):
            compare(a*48,52*48)
        for gate in (38,52,65,100):
            group = [compare(52*48,gate*48+n)[1] for n in (-1,0,1)]
            assert max(group)-min(group) < .02
    (root/"gates.json").write_bytes(encode(rows))


def measure(raw,pos,midi):
    import math
    w = samples(raw)
    levels = {key:db(w[pos+l*48:pos+r*48]) for key,l,r in (
        ("contact",-22,-12),("release",-6,0),("attack",0,6),("body",20,26),("tail",42,50))}
    # A 24 ms correlation window inside the vowel, before the final fade.
    period = 48000/(440*2**((midi-69)/12))
    a = pos+8*48
    def correlation(lag):
        x,y = w[a:a+1152],w[a+lag:a+lag+1152]
        return sum(l*r for l,r in zip(x,y))/(sum(l*l for l in x)*sum(r*r for r in y))**.5
    r = {n:correlation(n) for n in range(round(.9*period),round(1.1*period)+1)}
    k = max(r,key=r.get)
    assert r[k] > .8 and k-1 in r and k+1 in r
    fraction = .5*(r[k-1]-r[k+1])/(r[k-1]-2*r[k]+r[k+1])
    levels["cents"] = 1200*math.log2(period/(k+fraction))
    return levels


def verify(root):
    rows = []
    for i in range(2):
        j,x,t = previous(root/"base-dry",i)
        k,y,u = previous(root/"revised-dry",i)
        old,new = j["capabilities"],k["capabilities"]
        assert new["shortTapOpening"] and t == u
        assert old["range"] == new["range"] and old["timing"] == new["timing"]
        assert {field for field in j if j[field] != k[field]} == {"requestId","capabilities"}
        tap,vowel,next_phone = k["phonemes"][17:20]
        edge = vowel["startFrame"]
        assert tap["startFrame"] == 243301 and tap["endFrame"] == edge == 245111
        assert vowel["endFrame"] == 247594 and next_phone["startFrame"] == 257525
        pos = edge-k["pcm"]["startFrame"]
        for l,r in ((x,y),tuple(read(root/f"extended-{mode}"/f"{i}.wav")
                               for mode in ("base","revised"))):
            assert l[:2*(pos-432)] == r[:2*(pos-432)] and l[2*(pos+960):] == r[2*(pos+960):]
            assert not any(r[2*(pos+2483):2*(pos+12414)])
        before,after = [measure(raw,pos,72 if i else 79) for raw in (x,y)]
        print(i,before,after,flush=True)
        assert abs(after["cents"]-before["cents"]) < .5
        assert all(before[key] == after[key] for key in ("contact","body","tail"))
        if not i:
            assert .9 < before["attack"]-after["attack"] < 1.05
        else:
            assert abs(before["attack"]-after["attack"]) < .01
        rows.append(dict(voice=k["voice"]["id"],before=before,after=after))
        cuts = (edge-720,edge,edge+480,edge+2483,edge+3000)
        parts = [excerpt(root/"revised-dry",i,l,r,command(i,True))[0]
                 for l,r in zip(cuts,cuts[1:])]
        assert b"".join(parts) == y[2*(pos-720):2*(pos+3000)]
    left,right,mix = [samples(read(root/"extended-revised"/f"{name}.wav"))
                      for name in ("0","1","mix")]
    assert all((l+r)//2 == m for l,r,m in zip(left,right,mix,strict=True))
    (root/"short.json").write_bytes(encode(rows))
    listening(root,len(mix),pos)


if __name__ == "__main__":
    prior,root = map(Path,sys.argv[1:])
    root.mkdir(parents=True)
    render(prior,root)
    sweep(root)
    verify(root)
