"""Check short descending /no/ in linked language lines with both singer assignments."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys

from check_phrase_v2 import V2, compare, db, encode, previous, read_stem, samples, score, slower, steepest, take
from check_pulse_phase import pulse_positions
from continuous import _falling_no

FLAGS = V2+["--falling-no"]


def prepare(args):
    base, folder, swap = args
    source = (base/"song.ostf").read_bytes()
    assert source == (slower() if base.name.startswith("slow") else score())
    modes = take(source, folder, FLAGS, swap, base/"new")
    assert modes == ["full", "full"]


def measure(base, folder):
    slow = base.name.startswith("slow")
    for voice in (0, 1):
        old, raw, points = previous(base/"new", voice)
        job, pcm, new_points = previous(folder, voice)
        assert job["capabilities"]["fallingNo"] and old["requestId"] != job["requestId"]
        assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "tempos", "pitchCurves"))
        assert points == new_points
        if not voice or slow:
            assert raw == pcm
            continue
        profile = "extended" if base.name == "swap" else "compact"
        assert pulse_positions(old, raw, profile) == pulse_positions(job, pcm, profile)
        for cents, duration in ((700, 960), (700, 2304), (100, 1440)):
            probe = bytearray(raw)
            _falling_no(probe, 0, duration, cents)
            assert probe == raw
        dry, wet = samples(raw), samples(pcm)
        unchanged = list(wet)
        for i in (4, 32):
            p = job["phonemes"][i]
            assert p["symbol"] == "n" and job["phonemes"][i+1]["symbol"] == "o"
            a, b = [p[k]-job["pcm"]["startFrame"] for k in ("startFrame", "endFrame")]
            assert max(map(abs, wet[a:b])) <= max(map(abs, dry[a:b]))
            assert dry[a:a+240] == wet[a:a+240] and dry[b-144:b] == wet[b-144:b]
            for w in (192, 240, 336, 384):
                assert steepest(wet, a, b, w) < steepest(dry, a, b, w)
            unchanged[a:b] = dry[a:b]
            print(folder.name, i, [round(steepest(x, a, b, 240), 2) for x in (dry, wet)], flush=True)
        assert tuple(unchanged) == dry
        for label, filename in (("lower", "1.wav"), ("duet", "mix.wav")):
            pair = [read_stem(path/filename) for path in (base/"new", folder)]
            target = folder/(label+".wav")
            compare(target, pair)
            ab = read_stem(target)
            n = len(pair[0])
            assert abs(db(ab[:n])-db(ab[-n:])) < .001


def edit(root):
    data = json.loads(score())
    notes = data["tracks"][1]["clips"][0]["notes"]
    notes[16]["pitch"] += 1
    source = encode(data)
    modes = take(source, root/"partial", FLAGS, False, root/"lead")
    assert modes == ["reused", "partial"]
    take(source, root/"fresh", FLAGS, False)
    for voice in (0, 1):
        assert previous(root/"partial", voice) == previous(root/"fresh", voice)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"partial/mix.wav").read_bytes() != (root/"lead/mix.wav").read_bytes()


def check(base, root):
    root.mkdir(parents=True, exist_ok=False)
    cases = ("lead", "swap", "slow", "slow-swap")
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(base/name, root/name, name.endswith("swap")) for name in cases]))
    for name in cases:
        measure(base/name, root/name)
    edit(root)


if __name__ == "__main__":
    check(Path(sys.argv[1]), Path(sys.argv[2]))
