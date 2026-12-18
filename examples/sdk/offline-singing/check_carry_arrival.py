"""Three-note vowel turn ending on a time-varying pitch curve."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import tempfile

from blind_phrase import command, encode, song, take
from check_falling_carry import NAMES
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_wind_sustain import track
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import lead_choices


def turn():
    score = json.loads(song())
    lyrics = score["lyrics"]
    phrase = lyrics["phrases"][0]
    score["song"]["title"] = phrase["text"] = phrase["text"].replace("ひゅうと", "ひゅうー")
    units = lyrics["units"]
    units[4].update(text="ー", pronunciation="ウ", phonetics=deepcopy(units[3]["phonetics"]))
    for part in score["tracks"]:
        clip = part["clips"][0]
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        events[4]["duration"] += events[5]["duration"]
        events[6].update(id=events[5]["id"], symbol=events[4]["symbol"])
        del events[5]
    for note, pitch in zip(score["tracks"][0]["clips"][0]["notes"][2:5], (69, 76, 65)):
        note["pitch"] = pitch
    return encode(score)


def sing(data, folder, name, enabled, prior=None, *, rise=False, rising=False, high=False):
    lead = command(name, "lead", True) + [
        "--upper-carry", "--deep-carry", "--carry-resonance", "--carry-detail",
        "--carry-balance", "--carry-focus", "--falling-carry",
        "--carry-vowel", "lead.n3.p0", "lead.n4.p0"]
    if enabled:
        lead.append("--carry-arrival")
    if rise:
        lead.append("--palatal-rise")
    if rising:
        lead.append("--rising-carry")
    if high:
        lead.append("--high-vowel-level")
    return run(data, folder, command("compact-wide", "lower", True),
               routes={"voice.lead": lead}, voice_choices={"voice.lead": lead_choices(data)},
               strict=True, mix=True, reuse=prior)


def prepare(root):
    data = turn()
    (root / "turn.ostf").write_bytes(data)
    prior = None
    for name in NAMES:
        dirs = [root / (name+"-"+mode) for mode in ("before", "after")]
        for dest, enabled in zip(dirs, (False, True)):
            reports = sing(data, dest, name, enabled, prior)
            if prior:
                assert [r["mode"] for r in reports] == ["full", "reused"]
                assert previous(dest, 1) == previous(prior, 1)
            prior = dest
        for part in ("lead", "duet"):
            compare(root / f"{name}-{part}-ab.wav", [take(d, part) for d in dirs])
        print(name, flush=True)


def measure(x):
    edge = 24000
    def db(ms):
        at = edge+ms*48-288
        energy = sum(v*v*(1-math.cos(math.tau*k/576)) for k, v in enumerate(x[at:at+576]))
        return 10*math.log10(energy/576/32768**2)
    levels = [db(t) for t in range(-90, 31, 5)]
    pitches = track(x, edge-1440, 65, 76)+track(x, edge, 65, 76)[-3:]
    return dict(span=max(levels)-min(levels), pitches=pitches,
                step=max(abs(a-b) for a, b in zip(pitches, pitches[1:])),
                bend=track(x, edge+14400, 65, 66))


def probes(job, name):
    probe = deepcopy(job)
    probe["phonemes"] = probe["phonemes"][:6]
    probe["pcm"]["frameCount"] = 43200
    caps = job["capabilities"]

    def audio(part, enabled):
        reply = render(part, dict(caps, carryArrival=enabled), PROFILES[name])
        return samples(base64.b64decode(reply["audio"]))

    rows = []
    for value in (-45, 50):
        part = deepcopy(probe)
        part["pitchCurves"][0]["points"][0]["value"] = value
        x = audio(part, True)
        # Check the last 10 ms of the approach as well as the incoming curve.
        pitches = track(x, 24000, 64, 76)
        assert abs(pitches[5]-(65+value/100+(11-value/100)*(.16**2*(3-2*.16)))) < .4
        assert abs(pitches[8]-(65+(value+(20-value)*.08)/100)) < .05
        rows.append(dict(cents=value, pitches=pitches))
    for guard in ("left", "late", "step", "unmarked", "gap", "namespace", "different"):
        part = deepcopy(probe)
        a, b = part["phonemes"][4:6]
        curve = part["pitchCurves"][0]
        if guard == "left":
            # Isolate the outgoing pair. Otherwise this curve also enables
            # the preceding marked rise into the middle note.
            part["phonemes"][3]["id"] += ".other"
            part["pitchCurves"].append(dict(curve, targetNoteId=a["resolvedNoteId"],
                                             points=[dict(frame=42000, value=25)]))
        elif guard == "late":
            curve["points"][0]["frame"] += 48
        elif guard == "step":
            curve["interpolation"] = "step"
        elif guard == "unmarked":
            b["id"] += ".other"
        elif guard == "gap":
            a["endFrame"] -= 48
        elif guard == "namespace":
            b["namespace"] = "private"
        else:
            b["symbol"] = "a"
        assert audio(part, False) == audio(part, True), guard
    return rows


def verify(root):
    metrics = {}
    for name in NAMES:
        old, raw, _ = previous(root / (name+"-before"), 0)
        job, pcm, states = previous(root / (name+"-after"), 0)
        for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "tempos", "pcm"):
            assert job[key] == old[key]
        assert old["capabilities"]["timing"] == job["capabilities"]["timing"]
        assert [p["frame"] for p in job["pitchCurves"][0]["points"]] == [48000, 60000, 63600, 67200]
        assert [e["startFrame"] for e in job["phonemes"][2:6]] == [33600, 36000, 42000, 48000]
        x, y = samples(raw), samples(pcm)
        assert x[:18000] == y[:18000] and max(map(abs, y)) < 32767
        rows = [measure(z) for z in (x, y)]
        assert rows[1]["span"] < 2 < rows[0]["span"]
        assert rows[1]["step"] < 3.5 < rows[0]["step"]
        assert all(abs(p-76) < .05 for p in rows[1]["pitches"][:3])
        assert all(abs(p-65.25) < .03 for p in rows[1]["bend"][-3:])
        for k in (4, 5):
            reply = render(suffix(job, states[k], k), job["capabilities"], PROFILES[name])
            offset = states[k]["frame"]-job["pcm"]["startFrame"]
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k:]
        metrics[name] = dict(join=rows, offsets=probes(job, name))
        print(name, flush=True)
    edited = json.loads(turn())
    clip = edited["tracks"][0]["clips"][0]
    clip["vocalPerformances"][0]["pitchCurves"][0]["points"][0]["value"] = 50
    data = encode(edited)
    modes = sing(data, root / "changed", "extended", True, root / "extended-after")
    print([r["mode"] for r in modes], flush=True)
    sing(data, root / "fresh", "extended", True)
    assert previous(root / "changed", 0) == previous(root / "fresh", 0)
    assert (root / "changed/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    assert [r["mode"] for r in modes] == ["full", "reused"]
    later = json.loads(turn())
    later["tracks"][0]["clips"][0]["notes"][16]["pitch"] += 1
    data = encode(later)
    modes = sing(data, root / "partial", "extended", True, root / "extended-after")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing(data, root / "whole", "extended", True)
    assert previous(root / "partial", 0) == previous(root / "whole", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "whole/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        prepare(folder)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            prepare(Path(folder))
            verify(Path(folder))
