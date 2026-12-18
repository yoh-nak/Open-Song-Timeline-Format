"""Measure pitch on m and n in さめたなら around a tempo change."""
from pathlib import Path
import sys
import tempfile

from check_short_tap import stream
from check_tap_curve import BENT, bent, verify


def check(root):
    source = stream("さめたなら", "サメタナラ", ("sa", "me", "ta", "na", "ɾa"),
                    (56, 108, 48, 56, 48, 0))
    verify(root, bent(source, 56), BENT, BENT + ["--nasal-curve"], nasal=True)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
