"""Check a terminal vowel after two me syllables in a bilingual duet."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_breath_release import residual
from check_falling_n import FLAGS
from check_nasal_support import source_phases
from check_palatal_flow import compare, samples
from check_repeated_s import db
from check_s_inflection import pitch_error
from check_stop_ending import suffix
from check_voice_choices import encode
from check_wave_release import COMPACT, EXTENDED, song
from continuous import PROFILES, render
from duet_preview import read_stem
from negotiate import run
from reuse import previous

OPTIONS = FLAGS+["--falling-n", "--soft-ending", "--short-rest", "--breath-release", "--gradual-release"]


def guards(job, states, profile):
    part = deepcopy(suffix(job, states[-1], len(states)-1))
    caps = job["capabilities"]
    dry = dict(caps, finalBreath=False)
    vowel = part["phonemes"][-1]
    note = part["notes"][-1]
    for duration in (50, 60, 80, 110, 140, 200):
        length = 48*duration
        note["endFrame"] = vowel["endFrame"] = vowel["startFrame"]+length
        part["pcm"]["frameCount"] = length
        a, b = [samples(base64.b64decode(render(part, c, profile)["audio"])) for c in (dry, caps)]
        assert len(a) == len(b) == length+480
        assert (a == b) == (duration <= 60)
        assert a[:length-min(length//2, 2880)] == b[:length-min(length//2, 2880)]
        assert b[-1] == 0 and max(map(abs, b)) < 32767
    part["pcm"]["frameCount"] += 2400
    padded = samples(base64.b64decode(render(part, caps, profile)["audio"]))
    assert padded[:length-240] == b[:length-240] and not any(padded[length-1:])


def verify(output, root):
    score = song()
    (output/"wave.ostf").write_bytes(score)
    data = json.loads(score)
    data["tracks"][0]["clips"][0]["notes"][-1]["pitch"] -= 2
    edited = encode(data)
    (output/"edit.ostf").write_bytes(edited)
    for name, command in (("extended", EXTENDED), ("compact", COMPACT)):
        old, full, edit, fresh = [root/(name+tag) for tag in ("old", "full", "edit", "fresh")]
        cmd = command+OPTIONS
        run(score, old, cmd, strict=True, mix=True)
        cmd = cmd+["--final-breath"]
        run(score, full, cmd, strict=True, mix=True)
        modes = run(edited, edit, cmd, strict=True, mix=True, reuse=full)
        run(edited, fresh, cmd, strict=True, mix=True)
        assert [m["mode"] for m in modes] == ["partial", "reused"]
        assert (edit/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()
        assert (edit/"mix.wav").read_bytes() != (full/"mix.wav").read_bytes()
        for voice in (0, 1):
            assert previous(edit, voice) == previous(fresh, voice)
            job, pcm, states = previous(full, voice)
            control, raw, points = previous(old, voice)
            assert states == points and job["pcm"] == control["pcm"]
            assert job["pcm"]["startFrame"] == 21600 and job["pcm"]["frameCount"] == 64800
            assert [t["bpm"] for t in job["tempos"]] == [120, 100]
            assert [p["symbol"] for p in job["phonemes"][-6:]] == list("memese")
            assert source_phases(job, name, pcm) == source_phases(control, name, raw)
            a, b = samples(raw), samples(pcm)
            end = 64800
            assert len(a) == len(b) == end+480 and b[-1] == 0
            assert a[:end-2880] == b[:end-2880]
            notes = job["notes"]
            hz = 440*2**((notes[-1]["midi"]-69)/12)
            noise = [residual(x, end, hz) for x in (a, b)]
            levels = [db(x[end-240:end]) for x in (a, b)]
            centers = [pitch_error(b, pos, n["midi"]) for pos, n in
                       zip((39360, 48960, 60000), notes[-3:], strict=True)]
            print(name, voice, "residual", noise, "last 5 ms", levels, "cents", centers, flush=True)
            assert noise[1] > noise[0] and levels[1] < levels[0]
            assert max(map(abs, centers)) < 2
            for index in (8, 10, 13):
                part = suffix(job, states[index], index)
                result = render(part, job["capabilities"], PROFILES[name])
                assert base64.b64decode(result["audio"]) == pcm[2*(states[index]["frame"]-21600):]
                assert result["checkpoints"] == states[index:]
            guards(job, states, PROFILES[name])
            compare(output/f"{name}-{voice}.wav", (a, b))
        compare(output/f"{name}-duet.wav", [read_stem(folder/"mix.wav") for folder in (old, full)])


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    with TemporaryDirectory() as temp:
        verify(output, Path(temp))
