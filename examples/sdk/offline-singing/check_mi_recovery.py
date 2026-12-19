"""Switch only the lead across a Japanese /mi/ and a Spanish ending."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory

from check_bilingual_gaps import db
from check_mapping import COMPACT, EXTENDED
from check_mixed_entries import frequency
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_voice_choices import encode
from check_wave_lines import FLAGS, song
from continuous import PROFILES, _recover_mi, render
from duet_preview import read_stem
from negotiate import run
from reuse import previous

BASE = FLAGS+["--na-attack", "--rest-nasal-slide", "--me-recovery"]
ACTIVE = BASE+["--mi-recovery"]


def source():
    data = json.loads(song())
    data["timeline"]["tempoChanges"] = [dict(at=0, bpm=120), dict(at=1232, bpm=80)]
    for track in data["tracks"]:
        clip = track["clips"][0]
        for i in (0, 3, 4):
            clip["notes"][i]["duration"] = 144
            clip["vocalPerformances"][0]["phonemeEvents"][2*i+1]["duration"] = 144
    return encode(data)


def rise(x):
    return db(x[9920:10640])-db(x[8480:9200])


def check_voice(old, new, v, name):
    plain, before, old_states = previous(old, v)
    job, after, states = previous(new, v)
    assert job["pcm"] == plain["pcm"] and old_states == states
    assert job["pcm"]["startFrame"] == 21600 and len(after) == 83480*2
    assert [s["frame"] for s in states[2:4]] == [29600, 32600]
    assert [p["symbol"] for p in job["phonemes"][2:4]] == ["m", "i"]
    x, y = samples(before), samples(after)
    assert not any(y[6000:8000]) and x[:8144] == y[:8144] and x[10160:] == y[10160:]
    target = 440*2**((job["notes"][1]["midi"]-69)/12)
    cents = 1200*math.log2(frequency(y, 12920, target)/target)
    print(name, v, round(rise(x), 3), round(rise(y), 3), round(cents, 3), flush=True)
    assert 3 < rise(y) < rise(x)-.75 and abs(cents) < 1
    part = suffix(job, states[2], 2)
    reply = render(part, job["capabilities"], PROFILES[name])
    assert base64.b64decode(reply["audio"]) == after[16000:]
    assert reply["checkpoints"] == states[2:]


def check_limits():
    # Synthetic plateaus isolate the level gate, duration gate and PCM headroom.
    for length, early, late in ((2160, 1000, 5000), (3000, 1000, 1300),
                                (3000, 0, 5000), (3000, 99, 5000)):
        audio = bytearray(struct.pack("<hh", early, -early)*960
                          + struct.pack("<hh", late, -late)*((length-1920)//2))
        before = bytes(audio)
        _recover_mi(audio, 0, length, 3., 1.)
        assert audio == before
    audio = bytearray(struct.pack("<h", 1000)*1920+struct.pack("<h", 5000)*1080)
    struct.pack_into("<h", audio, 2*700, -32768)
    before = bytes(audio)
    _recover_mi(audio, 0, 3000, 3., 1.)
    assert audio == before


def check(output):
    check_limits()
    output.mkdir(parents=True, exist_ok=False)
    score = source()
    (output/"mi.ostf").write_bytes(score)
    with TemporaryDirectory() as temp:
        root = Path(temp)
        for name, command in (("compact", COMPACT), ("extended", EXTENDED)):
            current = root/name
            run(score, current, command+ACTIVE, strict=True, mix=True)
            with TemporaryDirectory() as plain:
                old = Path(plain)/"dry"
                run(score, old, command+BASE, strict=True, mix=True)
                for voice in (0, 1):
                    check_voice(old, current, voice, name)
                compare(output/(name+"-lead.wav"), [read_stem(f/"0.wav") for f in (old, current)])
        swapped = root/"switch"
        routes = {"voice.lead": EXTENDED+ACTIVE}
        reports = run(score, swapped, COMPACT+ACTIVE, routes=routes, strict=True, mix=True,
                      reuse=root/"compact")
        assert [r["mode"] for r in reports] == ["full", "reused"]
        for v, name in enumerate(("extended", "compact")):
            assert previous(swapped, v) == previous(root/name, v)
        left = previous(root/"compact", 0)
        right = previous(swapped, 0)
        assert left[1] != right[1]
        for key in ("pcm", "notes", "phonemes", "pitchCurves", "tempos", "units", "alignments"):
            assert left[0][key] == right[0][key]
        fresh = root/"fresh"
        run(score, fresh, COMPACT+ACTIVE, routes=routes, strict=True, mix=True)
        assert (swapped/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()
        compare(output/"switch-duet.wav", [read_stem(f/"mix.wav") for f in (root/"compact", swapped)])


if __name__ == "__main__":
    check(Path(sys.argv[1]))
