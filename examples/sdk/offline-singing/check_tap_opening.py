"""Check release and vowel continuity across a connected IPA tap in Mira."""
from pathlib import Path
import sys

from check_upper_mi import commands, db, encode, excerpt, pitch, previous
from morning_sea import read, run, samples, velocity_only


def render(prior,root):
    data = (prior/"high-phrase.ostf").read_bytes()
    (root/"high-phrase.ostf").write_bytes(data)
    run(data,root/"revised-dry",commands(0,True)+["--tap-opening"],
        routes={"voice.lower":commands(1,True)+["--tap-opening"]},strict=True,mix=True)
    velocity_only(data,prior/"revised-dry",root/"extended-base")
    velocity_only(data,root/"revised-dry",root/"extended-revised")


def listening(root,frames,pos):
    from check_step_i_entry import blind, check_pack, check_page, page
    import secrets
    import wave
    for focus in (False,True):
        cases = [("extended","lead"),("extended","lower" if focus else "duet")]
        dest = root/"focus" if focus else root
        if focus:
            dest.mkdir()
        length = 28800 if focus else frames
        def listen(folder,part):
            path = root/folder.name/("0.wav" if part=="lead" else "1.wav" if part=="lower" else "mix.wav")
            with wave.open(str(path),"rb") as w:
                assert w.getparams()[:4] == (1,2,48000,frames)
                if focus:
                    w.setpos(pos-12000+(50551 if part=="lower" else 0))
                return samples(w.readframes(length))
        blind(dest,secrets.randbits(63),cases=cases,reader=listen)
        page(dest,cases,frames=length)
        check_pack(dest,cases,reader=listen,frames=length)
        check_page(dest,cases,frames=length)


def measure(raw,pos,midi):
    u = samples(raw)
    row = {name:db(u[pos+l*48:pos+r*48]) for name,l,r in (
        ("contact",-22,-12),("release",-6,0),("attack",0,6),("body",20,50))}
    row["cents"] = pitch(raw,pos,midi)
    return row


def verify(prior,root):
    rows = []
    for i in range(2):
        j,x,t = previous(prior/"revised-dry",i)
        k,y,u = previous(root/"revised-dry",i)
        old,new = j["capabilities"],k["capabilities"]
        assert new["range"]["stateFormat"] == old["range"]["stateFormat"]+"+tap-opening/1"
        assert new["timing"]["lookaheadFrames"] == old["timing"]["lookaheadFrames"]+2832
        assert {field for field in j if j[field] != k[field]} == {"requestId","capabilities"}
        assert [(p["eventId"],p["frame"]) for p in t] == [(p["eventId"],p["frame"]) for p in u]
        origin = k["pcm"]["startFrame"]
        edge = (245111,295662)[i]
        pos = edge-origin
        for l,r in ((x,y),tuple(read(root/f"extended-{mode}"/f"{i}.wav")
                               for mode in ("base","revised"))):
            assert l[:2*(pos-432)] == r[:2*(pos-432)]
            assert l[2*(pos+960):] == r[2*(pos+960):]
            assert l != r
        for index in (13,17,23):
            tap,vowel = k["phonemes"][index:index+2]
            assert tap["symbol"] == "ɾ" and tap["endFrame"] == vowel["startFrame"]
            midi = next(n["midi"] for n in k["notes"] if n["id"] == vowel["resolvedNoteId"])
            start = vowel["startFrame"]
            before,after = [measure(raw,start-origin,midi) for raw in (x,y)]
            assert max(map(abs,after["cents"])) < .25
            assert before["contact"] == after["contact"] and before["body"] == after["body"]
            if start == edge:
                assert before["attack"] > after["attack"] > after["body"]
                assert before["release"] > after["release"]
                assert after["attack"]-after["body"] < .85
            else:
                assert before == after
            rows.append(dict(voice=k["voice"]["id"],edge=start,midi=midi,
                             symbol=vowel["symbol"],before=before,after=after))
        cuts = (edge-720,edge-240,edge,edge+240,edge+1200)
        cmd = commands(i,True)
        parts = [excerpt(root/"revised-dry",i,l,r,cmd+["--tap-opening"])[0]
                 for l,r in zip(cuts,cuts[1:])]
        assert b"".join(parts) == y[2*(cuts[0]-origin):2*(cuts[-1]-origin)]
        try:
            excerpt(root/"revised-dry",i,edge,edge+240,cmd)
        except ValueError as exc:
            assert "capabilities changed" in str(exc)
        else:
            raise AssertionError("old checkpoint format accepted")
        print(i,edge,flush=True)
    left,right,mix = [samples(read(root/"extended-revised"/f"{name}.wav"))
                      for name in ("0","1","mix")]
    assert all((l+r)//2 == m for l,r,m in zip(left,right,mix,strict=True))
    (root/"taps.json").write_bytes(encode(rows))
    listening(root,len(mix),245111-origin)


if __name__ == "__main__":
    prior,root = map(Path,sys.argv[1:])
    root.mkdir(parents=True)
    render(prior,root)
    verify(prior,root)
