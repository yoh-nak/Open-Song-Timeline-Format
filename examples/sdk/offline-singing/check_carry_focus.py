"""Compare selective harmonic support in two high sustained vowels."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import tempfile

from blind_phrase import command, encode, song, take
from check_nasal_n import amplitude
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_upper_carry import harmonics, span
from check_wind_sustain import track
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import lead_choices

MODES = ("gain", "detail", "focus")


def high_song():
    score = json.loads(song())
    notes = score["tracks"][0]["clips"][0]["notes"]
    notes[2]["pitch"], notes[3]["pitch"] = 69, 76
    return encode(score)


def sing(data, folder, profile, mode, prior=None, *, falling=False):
    lead = command(profile, "lead", True)+["--upper-carry", "--deep-carry"]
    if mode in ("detail", "focus"):
        lead += ["--carry-resonance", "--carry-detail", "--carry-balance"]
    if mode == "focus":
        lead.append("--carry-focus")
    if falling:
        lead.append("--falling-carry")
    return run(data, folder, command("compact-wide", "lower", True),
               routes={"voice.lead": lead}, voice_choices={"voice.lead": lead_choices(data)},
               strict=True, mix=True, reuse=prior)


def prepare(root):
    data = high_song()
    (root / "rise.ostf").write_bytes(data)
    prior = None
    for name in ("extended", "compact", "compact-wide"):
        folders = [root / (name+"-"+mode) for mode in MODES]
        for mode, dest in zip(MODES, folders):
            reports = sing(data, dest, name, mode, prior)
            if prior:
                assert [r["mode"] for r in reports] == ["full", "reused"]
                assert previous(dest, 1) == previous(prior, 1)
            prior = dest
        for part in ("duet", "lead"):
            compare(root / f"{name}-{part}-abc.wav", [take(p, part) for p in folders])


def second(x, edge, hz):
    segment = x[edge+480:edge+2400]
    return 20*math.log10(amplitude(segment, 2*hz)/amplitude(segment, hz))


def sweep(job, name):
    # Truncate after the next stop. Vary only the arrival note in the renderer.
    part = deepcopy(job)
    part["phonemes"] = part["phonemes"][:6]
    part["pcm"]["frameCount"] = 24000
    rows = []
    for midi in range(71, 81):
        part["notes"][3]["midi"] = midi
        pair = []
        for enabled in (False, True):
            caps = dict(job["capabilities"], carryFocus=enabled)
            reply = render(part, caps, PROFILES[name])
            pair.append(samples(base64.b64decode(reply["audio"])))
        hz = 440*2**((midi-69)/12)
        ratios = [second(z, 18000, hz) for z in pair]
        ranges = [span(z, 18000, 69, midi) for z in pair]
        assert ranges[1] <= ranges[0]
        if name == "compact" or midi >= 79:
            assert pair[0] == pair[1]
        if ratios[0] > 0:
            assert ratios[1] < 0 and ranges[1] < ranges[0]
        rows.append(dict(midi=midi, secondDb=ratios, rangeDb=ranges, changed=pair[0] != pair[1]))
    return rows


def verify(root):
    metrics = {}
    hz = 440*2**(7/12)
    for name in ("extended", "compact", "compact-wide"):
        runs = [previous(root / (name+"-"+mode), 0) for mode in MODES]
        job, pcm, states = runs[-1]
        for other, _, _ in runs[:-1]:
            for field in ("sourceSha256", "units", "notes", "phonemes", "tempos", "pitchCurves", "pcm"):
                assert job[field] == other[field]
            assert job["capabilities"]["timing"] == other["capabilities"]["timing"]
        assert runs[1][0]["capabilities"]["engineId"] != job["capabilities"]["engineId"]
        assert job["phonemes"][4]["symbol"] == ("u" if name == "compact" else "ɯ")
        edge = 42000-job["pcm"]["startFrame"]
        trio = [samples(raw) for _, raw, _ in runs]
        ranges = [span(x, edge, 69, 76) for x in trio]
        ratios = [second(x, edge, hz) for x in trio]
        upper = [harmonics(x, edge, hz) for x in trio]
        end = [track(x, edge, 69, 76)[-1] for x in trio]
        print(name, ranges, ratios, end, flush=True)
        assert max(abs(v-76) for v in end) < .01
        assert max(map(abs, trio[2])) < 32767
        assert ranges[2] < 2 and ratios[2] < 0
        if name == "compact":
            assert runs[1][1:] == runs[2][1:]
        else:
            assert ratios[1] > 0 and ranges[2] < ranges[1]
        # The envelope follower can retain the new energy until the rest.
        assert trio[1][:edge-2304] == trio[2][:edge-2304]
        assert trio[1][71520-24000:] == trio[2][71520-24000:]
        result = render(suffix(job, states[4], 4), job["capabilities"], PROFILES[name])
        assert base64.b64decode(result["audio"]) == pcm[2*edge:]
        assert result["checkpoints"] == states[4:]
        metrics[name] = dict(rangeDb=ranges, secondDb=ratios, upperDb=upper,
                             endMidi=end, sweep=sweep(job, name))
    edited = json.loads(high_song())
    edited["tracks"][0]["clips"][0]["notes"][16]["pitch"] += 1
    data = encode(edited)
    modes = sing(data, root / "partial", "extended", "focus", root / "extended-focus")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing(data, root / "fresh", "extended", "focus")
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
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
