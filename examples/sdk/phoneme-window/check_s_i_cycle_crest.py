import base64, json, math, struct, sys
from pathlib import Path
from copy import deepcopy

from check_bound_singer import cast, HOST
from continuous import render, PROFILES
from reuse import previous

FLAGS = "--sibilant --soft-onset --s-release --s-onset-level --s-i-entry --s-i-rise".split()


def probe(job, pitch, frames, caps, singer, *, bend=None, offset=0):
    req = deepcopy(job)
    fric, vowel = req["phonemes"][3:5]
    edge = vowel["startFrame"]
    req["phonemes"] = [fric,vowel]
    fric["startFrame"] = edge-frames
    vowel["endFrame"] = edge+5760
    req["notes"] = [dict(req["notes"][2], midi=pitch)]
    req["pitchCurves"] = [] if bend is None else [
        dict(targetNoteId=vowel["resolvedNoteId"], interpolation="linear",
             points=[dict(frame=edge,value=offset), dict(frame=edge+5760,value=offset+bend)])]
    req["pcm"].update(startFrame=edge-frames, frameCount=frames+5760)
    req["capabilities"] = caps
    rendered = render(req, caps, PROFILES[singer])
    raw = base64.b64decode(rendered["audio"])
    return struct.unpack(f"<{len(raw)//2}h",raw)[frames:frames+5760]


def levels(x, pitch):
    p = round(48000/(440*2**((pitch-69)/12)))
    def db(start,width):
        return 10*math.log10(sum(v*v for v in x[start:start+width])/width)
    body = db(1920, (1920//p)*p)
    return [db(96,p*2)-body, db(288,p*2)-body, db(576,p*2)-body, db(0,960)-body]

def check(root):
    from check_air_valley import preview, samples
    from check_stop_ending import suffix
    from xsampa_host import render as bounce

    import subprocess
    bad = subprocess.run(cast("extended")["default"]+["--s-i-cycle-crest"],input=b"",capture_output=True)
    assert bad.returncode and b"requires --s-i-rise" in bad.stderr
    root.mkdir(parents=True)
    score = json.loads((HOST/"mixed.ostf").read_bytes())
    score["timeline"]["tempoChanges"][1]["at"] = 2700
    score["tracks"][0]["clips"][0]["notes"][2]["pitch"] = 60
    raw = json.dumps(score, ensure_ascii=False).encode()
    rows = []
    for singer in ("extended", "compact-wide"):
        paths = []
        for enabled in (False,True):
            opts = cast(singer)
            opts["default"].extend(FLAGS)
            if enabled:
                opts["default"].append("--s-i-cycle-crest")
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
        for key in ("curve","namespace","short","other"):
            req=deepcopy(job)
            req["phonemes"]=req["phonemes"][3:5]
            vowel=req["phonemes"][1]
            req["pcm"].update(startFrame=70500,frameCount=12000)
            vowel["endFrame"]=82500
            if key=="curve":req["pitchCurves"]=[dict(targetNoteId="lead.2",interpolation="linear",points=[dict(frame=76500,value=0),dict(frame=82500,value=24)])]
            if key=="namespace":vowel["namespace"]="private"
            if key=="short":vowel["endFrame"]=80340
            if key=="other":vowel["symbol"]="a"
            def take(enabled):
                return render(req,dict(req["capabilities"],sICycleCrest=enabled),profile)["audio"]
            assert take(True)==take(False),key
        for pitch in (52,57,60,64,69,72,76,79):
            for frames in (1440,2880,6000,10500):
                x,y = [probe(job,pitch,frames,caps,singer) for caps in (a,b)]
                assert x[:288]==y[:288] and x[1920:]==y[1920:]
                assert all(abs(v)<=abs(u) for u,v in zip(x,y))
                left,right = levels(x,pitch)[2], levels(y,pitch)[2]
                if x!=y:
                    assert 0.99 <= right < left and left-right <= 2.01
                else:
                    assert left <= 1.01
                rows.append([singer,pitch,frames,left,right,x!=y])
        print(singer, "exact vowel restart", flush=True)
    changed = [r for r in rows if r[-1]]
    assert changed and len(changed)<len(rows)
    print("changed",len(changed),len(rows),"peak dB",max(r[3] for r in rows),max(r[4] for r in rows))
    (root/"levels.json").write_text(json.dumps(rows,indent=2),encoding="utf8")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
