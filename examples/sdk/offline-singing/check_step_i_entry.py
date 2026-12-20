"""Measure whole-tone vowel entries in two new melody and tempo variations."""
import base64
import json
from pathlib import Path
import secrets
import sys
import wave

from check_gap_i_body import (SINGERS, blind, check_pack, check_page, continuous, db,
                              encode, engine, excerpt, page, previous, route, run,
                              samples, score, verify_time)


def variation(bpm, gap):
    data = json.loads(score(gap))
    data["timeline"]["tempoChanges"][4]["bpm"] = bpm
    lines = ((69,71,72,74,72,69,67), (60,62,64,66,64,62,60)) if bpm == 120 else (
             (72,69,67,69,71,72,71), (67,64,62,64,66,67,64))
    for track, line in zip(data["tracks"], lines, strict=True):
        clip = track["clips"][0]
        for n, pitch in zip(clip["notes"][9:16], line, strict=True):
            n["pitch"] = pitch
        perf = clip["vocalPerformances"][0]
        perf["pitchCurves"] = [c for c in perf["pitchCurves"]
                               if c["targetNoteId"] not in {n["id"] for n in clip["notes"][9:16]}]
    return encode(data)


def levels(pcm, pos):
    x = samples(pcm)
    return [round(db(x[pos+48*l:pos+48*r]), 3) for l,r in
            ((0,10), (10,25), (25,50), (50,90), (15,75))]


def render(root, updated):
    for bpm in (120, 160):
        folder = root/str(bpm)
        folder.mkdir(exist_ok=True)
        for singer in SINGERS:
            cmd = route(singer)+(["--step-i-entry"] if updated else [])
            name = f"{singer}-{bpm}"
            for mode in (["revised"] if updated else ["joined", "base"]):
                data = variation(bpm, 0 if mode == "joined" else bpm//10)
                dest = folder/f"{name}-{mode}"
                if not updated:
                    (folder/f"{name}-{mode}.ostf").write_bytes(data)
                prior = folder/f"{name}-base" if updated else (
                    folder/f"{name}-joined" if mode == "base" else None)
                reports = run(data, dest, engine(True), routes={"voice.lower": cmd},
                              strict=True, mix=True, reuse=prior)
                print(dest.name, [r["mode"] for r in reports], flush=True)

def scan(root):
    from ostf_sdk._offline_singing import _project_score
    from negotiate import _plan_voice
    rows = []
    for singer in SINGERS:
        folder = root/"120"
        caps = [previous(folder/f"{singer}-120-{k}", 1)[0]["capabilities"]
                for k in ("base","revised")]
        for midi in (59,61,63,65,67,69,71):
            values = []
            for gap,c in ((0,caps[0]),(12,caps[0]),(12,caps[1])):
                data = json.loads(variation(144, gap))
                notes = data["tracks"][1]["clips"][0]["notes"]
                notes[11]["pitch"], notes[12]["pitch"] = midi-2, midi
                requests, expansions = _project_score(encode(data))
                job, _ = _plan_voice(requests[1], c, {}, {}, expansions, False, False)
                # In-process probe from a fresh state, with the next consonant as context.
                job["phonemes"] = job["phonemes"][23:26]
                start = job["phonemes"][0]["startFrame"]
                job["pcm"].update(startFrame=start,frameCount=job["phonemes"][-1]["endFrame"]-start)
                out = continuous.render(job,c,continuous.PROFILES[singer])
                pcm = base64.b64decode(out["audio"])
                values.append(levels(pcm,job["phonemes"][1]["startFrame"]-start))
            joined, before, after = values
            assert before[0] == after[0]
            row = dict(singer=singer,midi=midi,joined=joined,before=before,after=after)
            rows.append(row)
            print(singer, midi, [(round(before[k]-joined[k],3),round(after[k]-joined[k],3))
                                 for k in (1,4)],flush=True)
    check_scan(rows)
    (root/"scan.json").write_bytes(encode(rows))


def check_scan(rows):
    assert len(rows) == 14
    for r in rows:
        ref, a, b = r["joined"], r["before"], r["after"]
        assert a[0] == b[0]
        if r["midi"] >= 69:
            assert a == b
        else:
            for k in (1,2,3,4):
                assert abs(b[k]-ref[k]) < abs(a[k]-ref[k])


def packs(folder, trials, frames, pos):
    for focus in (False, True):
        dest = folder/"focus" if focus else folder
        if focus:
            dest.mkdir()
        length = 28800 if focus else frames

        def listen(path, part):
            wav = folder/path.name/("1.wav" if part == "lower" else "mix.wav")
            with wave.open(str(wav), "rb") as w:
                assert w.getparams()[:4] == (1, 2, 48000, frames)
                if focus:
                    w.setpos(pos-12000)
                return samples(w.readframes(length))

        blind(dest, secrets.randbits(63), cases=trials, reader=listen)
        page(dest, trials, frames=length)
        check_pack(dest, trials, reader=listen, frames=length)
        check_page(dest, trials, frames=length)


def verify(root):
    rows = []
    for bpm in (120,160):
        folder = root/str(bpm)
        trials = []
        for singer in SINGERS:
            name = f"{singer}-{bpm}"
            old, new = folder/f"{name}-base", folder/f"{name}-revised"
            joined = folder/f"{name}-joined"
            data = variation(bpm, bpm//10)
            assert (folder/f"{name}-base.ostf").read_bytes() == data
            assert (folder/f"{name}-joined.ostf").read_bytes() == variation(bpm,0)
            lead, main, states = previous(new,0)
            assert previous(old,0)[1:] == (main,states)
            ref,x,first = previous(old,1)
            job,y,second = previous(new,1)
            ctrl,z,_ = previous(joined,1)
            caps = job["capabilities"]
            assert caps["stepIEntry"] and caps["engineId"].endswith("-stepientry/1")
            assert caps["range"]["stateFormat"] == ref["capabilities"]["range"]["stateFormat"].replace(
                "+nasal-core/5","+nasal-core/6")
            assert {k for k in job if ref[k] != job[k]} == {"capabilities","requestId"}
            assert lead["pcm"] == job["pcm"] == ctrl["pcm"]
            verify_time(lead,json.loads(data),0)
            verify_time(job,json.loads(data),1)
            verify_time(ctrl,json.loads(variation(bpm,0)),1)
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
                    state[117:119] = bytes((1,255))
                    assert bytes(state) == base64.b64decode(b["state"])
                else:
                    assert a == b
            target, before, after = [levels(raw,pos) for raw in (z,x,y)]
            assert before[0] == after[0]
            for k in (1,4):
                assert abs(after[k]-target[k]) < abs(before[k]-target[k])
            print(name, target, before, after, flush=True)
            rows.append(dict(singer=singer,bpm=bpm,joined=target,before=before,after=after))
            cmd = route(singer)+["--step-i-entry"]
            cuts = (edge-150,edge,edge+480,edge+1200,edge+4704,s["endFrame"])
            pieces = [excerpt(new,1,l,r,cmd)[0] for l,r in zip(cuts,cuts[1:])]
            assert b"".join(pieces) == y[2*(cuts[0]-origin):2*(cuts[-1]-origin)]
            try:
                excerpt(new,1,edge,edge+480,route(singer))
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
