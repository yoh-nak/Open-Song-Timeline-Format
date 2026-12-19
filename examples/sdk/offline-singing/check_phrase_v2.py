"""Three connected bilingual lines using the version 2 example renderer controls."""
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import sys

from check_linked_no import db, samples, steepest
from check_mapping import COMPACT, EXTENDED
from check_phrase_v1 import EXPLICIT, capabilities, compare, encode, previous, read_stem, run
from check_shared_unison import farewell, phrase
from check_wave_release import song

ARTICULATION = ["--glide-j", "--glide-balance", "--tap-r", "--tap-smooth"]
V1 = ["--phrase-v1"]+ARTICULATION
V2 = ["--phrase-v2"]
EXPANDED = EXPLICIT+ARTICULATION+["--nasal-curve", "--ma-contrast", "--linked-no"]


def score():
    parts = [json.loads(data) for data in (phrase(True), song(), farewell())]
    data = deepcopy(parts[0])
    timeline = data["timeline"]
    timeline["tempoChanges"] = [dict(at=at, bpm=bpm) for at, bpm in
                                ((0, 200), (1920, 160), (4320, 120), (7680, 176), (9600, 104))]
    timeline["duration"] = 11520
    timeline["sections"][-1]["duration"] = 7680
    lyrics = data["lyrics"]
    for key in ("phrases", "units", "alignments"):
        lyrics[key] = []
    for line, part in enumerate(parts):
        tag = f".line{line}"
        source = part["lyrics"]
        text = source["phrases"][0]
        lyrics["phrases"].append(dict(text, id=text["id"]+tag))
        for unit in source["units"]:
            lyrics["units"].append(dict(unit, id=unit["id"]+tag, phraseId=unit["phraseId"]+tag))
        for link in source["alignments"]:
            lyrics["alignments"].append(dict(link, id=link["id"]+tag,
                noteIds=[link["noteIds"][0]+tag], unitIds=[link["unitIds"][0]+tag]))
    data["song"]["title"] = "。".join(p["text"] for p in lyrics["phrases"])
    for voice, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        clip.update(duration=9600, notes=[])
        perf.update(phonemeEvents=[], noteIds=[], pitchCurves=[])
        for line, part in enumerate(parts):
            tag, offset = f".line{line}", line*3360
            template = parts[0]["tracks"][voice]["clips"][0]
            events = part["tracks"][voice]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
            for i, note in enumerate(template["notes"]):
                duration = 960 if i == 6 else 320
                start = offset+i*320
                key = note["id"]+tag
                clip["notes"].append(dict(note, id=key, start=start, duration=duration))
                perf["noteIds"].append(key)
                for k, phone in enumerate(events[2*i:2*i+2]):
                    length = (duration if i == 6 else duration-96) if k else 96
                    perf["phonemeEvents"].append(dict(phone, id=phone["id"]+tag, unitId=phone["unitId"]+tag,
                        noteId=key, start=start if k else start-96, duration=length))
            curve = deepcopy(template["vocalPerformances"][0]["pitchCurves"][0])
            curve["id"] += tag
            curve["targetNoteId"] += tag
            for point in curve["points"]:
                point["at"] += offset
            perf["pitchCurves"].append(curve)
    return encode(data)


def take(source, folder, flags, swap, reuse=None):
    lead, lower = (COMPACT, EXTENDED) if swap else (EXTENDED, COMPACT)
    reports = run(source, folder, lower+flags, routes={"voice.lead": lead+flags},
                  strict=True, mix=True, reuse=reuse)
    modes = [r["mode"] for r in reports]
    print(folder.name, modes, flush=True)
    return modes


def slower():
    data = json.loads(score())
    for event, bpm in zip(data["timeline"]["tempoChanges"], (104, 84, 72, 96, 66), strict=True):
        event["bpm"] = bpm
    return encode(data)


def prepare(args):
    folder, source, swap = args
    folder.mkdir()
    (folder/"song.ostf").write_bytes(source)
    old = take(source, folder/"old", V1, swap)
    new = take(source, folder/"new", V2, swap, folder/"old")
    assert old == new == ["full", "full"]


