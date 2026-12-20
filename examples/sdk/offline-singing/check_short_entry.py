"""Vary Spanish /i/ duration at a linked /ɯ i k a/ boundary."""
import json
import wave
from pathlib import Path
import secrets
import sys

from check_vowel_pair import (blind, check_endpoints, check_pack, check_page, command,
                              connected, db, encode, excerpt, page, previous, read, run, samples)


def shortened(ticks, midi=72):
    data = json.loads(connected("i", midi))
    clip = data["tracks"][1]["clips"][0]
    delta = 480-ticks
    left, right = clip["notes"][12:14]
    left["duration"] -= delta
    right["start"] -= delta
    right["duration"] += delta
    vowel, stop, after = clip["vocalPerformances"][0]["phonemeEvents"][24:27]
    vowel["duration"] = ticks
    stop["start"] -= delta
    after["start"] -= delta
    after["duration"] += delta
    return encode(data)


TICKS = (224, 256, 288, 319, 320, 321, 352, 384)


def render(root):
    root.mkdir(parents=True)
    for flag in (False, True):
        prior = None
        for ticks in TICKS:
            data = shortened(ticks)
            if not flag:
                (root/f"{ticks}.ostf").write_bytes(data)
            folder = root/f"{ticks}-{'revised' if flag else 'base'}"
            reports = run(data, folder, command(flag), strict=True, mix=True, reuse=prior)
            print(folder.name, [r["mode"] for r in reports], flush=True)
            prior = folder


def measure(raw, start, length):
    x = samples(raw)[start:start+length]
    # Keep the reference clear of the closing /k/ and measure it each time.
    end = min(85*48, length-20*48)
    early = db(x[480:1440])
    body = db(x[end-960:end])
    return dict(earlyDb=early, bodyDb=body, difference=body-early, peak=max(map(abs, x)))


def verify(root):
    rows = []
    for ticks in TICKS:
        assert (root/f"{ticks}.ostf").read_bytes() == shortened(ticks)
        old, new = root/f"{ticks}-base", root/f"{ticks}-revised"
        assert previous(old, 0)[1:] == previous(new, 0)[1:]
        ref, x, first = previous(old, 1)
        job, y, second = previous(new, 1)
        check_endpoints(job)
        assert {k for k in ref if ref[k] != job[k]} == {"capabilities", "requestId"}
        assert "-linkedi2-" in job["capabilities"]["engineId"]
        i, k, a = job["phonemes"][24:27]
        assert [e["symbol"] for e in (i, k, a)] == ["i", "k", "a"]
        start = i["startFrame"]
        length = 15*ticks
        stop = start+length
        assert start == 177911 and i["endFrame"] == k["startFrame"] == stop
        assert k["endFrame"] == a["startFrame"] == stop+1440
        assert [n for n,(l,r) in enumerate(zip(first, second, strict=True)) if l != r] == [24]
        origin = job["pcm"]["startFrame"]
        offset = start-origin
        # The last 15 ms of the vowel and all subsequent audio are untouched.
        end = offset+min(4320, length-720)-1
        assert x[:2*(offset+1)] == y[:2*(offset+1)] and x[2*end:] == y[2*end:]
        with wave.open(str(old/"mix.wav"), "rb") as left, wave.open(str(new/"mix.wav"), "rb") as right:
            left.setpos(end)
            right.setpos(end)
            assert left.readframes(left.getnframes()) == right.readframes(right.getnframes())
        before, after = [measure(p, offset, length) for p in (x, y)]
        assert after["peak"] < 32767
        if ticks == 224:
            assert x == y
        else:
            assert 0 < after["earlyDb"]-before["earlyDb"] <= 3.51
            assert abs(after["difference"]) < abs(before["difference"])
        rows.append(dict(ticks=ticks, ms=length/48, before=before, after=after))
        print(ticks, round(before["difference"], 3), round(after["difference"], 3), flush=True)
        if ticks in (256, 320):
            edges = (start, start+480, stop-720, stop, stop+1440, stop+2880)
            parts = [excerpt(new, 1, lo, hi, command(True))[0] for lo,hi in zip(edges, edges[1:])]
            assert b"".join(parts) == y[2*offset:2*(edges[-1]-origin)]
    gains = [r["after"]["earlyDb"]-r["before"]["earlyDb"] for r in rows if 319 <= r["ticks"] <= 321]
    assert max(gains)-min(gains) < .1
    (root/"lengths.json").write_bytes(encode(rows))
    cases = [(str(t), part) for t in (256, 288, 320, 352) for part in ("lower", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=read)
    page(root, cases, frames=41311)
    check_pack(root, cases, reader=read, frames=41311)
    check_page(root, cases, frames=41311)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    verify(root)
