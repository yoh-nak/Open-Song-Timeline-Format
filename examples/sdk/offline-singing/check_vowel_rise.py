"""Compare level changes at every vowel join in both duet assignments."""
from functools import partial
from pathlib import Path
import struct
import sys

from check_phrase_v7 import db, encode, generate, matched, previous, read_stem, samples, take, wind
from check_z_opening import resume
from continuous import PROFILES, _ease_vowel_rise

renderer = partial(take, compare_flags=["--vowel-rise"])


def rise(x, at):
    levels = [db(x[at+i:at+i+480]) for i in range(-2880, 480, 480)]
    return max(b-a for a, b in zip(levels, levels[1:]))


def verify(root):
    for signal in ([0]*7200, [8000]*7200, [9000]*6960+[3000]*240,
                   [4000]*5520+[9000]*240, [4000]*6960+[32767]*240):
        raw = struct.pack(f"<{len(signal)}h", *signal)
        buf = bytearray(raw)
        _ease_vowel_rise(buf, len(signal), len(signal))
        assert buf == raw
    assert (root/"wind.ostf").read_bytes() == wind()
    for voice in (0, 1):
        assert previous(root/"partial", voice) == previous(root/"fresh", voice)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"partial/mix.wav").read_bytes() != (root/"new/mix.wav").read_bytes()
    rows = []
    for compact, tag in enumerate(("", "-swap")):
        dirs = [root/(label+tag) for label in ("old", "new")]
        matched(root/f"wind{tag}-ab.wav", [read_stem(d/"mix.wav") for d in dirs])
        for voice in (0, 1):
            before, raw, points = previous(dirs[0], voice)
            entry = previous(dirs[1], voice)
            job, pcm, states = entry
            name = "compact" if voice == compact else "extended"
            assert states == points and not job["unsupported"]
            assert {k for k in job if job[k] != before[k]} == {"capabilities", "requestId"}
            assert [t["bpm"] for t in job["tempos"]] == [120, 100, 80]
            origin = job["pcm"]["startFrame"]
            assert origin == 21600 and len(raw) == len(pcm) == 423360
            resume(entry, name, 13)
            x, y = samples(raw), samples(pcm)
            assert max(map(abs, y)) < 32767 and abs(db(x)-db(y)) < .1
            events = job["phonemes"]
            cursor = 0
            joins = []
            for a, b in zip(events, events[1:]):
                if (a["endFrame"] != b["startFrame"] or a["symbol"] not in PROFILES[name]
                        or b["symbol"] not in PROFILES[name]):
                    continue
                frame = b["startFrame"]
                at = frame-origin
                joins.append(frame)
                old, new = rise(x, at), rise(y, at)
                if frame in (103200, 117600):
                    assert new < old and new < 1
                    assert raw[cursor:2*(at-2640)] == pcm[cursor:2*(at-2640)]
                    cursor = 2*(at-240)
                else:
                    assert old == new
                rows.append(dict(voice=voice, singer=name, frame=frame, phones=[a["symbol"], b["symbol"]],
                                 oldRiseDb=old, newRiseDb=new))
            assert joins == [30000, 42000, 103200, 117600, 160800]
            assert raw[cursor:] == pcm[cursor:]
            matched(root/f"voice{voice}{tag}-ab.wav", [list(t[72000:105600]) for t in (x, y)])
    (root/"joins.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, renderer)
    verify(root)
