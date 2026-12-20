"""Measure IPA vowel entries after a descending or rising step."""
import base64
import json
from pathlib import Path
import sys

from check_step_i_entry import (SINGERS, continuous, db, encode, engine, excerpt, levels,
                                packs, previous, route, run, samples, variation, verify_time)


def line(symbol, rise, gap, bpm=160):
    data = json.loads(variation(bpm, gap))
    unit = data["lyrics"]["units"][12]
    data["lyrics"]["phrases"][0]["text"] = data["lyrics"]["phrases"][0]["text"].replace(", y ", ", "+("y" if symbol=="i" else symbol)+" ")
    unit.update(text="y" if symbol=="i" else symbol, pronunciation=symbol)
    unit["phonetics"][0]["symbols"] = [symbol]
    for track in data["tracks"]:
        clip = track["clips"][0]
        clip["vocalPerformances"][0]["phonemeEvents"][24]["symbol"] = symbol
        clip["notes"][12].pop("velocity",None)
        clip["notes"][11]["pitch"] = clip["notes"][12]["pitch"]-rise
    return encode(data)


def command(singer):
    return route(singer)+["--step-i-entry"]

def render(root, updated):
    for bpm, sym in ((160,"a"),(120,"o")):
        folder = root/sym
        folder.mkdir(exist_ok=True)
        for singer in SINGERS:
            name = f"{singer}-{sym}"
            cmd = command(singer)+(["--falling-vowel-entry"] if updated else [])
            for mode in (["revised"] if updated else ["joined","base"]):
                data = line(sym,-2,0 if mode=="joined" else bpm//10,bpm)
                dest = folder/f"{name}-{mode}"
                prior = folder/f"{name}-base" if updated else (
                    folder/f"{name}-joined" if mode=="base" else None)
                if not updated:
                    (folder/f"{name}-{mode}.ostf").write_bytes(data)
                reports = run(data,dest,engine(True),routes={"voice.lower":cmd},
                              strict=True,mix=True,reuse=prior)
                print(dest.name,[r["mode"] for r in reports],flush=True)


def scan(root):
    from ostf_sdk._offline_singing import _project_score
    from negotiate import _plan_voice
    rows = []
    for singer in SINGERS:
        folder = root/"a"
        caps = [previous(folder/f"{singer}-a-{mode}",1)[0]["capabilities"]
                for mode in ("base","revised")]
        cases = [(pair,64,-2) for pair in ("ɯa","ɯe","ɯi","ɯo","ɯu","ae","ei","ia","oa","uo","ao","ea","oi")]
        cases += [("ɯa",72,-2),("ɯi",72,-2),("ɯi",64,2),("ɯa",64,2),("aa",64,-2)]
        for pair,midi,rise in cases:
            values = []
            for gap,c in ((0,caps[0]),(16,caps[0]),(16,caps[1])):
                jobs,expansions = _project_score(line(pair[1],rise,gap))
                job,_ = _plan_voice(jobs[1],c,{},{},expansions,False,False)
                # Isolated engine probes vary the first phone and register in memory.
                job["notes"][11]["midi"],job["notes"][12]["midi"] = midi-rise,midi
                job["phonemes"] = job["phonemes"][23:26]
                job["phonemes"][0]["symbol"] = pair[0]
                start = job["phonemes"][0]["startFrame"]
                pos = job["phonemes"][1]["startFrame"]-start
                job["pcm"].update(startFrame=start,frameCount=job["phonemes"][-1]["endFrame"]-start)
                out = continuous.render(job,c,continuous.PROFILES[singer])
                pcm = base64.b64decode(out["audio"])
                if gap and c is caps[0]:
                    baseline = pcm
                if c is caps[1]:
                    assert pcm[:2*(pos+480)] == baseline[:2*(pos+480)]
                    assert pcm[2*(pos+4704):] == baseline[2*(pos+4704):]
                    if rise > 0 or midi == 72 or pair == "aa":
                        assert pcm == baseline
                values.append(levels(pcm,pos))
            joined,before,after = values
            rows.append(dict(singer=singer,pair=pair,midi=midi,rise=rise,
                             joined=joined,before=before,after=after))
            print(singer,pair,midi,rise,round(before[1]-joined[1],2),
                  round(after[1]-joined[1],2),flush=True)
    (root/"scan.json").write_bytes(encode(rows))


def pitch(raw,pos,midi):
    """Local period by normalized correlation around the score pitch, in cents."""
    import math
    x = samples(raw)
    period = 48000/(440*2**((midi-69)/12))
    left,right = round(period*.9),round(period*1.1)
    result = []
    for ms in (10,35,60):
        a = pos+ms*48
        u = x[a:a+24*48]
        energy = sum(t*t for t in u)
        def corr(lag):
            v = x[a+lag:a+lag+len(u)]
            return sum(t*s for t,s in zip(u,v))/(energy*sum(t*t for t in v))**.5
        r = {lag:corr(lag) for lag in range(left,right+1)}
        k = max(r,key=r.get)
        assert left < k < right and r[k] > .8
        fraction = .5*(r[k-1]-r[k+1])/(r[k-1]-2*r[k]+r[k+1])
        result.append(round(1200*math.log2(period/(k+fraction)),3))
    return result


def verify(root):
    rows = []
    for bpm,sym in ((160,"a"),(120,"o")):
        folder = root/sym
        trials = []
        for singer in SINGERS:
            name = f"{singer}-{sym}"
            old, new = folder/f"{name}-base", folder/f"{name}-revised"
            joined = folder/f"{name}-joined"
            data = line(sym,-2,bpm//10,bpm)
            assert (folder/f"{name}-base.ostf").read_bytes() == data
            assert (folder/f"{name}-joined.ostf").read_bytes() == line(sym,-2,0,bpm)
            lead, main, states = previous(new,0)
            assert previous(old,0)[1:] == (main,states)
            ref,x,first = previous(old,1)
            job,y,second = previous(new,1)
            ctrl,z,_ = previous(joined,1)
            caps = job["capabilities"]
            assert caps["fallingVowelEntry"] and caps["engineId"].endswith("-fallingvowel/1")
            assert caps["range"]["stateFormat"] == ref["capabilities"]["range"]["stateFormat"].replace(
                "+nasal-core/6","+nasal-core/7")
            assert {k for k in job if ref[k] != job[k]} == {"capabilities","requestId"}
            assert lead["pcm"] == job["pcm"] == ctrl["pcm"]
            verify_time(lead,json.loads(data),0,vowel=sym)
            verify_time(job,json.loads(data),1,vowel=sym)
            verify_time(ctrl,json.loads(line(sym,-2,0,bpm)),1,vowel=sym)
            u,i,s = job["phonemes"][23:26]
            edge = i["startFrame"]
            assert edge-u["endFrame"] == 300 and ctrl["phonemes"][23]["endFrame"] == edge
            assert edge == ctrl["phonemes"][24]["startFrame"]
            origin = job["pcm"]["startFrame"]
            pos = edge-origin
            assert not any(y[2*(pos-300):2*pos])
            assert x[:2*(pos+480)] == y[:2*(pos+480)]
            assert x[2*(pos+4704):] == y[2*(pos+4704):]
            for idx,(a,b) in enumerate(zip(first,second,strict=True)):
                if idx == 24:
                    assert a["frame"] == b["frame"] == edge and a["eventId"] == b["eventId"]
                    state = bytearray(base64.b64decode(a["state"]))
                    assert state[117:119] == bytes(2)
                    # MIDI 66 uses the smoothstep shoulder at 3/4, MIDI 64 full depth.
                    depth = 27/32 if job["notes"][12]["midi"] == 66 else 1
                    state[117:119] = bytes((2,round(255*.85*depth)))
                    assert bytes(state) == base64.b64decode(b["state"])
                else:
                    assert a == b
            target, before, after = [levels(raw,pos) for raw in (z,x,y)]
            assert before[0] == after[0]
            for k in (1,4):
                assert abs(after[k]-target[k]) < abs(before[k]-target[k])
            print(name, target, before, after, flush=True)
            pitch_curves = [pitch(raw,pos,job["notes"][12]["midi"]) for raw in (z,x,y)]
            assert max(abs(v) for track in pitch_curves for v in track) < 1
            assert max(abs(a-b) for a,b in zip(*pitch_curves[1:])) < .2
            rows.append(dict(singer=singer,bpm=bpm,symbol=sym,joined=target,before=before,
                             after=after,pitchCents=pitch_curves))
            cmd = command(singer)+["--falling-vowel-entry"]
            cuts = (edge-150,edge,edge+480,edge+1200,edge+4704,s["endFrame"])
            pieces = [excerpt(new,1,l,r,cmd)[0] for l,r in zip(cuts,cuts[1:])]
            assert b"".join(pieces) == y[2*(cuts[0]-origin):2*(cuts[-1]-origin)]
            try:
                excerpt(new,1,edge,edge+480,command(singer))
            except ValueError as exc:
                assert "capabilities changed" in str(exc)
            else:
                raise AssertionError("stale state accepted")
            trials.extend([(name,"lower"),(name,"duet")])
        packs(folder,trials,len(y)//2,pos)
    (root/"levels.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    render(root,False)
    render(root,True)
    scan(root)
    verify(root)
