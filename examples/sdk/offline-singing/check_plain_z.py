"""Short /z/ without bends, then add a written pitch curve."""
from pathlib import Path
import sys

from check_early_z import probe
from check_z_curve import encode, generate, previous, verify


def sweep(root, tag, name):
    old, new = [previous(root/(label+tag), 0) for label in ("old", "new")]
    assert probe(old, name, 48, True) == probe(new, name, 48, True)
    rows = []
    for frames in (1, 600, 959, 960, 961, 1152, 1680, 2495, 2496, 2497):
        a, before = probe(old, name, frames, target=6200)
        b, after = probe(new, name, frames, target=6200)
        if frames >= 2496:
            assert a == b
        if frames <= 960:
            assert abs(before-700) < .001
        assert after <= 1.5*700/max(frames, 1152)
        rows.append(dict(frames=frames, oldMaxStepCents=before, newMaxStepCents=after))
    return rows


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, z_ticks=16, anticipate=True, plain=True)
    verify(root, z_ticks=16, anticipate=True, plain=True)
    rows = {name: sweep(root, tag, name) for tag, name in (("", "compact"), ("-swap", "extended"))}
    (root/"plain.json").write_bytes(encode(rows))
