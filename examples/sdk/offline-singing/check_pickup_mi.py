"""Compare rested /mi/ pickups in Morning Sea."""
import json
from pathlib import Path
import sys


from morning_sea import (SINGERS, check_clock, encode, engine, previous, read, route,
                         run, samples, score, velocity_only)
from check_step_i_entry import blind, check_pack, check_page, db, excerpt, page
from check_falling_vowel_entry import pitch


def render(root, prior):
    data = score()
    assert (prior/"morning-sea.ostf").read_bytes() == data
    (root/"morning-sea.ostf").write_bytes(data)
    for singer in SINGERS:
        old = prior/f"{singer}-dry"
        new = root/f"{singer}-dry"
        run(data,new,engine(True)+["--settled-release","--pickup-mi"],
            routes={"voice.lower":route(singer)+["--settled-release","--pickup-mi"]},
            strict=True,mix=True,reuse=old)
        velocity_only(data,old,root/f"{singer}-base")
        velocity_only(data,new,root/f"{singer}-revised")
        print(singer,flush=True)


def measure(raw,pos,midi):
    u = samples(raw)
    early,late = [db(u[pos+a*48:pos+b*48]) for a,b in ((10,25),(40,55))]
    cents = pitch(raw,pos,midi)
    assert max(map(abs,cents)) < 9 and abs(cents[-1]) < .5
    return dict(early=early,late=late,rise=late-early,cents=cents)


def listening(root,frames,pos):
    import secrets
    import wave
    cases = [("extended","lead"),("extended","duet")]
    for focus in (False,True):
        dest = root/"focus" if focus else root
        if focus:
            dest.mkdir()
        length = 28800 if focus else frames
        def listen(folder,part):
            path = root/folder.name/("0.wav" if part=="lead" else "mix.wav")
            with wave.open(str(path),"rb") as w:
                assert w.getparams()[:4] == (1,2,48000,frames)
                if focus:
                    w.setpos(pos-12000)
                return samples(w.readframes(length))
        blind(dest,secrets.randbits(63),cases=cases,reader=listen)
        page(dest,cases,frames=length)
        check_pack(dest,cases,reader=listen,frames=length)
        check_page(dest,cases,frames=length)


def verify(root, prior):
    rows = []
    for singer in SINGERS:
        old,new = prior/f"{singer}-dry",root/f"{singer}-dry"
        for i,profile in enumerate(("compact-unrounded",singer)):
            j,x,first = previous(old,i)
            k,y,second = previous(new,i)
            assert first == second and j["pcm"] == k["pcm"]
            assert {field for field in j if j[field] != k[field]} == {"capabilities","requestId"}
            assert k["capabilities"]["pickupMi"]
            assert k["capabilities"]["engineId"] == j["capabilities"]["engineId"]+"-pickupmi/1"
            assert k["capabilities"]["range"] == j["capabilities"]["range"]
            check_clock(k,json.loads(score()),i)
            last,m,v = k["phonemes"][14:17]
            assert (m["symbol"],v["symbol"]) == ("m","i")
            origin = j["pcm"]["startFrame"]
            start = m["startFrame"]
            pos = start-origin
            assert start == 230031 and start-last["endFrame"] == 10667
            assert m["endFrame"] == v["startFrame"] == start+2666
            assert not any(y[2*(pos-10667):2*pos])
            a,b = [read(root/f"{singer}-{mode}"/f"{i}.wav") for mode in ("base","revised")]
            for left,right in ((x,y),(a,b)):
                assert left[:2*(pos+144)] == right[:2*(pos+144)]
                assert left[2*(pos+2160):] == right[2*(pos+2160):]
                assert (left == right) == bool(i)
            assert b[2*pos:2*(pos+2666)] == y[2*pos:2*(pos+2666)]
            if not i and singer == SINGERS[1]:
                assert y == previous(root/f"{SINGERS[0]}-dry",0)[1]
                continue
            before,after = [measure(raw,pos,57 if i else 65) for raw in (x,y)]
            if not i:
                assert 1.7 < before["rise"]-after["rise"] < 2
            else:
                assert before == after and after["rise"] < 3
            cmd = (route(singer) if i else engine(True))+["--settled-release"]
            cuts = (start-960,start,start+960,start+2666,start+4500)
            pieces = [excerpt(new,i,l,r,cmd+["--pickup-mi"])[0]
                      for l,r in zip(cuts,cuts[1:])]
            assert b"".join(pieces) == y[2*(cuts[0]-origin):2*(cuts[-1]-origin)]
            try:
                excerpt(new,i,start,start+480,cmd)
            except ValueError as exc:
                assert "capabilities changed" in str(exc)
            else:
                raise AssertionError("old capabilities accepted")
            rows.append(dict(voice=k["voice"]["id"],profile=profile,before=before,after=after))
            print(i,profile,before,after,flush=True)
        left,right,mix = [samples(read(root/f"{singer}-revised"/f"{name}.wav"))
                          for name in ("0","1","mix")]
        assert all((l+r)//2 == m for l,r,m in zip(left,right,mix,strict=True))
    (root/"pickup.json").write_bytes(encode(rows))
    listening(root,len(mix),pos)


if __name__ == "__main__":
    prior,root = map(Path,sys.argv[1:])
    root.mkdir(parents=True)
    render(root,prior)
    verify(root,prior)
