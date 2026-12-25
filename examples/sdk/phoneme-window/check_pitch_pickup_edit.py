"""Preview a single authored edit and compare the incremental PCM to an independent full render."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_cross_note_bend import HOST, inputs, previous, render, run
from xsampa_host import prepare


def proposal(raw,i):
    return dict(version=1,sourceSha256=sha256(raw).hexdigest(),clipId="clip.lead",
                voiceId="voice.lead",noteId=f"n{i}.1",curveId=f"bend.{i}",
                at={6:2904,18:8856}[i],expectedCents=-32,cents=48)


def command(name):
    return [sys.executable,"-B",str(HOST/"continuous.py"),"--glottal","--nasal-m",
            "--nasal-n","--singer",name,"--nasal-slide","--nasal-curve",
            "--cross-note-nasal","--cross-note-bend"]


def generate(root):
    (ipa,xs),times = inputs()
    root.mkdir(exist_ok=True,parents=True)
    for name,i in (("extended",6),("compact-wide",18)):
        cmd = command(name)
        folder = root/name
        original = folder/"original"
        run(ipa,original,cmd,strict=True,start_frame=0,pitch_plan=True,mix=True)
        full = json.loads(ipa)
        curve = next(c for c in full["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"]
                     if c["id"]==f"bend.{i}")
        curve["points"][0]["value"] = 48
        run(json.dumps(full,ensure_ascii=False).encode(),folder/"full",cmd,strict=True,
            start_frame=0,pitch_plan=True,mix=True)
        for notation,raw in (("ipa",ipa),("xsampa",xs)):
            edit = proposal(raw,i)
            reports,audit = render(raw,folder/notation,cmd,reuse=original,start_frame=0,
                                   pitch_edit=edit)
            result, = reports
            print(name,notation,{k:result.get(k) for k in
                  ("mode","resumedAt","replacedFrames","verifiedOverlapFrames")},flush=True)
        print(name,"finished",flush=True)
    return times

def guards(root):
    (ipa,xs),_ = inputs()
    good = proposal(ipa,6)
    dest = root/"rejected"
    for fields in (dict(version=True),dict(voiceId="other"),dict(clipId="other"),
                   dict(noteId="n18.1"),dict(curveId="bend.18"),dict(expectedCents=0),
                   dict(at=2922,expectedCents=-23),dict(cents=False),dict(cents=float("nan")),
                   dict(cents=2401),dict(cents=-32),dict(sourceSha256=sha256(xs).hexdigest())):
        try:
            render(ipa,dest,[],pitch_edit=dict(good,**fields))
        except ValueError as exc:
            assert "pitch" in str(exc)
        else:
            raise AssertionError(fields)
        assert not dest.exists()


def compare(root,times):
    pair,_ = inputs()
    for name,i in (("extended",6),("compact-wide",18)):
        folder = root/name
        old,original,states = previous(folder/"original",0)
        full = previous(folder/"full",0)
        truth = json.loads((folder/"full/0.report.json").read_bytes())
        start,gate,edge,_,_ = times[i]
        for notation,raw in zip(("ipa","xsampa"),pair):
            dest = folder/notation
            current = previous(dest,0)
            assert current == full
            job,pcm,points = current
            report = json.loads((dest/"0.report.json").read_bytes())
            audit = json.loads((dest/"notation.json").read_bytes())
            assert report["mode"] == "partial" and report["pitchPlan"] == truth["pitchPlan"]
            assert (dest/"mix.wav").read_bytes() == (folder/"full/mix.wav").read_bytes()
            assert audit["sourceSha256"] == sha256(raw).hexdigest()
            assert audit["renderSourceSha256"] == job["sourceSha256"]
            # IPA projection can reserialize X-SAMPA without changing the
            # score. The receipt covers the actual intermediate bytes.
            projected,_ = prepare(raw)
            assert json.loads(projected) == json.loads(pair[0])
            assert audit["beforePitchSha256"] == sha256(projected).hexdigest()
            edit = audit["pitchEdit"]
            assert edit["pointFrame"] == gate and edit["firstPhoneFrame"] == start
            assert edit["interpolation"] == ("linear" if i == 6 else "step")
            assert edit["songTick"] == edit["at"] == proposal(raw,i)["at"]
            link = audit["eventLinks"]["voice.lead"][2*i]
            assert link["alphabet"] == notation and link["noteOffsetFrames"] == -576
            assert link["scorePitchSegments"][0]["firstCents"] == 48
            for field in ("units","notes","phonemes","pcm"):
                assert old[field] == job[field]
            changed = [c for c in job["pitchCurves"] if c not in old["pitchCurves"]]
            curve, = changed
            assert curve["id"] == edit["curveId"]
            derived = [p["value"] for p in curve["points"] if p.get("derived")]
            assert derived == ([17] if i == 6 else [])
            assert points[:2*i] == states[:2*i] and points[2*i] != states[2*i]
            first = next(k//2 for k,(a,b) in enumerate(zip(original,pcm)) if a != b)
            assert start <= first < gate and report["pcmDifference"]["startFrame"] == first
            left = start-job["capabilities"]["timing"]["lookaheadFrames"]
            assert report["replacedFrames"] == [left,len(pcm)//2]
            assert report["resumedAt"] == times[i-1][2]
            assert report["verifiedOverlapFrames"] == left-report["resumedAt"] > 0
            print(name,notation,"first PCM",first,"gate",gate,"overlap",left-report["resumedAt"],flush=True)
        # Reapplying the preview reuses the whole voice. Dropping it restores the original.
        edit = proposal(pair[1],i)
        cmd = command(name)
        again,_ = render(pair[1],folder/"repeat",cmd,reuse=folder/"ipa",start_frame=0,pitch_edit=edit)
        assert again[0]["mode"] == "reused" and previous(folder/"repeat",0) == full
        undo,_ = render(pair[0],folder/"undo",cmd,reuse=folder/"xsampa",start_frame=0)
        assert undo[0]["mode"] == "partial"
        assert previous(folder/"undo",0) == (old,original,states)


def duet(root):
    # The first note cannot reuse an earlier checkpoint. The other singer can.
    raw = (HOST/"mixed.ostf").read_bytes()
    cmd = [sys.executable,"-B",str(HOST/"continuous.py"),"--singer"]
    lead = cmd+["extended"]
    routes = {"voice.lower":cmd+["compact-wide"]}
    edit = dict(version=1,sourceSha256=sha256(raw).hexdigest(),voiceId="voice.lead",
                clipId="clip.lead",noteId="lead.a",curveId="curve.lead",at=0,
                expectedCents=0,cents=25)
    render(raw,root/"duet-original",lead,routes)
    result,audit = render(raw,root/"duet-edit",lead,routes,reuse=root/"duet-original",
                          pitch_edit=edit)
    assert [r["mode"] for r in result] == ["full","reused"]
    assert audit["pitchEdit"]["songTick"] == 960
    assert audit["pitchEdit"]["pointFrame"] == 24000
    assert audit["pitchEdit"]["firstPhoneFrame"] == 21000
    assert previous(root/"duet-original",1)[1:] == previous(root/"duet-edit",1)[1:]
    assert previous(root/"duet-original",0)[1] != previous(root/"duet-edit",0)[1]
    score = json.loads(raw)
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"][0]["points"][0]["value"] = 25
    run(json.dumps(score,ensure_ascii=False).encode(),root/"duet-full",lead,routes,strict=True,mix=True)
    for file in ("0.wav","1.wav","mix.wav"):
        assert (root/"duet-edit"/file).read_bytes() == (root/"duet-full"/file).read_bytes()
    print("duet full/reused and three WAVs matched",flush=True)


def check(root):
    guards(root)
    duet(root)
    compare(root,generate(root))


if __name__ == "__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
