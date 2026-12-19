"""Isolate turbulent air without changing the voiced envelope or release clock."""
from pathlib import Path
import math
import sys
from unittest.mock import patch

import continuous
from check_release_pitch import measure
from check_release_rates import compare, db, encode, revisions, rise


def verify(folder, rates, output):
    output.mkdir(parents=True, exist_ok=False)
    rows = []
    for name, voice, ms, rate in (("extended", 1, 950, 7), ("compact", 0, 1050, 5),
                                  ("extended", 0, 1900, 7)):
        args = folder, name, voice, ms, rate
        midi, old, new = revisions(*args)
        wav = f"{name}-{voice}-{ms}-{rate}.wav"
        compare(output/wav, (old, new))
        assert (output/wav).read_bytes() == (rates/wav).read_bytes()
        with patch.object(continuous, "_release_air", lambda amount, drive, seed: 0.):
            _, dry_old, dry_new = revisions(*args)
            phases = []
            pulse = continuous.glottal_pulse

            def periodic(position, air, softness):
                phases.append(position)
                return pulse(position, 0., softness)

            with patch.object(continuous, "glottal_pulse", periodic):
                _, pure_old, pure_new = revisions(*args)
        size = len(new)
        assert len(phases) == 2*size, (len(phases), size)
        hz = 440*2**((midi-69)/12)
        compare(output/("dry-"+wav), (dry_old, dry_new))
        compare(output/("air-"+wav), (dry_new, new))
        for version, wet, dry, pure, phase in (
                ("prior", old, dry_old, pure_old, phases[:size]),
                ("current", new, dry_new, pure_new, phases[size:])):
            f0 = [1200*math.log2((phase[i]-phase[i-1]) % 1*48000/hz)
                  for i in range((ms-110)*48, ms*48)]
            c = measure(pure, ms, midi)
            assert len(wet) == len(dry) == ms*48+480
            start = (ms-60)*48
            assert wet[:start] == dry[:start] and wet != dry
            a, b = measure(wet, ms, midi), measure(dry, ms, midi)
            residual = [x-y for x, y in zip(wet[start:-480], dry[start:-480])]
            relative = db(residual)-db(dry[start:-480])
            print(ms, version, a["rise"], b["rise"], c["rise"], rise(f0), relative, flush=True)
            rows.append(dict(wav=wav, version=version, normal=a, noReleaseAir=b, periodicSource=c, oscillatorRise=rise(f0),
                             residualDbRelativeToDry=relative))
    (output/"air.json").write_bytes(encode(rows))


if __name__ == "__main__":
    verify(*(Path(arg) for arg in sys.argv[1:]))
