"""A pitch lane must not remove a quiet vowel just because it exists."""
import base64
import copy
import json
from pathlib import Path
import sys

import continuous
from checkpoint_excerpt import plan
from check_upper_rest_e import (cmd, command, encode, excerpt, level, listening, previous,
                                read, run, samples, velocity_only)
from check_falling_vowel_entry import pitch


def arc(note, cents):
    return dict(id="bend."+note["id"], targetNoteId=note["id"], unit="cents", interpolation="linear",
                points=[dict(at=note["start"]+offset, value=value)
                        for offset,value in ((0,0),(144,cents),(480,0))])


def sweep(folder, i, profile):
    job,raw,points = previous(folder,i)
    event = job["phonemes"][19]
    edge,end = event["startFrame"],event["endFrame"]
    origin = job["pcm"]["startFrame"]
    part = plan(job,points,edge,end)
    assert part["pcm"]["startFrame"] == edge
    part["phonemes"] = part["phonemes"][:1]
    part["pcm"]["frameCount"] = end-edge
    rows = []
    for depth in (None,0,1,-1,25,-25,35,36,50,64,65,80):
        probe = copy.deepcopy(part)
        if depth is not None:
            probe["pitchCurves"].append(dict(id="probe", targetNoteId=event["resolvedNoteId"],
                unit="cents", interpolation="linear", points=[
                    dict(frame=edge,value=0),dict(frame=edge+3600,value=depth),dict(frame=end+2483,value=0)]))
        def body(enabled):
            caps = dict(job["capabilities"],upperRestE=enabled)
            result = continuous.render(probe,caps,continuous.PROFILES[profile])
            return base64.b64decode(result["audio"])[:2*(end-edge)]
        dry,wet = body(False),body(True)
        if depth is None:
            plain = wet
        if depth == 0:
            assert wet == plain
        assert dry[:1152] == wet[:1152]
        before,after = [level(x,2400,4320) for x in (dry,wet)]
        if i or (depth and abs(depth)>=65):
            assert dry == wet
        elif depth in (None,0,1,-1,25,-25):
            assert 3.2 < after-before < 3.51
        if depth in (1,-1):
            assert abs(after-rows[1]["after"]) < .05
        rows.append(dict(cents=depth,before=before,after=after))
    return rows


def compare(prior,root):
    root.mkdir()
    data = json.loads((prior/"baseline"/"short-tap.ostf").read_bytes())
    for track in data["tracks"]:
        clip = track["clips"][0]
        clip["vocalPerformances"][0]["pitchCurves"].append(arc(clip["notes"][12],25))
    source = encode(data)
    (root/"bent.ostf").write_bytes(source)
    for mode,route in [("base",lambda i:command(i,True)),("revised",cmd)]:
        dest = root/mode
        run(source,dest,route(0),routes={"voice.lower":route(1)},strict=True,mix=True)
        velocity_only(source,dest,root/f"extended-{mode}")
    rows = []
    for i,profile in enumerate(("compact-unrounded","extended")):
        j,x,_ = previous(root/"base",i)
        k,y,_ = previous(root/"revised",i)
        assert {key for key in j if j[key] != k[key]} == {"capabilities","requestId"}
        assert k["capabilities"]["engineId"].endswith("-upperreste/2")
        e = j["phonemes"][19]
        edge,end = e["startFrame"],e["endFrame"]
        pos = edge-j["pcm"]["startFrame"]
        assert x[:2*(pos+576)] == y[:2*(pos+576)] and x[2*(pos+end-edge):] == y[2*(pos+end-edge):]
        if i:
            assert x == y
        else:
            a,b = [pitch(z,pos,81) for z in (x,y)]
            assert max(abs(u-v) for u,v in zip(a,b)) < .5
            print(a,b,flush=True)
        rows.append(sweep(prior/"revised-dry",i,profile))
        cuts = (edge-240,edge,edge+3600,edge+4500,end+120)
        parts = [excerpt(root/"revised",i,l,r,cmd(i))[0] for l,r in zip(cuts,cuts[1:])]
        assert b"".join(parts) == y[2*(pos-240):2*(pos+end-edge+120)]
    (root/"levels.json").write_bytes(encode(rows))
    left,right,mix = [samples(read(root/"extended-revised"/f"{n}.wav")) for n in ("0","1","mix")]
    assert all((a+b)//2==m for a,b,m in zip(left,right,mix,strict=True))
    # Restore a flat lane by editing only the lead. Its stem must equal
    # the no-lane reference, with the lower singer reused unchanged.
    lead = data["tracks"][0]["clips"][0]["vocalPerformances"][0]
    assert lead["pitchCurves"][-1]["targetNoteId"] == "lead.12"
    lead["pitchCurves"][-1]["points"][1]["value"] = 0
    flat = encode(data)
    for name,old in (("edit",root/"revised"),("fresh",None)):
        run(flat,root/name,cmd(0),routes={"voice.lower":cmd(1)},strict=True,mix=True,reuse=old)
    for name in ("0.wav","1.wav","mix.wav"):
        assert (root/"edit"/name).read_bytes() == (root/"fresh"/name).read_bytes()
    assert (root/"edit"/"0.wav").read_bytes() == (prior/"revised-dry"/"0.wav").read_bytes()
    for i,mode in enumerate(("partial","reused")):
        assert json.loads((root/"edit"/f"{i}.report.json").read_bytes())["mode"] == mode
    listening(root,len(mix),pos)


if __name__ == "__main__":
    compare(*map(Path,sys.argv[1:]))
