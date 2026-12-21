"""Measure gate pitch and timing on both casts, independent of curve evaluation."""
import hashlib
import json
import math
from pathlib import Path
import struct
import sys

from connected_si import read
from morning_arc import contour
from morning_pitch import glide, previous_by_voice, render, rms, song


def estimate(x, center, mid, *, half=720):
    # Normalized autocorrelation on 30 ms by default near the expected pitch.
    w = x[center-half:center+half]
    expected = 48000/(440*2**((mid-69)/12))

    def corr(k):
        a,b = w[:-k],w[k:]
        return sum(v*z for v,z in zip(a,b))/math.sqrt(sum(v*v for v in a)*sum(z*z for z in b))

    k = max(range(round(.82*expected),round(1.18*expected)),key=corr)
    a,b,c = corr(k-1),corr(k),corr(k+1)
    if b <= .55 or b <= max(a,c):
        return None
    period = k+.5*(a-c)/(a-2*b+c)
    return 1200*math.log2(expected/period)


def check_score(root):
    assert (root/"original.ostf").read_bytes() == song()
    assert (root/"glide.ostf").read_bytes() == glide()
    original, changed = map(json.loads,(song(),glide()))
    for t,u in zip(original["tracks"],changed["tracks"],strict=True):
        def perf(track):
            return track["clips"][0]["vocalPerformances"][0]
        lanes = perf(u)["pitchCurves"]
        old = perf(t)["pitchCurves"]
        assert [c for c in lanes if c in old] == old
        assert len({c["targetNoteId"] for c in lanes}) == len(lanes)
        for curve in lanes:
            pts = curve["points"]
            assert all(a["at"] < b["at"] for a,b in zip(pts,pts[1:]))
            assert all(abs(p["value"]) <= 200 for p in pts)
        perf(u)["pitchCurves"] = old
    assert changed == original


def check(original, root):
    check_score(root)
    groups = {"up": [], "down": []}
    stable = []
    widths = {"up": [], "down": []}
    for label in ("original","reverse"):
        target = root/label
        reports = json.loads((target/"glide.json").read_bytes())
        refs = []
        parts = []
        for name,path,source,report in zip(("arc","glide"),(original/label,target),
                                             (song(),glide()),reports,strict=True):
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
            wav = read(target/(name+".wav"))
            gain = report["gain"]
            assert gain == 2048/rms(mix) and abs(rms(wav)-2048)<.1
            assert wav == [round(v*gain) for v in mix]
            parts.append(wav)
            refs.append(full)
        assert read(target/"compare.wav") == parts[0]+[0]*24000+parts[1]
        for key in ("voice.lead","voice.lower"):
            waves = []
            for full in refs:
                job,raw,_ = full[key]
                waves.append(struct.unpack("<472080h",contour(job,raw)[1][-1]))
            baseline = refs[0][key][0]
            assert job["notes"] == baseline["notes"] and job["phonemes"] == baseline["phonemes"]
            lanes = {c["targetNoteId"]: c["points"] for c in job["pitchCurves"]}
            for i in (0,1,2,5,6,7,10,11,12):
                left,right = job["notes"][i:i+2]
                step = right["midi"]-left["midi"]
                if not step:
                    continue
                frame = right["startFrame"]
                a,b = lanes[left["id"]][-1],lanes[right["id"]][0]
                assert a["frame"] == b["frame"] == left["endFrame"] == frame
                assert a["value"] == -b["value"] == 50*step
                center = frame-28800
                mid = (left["midi"]+right["midi"])/2
                measures, spans = [], []
                for take, wave in enumerate(waves):
                    seq = [estimate(wave,center+48*k,mid) for k in (-60,-15,0,15,60)]
                    assert seq[0] is not None and seq[-1] is not None
                    assert seq[1] is not None and seq[3] is not None
                    spans.append(abs(seq[3]-seq[1]))
                    if None not in seq:
                        measures.append(abs(seq[2]))
                    else:
                        print("uncertain", label, key, i, take, seq)
                    stable.extend((abs(seq[0]+50*step),abs(seq[-1]-50*step)))
                direction = "up" if step > 0 else "down"
                widths[direction].append(spans)
                if len(measures) == 2:
                    groups[direction].append(measures)
        print(label, flush=True)
    for direction,group in groups.items():
        for metric, pairs in (("gate",group),("width",widths[direction])):
            before,after = zip(*pairs)
            print(direction,metric,len(pairs),[(sum(v)/len(v),max(v)) for v in (before,after)],
                  "larger",sum(a<b for a,b in pairs))
            assert sum(after) < sum(before)
    print("max stable deviation",max(stable))
    assert sum(map(len,widths.values())) == 34 and all(groups.values())
    assert max(stable) < 1


if __name__ == "__main__":
    check(Path(sys.argv[1]),Path(sys.argv[2]))
