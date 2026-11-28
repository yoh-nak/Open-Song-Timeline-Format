"""Write differential path-key cases from the pinned repertoire and Python NFC."""

import hashlib
import runpy
import sys
import unicodedata as u
from pathlib import Path


def normalization_cases(source: Path):
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if digest != "fb9ac8cc154a80cad6caac9897af55a4e75176af6f4e2bb6edc2bf8b1d57f326":
        raise ValueError("Unicode 15.0.0 normalization test digest does not match")
    with source.open(encoding="utf-8") as stream:
        if stream.readline().strip() != "# NormalizationTest-15.0.0.txt":
            raise ValueError("Expected the Unicode 15.0.0 normalization test")
        for line in stream:
            row = line.split("#", 1)[0].strip()
            if not row or row.startswith("@"):
                continue
            columns = row.rstrip(";").split(";")
            if len(columns) != 5:
                raise ValueError("Expected five normalization columns")
            c1, c2, c3, c4, c5 = ("".join(chr(int(point, 16)) for point in value.split())
                                  for value in columns)
            yield from zip((c1, c2, c3, c4, c5), (c2, c2, c2, c4, c4))


def main(output: str, official: str | None = None) -> None:
    if u.unidata_version not in {"15.0.0", "15.1.0"}:
        raise SystemExit("Use CPython with Unicode 15.0 or 15.1 normalization data.")
    pinned = runpy.run_path("sdk/python/src/ostf_sdk/_unicode15_data.py")
    folds = {chr(int(point, 16)): "".join(chr(int(value, 16)) for value in values.split(","))
             for point, values in (row.split(":") for row in pinned["FOLDS"].split())}
    points = [point for row in pinned["REPERTOIRE"].split()
              for start, end in [tuple(int(value, 16) for value in row.split(":"))]
              for point in range(start, end + 1)]
    with Path(output).open("w", encoding="ascii", newline="\n") as stream:
        def write(value: str, normalized: str) -> None:
            expected = "-"
            if normalized == value:
                folded = "".join(folds.get(char, char) for char in u.normalize("NFD", value))
                expected = u.normalize("NFC", folded).encode().hex()
            stream.write(f"{value.encode().hex()} {expected}\n")

        if official:
            count = 0
            for value, normalized in normalization_cases(Path(official)):
                if u.normalize("NFC", value) != normalized:
                    raise ValueError(f"Python NFC disagrees with official case {count + 1}")
                write(value, normalized)
                count += 1
            if count != 95370:
                raise ValueError(f"Expected 95,370 test columns, found {count}")
            return

        for point in points:
            char = chr(point)
            write(char, u.normalize("NFC", char))
            decomposed = u.normalize("NFD", char)
            if decomposed != char:
                write(decomposed, u.normalize("NFC", decomposed))
        for point in points:
            char = chr(point)
            if u.combining(char):
                for value in ("A" + char + "\u030a", "a\u0300" + char + "\U00011f41",
                              "\u1100" + char + "\u1161"):
                    write(value, u.normalize("NFC", value))


if __name__ == "__main__":
    main(*sys.argv[1:])
