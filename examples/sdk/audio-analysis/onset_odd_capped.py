# SPDX-License-Identifier: MIT
"""Bound the relative weight of quiet windows when combining odd harmonic powers."""
import argparse
import hashlib
import json
import math
from pathlib import Path

from onset_odd_normalized import METHODS as BASE_METHODS, compare as baseline, normalize, run_grid
from onset_odd_repeat import detected, replay
from onset_odd_sum import pool

CAPS = (6,12,18)
METHODS = BASE_METHODS + tuple(f"cap{db}" for db in CAPS)


def capped(spectra, db):
    """Divide each power by max(window total, peak window total / power ratio)."""
    if len(spectra)!=3 or not math.isfinite(db) or db < 0:
        raise ValueError("Expected three windows and a finite nonnegative cap in dB")
    peak = max(s["totalPower"] for s in spectra)
    floor = peak*10**(-db/10)
    return pool([normalize(s,minimum_power=floor) for s in spectra])


def compare(spectra,ratio):
    choices = baseline(spectra,ratio)
    for db in CAPS:
        choices[f"cap{db}"] = detected(capped(spectra,db),ratio)
    return choices


def study():
    return dict(contract="onset-odd-capped/1",capsDb=list(CAPS),**run_grid(compare,METHODS))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    parser.add_argument("--recordings",type=Path,help="Local onset-odd-bands/1 JSON")
    args = parser.parse_args()
    report = study()
    if args.recordings:
        raw = args.recordings.read_bytes()
        result = replay(json.loads(raw),evaluate=compare,rules=METHODS)
        report["recordings"] = dict(result,sha256=hashlib.sha256(raw).hexdigest())
        print(result["stats"])
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
