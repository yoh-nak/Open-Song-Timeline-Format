"""Join a Japanese /nɯ/ to Spanish /tu/ with and without a phoneme gap."""
import json
import secrets
import wave
from pathlib import Path
import sys

from check_slow_clock import check_endpoints
from check_turn_balance import (blind, check_pack, check_page, db, encode,
                                engine, excerpt, page, previous, run, samples, shifted)


def joined(gap, rise=72):
    data = json.loads(shifted(65))
    clip = data["tracks"][1]["clips"][0]
    perf = clip["vocalPerformances"][0]
    # 15 frames per tick at 200 BPM. Keep /t/ and /u/ fixed.
    end = 5664-gap
    start = end-256
    clip["notes"][10]["duration"] = start-4272
    clip["notes"][11].update(start=start, duration=256)
    prev, nasal, vowel = perf["phonemeEvents"][21:24]
    prev["duration"] = start-96-prev["start"]
    nasal["start"] = start-96
    vowel.update(start=start, duration=256)
    points = perf["pitchCurves"][1]["points"]
    for point, tick in zip(points, (start, start+rise, start+190, end), strict=True):
        point["at"] = tick
    return encode(data)


GAPS = (0, 1, 80, 400)


def render(root):
    root.mkdir(parents=True)
    for gap in GAPS:
        data = joined(gap)
        (root/f"{gap}.ostf").write_bytes(data)
        for mode in ("base", "revised"):
            run(data, root/f"{gap}-{mode}", engine(mode), strict=True, mix=True,
                reuse=root/f"0-{mode}" if gap else None)


def read(folder, part):
    path = folder/("1.wav" if part == "lower" else "mix.wav")
    with wave.open(str(path), "rb") as stream:
        stream.setpos(151000-25920)
        return samples(stream.readframes(192311-151000))


def verify(root):
    rows = []
    for gap in GAPS:
        old, new = root/f"{gap}-base", root/f"{gap}-revised"
        assert (root/f"{gap}.ostf").read_bytes() == joined(gap)
        assert previous(old, 0)[1:] == previous(new, 0)[1:]
        ref, x, baseline = previous(old, 1)
        job, y, states = previous(new, 1)
        check_endpoints(job)
        assert {k for k in ref if ref[k] != job[k]} == {"capabilities", "requestId"}
        assert "-turnbalance2-" in job["capabilities"]["engineId"]
        assert baseline == states
        vowel, consonant, following = job["phonemes"][23:26]
        assert (vowel["symbol"], consonant["symbol"], following["symbol"]) == ("ɯ", "t", "u")
        assert (consonant["startFrame"], following["startFrame"]) == (177911, 179351)
        start, stop = vowel["startFrame"], vowel["endFrame"]
        assert stop-start == 3840 and 177911-stop == gap*15
        origin = job["pcm"]["startFrame"]
        a, b = start-origin, stop-origin
        assert x != y and x[:2*a] == y[:2*a] and x[2*b:] == y[2*b:]
        assert not any(y[2*b:2*(177911-origin)])
        for folder in (old, new):
            with wave.open(str(folder/"mix.wav"), "rb") as stream:
                stream.setpos(b)
                rest = stream.readframes(stream.getnframes()-b)
            if folder == old:
                reference = rest
            else:
                assert reference == rest
        u, v = samples(x)[a:b], samples(y)[a:b]
        assert max(map(abs, v)) < 32767
        delta = [db(v[k:k+480])-db(u[k:k+480]) for k in range(0, 3840, 480)]
        rows.append(dict(gapTicks=gap, start=start, stop=stop, deltaDb10ms=delta,
                         lastChange=max(i for i,(l,r) in enumerate(zip(u,v)) if l != r)+start))
        print(gap, round(delta[-1], 3), rows[-1]["lastChange"], flush=True)
        if gap in (0, 1):
            edges = sorted({start+1080, stop, 177911, 179351, 185111})
            parts = [excerpt(new, 1, lo, hi, engine("revised"))[0] for lo,hi in zip(edges, edges[1:])]
            assert b"".join(parts) == y[2*(edges[0]-origin):2*(edges[-1]-origin)]
    (root/"joins.json").write_bytes(encode(rows))
    cases = [(str(g), part) for g in GAPS for part in ("lower", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=read)
    page(root, cases, frames=41311)
    check_pack(root, cases, reader=read, frames=41311)
    check_page(root, cases, frames=41311)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    verify(root)
