"""Optional pitch transition score for the Blue Morning duet."""
import json
from pathlib import Path
import sys

from blue_morning import render as synthesize
from morning_arc import encode, previous_by_voice, render, rms, save, song


def glide(*, timing=None):
    # The example's two tempi have integral ticks for quarter-ramps near 40 ms.
    data = json.loads(song())
    tempos = data["timeline"]["tempoChanges"]
    for track in data["tracks"]:
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        curves = perf["pitchCurves"]
        reserved = {c["targetNoteId"] for c in curves}
        notes = {n["id"]: n for n in clip["notes"]}
        points = {}
        phones = perf["phonemeEvents"]
        for a,b in zip(phones,phones[1:]):
            if any(p["alphabet"] != "ipa" or p.get("namespace") is not None
                   or p["symbol"] not in ("a","e","i","o","u","ɯ") for p in (a,b)):
                continue
            left,right = a["noteId"],b["noteId"]
            if left in reserved or right in reserved:
                continue
            boundary = b["start"]
            if (a["start"]+a["duration"] != boundary or notes[right]["start"] != boundary
                    or notes[left]["start"]+notes[left]["duration"] != boundary):
                continue
            delta = 100*(notes[right]["pitch"]-notes[left]["pitch"])
            if not 0 < abs(delta) <= 400:
                continue
            tick = clip["start"]+boundary
            bpm = next(t["bpm"] for t in reversed(tempos) if t["at"] <= tick)
            step = round(data["ppq"]*bpm/6000)
            if timing is not None:
                step = timing(data, clip, boundary, delta, bpm)
            if (min(a["duration"],b["duration"]) < 10*step
                    or any(abs(t["at"]-tick) < 4*step for t in tempos)):
                continue
            for i in range(-4,5):
                u = (i+4)/8
                cents = round(delta*u*u*(3-2*u))
                at = boundary+i*step
                if i <= 0:
                    points.setdefault(left,{})[at] = cents
                if i >= 0:
                    points.setdefault(right,{})[at] = cents-delta
        for key, lane in points.items():
            n = notes[key]
            lane.setdefault(n["start"],0)
            lane.setdefault(n["start"]+n["duration"],0)
            curves.append(dict(id="rise."+key, targetNoteId=key, unit="cents", interpolation="linear",
                               points=[dict(at=t,value=lane[t]) for t in sorted(lane)]))
        curves.sort(key=lambda c: notes[c["targetNoteId"]]["start"])
    return encode(data)


def generate(root):
    root.mkdir(parents=True)
    (root/"original.ostf").write_bytes(song())
    source = glide()
    (root/"glide.ostf").write_bytes(source)
    for label in ("original","reverse"):
        synthesize(root/label,reverse=label=="reverse",source=source)


def compare_scores(original, root, before, after, report_name):
    for label in ("original","reverse"):
        folder = root/label
        parts, reports = [], []
        for (name, source), take in zip((before,after), (original/label,folder), strict=True):
            if (take/"paired.ostf").read_bytes() != source:
                raise ValueError("unexpected score")
            takes = previous_by_voice(take/"edit")
            changes, mixes = render(takes)
            job = takes["voice.lead"][0]
            mix = mixes["arc"]
            gain = 2048/rms(mix)
            audio = [round(v*gain) for v in mix]
            save(folder/(name+".wav"),audio)
            parts.append(audio)
            reports.append(dict(sourceSha256=job["sourceSha256"], startFrame=job["pcm"]["startFrame"],
                                frameCount=len(mix), gain=gain, voices=changes))
        save(folder/"compare.wav",parts[0]+[0]*24000+parts[1])
        (folder/report_name).write_bytes(encode(reports))


def audition(original, root):
    compare_scores(original, root, ("arc",song()), ("glide",glide()), "glide.json")


if __name__ == "__main__":
    root = Path(sys.argv[2])
    generate(root)
    audition(Path(sys.argv[1]), root)
