"""Test native and mapped nasal arrivals after silence on opposite bends."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys

from check_nasal_bend import CORE, EXTENDED, SHORT, compare, db, encode, previous, pulse_positions
from check_nasal_bend import read_stem, run, samples, score, suffix
from check_nasal_core import COMPACT, capabilities
from continuous import PROFILES, render


def phrase(gap, edit=False):
    data = json.loads(score(100, edit))
    # Slow the preceding note, then restore 200 BPM for the 30 ms nasal.
    data["timeline"]["tempoChanges"][1]["bpm"] = 50
    data["timeline"]["tempoChanges"].insert(2, dict(at=2784, bpm=200))
    if gap:
        for track in data["tracks"]:
            clip = track["clips"][0]
            # At 50 BPM and 960 PPQ, 40 ticks of silence last 50 ms.
            ticks = gap*4//5
            clip["notes"][-2]["duration"] -= 96+ticks
            clip["vocalPerformances"][0]["phonemeEvents"][-3]["duration"] -= ticks
    return encode(data)


def generate(root):
    root.mkdir(parents=True)
    compact = COMPACT+CORE+SHORT
    extended = EXTENDED+CORE+SHORT
    policy = encode(dict(format="ipa-map/1", engines={
        capabilities(compact)["engineId"]: [{"language": "ja", "from": "ɯ", "to": "u"}]}))
    (root/"policy.json").write_bytes(policy)
    for name, gap, swap, prior, edit in (
            ("linked", 0, False, None, False), ("rest", 50, False, None, False),
            ("swap", 50, True, "rest", False), ("long", 200, False, None, False),
            ("edit", 50, False, "rest", True), ("fresh", 50, False, None, True)):
        lead, lower = (compact, extended) if swap else (extended, compact)
        source = phrase(gap, edit)
        reports = run(source, root/name, lower, {"voice.lead": lead}, strict=True, mix=True,
                      ipa_map=policy, reuse=root/prior if prior else None)
        (root/f"{name}.ostf").write_bytes(source)
        modes = [r["mode"] for r in reports]
        print(name, modes, flush=True)
        assert modes == (["partial", "reused"] if edit and prior else ["full", "full"])
        for v, report in enumerate(reports):
            phones = previous(root/name, v)[0]["phonemes"]
            assert phones[-2]["startFrame"]-phones[-3]["endFrame"] == gap*48
            assert phones[-2]["endFrame"]-phones[-2]["startFrame"] == 1440
            changes = [(d["source"], d["requested"]) for d in report["ipaDecisions"]
                       if d["action"] == "approximation"]
            assert changes == ([("ɯ", "u")] if bool(v) != swap else [])
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    for v in (0, 1):
        assert previous(root/"edit", v) == previous(root/"fresh", v)


def boundary(job, pcm, points, profile):
    part = suffix(job, points[-2], len(points)-2)
    start = points[-2]["frame"]-job["pcm"]["startFrame"]
    phases = pulse_positions(part, pcm[2*start:], profile)
    edge = points[-1]["frame"]-points[-2]["frame"]

    def pitch(k):
        return 1200*math.log2(((phases[k]-phases[k-1]) % 1)*48000/440)-500

    return pitch(edge-1), pitch(edge)


def verify(root):
    for name in ("linked", "rest", "swap", "long"):
        for v in (0, 1):
            profile = "compact" if bool(v) != (name == "swap") else "extended"
            job, pcm, points = previous(root/name, v)
            target = 100 if v else -100
            old = deepcopy(job)
            caps = old["capabilities"]
            caps.pop("nasalRestPitch")
            caps.pop("wideNasalSlide")
            caps.pop("fullShortNasalSlide")
            caps.pop("briefNasalLevel")
            caps.pop("nasalCycleLevel")
            caps["engineId"] = caps["engineId"].replace("-nasalcurve5-restpitch/", "-nasalcurve2/")
            reply = render(old, caps, PROFILES[profile])
            raw = base64.b64decode(reply["audio"])
            if name == "linked":
                assert raw == pcm
                continue
            before = boundary(old, raw, reply["checkpoints"], profile)
            after = boundary(job, pcm, points, profile)
            print(name, profile, before, after, flush=True)
            assert abs(before[0]) < .001 and abs(before[1]-target) < .001
            assert all(abs(t-target) < .001 for t in after)
            offset = points[-2]["frame"]-job["pcm"]["startFrame"]
            assert raw[:2*offset] == pcm[:2*offset] and len(raw) == len(pcm)
            path = root/f"{name}-{profile}.wav"
            compare(path, (samples(raw), samples(pcm)))
            pair = read_stem(path)
            assert abs(db(pair[:len(raw)//2])-db(pair[-len(pcm)//2:])) < .001
            if name == "rest":
                # Make the nasal the first event of an independent render.
                initial = suffix(job, points[-2], len(points)-2)
                initial.pop("resume")
                for symbol in ("m", "n"):
                    initial["phonemes"][0] = dict(initial["phonemes"][0], symbol=symbol)
                    fresh = render(initial, job["capabilities"], PROFILES[profile])
                    first = boundary(initial, base64.b64decode(fresh["audio"]), fresh["checkpoints"], profile)
                    assert all(abs(t-target) < .001 for t in first)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    generate(root)
    verify(root)
