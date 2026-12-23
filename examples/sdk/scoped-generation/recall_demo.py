# SPDX-License-Identifier: MIT
"""Retry bass, then melody, then audition the earlier combination without regenerating it."""
from pathlib import Path
from tempfile import TemporaryDirectory

from retry_part import call, new_part, save
from test_staged import USE


def retry(path, name, role, seed):
    saved = call(path, "open", USE)
    item = new_part(path, saved, name, role, seed)
    staged = call(path, "stage-part", USE, saved["version"], name, role, data=item)
    return staged, call(path, "compare", USE, "original", "variation")


def rounds(path):
    save(path)
    bass, first = retry(path, "ab", "bass", 3)
    duet, second = retry(path, "variation", "melody", 4)
    return bass, first, duet, second


def changed(diff):
    return sorted({(e["before"] or e["after"])["role"] for e in diff["events"]})


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        path = Path(folder)/"duet.sqlite"
        bass, first, duet, second = rounds(path)
        history = call(path, "choices", USE)
        review = call(path, "recall", USE, history["version"], "variation", "1", "variation")
        diff = call(path, "compare", USE, "current", "recalled")
        applied = call(path, "apply", USE, review["version"], "recalled", diff["right"])
        restored = call(path, "undo", USE, applied["version"])
        print("Changed roles", changed(first), changed(second), changed(diff))
        print("Earlier take applied", applied["sha256"] == first["right"])
        print("Source restored", restored["score"] == bass["score"])
