"""Neutral pitch lanes should not alter post-s level control."""
from copy import deepcopy
from pathlib import Path
import base64
import json
import sys

from check_s_i_cycle_crest import FLAGS, HOST, cast, previous, probe, render, PROFILES
from check_air_valley import samples, preview
from check_stop_ending import suffix
from continuous import _flat_s_weight
from xsampa_host import render as bounce


def check_offsets(job, singer, old, new):
    for vowel in ("a","i"):
        job["phonemes"][4]["symbol"] = vowel
        differences = {}
        for cents in (-10,-5,-.01,0,.01,5,10):
            x,y = [probe(job,60,2880,cap,singer,bend=0,offset=cents) for cap in (old,new)]
            assert x[1920:] == y[1920:]
            differences[cents] = max(abs(u-v) for u,v in zip(x,y))
        for sign in (-1,1):
            assert differences[sign*10] == 0 < differences[sign*5] < differences[sign*.01]
            assert abs(differences[sign*.01]-differences[0]) <= 2


def check(root):
    root.mkdir(parents=True)
    source = json.loads((HOST/"mixed.ostf").read_bytes())
    source["timeline"]["tempoChanges"][1]["at"] = 2700
    source["tracks"][0]["clips"][0]["notes"][2]["pitch"] = 60
    flat = deepcopy(source)
    flat["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"].append(
        dict(id="flat.i", targetNoteId="lead.2", unit="cents", interpolation="linear",
             points=[dict(at=t,value=0) for t in (1920,1950,2035,2880)]))
    for cents, gain in [(0,1.),(5,.5),(10,0.),(-5,.5)]:
        curve = dict(interpolation="linear",points=[dict(frame=0,value=0),
                     dict(frame=960,value=cents),dict(frame=3840,value=0)])
        assert _flat_s_weight(curve,0,4800) == gain
    rows = []
    for singer in ("extended","compact-wide"):
        def take(name, doc, enabled):
            options = cast(singer)
            options["default"].extend(FLAGS+["--s-i-cycle-crest","--s-i-bend-crest","--s-i-offset-crest"])
            if enabled:
                options["default"].append("--s-flat-entry")
            dest = root/(singer+"-"+name)
            reports, audit = bounce(json.dumps(doc,ensure_ascii=False).encode(), dest,
                                    start_frame=12000, **options)
            assert reports, audit
            preview(root/(dest.name+".wav"), samples(dest))
            return dest
        plain = take("plain",source,True)
        before = take("off",flat,False)
        after = take("on",flat,True)
        job, pcm, points = previous(after,0)
        old, dry, old_points = previous(before,0)
        a,b = old["capabilities"],job["capabilities"]
        assert a["engineId"] != b["engineId"] and a["timing"] == b["timing"]
        assert old["pitchCurves"] == job["pitchCurves"] and points == old_points
        assert dry != pcm and pcm == previous(plain,0)[1]
        assert (plain/"mix.wav").read_bytes() == (after/"mix.wav").read_bytes()
        assert previous(before,1) == previous(after,1)
        edge = job["phonemes"][4]["startFrame"]-job["pcm"]["startFrame"]
        resumed = render(suffix(job,points[4],4),b,PROFILES[singer])
        assert base64.b64decode(resumed["audio"]) == pcm[2*edge:] and resumed["checkpoints"] == points[4:]
        print(singer,"full match and restart",flush=True)
        check_offsets(deepcopy(job), singer, a, b)
        for vowel in "aeiou":
            job["phonemes"][4]["symbol"] = vowel
            for pitch in (52,60,64,72):
                def run(cap, bend):
                    return probe(job,pitch,2880,cap,singer,bend=bend)
                ref, old_flat, new_flat = run(a,None), run(a,0), run(b,0)
                assert ref == new_flat, (singer,vowel,pitch)
                assert run(a,36) == run(b,36)
                rows.append([singer,vowel,pitch,sum(u!=v for u,v in zip(ref,old_flat)),
                             max(abs(u-v) for u,v in zip(ref,old_flat))])
    print("mismatches before",sum(r[3]>0 for r in rows),"of",len(rows),"after 0")
    (root/"differences.json").write_text(json.dumps(rows,indent=2),encoding="utf8")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
