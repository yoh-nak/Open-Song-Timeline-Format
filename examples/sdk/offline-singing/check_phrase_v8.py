"""Two Japanese/French phrases with a varied repeat and an interior edit."""
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
import math
from pathlib import Path
import sys

from check_phrase_v7 import (UnsupportedPhonemes, capabilities, connected_singer, db, encode, matched,
                             previous, read_stem, run, samples, voice_choices, wind)
from check_z_opening import resume

EXPLICIT = """
    --phrase-v7 --short-vowels --brief-overlap --vowel-core --brief-nucleus
    --vowel-rise --vowel-portamento --portamento-balance --fricative-z
    --z-blend --z-slide --z-entry --z-opening --z-curve --z-anticipation
""".split()


def score(edit=False):
    data = json.loads(wind())
    offset = data["timeline"]["duration"]
    timeline = data["timeline"]
    timeline["duration"] += offset
    timeline["tempoChanges"] += [dict(t, at=t["at"]+offset) for t in timeline["tempoChanges"]]
    for items in (timeline["sections"], data["harmony"]["chords"]):
        items += [dict(item, id=item["id"]+".b", start=item["start"]+offset) for item in items]
    lyrics = data["lyrics"]
    lyrics["phrases"].append(dict(lyrics["phrases"][0], id="repeat"))
    lyrics["units"] += [dict(u, id=u["id"]+".b", phraseId="repeat") for u in lyrics["units"]]
    lyrics["alignments"] += [dict(a, id=a["id"]+".b", noteIds=[a["noteIds"][0]+".b"],
                                  unitIds=[a["unitIds"][0]+".b"]) for a in lyrics["alignments"]]
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        clip["duration"] += offset
        perf = clip["vocalPerformances"][0]
        notes, phones = deepcopy(clip["notes"]), deepcopy(perf["phonemeEvents"])
        # Shorten /a/ and /y/ while keeping the enclosing syllable pairs fixed.
        for i, k, ticks in ((7, 13, 96), (13, 22, 96)):
            shift = notes[i]["duration"]-ticks
            for left, right in ((notes[i], notes[i+1]), (phones[k], phones[k+1])):
                left["duration"] -= shift
                right["start"] -= shift
                right["duration"] += shift
        phones[27]["duration"] += 80
        phones[28].update(start=5744, duration=16)
        if edit and v == 0:
            notes[14]["pitch"] += 2
        for n in notes:
            n["start"] += offset
            n["id"] += ".b"
        for p in phones:
            p["start"] += offset
            for key in ("id", "noteId", "unitId"):
                p[key] += ".b"
        clip["notes"].extend(notes)
        perf["phonemeEvents"].extend(phones)
    return encode(data)


def take(args):
    root, label, compact = args
    tag = "-swap" if compact else ""
    source = (root/("edit.ostf" if label in ("partial", "fresh") else "wind.ostf")).read_bytes()
    commands = [connected_singer("compact" if v == compact else "extended")+
                ["--phrase-v7" if label == "old" else "--phrase-v8"] for v in (0, 1)]
    prior = root/("new"+tag) if label == "partial" else None
    choice = ("voice.lead", "voice.lower")[compact]
    reports = run(source, root/(label+tag), commands[1], routes={"voice.lead": commands[0]},
                  voice_choices={choice: voice_choices(source, compact)}, strict=True, mix=True, reuse=prior)
    modes = [r["mode"] for r in reports]
    print(label+tag, modes, flush=True)
    assert modes == (["partial", "reused"] if prior else ["full", "full"])


def generate(root):
    root.mkdir(parents=True)
    for edit, filename in enumerate(("wind.ostf", "edit.ostf")):
        (root/filename).write_bytes(score(edit))
    with ProcessPoolExecutor(max_workers=2) as pool:
        for label in ("old", "new", "partial", "fresh"):
            list(pool.map(take, [(root, label, v) for v in (0, 1)]))


