"""Check /i/ before a Spanish nasal or fricative in a Japanese–Spanish duet."""
import base64
import json
from pathlib import Path
import secrets
import sys

import continuous
from check_short_entry import (blind, check_endpoints, check_pack, check_page, command,
                               db, encode, excerpt, page, previous, read, run, samples, shortened)


def lyric(symbol, ticks=320):
    data = json.loads(shortened(ticks))
    word = {"m": "mami", "s": "Sami", "n": "Nami"}[symbol]
    lyrics = data["lyrics"]
    unit = next(u for u in lyrics["units"] if u["id"] == "unit.13")
    unit.update(text=word[:2], pronunciation=symbol+"a")
    unit["phonetics"][0]["symbols"] = [symbol, "a"]
    phrase = lyrics["phrases"][0]
    phrase["text"] = phrase["text"].replace("y camino", f"y {word} no")
    for track in data["tracks"]:
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        events[25]["symbol"] = symbol
    return encode(data)

CASES = [(f"s{ms}", "s", ms*16//5) for ms in (80,90,100,110,150,180)] + [
    ("m", "m", 320), ("n", "n", 320)]


def render(root):
    root.mkdir(parents=True)
    for flag in (False, True):
        prior = None
        cmd = command(True)
        if not flag:
            cmd.remove("--linked-s-release")
        for name, symbol, ticks in CASES:
            data = lyric(symbol,ticks)
            if not flag:
                (root/f"{name}.ostf").write_bytes(data)
            folder = root/f"{name}-{'revised' if flag else 'base'}"
            reports = run(data,folder,cmd,strict=True,mix=True,reuse=prior)
            print(folder.name,[r["mode"] for r in reports],flush=True)
            prior = folder


def verify(root):
    rows = []
    for name, symbol, ticks in CASES:
        assert (root/f"{name}.ostf").read_bytes() == lyric(symbol,ticks)
        old, new = root/f"{name}-base", root/f"{name}-revised"
        for voice in (0,1):
            ref, x, before = previous(old,voice)
            job, y, after = previous(new,voice)
            check_endpoints(job)
            assert {k for k in ref if ref[k]!=job[k]} == {"capabilities","requestId"}
            assert "-linkedsrelease2/" in job["capabilities"]["engineId"]
            assert before == after and len(x) == len(y)
            vowel, consonant, following = job["phonemes"][24:27]
            assert [p["symbol"] for p in (vowel,consonant,following)] == ["i",symbol,"a"]
            edge = consonant["startFrame"]
            assert edge == vowel["endFrame"] and edge+1440 == consonant["endFrame"] == following["startFrame"]
            assert edge-vowel["startFrame"] == (ticks*15 if voice else 5760)
            origin = job["pcm"]["startFrame"]
            pos = edge-origin
            assert x[:2*(pos-288)] == y[:2*(pos-288)] and x[2*(pos-1):] == y[2*(pos-1):]
            # Check both the reused lead and edits rendered from saved checkpoints.
            if (name,voice) in {("s100",0), ("m",0), ("n",0), ("n",1)}:
                reply = continuous.render(job,job["capabilities"],continuous.PROFILES["compact-unrounded"])
                assert base64.b64decode(reply["audio"]) == y and reply["checkpoints"] == after
            if symbol!="s" or (voice and ticks==576):
                assert x == y
                continue
            a,b = samples(x), samples(y)
            onset = db(a[pos:pos+144])
            gaps = [onset-db(z[pos-144:pos]) for z in (a,b)]
            assert 0 <= gaps[1] < gaps[0] and gaps[0]-gaps[1] <= 5.01
            assert max(map(abs,b[pos-288:pos])) <= max(map(abs,a[pos-432:pos]))
            rows.append(dict(name=name,voice=voice,before=gaps[0],after=gaps[1]))
            print(name,voice,*[round(v,3) for v in gaps],flush=True)
            if name=="s100" or (voice and name=="s80"):
                cuts = (edge-432,edge-120,edge,edge+1440)
                parts = [excerpt(new,voice,l,r,command(True))[0] for l,r in zip(cuts,cuts[1:])]
                assert b"".join(parts) == y[2*(pos-432):2*(pos+1440)]
    (root/"release.json").write_bytes(encode(rows))
    cases = [(name,part) for name in ("s80","s90","s100","s110","s150") for part in ("lower","duet")]
    blind(root,secrets.randbits(63),cases=cases,reader=read)
    page(root,cases,frames=41311)
    check_pack(root,cases,reader=read,frames=41311)
    check_page(root,cases,frames=41311)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    verify(root)
