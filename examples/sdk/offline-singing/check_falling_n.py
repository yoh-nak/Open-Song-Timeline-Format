"""Compare falling /n/ on a Japanese–Spanish duet with the same glottal pitch."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_front_join import span
from check_front_step import pair
from check_nasal_support import source_phases
from check_palatal_flow import compare, samples
from check_s_inflection import pitch_error
from check_stop_ending import suffix
from check_upper_n import whole
from check_voice_choices import encode
from check_wave_release import BASE, COMPACT, EXTENDED, IPA, song
from continuous import PROFILES, render
from duet_preview import read_stem
from negotiate import run
from reuse import previous

FLAGS = BASE+["--mid-front-opening", "--rest-dynamics", "--s-inflection", "--s-onset-level"]


def sweep(job, states, name):
    part = deepcopy(suffix(job, states[5], 5))
    part["phonemes"] = part["phonemes"][:3]
    left, nasal, right = part["phonemes"]
    part["pcm"]["frameCount"] = right["endFrame"]-left["startFrame"]
    rows = []
    for ms in (40, 50, 65):
        left["endFrame"] = nasal["startFrame"] = nasal["endFrame"]-48*ms
        edge = 8000-48*ms
        for midi in (60, 68, 69, 70, 71, 72, 73, 74, 75, 76):
            part["notes"][2]["midi"] = midi
            part["notes"][3]["midi"] = midi-3
            a, b = pair(part, job["capabilities"], PROFILES[name], "fallingN")
            if midi == 60:
                assert a == b
                continue
            rows.append([whole(x, edge, 8000) for x in (a, b)])
    means = [sum(col)/len(rows) for col in zip(*rows)]
    print(name, "range means", means, "reduced", sum(b < a for a, b in rows), flush=True)
    assert means[1] < means[0]-1
    for delta in (0, 3):
        part["notes"][3]["midi"] = 76+delta
        a, b = pair(part, job["capabilities"], PROFILES[name], "fallingN")
        assert a == b


def verify(output, root):
    source = song()
    (output/"wave.ostf").write_bytes(source)
    changed = json.loads(source)
    changed["tracks"][0]["clips"][0]["notes"][3]["pitch"] -= 1
    edit = encode(changed)
    (output/"edit.ostf").write_bytes(edit)
    for name, lead, lower, prior in (("compact", COMPACT, COMPACT, None),
                                     ("extended", EXTENDED, COMPACT, "compact"),
                                     ("edit", EXTENDED, COMPACT, "extended"),
                                     ("fresh", EXTENDED, COMPACT, None)):
        modes = run(edit if name in ("edit", "fresh") else source, root/name,
                    lower+FLAGS+["--falling-n"], routes={"voice.lead": lead+FLAGS+["--falling-n"]},
                    strict=True, mix=True, reuse=root/prior if prior else None)
        print(name, [m["mode"] for m in modes], flush=True)
        assert [m["mode"] for m in modes] == {"extended": ["full", "reused"],
            "edit": ["partial", "reused"]}.get(name, ["full", "full"])
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"edit/mix.wav").read_bytes() != (root/"extended/mix.wav").read_bytes()
    for voice in (0, 1):
        assert previous(root/"edit", voice) == previous(root/"fresh", voice)
    for name, cmd in (("compact", COMPACT), ("extended", EXTENDED)):
        old = root/(name+"-old")
        run(source, old, COMPACT+FLAGS, routes={"voice.lead": cmd+FLAGS}, strict=True, mix=True)
        job, pcm, states = previous(root/name, 0)
        control, dry, _ = previous(old, 0)
        assert previous(old, 1)[1] == previous(root/name, 1)[1]
        assert [u["phonetics"][0]["language"] for u in job["units"]] == ["ja"]*4+["es"]*3
        assert "".join(p["symbol"] for p in job["phonemes"]) == "".join(IPA)
        assert [t["bpm"] for t in job["tempos"]] == [120, 100]
        assert job["pcm"] == control["pcm"] and job["pcm"]["startFrame"] == 21600
        assert job["pcm"]["frameCount"] == 64800 and len(pcm) == len(dry) == 2*65280
        assert source_phases(job, name, pcm) == source_phases(control, name, dry)
        for k in (5, 6, 7, 8, 13):
            tail = render(suffix(job, states[k], k), job["capabilities"], PROFILES[name])
            assert base64.b64decode(tail["audio"]) == pcm[2*(states[k]["frame"]-21600):]
            assert tail["checkpoints"] == states[k:]
        a, b = samples(dry), samples(pcm)
        assert a[:18400] == b[:18400]
        levels = [(span(x, 24000), whole(x, 24000, 26400)) for x in (a, b)]
        errors = [pitch_error(b, (p["startFrame"]+p["endFrame"])//2-21600, n["midi"])
                  for p, n in zip(job["phonemes"][1::2], job["notes"], strict=True)]
        print(name, levels, "vowel cents", errors, flush=True)
        assert levels[1][1] < levels[0][1]-1 and max(map(abs, errors)) < 4
        compare(output/f"{name}-lead.wav", (a, b))
        compare(output/f"{name}-duet.wav", [read_stem(d/"mix.wav") for d in (old, root/name)])
        sweep(job, states, name)


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    with TemporaryDirectory() as temp:
        verify(output, Path(temp))