def transition(entry, name, index, note):
    job, _, states = entry
    phases = resume(entry, name, index)
    # The /z/ starts 600 frames before the note. Measure through the
    # consonant to the written note onset, as for a direct vowel join.
    edge = job["notes"][note+1]["startFrame"]-states[index]["frame"]
    pitch = [6900+1200*math.log2((phases[i]-phases[i-1])%1*48000/440)
             for i in range(edge-1440, edge+1)]
    left, right = [n["midi"]*100 for n in job["notes"][note:note+2]]
    assert abs(pitch[0]-left) < .001 and abs(pitch[-1]-right) < .001, (index, pitch[0], pitch[-1], left, right)
    return max(abs(x-y) for x, y in zip(pitch, pitch[1:]))


def verify(root):
    source = score()
    assert (root/"wind.ostf").read_bytes() == source and (root/"edit.ostf").read_bytes() == score(True)
    rows = []
    for compact, tag in enumerate(("", "-swap")):
        names = ["compact" if v == compact else "extended" for v in (0, 1)]
        commands = [connected_singer(name)+["--phrase-v8"] for name in names]
        try:
            run(source, root/("strict"+tag), commands[1], routes={"voice.lead": commands[0]},
                strict=True, inspect_only=True)
        except UnsupportedPhonemes as exc:
            report = exc.report
            assert report["unsupportedEventCount"] == 18 and report["blockedVoiceCount"] == 1
            assert len(report["voices"][compact]["unsupported"]) == 18
            (root/f"diagnostics{tag}.json").write_bytes(encode(report))
        else:
            raise AssertionError("unresolved IPA must block the compact singer")
        old, new, partial, fresh = [root/(k+tag) for k in ("old", "new", "partial", "fresh")]
        assert (partial/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()
        assert (partial/"mix.wav").read_bytes() != (new/"mix.wav").read_bytes()
        matched(root/f"duet{tag}-ab.wav", [read_stem(d/"mix.wav") for d in (old, new)])
        for v, name in enumerate(names):
            a, b, c = [previous(d, v) for d in (old, new, partial)]
            assert c == previous(fresh, v)
            job, pcm, states = b
            assert job["capabilities"] == capabilities(connected_singer(name)+EXPLICIT)
            assert {k for k in job if a[0][k] != job[k]} == {"capabilities", "requestId"}
            assert not job["unsupported"] and len(states) == 62 and len(job["notes"]) == 36
            assert [t["bpm"] for t in job["tempos"]] == [120, 100, 80]*2
            assert job["pcm"]["startFrame"] == 21600 and job["pcm"]["frameCount"] == 444000
            assert len(pcm) == 888960 and max(map(abs, samples(pcm))) < 32767
            assert [s["frame"] for s in states] == [s["frame"] for s in a[2]]
            assert [states[i]["frame"] for i in (31, 44, 45, 53, 54, 59, 60)] == [
                254400, 328800, 331680, 386400, 389280, 429000, 429600]
            units = json.loads(source)["lyrics"]["units"]
            expected = [p for u in units for p in u["phonetics"][-1 if v == compact else 0]["symbols"]]
            assert [e["symbol"] for e in job["phonemes"]] == expected
            report = json.loads((partial/f"{v}.report.json").read_bytes())
            if v:
                assert report["mode"] == "reused" and b[1:] == c[1:]
            else:
                assert report["mode"] == "partial" and report["resumedAt"] == 331680
                assert report["replacedFrames"] == [331680, 466080]
                assert pcm[:2*(386400-21600)] == c[1][:2*(386400-21600)] and pcm != c[1]
                assert transition(c, name, 53, 31) < .63
            steps = [[transition(entry, name, i, n) for entry in (a, b)]
                     for i, n in ((53, 31), (58, 34))]
            assert all(y < x for x, y in steps)
            delta = db(samples(pcm))-db(samples(a[1]))
            assert abs(delta) < .1
            print(tag, v, name, steps, delta, flush=True)
            rows.append(dict(swap=bool(tag), voice=v, profile=name, levelDeltaDb=delta,
                             vowelStepCents=steps[0], zStepCents=steps[1]))
    (root/"measurements.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root)
    verify(root)
