"""Connect Japanese /nɯ/ to a Spanish vowel on the next note."""
import json
import struct
import secrets
import wave
from pathlib import Path
import sys

from check_turn_balance import blind, check_pack, check_page, page
from check_nasal_interval import same
from check_slow_clock import check_endpoints
from check_vowel_link import joined, engine, encode, run, samples, previous, db, excerpt


def connected(symbol, midi, gap=0):
    data = json.loads(joined(gap))
    lyrics = data["lyrics"]
    unit = next(u for u in lyrics["units"] if u["id"] == "unit.12")
    word = "y" if symbol == "i" else symbol
    unit.update(text=word, pronunciation=symbol)
    unit["phonetics"][0]["symbols"] = [symbol]
    phrase = lyrics["phrases"][0]
    phrase["text"] = phrase["text"].replace("tu camino", word+" camino")
    for track in data["tracks"]:
        clip = track["clips"][0]
        phones = clip["vocalPerformances"][0]["phonemeEvents"]
        del phones[24]
        phones[24]["symbol"] = symbol
        if track["id"] == "lower":
            clip["notes"][12].update(start=5664, duration=576, pitch=midi)
            phones[24].update(start=5664, duration=480)
    return encode(data)


CASES = {"same": ("i", 65, 0), "low": ("i", 67, 0), "mid": ("i", 69, 0),
         "high": ("i", 72, 0), "upper": ("i", 76, 0), "gap": ("i", 72, 1),
         "open": ("a", 72, 0)}


def command(enabled):
    return engine("revised")+(["--linked-i"] if enabled else [])


def render(root):
    root.mkdir(parents=True)
    for enabled in (False, True):
        prior = None
        for label, args in CASES.items():
            data = connected(*args)
            if not enabled:
                (root/f"{label}.ostf").write_bytes(data)
            folder = root/f"{label}-{'revised' if enabled else 'base'}"
            reports = run(data, folder, command(enabled), strict=True, mix=True, reuse=prior)
            print(folder.name, [r["mode"] for r in reports], flush=True)
            prior = folder
    run(connected(*CASES["high"]), root/"fresh", command(True), strict=True, mix=True)


def read(folder, part):
    with wave.open(str(folder/("1.wav" if part == "lower" else "mix.wav")), "rb") as stream:
        stream.setpos(151000-25920)
        return samples(stream.readframes(192311-151000))


def levels(pcm, offset):
    x = samples(pcm)[offset:offset+7200]
    return dict(early=db(x[480:1440]), body=db(x[3120:4080]), peak=max(map(abs, x)))


def check_limits():
    from continuous import _lift_linked_i
    for ms in (65, 70, 71, 80, 99, 100, 101, 110, 120):
        length = ms*48
        for early, body in ((4000, 12000), (0, 12000), (4000, 4000), (4000, 32500)):
            raw = struct.pack("<h", early)*1440+struct.pack("<h", body)*(length-1440)
            data = bytearray(raw)
            _lift_linked_i(data, 0, length)
            assert (raw != data) == (ms > 70 and early == 4000 and body == 12000)
            assert raw[:2] == data[:2] and raw[2*4319:] == data[2*4319:]


def verify(root):
    check_limits()
    same(root/"fresh", root/"high-revised")
    results = []
    for label, args in CASES.items():
        assert (root/f"{label}.ostf").read_bytes() == connected(*args)
        old, new = root/f"{label}-base", root/f"{label}-revised"
        assert previous(old, 0)[1:] == previous(new, 0)[1:]
        ref, x, first = previous(old, 1)
        job, y, second = previous(new, 1)
        check_endpoints(job)
        assert {k for k in ref if ref[k] != job[k]} == {"capabilities", "requestId"}
        assert "-linkedi2-" in job["capabilities"]["engineId"]
        left, right = job["phonemes"][23:25]
        assert left["symbol"] == "ɯ" and right["symbol"] == args[0]
        assert right["startFrame"] == 177911 == left["endFrame"]+15*args[2]
        if label in ("same", "gap", "open"):
            assert x == y and first == second
            assert (old/"mix.wav").read_bytes() == (new/"mix.wav").read_bytes()
            continue
        assert [i for i,(a,b) in enumerate(zip(first, second, strict=True)) if a != b] == [24]
        origin = job["pcm"]["startFrame"]
        start = 177911-origin
        assert x[:2*(start+1)] == y[:2*(start+1)]
        assert x[2*(start+4319):] == y[2*(start+4319):]
        before, after = levels(x, start), levels(y, start)
        assert before["early"] < after["early"] <= before["early"]+3.51
        assert abs(after["early"]-after["body"]) < abs(before["early"]-before["body"])
        assert after["peak"] < 32767
        print(label, before, after, flush=True)
        results.append(dict(midi=args[1], before=before, after=after))
        for folder in (old, new):
            modes = [json.loads((folder/f"{i}.report.json").read_bytes())["mode"] for i in (0, 1)]
            assert modes == ["reused", "partial"]
        if label == "high":
            edges = (176000, 177911, 178391, 182231, 185111)
            chunks = [excerpt(new, 1, a, b, command(True))[0] for a,b in zip(edges, edges[1:])]
            assert b"".join(chunks) == y[2*(edges[0]-origin):2*(edges[-1]-origin)]
    (root/"pairs.json").write_bytes(encode(results))
    cases = [(label, part) for label in ("low", "mid", "high", "upper") for part in ("lower", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=read)
    page(root, cases, frames=41311)
    check_pack(root, cases, reader=read, frames=41311)
    check_page(root, cases, frames=41311)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    verify(root)
