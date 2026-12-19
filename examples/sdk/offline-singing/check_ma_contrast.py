"""Measure pre-note /m/ contrast on two solo stems without changing the pitch clock."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys
import struct

from continuous import _ma_contrast

from check_mixed_unison import previous
from check_pulse_phase import pulse_positions
from check_stop_routes import command, compare, db, encode, phrase, run
from unison_mix import samples


CASES = (("rise", 160, 200, False), ("swap", 160, 200, True),
         ("fall", 200, 160, False), ("fast", 200, 240, True))


def take(data, path, swap, enabled, reuse=None):
    flags = ["--phrase-contour", "--long-air-blend", "--brief-h"]
    if enabled:
        flags.append("--ma-contrast")
    lead, lower = ("compact", "extended") if swap else ("extended", "compact")
    logs = run(data, path, command(lower)+flags, routes={"voice.lead": command(lead)+flags},
               strict=True, mix=True, reuse=reuse)
    return [r["mode"] for r in logs]


def generate(args):
    root, (name, first, second, swap) = args
    folder = root/name
    folder.mkdir()
    data = json.loads(phrase(True))
    for t, bpm in zip(data["timeline"]["tempoChanges"], (first, second), strict=True):
        t["bpm"] = bpm
    source = encode(data)
    (folder/"song.ostf").write_bytes(source)
    off = take(source, folder/"off", swap, False)
    on = take(source, folder/"on", swap, True, folder/"off")
    assert off == on == ["full", "full"]
    print(name, flush=True)


def verify(root):
    for name, first, second, swap in CASES:
        folder = root/name
        for voice, singer in enumerate(("compact", "extended") if swap else ("extended", "compact")):
            old, raw, _ = previous(folder/"off", voice)
            job, pcm, _ = previous(folder/"on", voice)
            assert job["capabilities"]["maContrast"] and job["requestId"] != old["requestId"]
            assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "pitchCurves", "tempos"))
            assert pulse_positions(job, pcm, singer) == pulse_positions(old, raw, singer)
            dry, wet = samples(raw), samples(pcm)
            origin = job["pcm"]["startFrame"]
            unchanged = list(wet)
            changes = []
            for index in (2, 10, 12):
                p = job["phonemes"][index]
                assert p["symbol"] == "m" and job["phonemes"][index+1]["symbol"] == "a"
                a, b = p["startFrame"]-origin, p["endFrame"]-origin
                width = min(384, (b-a)//4)
                mid = a+(b-a-width)//2
                before, after = [db(x[b-width:b])-db(x[mid:mid+width]) for x in (dry, wet)]
                assert dry[a:a+96] == wet[a:a+96] and dry[b-width:b] == wet[b-width:b]
                assert all(abs(v) <= abs(u) for u, v in zip(dry[a:b], wet[a:b]))
                if before >= 3.5:
                    assert dry[a:b] == wet[a:b]
                else:
                    assert before < after < 3.51 and after-before <= 4.01
                unchanged[a:b] = dry[a:b]
                changes.append((round(before, 2), round(after, 2)))
            assert tuple(unchanged) == dry
            print(name, singer, changes, flush=True)
            assert dry != wet
            compare(folder/f"{voice}-compare.wav", (dry, wet))


def excluded():
    for n, level in ((960, 8000), (3840, 8000), (1440, 90)):
        raw = struct.pack(f"<{n}h", *([level]*n))
        audio = bytearray(raw)
        _ma_contrast(audio, 0, n)
        assert audio == raw


def edited(root):
    base = root/"rise"
    data = json.loads((base/"song.ostf").read_bytes())
    data["tracks"][1]["clips"][0]["notes"][-1]["pitch"] += 2
    modes = take(encode(data), root/"partial", False, True, base/"on")
    assert modes == ["reused", "partial"]
    take(encode(data), root/"fresh", False, True)
    for voice in (0, 1):
        assert previous(root/"partial", voice) == previous(root/"fresh", voice)


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    directory.mkdir(parents=True, exist_ok=False)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(generate, [(directory, case) for case in CASES]))
    excluded()
    verify(directory)
    edited(directory)
