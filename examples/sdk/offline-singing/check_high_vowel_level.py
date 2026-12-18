"""Check G5 and A5 vowel turns in two voices at three tempos."""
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
from check_carry_arrival import sing
from check_nasal_n import amplitude
from check_palatal_flow import samples
from check_stop_ending import suffix
from check_upper_carry import harmonics
from check_mixed_entries import frequency
from continuous import PROFILES, render
from reuse import previous

TONES = {"G5": 79, "A5": 81}


def phrase(midi):
    score = json.loads(song())
    notes = score["tracks"][0]["clips"][0]["notes"]
    for note, pitch in zip(notes[2:5], (midi-12, midi, midi-10)):
        note["pitch"] = pitch
    return encode(score)


def prepare(root, seed=None):
    for label, midi in TONES.items():
        dest = root / label
        dest.mkdir()
        data = phrase(midi)
        (dest / "upper.ostf").write_bytes(data)
        prior = None
        for name in NAMES:
            for mode in ("base", "revised"):
                folder = dest / f"{name}-{mode}"
                reports = sing(data, folder, name, True, prior, rise=True, rising=True, high=mode=="revised")
                if prior:
                    assert [r["mode"] for r in reports] == ["full", "reused"]
                    assert previous(folder, 1) == previous(prior, 1)
                prior = folder
            print(label, name, flush=True)
        blind(dest, secrets.randbits(63) if seed is None else seed+midi, cases=CASES)
        page(dest)


def measure(x, edge, midi):
    def db(ms):
        at = edge+48*ms-288
        power = sum(v*v*(1-math.cos(math.tau*i/576)) for i, v in enumerate(x[at:at+576]))
        return 10*math.log10(power/576/32768**2)
    levels = [db(t) for t in range(-90, 41, 5)]
    slide = levels[5:19]
    steps = [abs(a-b) for a,b in zip(slide, slide[1:])]
    # The full octave admits both one and two cycles. Fit just the plateau
    # near its written pitch to avoid reporting an octave error at A5.
    hz = 440*2**((midi-69)/12)
    stable = 69+12*math.log2(frequency(x, edge+7*48, hz)/440)
    return dict(span=max(levels)-min(levels), maxChange=max(steps), total=sum(steps),
                stable=stable, harmonics=harmonics(x, edge, hz),
                levels=levels)


def controls(job, states, name):
    part = deepcopy(suffix(job, states[3], 3))
    part["phonemes"] = part["phonemes"][:2]
    part["pcm"]["frameCount"] = 12000
    for guard in ("lower", "different", "unmarked", "curve", "gap", "namespace"):
        p = deepcopy(part)
        a, b = p["phonemes"]
        if guard == "lower":
            p["notes"][2]["midi"], p["notes"][3]["midi"] = 64, 76
        elif guard == "different":
            a["symbol"] = b["symbol"] = "a"
        elif guard == "unmarked":
            b["id"] += ".other"
        elif guard == "curve":
            p["pitchCurves"].append(dict(p["pitchCurves"][0], targetNoteId=a["resolvedNoteId"],
                                          points=[dict(frame=a["startFrame"], value=0)]))
        elif guard == "gap":
            a["endFrame"] -= 48
        else:
            b["namespace"] = "private"
        x, y = [render(p, dict(job["capabilities"], riseLevel=flag), PROFILES[name])
                for flag in (False, True)]
        assert x["audio"] == y["audio"] and x["checkpoints"] == y["checkpoints"], guard


def spectrum(x, midi):
    """Peak dBFS of H1–H4 using the coherent gain of a symmetric Hann window."""
    segment = x[18480:20400]
    hz = 440*2**((midi-69)/12)
    return [20*math.log10(4*amplitude(segment, hz*k)/(len(segment)-1)/32768)
            for k in range(1, 5)]


