"""Repeated /na/ at 125 BPM with different rests and consonant lengths."""
import base64
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_bilingual_gaps import db
from check_mapping import COMPACT, EXTENDED
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import PROFILES, render
from check_wave_lines import FLAGS, song
from duet_preview import read_stem
from negotiate import run
from reuse import previous

# Rest before the consonant, then consonant duration, in ms.
ENTRIES = [(0, 30), (120, 35), (120, 40), (120, 45), (120, 50), (80, 40), (90, 40)]


def score(entries=ENTRIES):
    data = json.loads(song())
    data["timeline"]["tempoChanges"] = [dict(at=0, bpm=125)]
    lyrics = data["lyrics"]
    first = lyrics["units"][0]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = first["text"]*len(entries)
    for unit in lyrics["units"]:
        unit.update(dict(first, id=unit["id"]))
    for track in data["tracks"]:
        clip = track["clips"][0]
        phones = clip["vocalPerformances"][0]["phonemeEvents"]
        at = 0
        for i, (gap, length) in enumerate(entries):
            if i:
                at += 2*(160+gap+length)
            clip["notes"][i].update(start=at, duration=320, pitch=clip["notes"][0]["pitch"])
            phones[2*i].update(start=at-2*length, duration=2*length, symbol="n")
            phones[2*i+1].update(start=at, duration=320, symbol="a")
        clip["duration"] = at+320
    return encode(data)


def levels(x, start, end):
    return db(x[end+480:end+4320])-db(x[start+288:end-480])


def check(root, output):
    output.mkdir(parents=True, exist_ok=False)
    source = score()
    (output / "short-na.ostf").write_bytes(source)
    for name, command in (("compact", COMPACT), ("extended", EXTENDED)):
        dry, shaped = root / (name+"-dry"), root / name
        for folder, flags in ((dry, FLAGS), (shaped, FLAGS+["--na-attack"])):
            run(source, folder, command+flags, strict=True, mix=True)
        for voice in (0, 1):
            old, before, points = previous(dry, voice)
            job, after, states = previous(shaped, voice)
            assert old["pcm"] == job["pcm"] and points == states
            assert "naattack2" in job["capabilities"]["engineId"].split("-")
            x, y = samples(before), samples(after)
            origin = job["pcm"]["startFrame"]
            cursor = 0
            rows = []
            for i, (gap, length) in enumerate(ENTRIES):
                start = cursor+gap*48
                end = start+length*48
                assert states[2*i]["frame"] == start+origin
                assert states[2*i+1]["frame"] == end+origin
                assert x[cursor:start] == y[cursor:start]
                assert x[end:end+7680] == y[end:end+7680]
                if length <= 30:
                    assert x[start:end] == y[start:end]
                a, b = levels(x, start, end), levels(y, start, end)
                rows.append(b)
                if gap in (80, 90):
                    assert b > a+.65 and 1 < b < 1.65
                    part = suffix(job, states[2*i], 2*i)
                    response = render(part, job["capabilities"], PROFILES[name])
                    assert base64.b64decode(response["audio"]) == after[2*start:]
                    assert response["checkpoints"] == states[2*i:]
                cursor = end+7680
            assert x[cursor:] == y[cursor:]
            assert abs(rows[-1]-rows[-2]) < .12
            print(name, voice, *(round(value, 3) for value in rows), flush=True)
        for label, filename in (("lead", "0.wav"), ("duet", "mix.wav")):
            compare(output / (name+"-"+label+".wav"), [read_stem(f / filename) for f in (dry, shaped)])


if __name__ == "__main__":
    with TemporaryDirectory() as temp:
        check(Path(temp), Path(sys.argv[1]))
