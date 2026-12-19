"""Compare oral opening in Japanese and Spanish before and after a pitch edit."""
import base64
import json
import math
from pathlib import Path
import sys

from check_harmony_phase import harmony
from check_moon import command, encode, lead_choices, take
from check_palatal_flow import compare, rms, samples
from check_pulse_phase import pulse_positions
from check_stop_ending import suffix
from continuous import ORAL_OPENING, PROFILES, render
from negotiate import run
from reuse import previous


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    source = harmony()
    (root / "harmony.ostf").write_bytes(source)
    choices = lead_choices(source)
    (root / "lead.json").write_bytes(choices)
    for revised in (False, True):
        flags = ["--oral-opening"] if revised else []
        prior = None
        for singer in ("extended", "compact"):
            folder = root / (singer+("-new" if revised else "-old"))
            reports = run(source, folder, command("compact-wide", True)+flags,
                          routes={"voice.lead": command(singer, True)+flags}, strict=True,
                          mix=True, voice_choices={"voice.lead": choices}, reuse=prior)
            print(folder.name, [r["mode"] for r in reports], flush=True)
            prior = folder
    data = json.loads(source)
    data["tracks"][0]["clips"][0]["notes"][13]["pitch"] += 2
    edit = encode(data)
    (root / "edit.ostf").write_bytes(edit)
    for label, prior in (("edit", root / "compact-new"), ("fresh", None)):
        reports = run(edit, root / label, command("compact-wide", True)+flags,
                      routes={"voice.lead": command("compact", True)+flags}, strict=True,
                      mix=True, voice_choices={"voice.lead": lead_choices(edit)}, reuse=prior)
        modes = [r["mode"] for r in reports]
        print(label, modes, flush=True)
        assert modes == (["partial", "reused"] if prior else ["full", "full"])


def rise(signal, boundary, width):
    # Fixed 5 ms hops, from 35 ms before the vowel to 5 ms after onset.
    levels = [20*math.log10(rms(signal[a:a+width]))
              for a in range(boundary-1680, boundary+480, 240)]
    return max(y-x for x, y in zip(levels, levels[1:]))


def verify(root):
    assert (root / "harmony.ostf").read_bytes() == harmony()
    results = {}
    for singer in ("extended", "compact"):
        old, new = [root / (singer+tag) for tag in ("-old", "-new")]
        for i, profile in enumerate((singer, "compact-wide")):
            original, raw, _ = previous(old, i)
            job, pcm, states = previous(new, i)
            caps = job["capabilities"]
            assert caps["oralOpening"] and caps["timing"]["lookaheadFrames"] >= ORAL_OPENING
            assert original["capabilities"]["engineId"] != caps["engineId"]
            assert len(raw) == len(pcm) == 2*211680 and job["pcm"]["startFrame"] == 21600
            for key in ("notes", "pitchCurves", "tempos", "phonemes", "units", "pcm"):
                assert job[key] == original[key]
            assert [t["bpm"] for t in job["tempos"]] == [120, 100, 80]
            if i and singer == "compact":
                assert previous(new, i) == previous(root / "extended-new", i)
                continue
            assert pulse_positions(original, raw, profile) == pulse_positions(job, pcm, profile)
            assert raw[:768*2] == pcm[:768*2] and raw[:4800] != pcm[:4800]
            before, after = samples(raw), samples(pcm)
            assert max(map(abs, after)) < 32767
            for k in (0, 4, 6, 25, 27):
                end = job["phonemes"][k]["endFrame"]-21600
                assert abs(20*math.log10(rms(after[end:end+960])/rms(before[end:end+960]))) < .15
            for k in (25, 26):
                part = suffix(job, states[k], k)
                reply = render(part, caps, PROFILES[profile])
                assert reply["checkpoints"] == states[k:]
                assert base64.b64decode(reply["audio"]) == pcm[2*(states[k]["frame"]-21600):]
        for part in ("lead", "duet"):
            pair = [take(f, part) for f in (old, new)]
            rates = {width: [[rise(x, t, width) for t in (2400, 14400, 20400, 132000, 139200)]
                             for x in pair] for width in (240, 960)}
            short, broad = rates[240], rates[960]
            if part == "lead":
                assert short[1][1] < short[0][1]-.8 and short[1][3] < short[0][3]-.7
            else:
                assert max(broad[1]) < max(broad[0])-.2
            print(singer, part, "no", [[round(v[1], 3) for v in rates[w]] for w in rates], flush=True)
            results[singer+"-"+part] = rates
            compare(root / (singer+"-"+part+".wav"), pair)
    for i in range(2):
        assert previous(root / "edit", i) == previous(root / "fresh", i)
    assert take(root / "edit", "duet") == take(root / "fresh", "duet")
    assert take(root / "edit", "duet") != take(root / "compact-new", "duet")
    (root / "rises.json").write_bytes(encode(results))


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    prepare(destination)
    verify(destination)
