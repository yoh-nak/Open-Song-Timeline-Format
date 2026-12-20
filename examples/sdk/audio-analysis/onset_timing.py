# SPDX-License-Identifier: MIT
"""Offline string onset timing study. No changes to the exchange detector."""
import argparse
import json
from pathlib import Path
from statistics import median

from onset_compare import END, FIRST, HOP, LAST, RATE, flux_onsets, match, read_take

SHIFT = -2*HOP  # Frozen from 2191 and 2298 before evaluating 2659 and 2217.


def timing(reference, hits, offset, *, start=0):
    """Shift before cropping. Positive residual means a late detection."""
    detected = [frame+offset for frame in hits if start+FIRST <= frame+offset < start+LAST]
    scores = []
    for tolerance in (2*HOP, 5*HOP):
        score = match(reference, detected, tolerance)
        residuals = [d-r for r, d in score["pairs"]]
        score.update(medianSignedFrames=median(residuals) if residuals else None,
                     early=sum(x < 0 for x in residuals), exact=residuals.count(0),
                     late=sum(x > 0 for x in residuals))
        scores.append(score)
    return dict(offsetFrames=offset, detected=detected, scores=scores)


def compare_timing(reference, hits):
    labels = sorted({frame for frame in reference if FIRST <= frame < LAST})
    raw = timing(labels, hits, 0)
    shifted = timing(labels, hits, SHIFT)
    # Re-matching can change which attacks qualify. Also track the original
    # 50 ms pairs without discarding new outliers or finding replacements.
    errors = [d-r for r, d in raw["scores"][1]["pairs"]]
    frozen = dict(count=len(errors),
                  shiftedMedianAbsFrames=median(abs(e+SHIFT) for e in errors) if errors else None,
                  improved=sum(abs(e+SHIFT) < abs(e) for e in errors),
                  worsened=sum(abs(e+SHIFT) > abs(e) for e in errors))
    return dict(reference=labels, peaks=hits, raw=raw, shifted=shifted, fixedPairs=frozen)


def study(folder):
    root = Path(__file__).parent
    prior = json.loads((root/"musicnet.json").read_text(encoding="utf8"))
    new = json.loads((root/"strings.json").read_text(encoding="utf8"))
    calibration = [t for t in prior["takes"] if t["id"] in ("2191", "2298")]
    takes = calibration+new["takes"]
    if len(calibration) != 2 or len(takes) != 4 or any(
            len({t[key] for t in takes}) != 4 for key in ("id", "wavSha256", "csvSha256")):
        raise ValueError("Expected four distinct recordings and annotations")
    recordings = []
    for take in takes:
        samples, labels = read_take(folder, take)
        role = "calibration" if take in calibration else "evaluation"
        recordings.append(dict(role=role, take=take, **compare_timing(labels, flux_onsets(samples))))
    return dict(contract="onset-timing/1", detector="log-flux/1", sampleRateHz=RATE,
                processed=[0, END], scored=[FIRST, LAST], recordings=recordings)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = study(args.folder)
    with args.output.open("x", encoding="utf8") as out:
        json.dump(result, out, allow_nan=False, indent=2)
        out.write("\n")
