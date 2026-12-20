"""Compare gain and harmonic balance on the same /nɯ/ pitch turn in five registers."""
import cmath
import json
import math
from pathlib import Path
import secrets
import subprocess
import sys

from check_back_crossing import db
from check_vowel_crest import (NAME, blind, check_pack, check_page, check_timing, command,
                               encode, estimate, excerpt, moved, page, previous, read, run,
                               samples, trace)


REGISTERS = (64, 65, 60, 62, 68)


def shifted(midi):
    data = json.loads(moved(18))
    notes = data["tracks"][1]["clips"][0]["notes"]
    notes[10]["pitch"], notes[11]["pitch"] = midi-4, midi
    return encode(data)


def engine(mode):
    return command(mode != "off")+(["--turn-balance"] if mode == "revised" else [])


def render(root):
    root.mkdir(parents=True)
    for mode in ("off", "base", "revised"):
        prior = None
        for midi in REGISTERS:
            data = shifted(midi)
            if mode == "off":
                (root/f"{midi}.ostf").write_bytes(data)
            folder = root/f"{midi}-{mode}"
            reports = run(data, folder, engine(mode), strict=True, mix=True, reuse=prior)
            print(folder.name, [r["mode"] for r in reports], flush=True)
            prior = folder
    run(shifted(65), root/"fresh65", engine("revised"), strict=True, mix=True)


def harmonic_db(signal, phase, center):
    """H2–H6 power relative to H1, 16 ms Hann window following glottal phase."""
    window = [(signal[k]*(1+math.cos(math.pi*(k-center)/384)), phase[k])
              for k in range(center-384, center+384)]
    powers = [abs(sum(x*cmath.exp(-1j*math.tau*h*t) for x,t in window))**2
              for h in range(1, 7)]
    return 10*math.log10(sum(powers[1:])/powers[0])


def measure(pcm, phase):
    x = samples(pcm)[158344-25920:171911-25920]
    assert len(x) == 13567 and max(map(abs, x)) < 32767
    out = estimate(x[607-216:607+216], window_ms=9)
    hz = (phase[607]-phase[606]) % 1 * 48000
    return dict(earlyDb=db(x[480:2400]), lateDb=db(x[2400:4800]),
                harmonicDb=[harmonic_db(x, phase, k) for k in (960, 1920, 3360)],
                crestCents=1200*math.log2(out["hz"]/hz) if "hz" in out else None)


def verify(root):
    guard = subprocess.run(command(False)+["--turn-balance"], input=b"", capture_output=True)
    assert guard.returncode != 0 and b"--turn-balance requires --vowel-turn" in guard.stderr
    # A half-amplitude second harmonic has one quarter of the fundamental power.
    phase = [k/120 for k in range(768)]
    control = [math.sin(math.tau*t)+.5*math.cos(2*math.tau*t) for t in phase]
    assert abs(harmonic_db(control, phase, 384)-10*math.log10(.25)) < .02
    results = []
    for midi in REGISTERS:
        assert (root/f"{midi}.ostf").read_bytes() == shifted(midi)
        folders = [root/f"{midi}-{m}" for m in ("off", "base", "revised")]
        lead = previous(folders[0], 0)[1:]
        versions = []
        for folder in folders:
            assert previous(folder, 0)[1:] == lead
            job, pcm, states = previous(folder, 1)
            if midi != REGISTERS[0]:
                modes = [json.loads((folder/f"{v}.report.json").read_bytes())["mode"] for v in (0, 1)]
                assert modes == ["reused", "partial"]
            check_timing(job)
            assert job["notes"][11]["midi"] == midi
            assert states[23]["frame"] == 158344
            phase = trace(job, states, 23, NAME, pcm)
            if versions:
                ref, raw, positions = versions[0]
                assert {k for k in ref if ref[k] != job[k]} == {"capabilities", "requestId"}
                assert positions == phase
                assert pcm[:2*(158344-25920)] == raw[:2*(158344-25920)]
                assert pcm[2*(171911-25920):] == raw[2*(171911-25920):]
            versions.append((job, pcm, phase))
        assert "-turnbalance2-" in job["capabilities"]["engineId"]
        if midi == 68:
            assert versions[0][1] == versions[1][1] == versions[2][1]
            continue
        off, base, revised = [measure(raw, positions) for _,raw,positions in versions]
        print(midi, off, base, revised, flush=True)
        assert abs(revised["earlyDb"]-off["earlyDb"]) < abs(base["earlyDb"]-off["earlyDb"])
        for old, new, reference in zip(base["harmonicDb"], revised["harmonicDb"], off["harmonicDb"]):
            assert abs(new-reference) < abs(old-reference)
        results.append(dict(midi=midi, off=off, base=base, revised=revised))
        if midi == 65:
            from check_nasal_interval import same
            same(folders[2], root/"fresh65")
            edges = (158344, 158951, 159095, 164231, 171911)
            chunks = [excerpt(folders[2], 1, a, b, engine("revised"))[0]
                      for a,b in zip(edges, edges[1:])]
            assert b"".join(chunks) == pcm[2*(158344-25920):2*(171911-25920)]
    (root/"balance.json").write_bytes(encode(results))
    cases = [(str(m), part) for m in REGISTERS if m != 68 for part in ("lower", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=read)
    page(root, cases, frames=30791)
    check_pack(root, cases, reader=read, frames=30791)
    check_page(root, cases, frames=30791)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    verify(root)
