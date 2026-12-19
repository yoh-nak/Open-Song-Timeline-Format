"""Japanese to Spanish across a tempo change inside a pre-note /m/."""
import base64
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_bilingual_gaps import db
from check_mapping import COMPACT, EXTENDED
from check_mixed_entries import frequency
from check_palatal_flow import compare, samples
from check_pulse_phase import pulse_positions
from check_stop_ending import suffix
from check_voice_choices import encode
from check_wave_lines import FLAGS, song
from continuous import PROFILES, render
from duet_preview import read_stem
from negotiate import run
from reuse import previous


def mixed(edit=False):
    data = json.loads(song())
    data["timeline"]["tempoChanges"] = [dict(at=0, bpm=120), dict(at=2192, bpm=80)]
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        for i in (3, 4):
            clip["notes"][i]["duration"] = 144
            clip["vocalPerformances"][0]["phonemeEvents"][2*i+1]["duration"] = 144
        if edit and not v:
            clip["notes"][5]["pitch"] += 2
    return encode(data)


def rise(x, start):
    return db(x[start+1920:start+2400])-db(x[start+480:start+960])


def verify(plain, shaped, v, name):
    control, before, old = previous(plain, v)
    job, after, states = previous(shaped, v)
    assert control["pcm"] == job["pcm"] and old == states
    origin = job["pcm"]["startFrame"]
    assert origin == 21600
    languages = {u["id"]: u["phonetics"][0]["language"] for u in job["units"]}
    assert [languages[p["unit_id"]] for p in job["phonemes"]] == ["ja"]*8+["es"]*6
    x, y = samples(before), samples(after)
    phases = pulse_positions(job, after, name)
    cursor = silence = 0
    for index, start, edge, gap in ((8, 53600, 56600, 2000), (10, 65000, 68600, 3000)):
        assert [p["symbol"] for p in job["phonemes"][index:index+2]] == ["m", "e"]
        assert states[index]["frame"] == start and states[index+1]["frame"] == edge
        a, b = start-origin, edge-origin
        assert x[cursor:a+144] == y[cursor:a+144] and not any(y[a-gap:a])
        cursor = a+2160
        silence += gap
        target = 440*2**((job["notes"][index//2]["midi"]-69)/12)

        def cents(at):
            k = at-silence
            return 1200*math.log2((phases[k]-phases[k-1])%1*48000/target)

        body = 1200*math.log2(frequency(y, b+1200, target)/target)
        left, right = rise(x, a), rise(y, a)
        print(name, v, start, *(round(z, 3) for z in
              (left, right, cents(a+1), cents(b), body)), flush=True)
        assert 0 < right < left-.5
        assert 10 < cents(a+1) < 60 and abs(cents(b)) < .001 and abs(body) < 1
        part = suffix(job, states[index], index)
        answer = render(part, job["capabilities"], PROFILES[name])
        assert base64.b64decode(answer["audio"]) == after[2*a:]
        assert answer["checkpoints"] == states[index:]
    assert x[cursor:] == y[cursor:]


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    (output / "me.ostf").write_bytes(mixed())
    flags = FLAGS+["--na-attack", "--rest-nasal-slide"]
    for name, command in (("compact", COMPACT), ("extended", EXTENDED)):
        with TemporaryDirectory() as tmp:
            plain, shaped = Path(tmp)/"plain", Path(tmp)/"shaped"
            run(mixed(), plain, command+flags, strict=True, mix=True)
            active = command+flags+["--me-recovery"]
            run(mixed(), shaped, active, strict=True, mix=True)
            for v in (0, 1):
                verify(plain, shaped, v, name)
            for label, filename in (("lead", "0.wav"), ("duet", "mix.wav")):
                compare(output / (name+"-"+label+".wav"), [read_stem(f / filename) for f in (plain, shaped)])
            if name == "compact":
                edit, fresh = Path(tmp)/"edit", Path(tmp)/"fresh"
                reports = run(mixed(True), edit, active, strict=True, mix=True, reuse=shaped)
                assert [r["mode"] for r in reports] == ["partial", "reused"]
                run(mixed(True), fresh, active, strict=True, mix=True)
                for v in (0, 1):
                    assert previous(edit, v) == previous(fresh, v)
                assert (edit/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()
                assert (edit/"mix.wav").read_bytes() != (shaped/"mix.wav").read_bytes()


if __name__ == "__main__":
    check(Path(sys.argv[1]))
