"""After a rest, compare plain and horizontal /s/ entries near 12 ms."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys

from check_air_valley import preview, samples
from check_s_i_cycle_crest import FLAGS, HOST, cast, previous, probe, render, PROFILES
from check_stop_ending import suffix
from region_pitch import _period
from xsampa_host import render as bounce


def level(x):
    return 10*math.log10(sum(v*v for v in x)/len(x))


def check(root):
    root.mkdir(parents=True)
    source = json.loads((HOST/"mixed.ostf").read_bytes())
    source["timeline"]["tempoChanges"][1]["at"] = 2700
    clip = source["tracks"][0]["clips"][0]
    clip["notes"][2]["pitch"] = 60
    perf = clip["vocalPerformances"][0]
    perf["phonemeEvents"][3].update(start=1910,duration=10)
    plain = json.dumps(source,ensure_ascii=False).encode()
    perf["pitchCurves"].append(dict(id="flat.i", targetNoteId="lead.2", unit="cents",
                                   interpolation="linear", points=[dict(at=t,value=0)
                                                                  for t in (1920,1950,2880)]))
    flat = json.dumps(source,ensure_ascii=False).encode()
    rows = []
    for singer in ("extended","compact-wide"):
        options = cast(singer)
        options["default"].extend(FLAGS+["--s-i-cycle-crest","--s-i-bend-crest",
                                         "--s-i-offset-crest","--s-flat-entry","--brief-s"])
        folder = root/singer
        for name,raw in (("plain",plain),("flat",flat)):
            reports,audit = bounce(raw,folder/name,start_frame=12000,**options)
            assert reports,audit
        job,pcm,points = previous(folder/"flat",0)
        caps = job["capabilities"]
        assert caps["sShortFlatEntry"] and caps["engineId"].endswith("-sflatentry/2")
        assert previous(folder/"plain",0)[1:] == (pcm,points)
        assert (folder/"plain/mix.wav").read_bytes() == (folder/"flat/mix.wav").read_bytes()
        phones = job["phonemes"]
        assert phones[3]["startFrame"]-phones[2]["endFrame"] == 5500
        edge = phones[4]["startFrame"]-job["pcm"]["startFrame"]
        assert phones[4]["startFrame"]-phones[3]["startFrame"] == 500
        for idx in (3,4):
            start = points[idx]["frame"]-job["pcm"]["startFrame"]
            answer = render(suffix(job,points[idx],idx),caps,PROFILES[singer])
            assert base64.b64decode(answer["audio"]) == pcm[2*start:]
            assert answer["checkpoints"] == points[idx:]
        old = dict(caps, engineId=caps["engineId"].replace("-sflatentry/2","-sflatentry/1"))
        del old["sShortFlatEntry"]
        control = render(job,old,PROFILES[singer])
        import struct
        prior = base64.b64decode(control["audio"])
        x = struct.unpack(f"<{len(prior)//2}h",prior)
        y = samples(folder/"flat")
        assert x[:edge]==y[:edge] and x[edge+1920:]==y[edge+1920:] and x!=y
        for label,values in (("before",x),("after",y)):
            preview(folder/(label+".wav"),values)
            obs = _period(values[edge+1920:edge+4800])
            assert obs["status"] == "estimated",obs
            cents = 1200*math.log2(obs["measuredHz"]/440)+900
            print(singer,label,"cents",round(cents,3),"onset dB",
                  round(level(values[edge:edge+288])-level(values[edge+1920:edge+4800]),3),flush=True)
        for vowel in "aeiou":
            req = deepcopy(job)
            req["phonemes"][4]["symbol"] = vowel
            for frames in (96,192,384,480,574,575,576,577):
                ref = probe(req,60,frames,caps,singer)
                off,on = [probe(req,60,frames,c,singer,bend=0) for c in (old,caps)]
                assert ref == on, (singer,vowel,frames)
                if frames>=576:
                    assert off==on
                rows.append([singer,vowel,frames,off!=ref,level(ref[:288])-level(off[:288])])
    print("old mismatches",sum(r[3] for r in rows),"of",len(rows),"new 0")
    (root/"delta.json").write_text(json.dumps(rows,indent=2),encoding="utf8")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
