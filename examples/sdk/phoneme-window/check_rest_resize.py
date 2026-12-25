"""Offline pitch and duration edits following a rest, with verified undo."""
import json
from pathlib import Path
import sys

from check_mix_tails import HOST, cast, bounce, previous, mix


def render_cases(root, *, curved=False):
    score = json.loads((HOST/"mixed.ostf").read_bytes())
    clip = score["tracks"][1]["clips"][0]
    events = clip["vocalPerformances"][0]["phonemeEvents"]
    clip["notes"][-2]["duration"] = events[-2]["duration"] = 720
    opts = cast("extended", "compact-wide")
    opts["routes"]["voice.lower"].extend(["--smooth-tail-end","--rest-boundary-resume","--final-rest-resize"])
    if curved:
        opts["routes"]["voice.lower"].append("--final-rest-pitch")
    for name, parent in (("base",None), ("edited","base"), ("direct",None), ("undo","edited")):
        pitch, ticks = (64,1080) if name in ("edited","direct") else (57,720)
        clip["notes"][-1].update(pitch=pitch,duration=ticks)
        events[-1]["duration"] = ticks
        if curved:
            curves = clip["vocalPerformances"][0]["pitchCurves"]
            values = ((0,-80),(240,-80),(600,80),(840,80),(1080,0)) if ticks==1080 else (
                (0,60),(320,-60),(600,0))
            curves[1:] = [dict(id="curve.ending",targetNoteId="lower.4",unit="cents",
                               interpolation="linear" if ticks==1080 else "step",
                               points=[dict(at=3840+t,value=v) for t,v in values])]
        reports, _ = bounce(json.dumps(score,ensure_ascii=False).encode(), root/name,
                            start_frame=12000, voice_ends=True, **opts,
                            **({"reuse":root/parent} if parent else {}))
        print(name, [r["mode"] for r in reports], reports[1].get("resumedAt"),
              reports[1].get("replacedFrames"), flush=True)


def analyze(root, *, curved=False):
    from copy import deepcopy
    import struct
    from check_mix_resize import analyze as receive
    from reuse import _final_rest_plan
    for name, target, prior, hz in (("edited","direct","base",329.628), ("undo","base","edited",220)):
        for i in (0,1):
            assert previous(root/name,i) == previous(root/target,i)
        assert mix(root/name) == mix(root/target)
        report = json.loads((root/name/"1.report.json").read_bytes())
        old, before, points = previous(root/prior,1)
        job, pcm, _ = previous(root/name,1)
        assert report["previousFrameCount"] == len(before)//2 and "pcmDifference" not in report
        assert report["mode"] == "partial" and report["resumedAt"] == 156000
        assert report["verifiedOverlapFrames"] == 46560
        assert report["replacedFrames"] == [202560,12000+len(pcm)//2]
        assert json.loads((root/name/"0.report.json").read_bytes())["mode"] == "reused"
        assert pcm[:2*192000] == before[:2*192000]
        if not curved:
            # Estimate period from a settled 100 ms slice, searching ±20% around score pitch.
            x = struct.unpack_from("<4800h", pcm, 2*(204000-12000+9600))
            assert max(x) > 100
            lag = min(range(round(.8*48000/hz),round(1.2*48000/hz)),
                      key=lambda k:sum((x[j]-x[j+k])**2 for j in range(4400)))
            print(name, round(48000/lag,2), flush=True)
            assert abs(48000/lag/hz-1) < .02
        from ostf_sdk._singing_checkpoints import _verify_overlap
        plan = _final_rest_plan(old,job,points)
        offset = 2*(report["resumedAt"]-12000)
        damaged = bytearray(pcm[offset:])
        damaged[2*report["verifiedOverlapFrames"]-1] ^= 1
        try:
            _verify_overlap(job,plan,before,damaged)
        except ValueError as error:
            assert "overlap differs" in str(error)
        else:
            raise AssertionError("accepted a corrupt overlap")
        for key in ("onset","earlier","capability","shortRest","clock","symbol"):
            a, b = deepcopy(old), deepcopy(job)
            for req in (a,b):
                if key=="shortRest":
                    req["phonemes"][-2]["endFrame"] = 203000
                if key=="capability":
                    del req["capabilities"]["finalRestResize"]
            if key=="onset":
                b["phonemes"][-1]["startFrame"] += 1
            if key=="earlier":
                b["notes"][0]["midi"] += 1
            if key=="clock":
                b["pcm"]["startFrame"] += 1
            if key=="symbol":
                b["phonemes"][-1]["symbol"] = "a"
            assert _final_rest_plan(a,b,points) is None, key
    receive(root, (("base","edited"),("edited","undo")))


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    render_cases(folder)
    analyze(folder)
