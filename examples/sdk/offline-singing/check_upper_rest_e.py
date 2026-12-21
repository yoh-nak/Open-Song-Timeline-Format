"""Compare the same raised Morning Sea score with and without upper /e/ support."""
from pathlib import Path
import sys
import math
import json
from morning_sea import score
from check_short_tap_opening import command, encode, excerpt, listening, previous, read, run, samples, velocity_only
from check_falling_vowel_entry import pitch


def cmd(i):
    return command(i, True)+["--upper-rest-e"]


def level(raw, start, stop):
    x = samples(raw[2*start:2*stop])
    return 10*math.log10(sum(a*a for a in x)/len(x)/32768**2)


def verify(prior, root):
    source = (prior/"short-tap.ostf").read_bytes()
    old, new = prior/"revised-dry", root/"revised-dry"
    run(source,new,cmd(0),routes={"voice.lower":cmd(1)},strict=True,mix=True)
    rows = []
    for i in (0,1):
        j,x,_ = previous(old,i)
        k,y,_ = previous(new,i)
        assert {key for key in j if j[key] != k[key]} == {"capabilities","requestId"}
        event = k["phonemes"][19]
        assert event["symbol"] == "e"
        edge = event["startFrame"]
        pos = edge-k["pcm"]["startFrame"]
        end = event["endFrame"]-k["pcm"]["startFrame"]
        a,b = [level(z,pos+2400,pos+4320) for z in (x,y)]
        print(i,a,b, x==y,flush=True)
        assert x[:2*(pos+576)] == y[:2*(pos+576)] and x[2*end:] == y[2*end:]
        if i:
            assert x == y
        else:
            assert 3.2 < b-a <= 3.51
            before,after = [pitch(z,pos,81) for z in (x,y)]
            assert max(abs(u-v) for u,v in zip(before,after)) < .5
            print(before,after,flush=True)
        cuts = (edge-240,edge,edge+2200,edge+4600,event["endFrame"]+120)
        parts = [excerpt(new,i,l,r,cmd(i))[0] for l,r in zip(cuts,cuts[1:])]
        assert b"".join(parts) == y[2*(pos-240):2*(end+120)]
        rows.append(dict(voice=k["voice"]["id"],before=a,after=b))
    for mode, folder in [("base",old),("revised",new)]:
        dest = root/f"extended-{mode}"
        velocity_only(source,folder,dest)
        left,right,mix = [samples(read(dest/f"{name}.wav")) for name in ("0","1","mix")]
        assert all((l+r)//2 == m for l,r,m in zip(left,right,mix,strict=True))
    (root/"levels.json").write_bytes(encode(rows))
    listening(root,len(mix),pos)


def fixture(root):
    data = json.loads(score())
    for track in data["tracks"]:
        clip = track["clips"][0]
        for note in clip["notes"][10:]:
            note["pitch"] += 12
        left,tap,vowel = clip["vocalPerformances"][0]["phonemeEvents"][16:19]
        assert [p["symbol"] for p in (left,tap,vowel)] == ["i","ɾ","a"]
        left["duration"] += 26
        tap["start"] += 26
        tap["duration"] -= 26
        clip["notes"][11]["duration"] = vowel["duration"] = 96
    source = encode(data)
    root.mkdir()
    (root/"short-tap.ostf").write_bytes(source)
    run(source,root/"revised-dry",command(0,True),
        routes={"voice.lower":command(1,True)},strict=True,mix=True)


def verify_edit(root):
    # A real note edit after the rest must invalidate the right checkpoint.
    data = json.loads((root/"baseline"/"short-tap.ostf").read_bytes())
    data["tracks"][0]["clips"][0]["notes"][12]["pitch"] -= 1
    source = encode(data)
    for name,prior in [("edit",root/"revised-dry"),("fresh",None)]:
        run(source,root/name,cmd(0),routes={"voice.lower":cmd(1)},strict=True,mix=True,reuse=prior)
    for name in ("0.wav","1.wav","mix.wav"):
        assert (root/"edit"/name).read_bytes() == (root/"fresh"/name).read_bytes()
    assert (root/"edit"/"0.wav").read_bytes() != (root/"revised-dry"/"0.wav").read_bytes()
    for i in range(2):
        report = json.loads((root/"edit"/f"{i}.report.json").read_bytes())
        assert report["mode"] == ("reused" if i else "partial")
        if not i:
            assert report["resumedAt"] == 186031 and report["replacedFrames"] == [213509,337680]
        print(i,report["mode"],report.get("resumedAt"),report.get("replacedFrames"),flush=True)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    fixture(root/"baseline")
    verify(root/"baseline",root)
    verify_edit(root)
