"""Two linked-language lines with a long breath and short articulation gaps."""
import base64
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_bilingual_gaps import BASE, db
from check_mapping import COMPACT, EXTENDED
from check_palatal_flow import compare, samples
from duet_preview import read_stem
from check_stop_ending import suffix
from check_voice_choices import encode
from check_wave_release import song
from continuous import PROFILES, render
from negotiate import run
from reuse import previous

FLAGS = BASE+["--brief-gap-release", "--long-breath", "--vibrato", "--vibrato-level"]


def lines():
    data = json.loads(song())
    data["timeline"]["tempoChanges"] = [dict(at=0, bpm=120), dict(at=2040, bpm=100), dict(at=4440, bpm=80)]
    lyrics = data["lyrics"]
    data["song"]["title"] = "なみのね、me mece。なみのね、me mece"
    lyrics["phrases"].append(dict(lyrics["phrases"][0], id="phrase.return"))
    for unit in lyrics["units"][:]:
        lyrics["units"].append(dict(unit, id=unit["id"]+".return", phraseId="phrase.return"))
    for link in lyrics["alignments"][:]:
        lyrics["alignments"].append(dict(link, id=link["id"]+".return",
                                         unitIds=[link["unitIds"][0]+".return"],
                                         noteIds=[link["noteIds"][0]+".return"]))
    for track in data["tracks"]:
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        clip["duration"] = 6480
        for i, note in enumerate(clip["notes"][:]):
            note.update(start=360*i, duration=840 if i == 6 else 360)
            if i in (3, 5):
                note["duration"] -= 112
            new = dict(note, id=note["id"]+".return", start=note["start"]+3480,
                       pitch=note["pitch"]-(2 if i == 6 else 0))
            clip["notes"].append(new)
            perf["noteIds"].append(new["id"])
            phones = perf["phonemeEvents"][2*i:2*i+2]
            phones[0].update(start=note["start"]-96)
            phones[1].update(start=note["start"], duration=min(note["duration"], 264) if i != 6 else 840)
            for p in phones:
                perf["phonemeEvents"].append(dict(p, id=p["id"]+".return", noteId=new["id"],
                                                   unitId=p["unitId"]+".return", start=p["start"]+3480))
    return encode(data)


def prepare(root, *, base=FLAGS, option="--s-sustain"):
    root.mkdir(parents=True, exist_ok=False)
    source = lines()
    (root / "lines.ostf").write_bytes(source)
    edited = json.loads(source)
    edited["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 2
    edit = encode(edited)
    (root / "edit.ostf").write_bytes(edit)
    for label, command, prior in (
            ("compact-old", COMPACT, None), ("compact", COMPACT, None),
            ("extended-old", EXTENDED, None), ("extended", EXTENDED, None),
            ("edit", EXTENDED, "extended"), ("fresh", EXTENDED, None)):
        flags = base+([] if label.endswith("-old") else [option])
        reports = run(edit if label in ("edit", "fresh") else source, root / label, command+flags,
                      strict=True, mix=True, reuse=root / prior if prior else None)
        modes = [r["mode"] for r in reports]
        print(label, modes, flush=True)
        assert modes == (["partial", "reused"] if prior else ["full", "full"])



def excess(x, edge):
    return db(x[edge+480:edge+1920])-db(x[edge+3840:edge+7680])


def verify(root, output):
    output.mkdir(parents=True, exist_ok=False)
    for filename in ("lines.ostf", "edit.ostf"):
        (output / filename).write_bytes((root / filename).read_bytes())
    for name in ("compact", "extended"):
        plain, revised = root / (name+"-old"), root / name
        for voice in (0, 1):
            control, before, old_states = previous(plain, voice)
            job, after, states = previous(revised, voice)
            assert old_states == states
            assert control["pcm"] == job["pcm"] and job["pcm"]["startFrame"] == 21600
            assert job["pcm"]["frameCount"] == 213900 and len(before) == len(after) == 2*214380
            assert [t["bpm"] for t in job["tempos"]] == [120, 100, 80]
            languages = {u["id"]: u["phonetics"][0]["language"] for u in job["units"]}
            assert [languages[p["unit_id"]] for p in job["phonemes"]] == (["ja"]*8+["es"]*6)*2
            assert job["capabilities"]["timing"]["lookaheadFrames"] == (
                control["capabilities"]["timing"]["lookaheadFrames"]+7680)
            x, y = samples(before), samples(after)
            for a, b in ((58440, 58920), (80040, 80520), (108600, 120120),
                         (172800, 173400), (199800, 200400)):
                assert not any(y[a-21600:b-21600])
            cursor = 0
            for index, frame in ((13, 83400), (27, 204000)):
                assert job["phonemes"][index]["symbol"] == "e" and states[index]["frame"] == frame
                edge = frame-21600
                assert x[cursor:edge+480] == y[cursor:edge+480]
                cursor = edge+3840
                a, b = excess(x, edge), excess(y, edge)
                assert .5 < b < 1 and b < a-.35
                print(name, voice, frame, round(a, 3), round(b, 3), flush=True)
                part = suffix(job, states[index], index)
                reply = render(part, job["capabilities"], PROFILES[name])
                assert base64.b64decode(reply["audio"]) == after[2*edge:]
                assert reply["checkpoints"] == states[index:]
            assert x[cursor:] == y[cursor:]
        for label, filename in (("lead", "0.wav"), ("duet", "mix.wav")):
            compare(output / (name+"-"+label+".wav"), [read_stem(f / filename) for f in (plain, revised)])
    for i in (0, 1):
        assert previous(root / "edit", i) == previous(root / "fresh", i)
    assert (root / "edit/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    assert (root / "edit/mix.wav").read_bytes() != (root / "extended/mix.wav").read_bytes()


if __name__ == "__main__":
    with TemporaryDirectory() as temp:
        folder = Path(temp) / "stems"
        prepare(folder)
        verify(folder, Path(sys.argv[1]))
