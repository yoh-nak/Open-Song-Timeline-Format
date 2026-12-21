"""Compare independent and connected attenuation on a held backing vowel."""
import json
import math
from pathlib import Path
import sys

from focus_s import focus
from weighted_s import encode, mixes, previous_by_voice, rms, save, shifted, synthesize


def phrase(rest, velocity):
    song = json.loads(shifted(312, 24))
    lyrics = song["lyrics"]
    lyrics["units"][8].update(text="sa", pronunciation="sa",
        phonetics=[dict(alphabet="ipa", language="es", symbols=["s", "a"])])
    lyrics["phrases"][0]["text"] = " ".join(u["text"] for u in lyrics["units"])
    for track in song["tracks"]:
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        events = perf["phonemeEvents"]
        note = clip["notes"][8]
        vowel = next(p for p in events if p.get("noteId") == note["id"])
        if track["id"] == "lead":
            note.update(start=3488 + (48 if rest else 0), duration=128, pitch=79, velocity=velocity)
            vowel.update(start=note["start"], duration=128)
            prior = next(p for p in events if p["id"] == "v.lead.7")
            prior["duration"] = 104
            if rest:
                clip["notes"][7]["duration"] = 104
                perf["pitchCurves"][2]["points"][-1]["at"] = 3464
        vowel["symbol"] = "a"
        events.insert(events.index(vowel), dict(id="s." + note["id"], unitId="u.8",
                      alphabet="ipa", symbol="s", start=note["start"]-24, duration=24))
    return encode(song)


def cases(root):
    for gap in ("joined", "rest"):
        for velocity in (24, 80):
            for cast in ("original", "reverse"):
                yield root / gap / str(velocity) / cast, phrase(gap == "rest", velocity), cast


def generate(root):
    root.mkdir(parents=True)
    for folder, source, cast in cases(root):
        folder.parent.mkdir(parents=True, exist_ok=True)
        synthesize(folder, reverse=cast == "reverse", source=source)


def transitions(lead, spans):
    phones = lead["phonemes"]
    adjacent = {(v["id"], w["id"]): (v, s, w)
                for v, s, w in zip(phones, phones[1:], phones[2:])}
    for left, right in zip(spans, spans[1:]):
        if left["lower"] != right["lower"] or min(left["depthDb"], right["depthDb"]) <= 0:
            continue
        if any(p["endFrame"] - p["startFrame"] < 2306 for p in (left, right)):
            continue
        trio = adjacent.get((left["lead"], right["lead"]))
        if not trio:
            continue
        v, s, w = trio
        if (s["symbol"] != "s" or s["alphabet"] != "ipa" or s.get("namespace") is not None
                or v["endFrame"] != s["startFrame"] or s["endFrame"] != w["startFrame"]
                or s["resolvedNoteId"] != w["resolvedNoteId"]
                or not 0 <= right["startFrame"] - left["endFrame"] <= 1440):
            continue
        # Join the last and first full-depth samples of the 24 ms ramps.
        yield dict(startFrame=left["endFrame"]-1153, endFrame=right["startFrame"]+1153,
                   fromDb=left["depthDb"], toDb=right["depthDb"], held=left["lower"])


def connect(lead, backing, origin, spans):
    out = focus(backing, origin, spans)
    for segment in transitions(lead, spans):
        a, b = segment["startFrame"]-origin, segment["endFrame"]-origin
        for i in range(a, b):
            t = (1 - math.cos(math.pi * (i-a) / (b-a-1))) / 2
            depth = (1-t)*segment["fromDb"] + t*segment["toDb"]
            out[i] = round(backing[i] * 10 ** (-depth/20))
    return out


def connected_mix(lead, backing, origin, spans, independent, bus):
    # The duet release detector uses future samples. Restrict its response
    # to the declared transition, with 4 ms of taper at either edge.
    segments = list(transitions(lead, spans))
    if not segments:
        return independent
    candidate = bus(connect(lead, backing, origin, spans))
    out = independent.copy()
    for segment in segments:
        a, b = segment["startFrame"]-origin, segment["endFrame"]-origin
        for i in range(a, b):
            t = min(i-a, b-1-i, 192) / 192
            weight = (1 - math.cos(math.pi*t)) / 2
            out[i] = round(independent[i] + weight*(candidate[i]-independent[i]))
    return out


def audition(root):
    for folder, source, cast in cases(root):
        if (folder / "paired.ostf").read_bytes() != source:
            raise ValueError("unexpected connected input")
        takes = previous_by_voice(folder / "edit")
        job = takes["voice.lead"][0]
        for db, spans, audio in mixes(takes, source, connect=connected_mix):
            target = folder / str(db)
            target.mkdir()
            report = dict(sourceSha256=job["sourceSha256"], startFrame=job["pcm"]["startFrame"],
                          frameCount=len(audio["joined"]), spans=spans, lowerDb=db, gains={},
                          transitions=list(transitions(job, spans)))
            for name in ("weighted", "joined"):
                mix = audio[name]
                gain = 2048 / rms(mix)
                report["gains"][name] = gain
                save(target / (name + ".wav"), [round(v * gain) for v in mix])
            (target / "joined.json").write_bytes(encode(report))
        print(folder, flush=True)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    generate(root)
    audition(root)
