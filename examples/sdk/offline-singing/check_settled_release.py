"""Compare a phrase release after the pitch curve has settled in Morning Sea."""
import base64
import json
from pathlib import Path
import sys
from unittest.mock import patch

from morning_sea import (SINGERS, check_clock, encode, engine, previous, read, route,
                         run, samples, score, velocity_only)
from check_step_i_entry import continuous, db, excerpt, packs
from checkpoint_excerpt import plan


def render(root, prior):
    data = score()
    assert (prior/"morning-sea.ostf").read_bytes() == data
    (root/"morning-sea.ostf").write_bytes(data)
    for singer in SINGERS:
        old = prior/f"{singer}-dry"
        new = root/f"{singer}-dry"
        run(data,new,engine(True)+["--settled-release"],
            routes={"voice.lower":route(singer)+["--settled-release"]},
            strict=True,mix=True,reuse=old)
        velocity_only(data,old,root/f"{singer}-base")
        velocity_only(data,new,root/f"{singer}-revised")
        print(singer,flush=True)


def voice_part(job, states, singer, *, air=True, curve=None):
    section = plan(job,states,83571,115714)
    section["phonemes"] = section["phonemes"][:2]
    section["pcm"]["frameCount"] = section["phonemes"][-1]["endFrame"]-83571
    if curve is not None:
        section["pitchCurves"] = curve
    def synth():
        out = continuous.render(section,job["capabilities"],continuous.PROFILES[singer])
        return samples(base64.b64decode(out["audio"]))[:32143]
    if air:
        return synth()
    # Isolate the measured effect of the model's noise drive in this take.
    with patch.object(continuous,"_release_air",return_value=0.):
        return synth()


def measure(job,raw,states,singer):
    full = samples(raw)
    stop = 115714-job["pcm"]["startFrame"]
    heard = full[stop-32143:stop]
    dry = voice_part(job,states,singer,air=False)
    assert heard[:-2880] == dry[:-2880]
    noise = [v-w for v,w in zip(heard,dry)]
    rows = []
    for l,r in ((60,40),(40,20),(20,10),(10,0)):
        a,b = 32143-48*l,32143-48*r
        rows.append(dict(left=l,right=r,total=db(heard[a:b]),withoutAir=db(dry[a:b]),
                         airDelta=db(noise[a:b])))
    return rows


def variants(base, updated, states, singer):
    curve, = base["pitchCurves"]
    stop = base["phonemes"][7]["endFrame"]
    def shape(delay, value=0):
        last = dict(curve["points"][-1],frame=stop-delay*48,value=value)
        return [dict(curve,points=curve["points"][:2]+[last])]
    # In-process frame probes, independent of wire request identity.
    for curves in ([],shape(0),shape(30),shape(60),shape(150,25)):
        assert voice_part(base,states,singer,curve=curves) == voice_part(
            updated,states,singer,curve=curves)
    for delay,expected in ((60,0.),(90,.5),(120,1.)):
        assert abs(continuous._settled_release(shape(delay)[0],stop)-expected) < 1e-9
    assert continuous._settled_release(dict(curve,interpolation="step"),stop) == 0.
    assert continuous._settled_release(dict(curve,unit="hz"),stop) == 0.
    assert continuous._settled_release(dict(curve,points=curve["points"]+[
        dict(curve["points"][-1],frame=stop)]),stop) == 1.


def verify(root, prior):
    rows,trials = [],[]
    for singer in SINGERS:
        old,new = prior/f"{singer}-dry",root/f"{singer}-dry"
        for i,profile in enumerate(("compact-unrounded",singer)):
            j,x,first = previous(old,i)
            k,y,second = previous(new,i)
            assert first == second and j["pcm"] == k["pcm"]
            assert {field for field in j if j[field] != k[field]} == {"capabilities","requestId"}
            assert k["capabilities"]["settledRelease"]
            assert k["capabilities"]["engineId"] == j["capabilities"]["engineId"]+"-settledrelease/1"
            assert k["capabilities"]["range"] == j["capabilities"]["range"]
            check_clock(k,json.loads(score()),i)
            vowel,following = k["phonemes"][7:9]
            assert vowel["symbol"] == "i" and following["symbol"] == "a"
            origin = j["pcm"]["startFrame"]
            end = vowel["endFrame"]
            pos = end-origin
            assert end == 115714 and following["startFrame"] == end+12857
            assert x[:2*(pos-2880)] == y[:2*(pos-2880)] and x[2*pos:] == y[2*pos:]
            assert x != y and not any(y[2*pos:2*(pos+12857)])
            a,b = [read(root/f"{singer}-{mode}"/f"{i}.wav") for mode in ("base","revised")]
            assert a[:2*(pos-2880)] == b[:2*(pos-2880)] and a[2*pos:] == b[2*pos:]
            assert b[2*(pos-2880):2*pos] == y[2*(pos-2880):2*pos]
            if not i and singer == SINGERS[1]:
                assert y == previous(root/f"{SINGERS[0]}-dry",0)[1]
                continue
            before,after = [measure(job,raw,states,profile) for job,raw,states in
                            ((j,x,first),(k,y,second))]
            assert after[2]["withoutAir"] < before[2]["withoutAir"]-2
            assert after[3]["airDelta"] > before[3]["airDelta"]+3
            assert all(l["total"] > r["total"] for l,r in zip(after,after[1:]))
            assert voice_part(k,second,profile) == samples(y)[pos-32143:pos]
            cmd = route(singer) if i else engine(True)
            cuts = (end-3360,end-1440,end,end+6000,end+12857+1440)
            pieces = [excerpt(new,i,l,r,cmd+["--settled-release"])[0]
                      for l,r in zip(cuts,cuts[1:])]
            assert b"".join(pieces) == y[2*(cuts[0]-origin):2*(cuts[-1]-origin)]
            try:
                excerpt(new,i,end-480,end,cmd)
            except ValueError as exc:
                assert "capabilities changed" in str(exc)
            else:
                raise AssertionError("old capabilities accepted")
            rows.append(dict(voice=k["voice"]["id"],profile=profile,before=before,after=after))
            print(i,profile,before[-1]["airDelta"],after[-1]["airDelta"],flush=True)
        left,right,mix = [samples(read(root/f"{singer}-revised"/f"{name}.wav"))
                          for name in ("0","1","mix")]
        assert all((l+r)//2 == m for l,r,m in zip(left,right,mix,strict=True))
        trials.extend([(singer,"lower"),(singer,"duet")])
    (root/"release.json").write_bytes(encode(rows))
    packs(root,trials,len(mix),pos)


if __name__ == "__main__":
    prior,root = map(Path,sys.argv[1:])
    root.mkdir(parents=True)
    render(root,prior)
    for i,profile in enumerate(("compact-unrounded","extended")):
        old,_,states = previous(prior/"extended-dry",i)
        new,_,_ = previous(root/"extended-dry",i)
        variants(old,new,states,profile)
    verify(root,prior)