def generate(root):
    root.mkdir(parents=True, exist_ok=False)
    for cmd in (COMPACT, EXTENDED):
        assert capabilities(cmd+V2) == capabilities(cmd+EXPANDED)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root/"lead", score(), False), (root/"swap", score(), True),
                                (root/"slow", slower(), False), (root/"slow-swap", slower(), True)]))


def frame(tick, tempos):
    total = Fraction()
    for i, event in enumerate(tempos):
        end = min(tick, tempos[i+1]["at"]) if i+1 < len(tempos) else tick
        total += Fraction(max(0, end-event["at"])*48000*60, 960*event["bpm"])
    return round(total)


def verify(root):
    for case in ("lead", "swap", "slow", "slow-swap"):
        folder = root/case
        source = (folder/"song.ostf").read_bytes()
        assert source == (slower() if case.startswith("slow") else score())
        data = json.loads(source)
        tempos = data["timeline"]["tempoChanges"]
        units = {u["id"]: u for u in data["lyrics"]["units"]}
        for v in (0, 1):
            job, raw, points = previous(folder/"new", v)
            old, before, _ = previous(folder/"old", v)
            assert not job["unsupported"] and len(points) == len(job["phonemes"]) == 42
            assert all(job[k] == old[k] for k in ("notes", "units", "phonemes", "pitchCurves", "pcm"))
            assert {u["id"]: u for u in job["units"]} == units
            assert len(job["pitchCurves"]) == 3
            for curve in job["pitchCurves"]:
                assert [p["value"] for p in curve["points"]] == [0, -25 if v else 30, 0]
                assert all(p["frame"] == frame(job["clipStartTick"]+p["at"], tempos) for p in curve["points"])
            origin = job["pcm"]["startFrame"]
            x, y = samples(before), samples(raw)
            assert origin == frame(864, tempos)
            assert len(y) == len(x) == frame(10560, tempos)-origin+480
            for i, phone in enumerate(job["phonemes"]):
                assert phone["symbol"] == units[phone["unit_id"]]["phonetics"][0]["symbols"][i%2]
                assert phone["startFrame"] == frame(phone["start_tick"], tempos)
                assert phone["endFrame"] == frame(phone["end_tick"], tempos)
                if i%2 == 0:
                    note = job["notes"][i//2]
                    assert phone["start_tick"] == note["startTick"]-96
                    assert phone["endFrame"] == note["startFrame"]
            for i in (13, 27):
                a = job["phonemes"][i]["endFrame"]-origin
                b = job["phonemes"][i+1]["startFrame"]-origin
                assert b > a and not any(y[a:b])
            p = job["phonemes"][4]
            a, b = p["startFrame"]-origin, p["endFrame"]-origin
            changes = [(round(db(z[a:a+240])-db(z[a-240:a]), 2),
                        round(steepest(z, a, b, 240), 2)) for z in (x, y)]
            print(case, v, origin, len(y), changes, flush=True)
            if not case.startswith("slow"):
                if v == 0:
                    assert changes[1][1] < changes[0][1]
                else:
                    assert abs(changes[1][0]) < abs(changes[0][0])
        for name, wav in (("lead", "0.wav"), ("lower", "1.wav"), ("duet", "mix.wav")):
            pair = [read_stem(folder/m/wav) for m in ("old", "new")]
            assert len(pair[0]) == len(pair[1]) == len(y)
            target = folder/(name+".wav")
            compare(target, pair)
            ab = read_stem(target)
            n = len(pair[0])
            assert len(ab) == 2*n+24000 and not any(ab[n:n+24000])
            assert abs(db(ab[:n])-db(ab[-n:])) < .001


def edit_last_line(root):
    data = json.loads(score())
    data["tracks"][0]["clips"][0]["notes"][16]["pitch"] -= 1
    source = encode(data)
    (root/"edit.ostf").write_bytes(source)
    modes = take(source, root/"partial", V2, False, root/"lead"/"new")
    assert modes == ["partial", "reused"]
    take(source, root/"fresh", EXPANDED, False)
    for v in (0, 1):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"partial/mix.wav").read_bytes() != (root/"lead/new/mix.wav").read_bytes()


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    generate(directory)
    verify(directory)
    edit_last_line(directory)
