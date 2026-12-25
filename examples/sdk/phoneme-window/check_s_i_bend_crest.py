"""Compare curved /si/ attacks with an independent linear-ramp frequency sum."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys

from check_s_i_cycle_crest import FLAGS, HOST, cast, previous, probe, render, PROFILES

def level(x, pitch, bend):
    # Independent geometric sum of frequencies along the 120 ms linear ramp.
    base = 440*2**((pitch-69)/12)/48000
    k = math.log(2)*bend/(1200*5760)
    def cycles(offset, n):
        return base*math.exp(k*offset)*math.expm1(k*n)/math.expm1(k)
    def span(offset, turns):
        return round(math.log1p(turns*math.expm1(k)/(base*math.exp(k*offset)))/k)
    def energy(offset, width):
        return sum(v*v for v in x[offset:offset+width])/width
    return 10*math.log10(energy(576,span(576,2))/energy(1920,span(1920,int(cycles(1920,1920)))))

def phrase_pairs(root, *, offset=False):
    from check_air_valley import preview, samples
    from check_stop_ending import suffix
    from xsampa_host import render as bounce

    score = json.loads((HOST/"mixed.ostf").read_bytes())
    score["timeline"]["tempoChanges"][1]["at"] = 2700
    score["tracks"][0]["clips"][0]["notes"][2]["pitch"] = 60

    for singer in ("extended", "compact-wide"):
        bend = 36 if singer == "extended" else -36
        initial = -bend if offset else 0
        perf = score["tracks"][0]["clips"][0]["vocalPerformances"][0]
        perf["pitchCurves"][1:] = [dict(id="bend.i",targetNoteId="lead.2",unit="cents",
                                       interpolation="linear",points=[dict(at=1920,value=initial),
                                                                     dict(at=2035,value=initial+bend)])]
        raw = json.dumps(score, ensure_ascii=False).encode()
        paths = []
        for enabled in (False,True):
            opts = cast(singer)
            opts["default"].extend(FLAGS+["--s-i-cycle-crest"])
            if enabled or offset:
                opts["default"].append("--s-i-bend-crest")
            if enabled and offset:
                opts["default"].append("--s-i-offset-crest")
            dest = root/(singer+("-on" if enabled else "-off"))
            reports, audit = bounce(raw, dest, start_frame=12000, **opts)
            assert reports, audit
            paths.append(dest)
            preview(root/(dest.name+".wav"), samples(dest))
        before, after = paths
        assert previous(before,1) == previous(after,1)
        job, pcm, points = previous(after,0)
        old, dry, _ = previous(before,0)
        a,b = old["capabilities"],job["capabilities"]
        assert a["engineId"] != b["engineId"] and a["timing"] == b["timing"]
        edge = job["phonemes"][4]["startFrame"]-job["pcm"]["startFrame"]
        assert dry != pcm and dry[:2*(edge+288)] == pcm[:2*(edge+288)]
        assert dry[2*(edge+1920):] == pcm[2*(edge+1920):]
        profile = PROFILES[singer]
        resumed = render(suffix(job, points[4], 4), b, profile)
        assert base64.b64decode(resumed["audio"]) == pcm[2*edge:]
        assert resumed["checkpoints"] == points[4:]
        assert old["pitchCurves"] == job["pitchCurves"] and points == previous(before,0)[2]
        yield singer, job, a, b, profile


def check(root):
    import subprocess
    bad = subprocess.run(cast("extended")["default"]+["--s-i-bend-crest"],input=b"",capture_output=True)
    assert bad.returncode and b"requires --s-i-cycle-crest" in bad.stderr
    root.mkdir(parents=True)
    rows = []
    for singer, job, a, b, profile in phrase_pairs(root):
        for key in ("plain","offset","steep","turn","private","short"):
            req = deepcopy(job)
            req["phonemes"] = req["phonemes"][3:5]
            vowel = req["phonemes"][1]
            req["pcm"].update(startFrame=70500, frameCount=12000)
            vowel["endFrame"] = 82500
            line = req["pitchCurves"][1]["points"]
            if key == "plain":
                req["pitchCurves"] = []
            elif key == "offset":
                line[0]["value"] = 10
            elif key == "steep":
                line[1]["value"] = 120
            elif key == "turn":
                line.insert(1,dict(frame=78000,value=-line[1]["value"]))
            elif key == "private":
                vowel["namespace"] = "private"
            else:
                vowel["endFrame"] = 80340
            assert render(req,a,profile)["audio"] == render(req,b,profile)["audio"], key
        for pitch in (52,60,64,72):
            for frames in (1440,2880,6000,10500):
                for delta in (-36,36):
                    x,y = [probe(job,pitch,frames,caps,singer,bend=delta) for caps in (a,b)]
                    assert x[:288] == y[:288] and x[1920:] == y[1920:]
                    assert all(abs(v)<=abs(u) for u,v in zip(x,y))
                    left,right = level(x,pitch,delta), level(y,pitch,delta)
                    expected = left-min(2.,.8*max(0.,left-1.))
                    assert abs(right-expected)<.015, (left,right,expected)
                    rows.append([singer,pitch,frames,delta,left,right,x!=y])
        print(singer, "exact vowel restart", flush=True)
    changed = [r for r in rows if r[-1]]
    assert changed and len(changed)<len(rows)
    print("changed",len(changed),len(rows),"peak dB",max(r[4] for r in rows),max(r[5] for r in rows))
    (root/"levels.json").write_text(json.dumps(rows,indent=2),encoding="utf8")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
