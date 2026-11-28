"""Write differential path-key cases from the pinned repertoire and Python NFC."""

import runpy
import sys
import unicodedata as u
from pathlib import Path


def main(output: str) -> None:
    if u.unidata_version not in {"15.0.0", "15.1.0"}:
        raise SystemExit("Use CPython with Unicode 15.0 or 15.1 normalization data.")
    pinned = runpy.run_path("sdk/python/src/ostf_sdk/_unicode15_data.py")
    folds = {chr(int(point, 16)): "".join(chr(int(value, 16)) for value in values.split(","))
             for point, values in (row.split(":") for row in pinned["FOLDS"].split())}
    points = [point for row in pinned["REPERTOIRE"].split()
              for start, end in [tuple(int(value, 16) for value in row.split(":"))]
              for point in range(start, end + 1)]
    with Path(output).open("w", encoding="ascii", newline="\n") as stream:
        def write(value: str) -> None:
            expected = "-"
            if u.normalize("NFC", value) == value:
                folded = "".join(folds.get(char, char) for char in u.normalize("NFD", value))
                expected = u.normalize("NFC", folded).encode().hex()
            stream.write(f"{value.encode().hex()} {expected}\n")

        for point in points:
            char = chr(point)
            write(char)
            decomposed = u.normalize("NFD", char)
            if decomposed != char:
                write(decomposed)
        for point in points:
            char = chr(point)
            if u.combining(char):
                for value in ("A" + char + "\u030a", "a\u0300" + char + "\U00011f41",
                              "\u1100" + char + "\u1161"):
                    write(value)


if __name__ == "__main__":
    main(sys.argv[1])
