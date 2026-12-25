"""Compare post-rest noise and state after shortening a pre-note consonant."""
import base64
import json
from pathlib import Path
import sys

from check_rest_s_edit import render_edits, previous
from check_rest_s_phase import render, PROFILES, suffix
from continuous import GLOTTAL_STATE


def changes(a,b,origin):
    assert len(a)==len(b)
    indices = [origin+i//2 for i in range(0,len(a),2) if a[i:i+2]!=b[i:i+2]]
    return dict(first=indices[0], last=indices[-1], count=len(indices))


def check_controls(root):
    from copy import deepcopy
    from check_rest_s_phase import probe

    for singer in ("extended","compact-wide"):
        job = previous(root/singer/"base",0)[0]
        caps = job["capabilities"]
        prior = dict(caps,engineId=caps["engineId"].removesuffix("-restsairclock/1"))
        del prior["restSAirClock"]
        linked = deepcopy(job)
        linked["phonemes"] = linked["phonemes"][2:5]
        linked["phonemes"][0]["endFrame"] = linked["phonemes"][1]["startFrame"]
        linked["pcm"].update(startFrame=48000,frameCount=76500)
        assert render(linked,prior,PROFILES[singer])["audio"] == render(linked,caps,PROFILES[singer])["audio"]
        for vowel in "aeiou":
            job["phonemes"][4]["symbol"] = vowel
            def residual(profile):
                x,y = [probe(job,52,n,profile,singer,bend=0) for n in (300,500)]
                return max(abs(u-v) for u,v in zip(x[4800:],y[4800:]))
            before,after = residual(prior),residual(caps)
            print(singer,vowel,before,after)
            assert after < before


def check(root):
    render_edits(root, air_clock=True)
    analyze(root)
    check_controls(root)


def analyze(root):
    results = {}
    for singer in ("extended","compact-wide"):
        versions = []
        for name in ("base","edited"):
            job,pcm,states = previous(root/singer/name,0)
            cap = job["capabilities"]
            assert cap["restSAirClock"] and cap["engineId"].endswith("-restsairclock/1")
            old = dict(cap, engineId=cap["engineId"].removesuffix("-restsairclock/1"))
            del old["restSAirClock"]
            start = job["pcm"]["startFrame"]
            fric,vowel,next_note = [p["frame"] for p in states[3:6]]
            assert (start,vowel,next_note)==(12000,76500,124500)
            for idx in (3,4):
                part = suffix(job,states[idx],idx)
                answer = render(part,cap,PROFILES[singer])
                assert base64.b64decode(answer["audio"])==pcm[2*(states[idx]["frame"]-start):]
                assert answer["checkpoints"]==states[idx:]
            # Start at the fresh /s/ so both modes have identical input state.
            control = render(suffix(job,states[3],3),old,PROFILES[singer])
            reference = base64.b64decode(control["audio"])
            # _balance_s_release adapts the tail of the hiss to the new vowel.
            span = min(288,(vowel-fric)//2)
            keep = 2*(vowel-fric-span)
            assert reference[:keep] == pcm[2*(fric-start):2*(fric-start)+keep]
            assert reference[2*(vowel-fric)-2:2*(vowel-fric)] == pcm[2*(vowel-start)-2:2*(vowel-start)]
            versions.append((pcm,states,reference[2*(vowel-fric):]))
        (x,a,old_x),(y,b,old_y) = versions
        before = changes(old_x,old_y,vowel)
        after = changes(x[2*(vowel-start):],y[2*(vowel-start):],vowel)
        assert before["last"] >= next_note and after["last"] < next_note
        assert x[2*(next_note-start):] == y[2*(next_note-start):]
        def state(point):
            return GLOTTAL_STATE.unpack(base64.b64decode(point["state"]))
        assert [i for i,(u,v) in enumerate(zip(state(a[4]),state(b[4]))) if u!=v]==[10]
        # Identical PCM need not imply identical energy followers.
        assert a[-1]==b[-1]
        results[singer] = dict(before=before,after=after,nextStateEqual=a[5]==b[5])
        print(singer,results[singer],flush=True)
    (root/"effects.json").write_text(json.dumps(results,indent=2),encoding="utf8")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
