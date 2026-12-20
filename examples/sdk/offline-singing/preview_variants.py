"""Compare two confirmed casts at matched whole-mix RMS, with 500 ms silence."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_phrase_v7 import matched, read_stem

HERE = Path(__file__).resolve().parent


def preview(package, pin, output):
    if output.exists():
        raise FileExistsError(output)
    mixes = []
    with TemporaryDirectory() as tmp:
        for i, cast in enumerate((("extended", "compact"), ("compact", "extended"))):
            prefix = Path(tmp) / f"cast-{i}-"
            subprocess.run(["node", HERE / "receive_variants.mjs", package, pin, prefix, *cast,
                            "allow-approximation"], check=True)
            stems = [read_stem(Path(f"{prefix}{j}.wav")) for j in range(2)]
            mixes.append([(a+b)//2 for a, b in zip(*stems, strict=True)])
    matched(output, mixes)


if __name__ == "__main__":
    preview(Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]))
