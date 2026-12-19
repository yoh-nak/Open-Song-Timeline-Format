"""Connected nasal pitch across an octave, with opposite bends in two voices."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys

from check_nasal_rest_pitch import (COMPACT, CORE, EXTENDED, PROFILES, SHORT, capabilities, compare,
                                    db, encode, phrase, previous, pulse_positions, read_stem, render,
                                    run, samples, suffix)


def score(span, edit=False):
    data = json.loads(phrase(0))
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        left, right = clip["notes"][-2:]
        right["pitch"] = 59 if v else 74
        left["pitch"] = (75 if v else 58) if span == 1460 else (72 if v else 61)
        arrival = 6000 if v else 7300
        departure = arrival+(span if v else -span)-100*left["pitch"]
        if edit and not v:
            departure += 20
        perf = clip["vocalPerformances"][0]
        perf["pitchCurves"].append(dict(
            id=left["id"]+".departure", targetNoteId=left["id"], unit="cents", interpolation="linear",
            points=[dict(at=left["start"], value=0), dict(at=1824, value=departure)]))
    return encode(data)


def generate(root):
    root.mkdir(parents=True)
    compact = COMPACT+CORE+SHORT
    extended = EXTENDED+CORE+SHORT
    policy = encode(dict(format="ipa-map/1", engines={
        capabilities(compact)["engineId"]: [{"language": "ja", "from": "ɯ", "to": "u"}]}))
    (root/"policy.json").write_bytes(policy)
    for name in ("1200", "1201", "1460", "edit", "fresh"):
        changed = name in ("edit", "fresh")
        source = score(1460 if changed else int(name), changed)
        (root/f"{name}.ostf").write_bytes(source)
        reports = run(source, root/name, compact, {"voice.lead": extended}, strict=True, mix=True,
                      ipa_map=policy, reuse=root/"1460" if name == "edit" else None)
        modes = [r["mode"] for r in reports]
        print(name, modes, flush=True)
        assert modes == (["partial", "reused"] if name == "edit" else ["full", "full"])
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    for v in (0, 1):
        assert previous(root/"edit", v) == previous(root/"fresh", v)


def trajectory(job, pcm, points, profile, frames=1440):
    origin = job["pcm"]["startFrame"]
    # Re-render from both sides of the first boundary. Starting at /m/ must
    # restore both the departing interval and the receiving curve offset.
    for index in (-2, -3):
        part = suffix(job, points[index], len(points)+index)
        start = points[index]["frame"]-origin
        p = pulse_positions(part, pcm[2*start:], profile)
    k = points[-2]["frame"]-points[-3]["frame"]
    length = points[-1]["frame"]-points[-2]["frame"]
    assert length == frames
    return [6900+1200*math.log2(((p[i]-p[i-1]) % 1)*48000/440)
            for i in range(k-1, k+length+1)]


def verify(root):
    for span in (1200, 1201, 1460):
        for v, profile in enumerate(("extended", "compact")):
            job, pcm, points = previous(root/str(span), v)
            assert [p["symbol"] for p in job["phonemes"][-2:]] == ["m", "u" if v else "ɯ"]
            old = deepcopy(job)
            caps = old["capabilities"]
            caps.pop("wideNasalSlide")
            caps.pop("fullShortNasalSlide")
            caps.pop("briefNasalLevel")
            caps.pop("nasalCycleLevel")
            caps["engineId"] = caps["engineId"].replace("-nasalcurve5-", "-nasalcurve2-")
            reply = render(old, caps, PROFILES[profile])
            raw = base64.b64decode(reply["audio"])
            before = trajectory(old, raw, reply["checkpoints"], profile)
            after = trajectory(job, pcm, points, profile)
            arrival = 6000 if v else 7300
            sign = -1 if v else 1
            assert abs(after[1]-(arrival-sign*span)) < .001 and abs(after[-1]-arrival) < .001
            assert all(0 <= sign*(b-a) < 1.6 for a, b in zip(after[1:], after[2:]))
            assert abs(after[0]-after[1]) < .004 and abs(after[-2]-after[-1]) < .004
            if span == 1200:
                assert raw == pcm
                continue
            print(span, profile, *(round(abs(p[i]-p[i+1]), 4)
                                   for p in (before, after) for i in (0, -2)), flush=True)
            assert abs(before[0]-before[1]) > 1200 and abs(abs(before[-2]-before[-1])-100) < .001
            # Isolate place of articulation in the renderer, keeping the same
            # score timing and pitch. This is not a second lyric negotiation.
            probe = deepcopy(job)
            probe["phonemes"][-2]["symbol"] = "n"
            nasal = render(probe, probe["capabilities"], PROFILES[profile])
            contour = trajectory(probe, base64.b64decode(nasal["audio"]), nasal["checkpoints"], profile)
            assert contour == after
            path = root/f"{span}-{profile}.wav"
            compare(path, (samples(raw), samples(pcm)))
            pair = read_stem(path)
            assert abs(db(pair[:len(raw)//2])-db(pair[-len(pcm)//2:])) < .001


if __name__ == "__main__":
    root = Path(sys.argv[1])
    generate(root)
    verify(root)
