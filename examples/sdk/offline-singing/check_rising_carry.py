"""Compare wide rises with a fixed palatal attack, curved fall and lower part."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import secrets
import sys
import tempfile

from blind_phrase import blind, encode
from blind_turn import CASES, NAMES, page, song
from check_blind_phrase import check_pack
from check_blind_turn import check_page
from check_carry_arrival import measure as descent, sing
from check_palatal_flow import samples
from check_palatal_rise import measure as opening
from check_stop_ending import suffix
from check_upper_carry import harmonics
from check_wind_sustain import track
from continuous import PROFILES, render
from reuse import previous


def prepare(root, seed=None):
    data = song()
    (root / "octave.ostf").write_bytes(data)
    prior = None
    for name in NAMES:
        for mode in ("base", "revised"):
            dest = root / f"{name}-{mode}"
            reports = sing(data, dest, name, True, prior, rise=True, rising=mode == "revised")
            if prior:
                assert [r["mode"] for r in reports] == ["full", "reused"]
                assert previous(dest, 1) == previous(prior, 1)
            prior = dest
        print(name, flush=True)
    blind(root, secrets.randbits(63) if seed is None else seed, cases=CASES)
    page(root)


def measure(x, edge, low, high):
    # Use overlapping windows to include the full 72 ms anticipation.
    pitch = track(x, edge-1440, low, high)+track(x, edge, low, high)[-3:]
    def level(ms):
        at = edge+48*ms-288
        power = sum(v*v*(1-math.cos(math.tau*i/576)) for i,v in enumerate(x[at:at+576]))
        return 10*math.log10(power/576/32768**2)
    levels = [level(ms) for ms in range(-90, 41, 5)]
    return dict(pitch=pitch, step=max(abs(a-b) for a,b in zip(pitch, pitch[1:])),
                span=max(levels)-min(levels), levels=levels,
                harmonics=harmonics(x, edge, 440*2**((high-69)/12)))


def sweep(job, states, name):
    probe = deepcopy(suffix(job, states[3], 3))
    probe["phonemes"] = probe["phonemes"][:2]
    probe["pcm"]["frameCount"] = 12000

    def pair(p):
        def audio(enabled):
            reply = render(p, dict(p["capabilities"], risingCarry=enabled), PROFILES[name])
            return samples(base64.b64decode(reply["audio"]))
        return audio(False), audio(True)

    rows = []
    for lo, hi in ((67, 76), (66, 76), (65, 76), (60, 72), (62, 74), (67, 79),
                   (68, 76), (69, 76), (76, 65), (63, 76)):
        probe["notes"][2]["midi"], probe["notes"][3]["midi"] = lo, hi
        x, y = pair(probe)
        if not 8 < hi-lo <= 12:
            assert x == y
            continue
        measures = [measure(z, 6000, lo, hi) for z in (x, y)]
        assert all(abs(m["pitch"][0]-lo) < .08 and abs(m["pitch"][-1]-hi) < .08 for m in measures)
        assert measures[1]["step"] < measures[0]["step"]
        rows.append(dict(midi=[lo, hi], measures=measures))
    probe["notes"][2]["midi"], probe["notes"][3]["midi"] = 64, 76
    for guard in ("curve", "short", "unmarked", "gap", "namespace", "reattack"):
        p = deepcopy(probe)
        left, right = p["phonemes"]
        if guard == "curve":
            p["pitchCurves"].append(dict(p["pitchCurves"][0], targetNoteId=left["resolvedNoteId"],
                                        points=[dict(frame=36000, value=10)]))
        elif guard == "short":
            left["endFrame"] = right["startFrame"] = 39840
            p["notes"][2]["endFrame"] = p["notes"][3]["startFrame"] = 39840
        elif guard == "unmarked":
            right["id"] += ".other"
        elif guard == "gap":
            left["endFrame"] -= 48
        elif guard == "namespace":
            right["namespace"] = "private"
        else:
            p["capabilities"]["reattackEvents"] = [right["id"]]
        x, y = pair(p)
        assert x == y, guard
    # Longer gate reaches the full 72 ms limit. Compare with the regular glide.
    long = deepcopy(probe)
    long["phonemes"][0]["endFrame"] = long["notes"][2]["endFrame"] = 44640
    long["phonemes"][1]["startFrame"] = long["notes"][3]["startFrame"] = 44640
    long["phonemes"][1]["endFrame"] = long["notes"][3]["endFrame"] = 50640
    long["pcm"]["frameCount"] = 14640
    x, y = pair(long)
    assert x[:5184] == y[:5184] and x[5184:6336] != y[5184:6336]
    wide = [measure(z, 8640, 64, 76) for z in (x, y)]
    assert wide[1]["step"] < wide[0]["step"]
    return dict(intervals=rows, longGate=wide)


def verify(root):
    check_pack(root, CASES)
    check_page(root)
    assert (root / "octave.ostf").read_bytes() == song()
    metrics = {}
    for name in NAMES:
        old, raw, _ = previous(root / (name+"-base"), 0)
        job, pcm, states = previous(root / (name+"-revised"), 0)
        for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "tempos", "pcm"):
            assert job[key] == old[key]
        assert job["capabilities"]["timing"] == old["capabilities"]["timing"]
        assert job["capabilities"]["timing"]["lookaheadFrames"] >= 3456
        assert [e["startFrame"] for e in job["phonemes"][2:6]] == [33600, 36000, 42000, 48000]
        x, y = samples(raw), samples(pcm)
        assert x[:12000] == y[:12000] and x[43200:] == y[43200:]
        assert max(map(abs, y)) < 32767
        attack = [opening(z, 12000)["excessDb"] for z in (x, y)]
        assert abs(attack[1]-attack[0]) < .03
        rise = [measure(z, 18000, 64, 76) for z in (x, y)]
        assert rise[1]["step"] < rise[0]["step"]
        assert rise[1]["span"] < rise[0]["span"]
        assert abs(rise[1]["harmonics"]-rise[0]["harmonics"]) < .05
        assert all(abs(r["pitch"][0]-64) < .05 and abs(r["pitch"][-1]-76) < .05 for r in rise)
        fall = [descent(z) for z in (x, y)]
        assert abs(fall[1]["step"]-fall[0]["step"]) < .1 and fall[1]["span"] < 2
        assert abs(fall[1]["bend"][-2]-65.25) < .04
        for k in (3, 4, 5):
            reply = render(suffix(job, states[k], k), job["capabilities"], PROFILES[name])
            offset = states[k]["frame"]-job["pcm"]["startFrame"]
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k:]
        metrics[name] = dict(attack=attack, rise=rise, fall=fall, probes=sweep(job, states, name))
        print(name, flush=True)
    edited = json.loads(song())
    edited["tracks"][0]["clips"][0]["notes"][16]["pitch"] += 1
    data = encode(edited)
    modes = sing(data, root / "partial", "extended", True, root / "extended-revised",
                 rise=True, rising=True)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing(data, root / "fresh", "extended", True, rise=True, rising=True)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        dest = Path(sys.argv[1])
        dest.mkdir(parents=True, exist_ok=False)
        prepare(dest)
        verify(dest)
    else:
        with tempfile.TemporaryDirectory() as folder:
            prepare(Path(folder), 731)
            verify(Path(folder))
