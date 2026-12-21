"""Compare measured pitch changes by interval and check the retained score."""
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import struct
import sys

from check_morning_pitch import estimate
from connected_si import read
from morning_arc import contour
from morning_pitch import glide, previous_by_voice, render, rms, song
from morning_timing import timed


def check_scores(root):
    assert (root/"fixed.ostf").read_bytes() == glide()
    assert (root/"timed.ostf").read_bytes() == timed()
    fixed, variable, original = map(json.loads,(glide(),timed(),song()))
    for a,b,c in zip(fixed["tracks"],variable["tracks"],original["tracks"],strict=True):
        def lanes(track):
            return track["clips"][0]["vocalPerformances"][0]["pitchCurves"]
        for curve in lanes(c):
            assert curve in lanes(a) and curve in lanes(b)
        for x,y in zip(lanes(a),lanes(b),strict=True):
            pts = y["points"]
            assert all(p["at"] < q["at"] for p,q in zip(pts,pts[1:]))
            for p,q in zip(x["points"],pts,strict=True):
                assert p["value"] == q["value"]
                q["at"] = p["at"]
    assert variable == fixed


def check(original, root):
    check_scores(root)
    widths = defaultdict(list)
    durations = defaultdict(set)
    gates, stable = [], []
    for label in ("original","reverse"):
        folder = root/label
        reports = json.loads((folder/"timing.json").read_bytes())
        refs, parts = [], []
        for name,path,source,report in zip(("fixed","timed"),(original/label,folder),
                                            (glide(),timed()),reports,strict=True):
            assert (path/"paired.ostf").read_bytes() == source
            full = previous_by_voice(path/"full")
            assert full == previous_by_voice(path/"edit")
            edits = [json.loads((path/"edit"/f"{i}.report.json").read_bytes()) for i in (0,1)]
            assert [r["mode"] for r in edits] == ["reused","partial"]
            assert edits[1]["resumedAt"] == 172800
            changes, mixes = render(full)
            mix = mixes["arc"]
            assert report["voices"] == changes
            assert report["sourceSha256"] == hashlib.sha256(source).hexdigest()
            assert (report["startFrame"],report["frameCount"]) == (28800,472080)
            assert not any(mix[129599:144000]) and not any(mix[291599:309600])
            wav = read(folder/(name+".wav"))
            gain = report["gain"]
            assert gain == 2048/rms(mix) and abs(rms(wav)-2048)<.1
            assert wav == [round(v*gain) for v in mix]
            refs.append(full)
            parts.append(wav)
        assert parts[0] == read(original/label/"glide.wav")
        assert read(folder/"compare.wav") == parts[0]+[0]*24000+parts[1]
        for key in ("voice.lead","voice.lower"):
            waves = []
            for full in refs:
                job,raw,_ = full[key]
                waves.append(struct.unpack("<472080h",contour(job,raw)[1][-1]))
            baseline = refs[0][key][0]
            assert job["notes"] == baseline["notes"] and job["phonemes"] == baseline["phonemes"]
            lanes = {c["targetNoteId"]:c["points"] for c in job["pitchCurves"]}
            for i in (0,1,2,5,6,7,10,11,12):
                left,right = job["notes"][i:i+2]
                step = right["midi"]-left["midi"]
                if not step:
                    continue
                frame = right["startFrame"]
                a,b = lanes[left["id"]],lanes[right["id"]]
                assert a[-1]["frame"] == b[0]["frame"] == frame
                assert a[-1]["value"] == -b[0]["value"] == 50*step
                length = frame-a[-5]["frame"]
                assert length == b[4]["frame"]-frame
                durations[abs(step)].add(length/48)
                center = frame-28800
                mid = (left["midi"]+right["midi"])/2
                seqs = [[estimate(wave,center+48*k,mid) for k in (-80,-15,0,15,80)] for wave in waves]
                assert all(None not in seq for seq in seqs)
                widths[abs(step)].append([abs(seq[3]-seq[1]) for seq in seqs])
                gates.append([abs(seq[2]) for seq in seqs])
                for seq in seqs:
                    stable.extend((abs(seq[0]+50*step),abs(seq[4]-50*step)))
        print(label,flush=True)
    for step in sorted(widths):
        print(step,sorted(durations[step]),len(widths[step]),
              [sum(v)/len(v) for v in zip(*widths[step])],sum(a<b for a,b in widths[step]))
    print("gate",[(sum(v)/len(v),max(v)) for v in zip(*gates)],sum(a<b for a,b in gates))
    print("max stable error",max(stable))
    assert len(gates)==34 and max(stable)<1
    assert len(durations[2])>1
    assert all(max(durations[k]) < min(durations[k+1]) for k in (1,2,3))


if __name__ == "__main__":
    check(Path(sys.argv[1]),Path(sys.argv[2]))
