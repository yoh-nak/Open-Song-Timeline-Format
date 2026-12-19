"""Remove the two turbulent sources separately on the held /e/ phase probes."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from statistics import mean
import json
import sys
from unittest.mock import patch

import continuous
from check_final_e_phase import CASES
from check_final_e_range import pair, metrics
from check_held_release import compare, encode, held, previous, read_stem, run, samples, singer


def trial(args):
    root, output, name, ms, q = args
    pulse = continuous.glottal_pulse

    def periodic(position, air, softness):
        return pulse(position, 0., softness)

    with patch.object(continuous, "_release_air", lambda amount, drive, noise: 0.):
        gated = pair(root, name, 57, ms, phase=q/4)
        with patch.object(continuous, "glottal_pulse", periodic):
            dry = pair(root, name, 57, ms, phase=q/4)
    wet = pair(root, name, 57, ms, phase=q/4)
    for a, b in zip(wet, gated):
        assert a[:(ms-60)*48] == b[:(ms-60)*48] and a != b
    assert dry != gated
    compare(output/f"{name}-{ms}-q{q}.wav", (dry[1], gated[1], wet[1]))
    steps = [metrics(*p, ms)[0] for p in (dry, gated, wet)]
    return dict(profile=name, ms=ms, phase=q/4, periodic=steps[0], gated=steps[1], both=steps[2])


def edit_check(root, output):
    data = json.loads(held(7))
    data["tracks"][0]["clips"][0]["notes"][-1]["pitch"] = 56
    score = encode(data)
    cmd = singer("extended")+["--held-release"]
    off, partial, fresh = [output/key for key in ("off", "partial", "fresh")]
    run(score, off, cmd, strict=True, mix=True)
    cmd.append("--clear-final-e")
    reports = run(score, partial, cmd, strict=True, mix=True, reuse=root/"extended")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    run(score, fresh, cmd, strict=True, mix=True)
    for voice in (0, 1):
        assert previous(partial, voice) == previous(fresh, voice)
    assert (partial/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()
    assert previous(off, 1)[1] != previous(fresh, 1)[1]
    assert previous(root/"extended", 1)[1] == previous(fresh, 1)[1]
    assert previous(fresh, 0)[0]["notes"][-1]["midi"] == 56
    compare(output/"lead.wav", [samples(previous(p, 0)[1]) for p in (off, fresh)])
    compare(output/"duet.wav", [read_stem(p/"mix.wav") for p in (off, fresh)])


def verify(root, output):
    output.mkdir(parents=True, exist_ok=False)
    with ProcessPoolExecutor(max_workers=3) as pool:
        rows = []
        for row in pool.map(trial, [(root, output, name, ms, q)
                                    for name, ms in CASES for q in range(4)]):
            rows.append(row)
            print(row["ms"], row["phase"], [[round(v, 2) for v in row[key]]
                                             for key in ("periodic", "gated", "both")], flush=True)
    for key in ("periodic", "gated", "both"):
        print(key, [mean(map(abs, col)) for col in zip(*(r[key] for r in rows))])
    (output/"sources.json").write_bytes(encode(rows))
    edit_check(root, output)


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
