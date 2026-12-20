"""Compare two confirmed casts at matched whole-mix RMS, with 500 ms silence."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_phrase_v7 import matched, read_stem

HERE = Path(__file__).resolve().parent


def preview(package, pin, output, against=None):
    if output.exists():
        raise FileExistsError(output)
    mixes = []
    with TemporaryDirectory() as tmp:
        cast = ("extended", "compact")
        second = (*against, cast) if against else (package, pin, cast[::-1])
        for i, (source, identity, singers) in enumerate(((package, pin, cast), second)):
            prefix = Path(tmp) / f"cast-{i}-"
            subprocess.run(["node", HERE / "receive_variants.mjs", source, identity, prefix, *singers,
                            "allow-approximation"], check=True)
            stems = [read_stem(Path(f"{prefix}{j}.wav")) for j in range(2)]
            mixes.append([(a+b)//2 for a, b in zip(*stems, strict=True)])
    matched(output, mixes)


if __name__ == "__main__":
    if len(sys.argv) != 4 and not (len(sys.argv) == 7 and sys.argv[4] == "--against"):
        raise SystemExit("preview_variants.py PACKAGE PIN OUTPUT.wav [--against SECOND PIN]")
    preview(Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), sys.argv[5:])
