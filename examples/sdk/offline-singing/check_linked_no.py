"""Separate the pre-note pitch glide from /no/ level shaping on two singing lines."""
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path
import sys

from check_ma_contrast import CASES, command, compare, db, encode, phrase, previous, pulse_positions, run, samples


def take(data, dest, swap, mode, reuse=None):
    flags = ["--phrase-contour", "--long-air-blend", "--brief-h", "--ma-contrast"]
    if mode != "plain":
        flags += ["--nasal-curve", "--nasal-n-support"]
    if mode == "linked":
        flags.append("--linked-no")
    lead, lower = ("compact", "extended") if swap else ("extended", "compact")
    reports = run(data, dest, command(lower)+flags, routes={"voice.lead": command(lead)+flags},
                  strict=True, mix=True, reuse=reuse)
    return [r["mode"] for r in reports]


def generate(args):
    root, (name, first, second, swap) = args
    folder = root/name
    folder.mkdir()
    data = json.loads(phrase(True))
    for t, bpm in zip(data["timeline"]["tempoChanges"], (first, second), strict=True):
        t["bpm"] = bpm
    source = encode(data)
    (folder/"song.ostf").write_bytes(source)
    for mode in ("plain", "glide", "linked"):
        reuse = folder/"glide" if mode == "linked" else None
        modes = take(source, folder/mode, swap, mode, reuse)
        assert modes == ["full", "full"]
    print(name, flush=True)


def steepest(x, a, b, width):
    return max(db(x[t:t+width])-db(x[t-width:t]) for t in range(a+width, b-width+1, 24))


def verify(root):
    for name, first, _, swap in CASES:
        folder = root/name
        for voice, singer in enumerate(("compact", "extended") if swap else ("extended", "compact")):
            plain, glide, linked = [previous(folder/m, voice) for m in ("plain", "glide", "linked")]
            job = linked[0]
            assert job["capabilities"]["linkedNo"] and job["requestId"] != glide[0]["requestId"]
            assert all(plain[0][k] == glide[0][k] == job[k]
                       for k in ("pcm", "phonemes", "notes", "pitchCurves", "tempos"))
            phone = job["phonemes"][4]
            a, b = [phone[k]-job["pcm"]["startFrame"] for k in ("startFrame", "endFrame")]
            assert phone["symbol"] == "n" and job["phonemes"][5]["symbol"] == "o"
            assert b-a == (1440 if first == 200 else 1800)
            positions = [pulse_positions(j, pcm, singer) for j, pcm, _ in (plain, glide, linked)]
            assert positions[1] == positions[2]
            for i, pos in enumerate(positions):
                def cents(t):
                    step = (pos[t]-pos[t-1]) % 1
                    return 1200*math.log2(step/((pos[a-1]-pos[a-2]) % 1))
                interval = -700 if voice else 500
                jump = i == 0 and first == 200
                assert abs(cents(a)-(interval if jump else 0)) < .1
                assert abs(cents((a+b)//2)-(interval if jump else interval/2)) < .1
                assert abs(cents(b)-interval) < .1
            old, dry, wet = [samples(item[1]) for item in (plain, glide, linked)]
            if voice:
                assert dry == wet
                compare(folder/"lower.wav", (old, wet))
                continue
            assert dry[:a+192] == wet[:a+192] and dry[b-192:] == wet[b-192:]
            assert max(map(abs, wet[a:b])) <= max(map(abs, dry[a:b]))
            for width in (192, 240, 336, 384):
                assert steepest(wet, a, b, width) < steepest(dry, a, b, width)
            print(name, [round(steepest(x, a, b, 240), 3) for x in (old, dry, wet)], flush=True)
            compare(folder/"lead.wav", (old, wet))
            compare(folder/"level.wav", (dry, wet))


def edited(root):
    base = root/"fall"
    data = json.loads((base/"song.ostf").read_bytes())
    # The first /no/ falls within the engine lookahead. The lead restarts.
    data["tracks"][0]["clips"][0]["notes"][2]["pitch"] -= 1
    modes = take(encode(data), root/"early", False, "linked", base/"linked")
    assert modes == ["full", "reused"]
    take(encode(data), root/"early-fresh", False, "linked")
    for voice in (0, 1):
        assert previous(root/"early", voice) == previous(root/"early-fresh", voice)

    # A late /no/ on a separate line can resume from a checkpoint.
    data = json.loads((base/"song.ostf").read_bytes())
    data["song"]["title"] = data["lyrics"]["phrases"][0]["text"] = "mi mano、そのもの"
    for unit, text, reading, ipa in zip(data["lyrics"]["units"][-2:], "もの", "モノ", ("mo", "no"), strict=True):
        unit.update(text=text, pronunciation=reading,
                    phonetics=[dict(language="ja", alphabet="ipa", symbols=list(ipa))])
    for track in data["tracks"]:
        clip = track["clips"][0]
        for event, symbol in zip(clip["vocalPerformances"][0]["phonemeEvents"][-4:], "mono", strict=True):
            event["symbol"] = symbol
    notes = data["tracks"][0]["clips"][0]["notes"]
    notes[-2]["pitch"] = 67
    notes[-1]["pitch"] = notes[-2]["pitch"]+4
    take(encode(data), root/"late", False, "linked")
    notes[-1]["pitch"] += 1
    modes = take(encode(data), root/"partial", False, "linked", root/"late")
    print("late", modes, flush=True)
    assert modes == ["partial", "reused"]
    take(encode(data), root/"fresh", False, "linked")
    for voice in (0, 1):
        assert previous(root/"partial", voice) == previous(root/"fresh", voice)
    take(encode(data), root/"without", False, "glide")
    job, raw, _ = previous(root/"partial", 0)
    a = job["phonemes"][-2]["startFrame"]-job["pcm"]["startFrame"]
    b = job["phonemes"][-2]["endFrame"]-job["pcm"]["startFrame"]
    assert raw[2*a:2*b] != previous(root/"without", 0)[1][2*a:2*b]


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    directory.mkdir(parents=True, exist_ok=False)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(generate, [(directory, case) for case in CASES]))
    verify(directory)
    edited(directory)