def compare_detail(root, seed=None):
    # Keep the previous F1 extension active. Isolate only the extra upper band.
    dest = root / "detail"
    dest.mkdir()
    cases = (("extended", "lead"), ("compact-wide", "lead"))
    clips, metrics = {}, {}
    for label, midi in TONES.items():
        metrics[label] = {}
        for name in NAMES:
            job, pcm, _ = previous(root / label / (name+"-revised"), 0)
            assert job["capabilities"]["riseDetail"]
            prior = render(job, dict(job["capabilities"], riseDetail=False), PROFILES[name])
            older = base64.b64decode(prior["audio"])
            if label == "G5" or name == "compact":
                assert older == pcm
                continue
            raw = previous(root / label / (name+"-base"), 0)[1]
            x, y, z = [samples(data) for data in (raw, older, pcm)]
            clips[name+"-base"], clips[name+"-revised"] = y, z
            a, b, c = [spectrum(s, midi) for s in (x, y, z)]
            assert abs(c[0]-b[0]) < .5 and c[0]-a[0] > 7
            for k in (1, 2, 3):
                assert b[k] < c[k] and abs(c[k]-a[k]) < abs(b[k]-a[k])
            rows = [measure(s, 18000, midi) for s in (y, z)]
            assert rows[1]["span"] < rows[0]["span"]
            metrics[label][name] = dict(withoutExtension=a, previous=b, revised=c, measures=rows)
    def reader(folder, part):
        assert part == "lead"
        return clips[folder.name]
    blind(dest, secrets.randbits(63) if seed is None else seed, cases=cases, reader=reader)
    page(dest, cases)
    check_pack(dest, cases, reader=reader)
    check_page(dest, cases)
    (dest / "spectrum.json").write_bytes(encode(metrics))


def verify(root, seed=None):
    compare_detail(root, seed)
    metrics = {}
    for label, midi in TONES.items():
        dest = root / label
        check_pack(dest, CASES)
        check_page(dest)
        assert (dest / "upper.ostf").read_bytes() == phrase(midi)
        metrics[label] = {}
        for name in NAMES:
            old, raw, _ = previous(dest / (name+"-base"), 0)
            job, pcm, states = previous(dest / (name+"-revised"), 0)
            for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "tempos", "pcm"):
                assert job[key] == old[key]
            assert job["capabilities"]["timing"] == old["capabilities"]["timing"]
            assert job["capabilities"]["engineId"] != old["capabilities"]["engineId"]
            assert [e["startFrame"] for e in job["phonemes"][2:6]] == [33600, 36000, 42000, 48000]
            x, y = samples(raw), samples(pcm)
            assert x[:12000] == y[:12000] and x[43200:] == y[43200:]
            assert max(map(abs, y)) < 32767
            rows = [measure(z, 18000, midi) for z in (x, y)]
            assert all(abs(r["stable"]-midi) < .02 for r in rows)
            assert rows[1]["maxChange"] < rows[0]["maxChange"]
            assert rows[1]["total"] < rows[0]["total"]
            assert rows[1]["span"] < rows[0]["span"]+.15
            if label == "G5" or name == "compact":
                assert rows[1]["harmonics"] == rows[0]["harmonics"]
            else:
                assert rows[1]["span"] < rows[0]["span"]*.35
            for k in (3, 4, 5):
                reply = render(suffix(job, states[k], k), job["capabilities"], PROFILES[name])
                offset = states[k]["frame"]-job["pcm"]["startFrame"]
                assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
                assert reply["checkpoints"] == states[k:]
            if label == "A5":
                controls(job, states, name)
            metrics[label][name] = rows
            print(label, name, flush=True)
    edited = json.loads(phrase(81))
    edited["tracks"][0]["clips"][0]["notes"][16]["pitch"] += 1
    data = encode(edited)
    modes = sing(data, root / "partial", "extended", True, root / "A5/extended-revised",
                 rise=True, rising=True, high=True)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing(data, root / "fresh", "extended", True, rise=True, rising=True, high=True)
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
            verify(Path(folder), 732)
