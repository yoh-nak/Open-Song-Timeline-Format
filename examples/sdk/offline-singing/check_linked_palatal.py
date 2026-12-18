"""Check the second palatal onset in two voices without moving the vowel."""
import base64
import cmath
from copy import deepcopy
import math
from pathlib import Path
import sys
import tempfile

from check_blue_sky import matched_mix
from check_long_breath import db
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import connected_singer, encode, lead_choices, sing, supported_lead, wind, wind_sustains


def band(x, at):
    # Hann-windowed 5 ms segment. Bins 10 through 40 cover 2–8 kHz.
    w = [v*(.5-.5*math.cos(math.tau*i/240)) for i, v in enumerate(x[at:at+240])]
    def power(k):
        return abs(sum(v*cmath.exp(-1j*math.tau*k*i/240) for i, v in enumerate(w)))**2
    return 10*math.log10(sum(power(k) for k in range(10, 41)))


def contrast(x, at):
    body = sum(band(x, at+i*240) for i in range(3, 8))/5
    return band(x, at)-body


def probes(job, profile):
    part = deepcopy(job)
    part["phonemes"] = part["phonemes"][:5]
    part["pcm"]["frameCount"] = part["phonemes"][-1]["endFrame"]-part["pcm"]["startFrame"]
    at = part["phonemes"][3]["startFrame"]-part["pcm"]["startFrame"]

    def audio(enabled):
        caps = dict(job["capabilities"], linkedPalatal=enabled)
        return samples(base64.b64decode(render(part, caps, PROFILES[profile])["audio"]))

    rows = []
    for seed in range(4):
        part["voice"]["id"] = f"probe.{seed}"
        x, y = audio(False), audio(True)
        assert x[:at] == y[:at] and x[at+720:] == y[at+720:]
        pair = [contrast(z, at) for z in (x, y)]
        print(profile, seed, pair, flush=True)
        assert pair[0]+6 < pair[1] < 2
        rows.append(pair)
    # The jet must not read the next vowel at the start of the consonant.
    connected = audio(True)
    phone = part["phonemes"][4]
    original = phone["symbol"]
    phone["symbol"] = "i"
    assert audio(True)[at:at+720] == connected[at:at+720]
    phone["symbol"] = original
    # A gap resets the tract. A short connected consonant keeps its original rise.
    part["phonemes"][2]["endFrame"] -= 480
    assert audio(False) == audio(True)
    part["phonemes"][2]["endFrame"] += 480
    part["phonemes"][3]["endFrame"] -= 1200
    part["phonemes"][4]["startFrame"] -= 1200
    assert audio(False) == audio(True)
    return rows


def verify(root):
    source = wind()
    (root / "wind.ostf").write_bytes(source)
    flags = wind_sustains(source)
    lead = supported_lead("extended")+["--nasal-slide"]+flags["voice.lead"]
    lower = connected_singer("compact-wide")+flags["voice.lower"]+["--low-carry"]
    for cmd in (lead, lower):
        cmd.remove("--linked-palatal")
    run(source, root / "before", lower, routes={"voice.lead": lead},
        voice_choices={"voice.lead": lead_choices(source)}, strict=True, mix=True)
    modes = sing(source, root / "after", "extended", root / "before", sustain=True)
    assert [m["mode"] for m in modes] == ["full", "full"]
    matched_mix(root)
    metrics = {}
    for i, name in enumerate(("extended", "compact-wide")):
        old, raw, baseline = previous(root / "before", i)
        job, pcm, states = previous(root / "after", i)
        for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "tempos", "pcm"):
            assert old[key] == job[key]
        assert states == baseline
        x, y = samples(raw), samples(pcm)
        compare(root / (name+"-ab.wav"), [x, y])
        event = job["phonemes"][3]
        assert event["symbol"] == "ç" and event["startFrame"] == 33600
        at = event["startFrame"]-job["pcm"]["startFrame"]
        assert x[:at] == y[:at] and x[at+720:] == y[at+720:]
        levels = [db(z, at, 240) for z in (x, y)]
        bands = [contrast(z, at) for z in (x, y)]
        print(name, levels, bands, flush=True)
        assert levels[0]+3 < levels[1] < db(y, at+720, 1200)
        assert bands[0]+10 < bands[1] < 0
        result = render(suffix(job, states[3], 3), job["capabilities"], PROFILES[name])
        assert base64.b64decode(result["audio"]) == pcm[2*at:]
        assert result["checkpoints"] == states[3:]
        metrics[name] = dict(dbfs=levels, bandDeltaDb=bands, probes=probes(job, name))
    sing(source, root / "compact", "compact", root / "after", sustain=True)
    limited = previous(root / "compact", 0)[0]
    assert limited["phonemes"][4]["symbol"] == "u"
    metrics["compact"] = dict(probes=probes(limited, "compact"))
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
