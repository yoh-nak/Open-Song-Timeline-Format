"""Check the voiced release into /ɯ/ or its authored /u/ alternative."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import struct
import sys

from check_long_breath import db
from check_mixed_entries import frequency
from check_moon import command, lead_choices, moon, take
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from continuous import PROFILES, _settle_entry, render
from negotiate import run
from reuse import previous
from wind_song import encode


def save(root, label, name, revised, prior=None, pitch=64):
    data = json.loads(moon())
    data["tracks"][0]["clips"][0]["notes"][11]["pitch"] = pitch
    data = encode(data)
    flags = ["--b-opening"] if revised else []
    reports = run(data, root / label, command("compact-wide", True)+flags,
                  routes={"voice.lead": command(name, True)+flags},
                  voice_choices={"voice.lead": lead_choices(data)}, strict=True, mix=True,
                  reuse=root / prior if prior else None)
    modes = [r["mode"] for r in reports]
    print(label, modes, flush=True)
    return modes


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    (root / "moon.ostf").write_bytes(moon())
    (root / "lead.json").write_bytes(lead_choices(moon()))
    for mode in ("base", "revised"):
        for name in ("extended", "compact"):
            prior = "extended-"+mode if name == "compact" else None
            modes = save(root, name+"-"+mode, name, mode == "revised", prior)
            assert modes == ["full", "reused" if prior else "full"]
    for label, prior in (("edit", "compact-revised"), ("fresh", None)):
        modes = save(root, label, "compact", True, prior, 65)
        assert modes == (["partial", "reused"] if prior else ["full"]*2)


def controls():
    for ms, body, changed in ((80, 3000, False), (95, 3000, True),
                              (120, 0, False), (120, 8000, False), (120, 7600, False)):
        audio = bytearray(struct.pack("<480h", *([8000]*480)) +
                          struct.pack("<h", body)*(48*ms-480))
        original = bytes(audio)
        _settle_entry(audio, 0, ms*48, after_b=True)
        assert (original != audio) == changed
        assert original[:2] == audio[:2] and original[2110:] == audio[2110:]


def probe(job, states, profile, guard):
    part = deepcopy(suffix(job, states[21], 21))
    part["phonemes"] = part["phonemes"][:2]
    b, vowel = part["phonemes"]
    part["pcm"]["frameCount"] = vowel["endFrame"]-b["startFrame"]
    if guard == "curve":
        part["pitchCurves"] = [dict(id="fixed", targetNoteId=b["resolvedNoteId"],
                                     interpolation="step", points=[dict(frame=b["startFrame"], value=8)])]
    elif guard == "unit":
        assert b["unit_id"] != job["phonemes"][0]["unit_id"]
        b["unit_id"] = job["phonemes"][0]["unit_id"]
    elif guard == "gap":
        b["endFrame"] -= 48
    return render(part, job["capabilities"], profile)["audio"]


def short_stops(old, prior, job, states, profile):
    # Shorten the closure in a direct renderer probe, retaining the vowel clock.
    rows = {}
    for ms in (12, 24, 40, 60):
        pair = []
        for source, points in ((old, prior), (job, states)):
            part = deepcopy(suffix(source, points[20], 20))
            part["phonemes"] = part["phonemes"][:3]
            left, stop, vowel = part["phonemes"]
            left["endFrame"] = stop["startFrame"] = vowel["startFrame"]-48*ms
            origin = part["pcm"]["startFrame"]
            part["pcm"]["frameCount"] = vowel["endFrame"]-origin
            reply = render(part, source["capabilities"], profile)
            pair.append(samples(base64.b64decode(reply["audio"])))
        at = vowel["startFrame"]-origin
        a, b = pair
        assert a[:at+1] == b[:at+1] and a[at+1055:] == b[at+1055:]
        before, after = [db(z, at, 480)-db(z, at+1152, 1728) for z in pair]
        assert (a == b if before <= .6 else 0 < after <= before)
        rows[ms] = [before, after]
    return rows


def verify(root):
    controls()
    assert moon() == (root / "moon.ostf").read_bytes()
    assert take(root / "edit", "duet") == take(root / "fresh", "duet")
    for i in (0, 1):
        assert previous(root / "edit", i) == previous(root / "fresh", i)
    results = {}
    for name, i in (("extended", 0), ("compact", 0), ("compact-wide", 1)):
        prefix = "extended" if i else name
        old, raw, prior = previous(root / (prefix+"-base"), i)
        job, pcm, states = previous(root / (prefix+"-revised"), i)
        for key in ("sourceSha256", "notes", "units", "phonemes", "pcm", "pitchCurves", "tempos"):
            assert old[key] == job[key]
        caps = job["capabilities"]
        assert caps["timing"]["lookaheadFrames"]-old["capabilities"]["timing"]["lookaheadFrames"] == 2880
        assert len(base64.b64decode(states[22]["state"])) == len(base64.b64decode(prior[22]["state"]))+1
        assert job["phonemes"][22]["symbol"] == ("u" if name == "compact" else "ɯ")
        assert states[21]["frame"] == 121920 and states[22]["frame"] == 124800
        edge = 124800-job["pcm"]["startFrame"]
        x, y = samples(raw), samples(pcm)
        assert x[:edge+1] == y[:edge+1] and x[edge+1055:] == y[edge+1055:]
        levels = [db(z, edge, 480)-db(z, edge+1152, 1728) for z in (x, y)]
        assert .5 < levels[1] < min(1., levels[0])
        target = 440*2**((job["notes"][11]["midi"]-69)/12)
        hz = frequency(y, edge+1440, target)
        assert abs(hz-target) < 1
        for k in (21, 22):
            req = suffix(job, states[k], k)
            reply = render(req, caps, PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*(states[k]["frame"]-21600):]
            assert reply["checkpoints"] == states[k:]
        for guard in ("none", "curve", "unit", "gap"):
            a = probe(old, prior, PROFILES[name], guard)
            b = probe(job, states, PROFILES[name], guard)
            assert (a != b) == (guard == "none")
        sweep = short_stops(old, prior, job, states, PROFILES[name])
        results[name] = dict(contrast=levels, hz=hz, sweep=sweep)
        print(name, results[name], flush=True)
        if not i:
            compare(root / (name+".wav"), [z[edge-14400:edge+24000] for z in (x, y)])
    compare(root / "duet.wav", [take(root / ("compact-"+m), "duet") for m in ("base", "revised")])
    (root / "results.json").write_bytes(encode(results))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    prepare(root)
    verify(root)
