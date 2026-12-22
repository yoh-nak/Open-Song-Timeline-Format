"""Compare voiced tap approaches in Mira and sirena, including restarts."""
import json
from pathlib import Path
import secrets
import struct
import sys

from check_short_si import (encode, excerpt, level, previous, read, run, samples,
                            supported, validate_core_vocal_references, velocity_only)
from check_step_i_entry import blind, check_pack, check_page, page
from continuous import _bridge_tap


def route(i,brief=True):
    return supported(i)+["--tap-approach","--tap-bridge"]+(["--brief-tap-bridge"] if brief else [])


def gates():
    # Guard both sides. The approach can be shorter than a period.
    for length in range(0,20*48+1):
        values = bytearray(struct.pack("<h",8000)*(length+288+2))
        old = values.copy()
        _bridge_tap(old,1,length,4000**2,1.)
        _bridge_tap(values,1,length,4000**2,1.,brief=True)
        assert values[:4] == values[-4:] == struct.pack("<hh",8000,8000)
        if length <= 192 or length >= 768:
            assert values == old
        if length == 466:
            assert values != old
        assert min(samples(values)) >= 5663


def edited(root,source):
    data = json.loads(source)
    data["tracks"][1]["clips"][0]["notes"][11]["pitch"] -= 1
    changed = encode(data)
    validate_core_vocal_references(changed,1048576)
    for name,prior in [("edit",root/"revised"),("fresh",None)]:
        run(changed,root/name,route(0),routes={"voice.lower":route(1)},strict=True,mix=True,reuse=prior)
    for name in ("0.wav","1.wav","mix.wav"):
        assert (root/"edit"/name).read_bytes()==(root/"fresh"/name).read_bytes()
    assert (root/"edit/1.wav").read_bytes()!=(root/"revised/1.wav").read_bytes()
    for i,mode in enumerate(("reused","partial")):
        assert json.loads((root/"edit"/f"{i}.report.json").read_bytes())["mode"] == mode


def compare(root,source):
    gates()
    for name,folder in [("base","bridge"),("revised","revised")]:
        dest = root/f"extended-{name}"
        velocity_only(source,root/folder,dest)
        a,b,mix = [samples(read(dest/f"{n}.wav")) for n in ("0","1","mix")]
        assert all((l+r)//2 == m for l,r,m in zip(a,b,mix,strict=True))
    assert (root/"bridge/0.wav").read_bytes()==(root/"revised/0.wav").read_bytes()
    j,x,_ = previous(root/"bridge",1)
    k,y,_ = previous(root/"revised",1)
    assert {f for f in j if j[f]!=k[f]} == {"capabilities","requestId"}
    assert j["capabilities"]["range"]==k["capabilities"]["range"]
    origin = j["pcm"]["startFrame"]
    for index in (17,24):
        tap = j["phonemes"][index]
        assert tap["symbol"] == "ɾ"
        edge,end = tap["startFrame"],tap["endFrame"]
        start = edge-origin
        contact = end-origin-1344
        body = level(x,start-1536,start-768)
        gains = [level(z,contact-384,contact)-body for z in (x,y)]
        print(index,edge,contact-start,gains,flush=True)
        if index == 17:
            focus = start
            assert gains[0] > 4.5 and 2 < gains[1] < 2.5
            assert x[:2*start]==y[:2*start] and x[2*(contact+288):]==y[2*(contact+288):]
        else:
            assert gains[0] == gains[1]
        cuts = (edge-600,edge,edge+192,contact+origin,end,end+600)
        parts = [excerpt(root/"revised",1,l,r,route(1))[0] for l,r in zip(cuts,cuts[1:])]
        assert b"".join(parts)==y[2*(cuts[0]-origin):2*(cuts[-1]-origin)]
    cases = [("extended","lower"),("extended","duet")]
    for short in (False,True):
        dest = root/"focus" if short else root
        if short:
            dest.mkdir()
        frames = 28800 if short else len(mix)
        def listen(folder,part):
            z = samples(read(root/folder.name/("1.wav" if part=="lower" else "mix.wav")))
            return z[focus-12000:focus+16800] if short else z
        blind(dest,secrets.randbits(63),cases=cases,reader=listen)
        page(dest,cases,frames=frames)
        check_pack(dest,cases,reader=listen,frames=frames)
        check_page(dest,cases,frames=frames)


def swap(root,source):
    for name,brief in [("alternate-off",False),("alternate-on",True)]:
        lower = route(0,brief)
        run(source,root/name,route(0,brief),routes={"voice.lower":lower},strict=True,mix=True)
    j,x,_ = previous(root/"alternate-off",1)
    k,y,_ = previous(root/"alternate-on",1)
    assert {f for f in j if j[f]!=k[f]} == {"capabilities","requestId"}
    tap = j["phonemes"][17]
    start = tap["startFrame"]-j["pcm"]["startFrame"]
    contact = tap["endFrame"]-j["pcm"]["startFrame"]-1344
    assert x[:2*start]==y[:2*start] and x[2*(contact+288):]==y[2*(contact+288):]
    body = level(x,start-1536,start-768)
    gains = [level(z,contact-384,contact)-body for z in (x,y)]
    assert gains[0] > 5 and 2.5 < gains[1] < 3.5
    print("alternate",gains,flush=True)


if __name__ == "__main__":
    prior,root = map(Path,sys.argv[1:])
    root.mkdir()
    source = (prior/"short.ostf").read_bytes()
    for folder,brief in [("bridge",False),("revised",True)]:
        run(source,root/folder,route(0,brief),routes={"voice.lower":route(1,brief)},strict=True,mix=True)
    compare(root,source)
    edited(root,source)
    swap(root,source)
