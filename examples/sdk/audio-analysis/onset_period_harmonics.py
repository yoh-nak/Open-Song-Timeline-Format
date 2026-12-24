# SPDX-License-Identifier: MIT
"""Replay the twelve additional decisions retained by both period checks."""
import argparse
import json
import math
from pathlib import Path

from onset_balanced import manifest
from onset_compare import END, RATE, read_take, windowed_fft
from onset_harmonics import read_notes, supported_partials
from onset_noise_grid import score
from onset_period_context import analyze
from onset_search_transfer import isolated
from onset_string_windows import LONG, WINDOW, REVERSE, ROOTS

# Frozen source-frame starts, without expected pitch or an error label.
CENTERS = {"2298": (3417822, 3506909, 676318, 734430, 1194718, 1207518, 1275870),
           "2217": (544990, 554974, 672222, 1207262, 1379806)}


def neighbors(notes, first, last, hz):
    """Retain ties at the two nearest distinct boundaries on each side."""
    result = {}
    for key, index in (("before", 1), ("after", 0)):
        groups = {}
        for a, b, pitch in notes:
            gap = first-b if index else a-last
            if gap >= 0:
                delta = 1200*math.log2(hz/(440*2**((pitch-69)/12)))
                groups.setdefault(gap, []).append(dict(frames=[a,b], midi=pitch, deltaCents=delta))
        result[key] = [dict(gapFrames=g, notes=groups[g]) for g in sorted(groups)[:2]]
    return result


def measure(samples, offset, frame, hz):
    if offset < 0 or offset+LONG > len(samples):
        raise ValueError("Incomplete analysis window")
    bins = [abs(z) for z in windowed_fft(samples,offset,WINDOW,REVERSE,ROOTS)]
    peaks = supported_partials(bins,LONG,60)
    delta = 1200*math.log2(peaks["dominantHz"]/hz) if peaks else None
    return dict(frames=[frame,frame+LONG], peak=peaks, deltaCents=delta)


def common(windows):
    """Only count orders when every dominant is close to the retried period."""
    if len(windows) != 3 or any(not w["peak"] or abs(w["deltaCents"]) > 50 for w in windows):
        return []
    return sorted(set.intersection(*(set(w["peak"]["multiples"]) for w in windows)))


def boundary_flags(adjacent, windows):
    """For score-assisted review only. Never use the target MIDI pitch."""
    flags = []
    for side, window in (("before", windows[0]), ("after", windows[-1])):
        groups = adjacent[side]
        delta = window["deltaCents"]
        if not groups or delta is None or abs(delta) > 50:
            continue
        # A point across a rest does not establish evidence for the adjacent note.
        group = groups[0]
        if group["gapFrames"] == 0 and any(abs(n["deltaCents"]) <= 25 and
                n["frames"][0] <= window["frames"][0] and n["frames"][1] >= window["frames"][1]
                for n in group["notes"]):
            flags.append(side)
    return flags


def replay(samples, start, notes, center):
    first = center-LONG
    last = first+3*LONG
    matching = [(m,h) for f,m,h in isolated(notes,start) if f == first]
    if len(matching) != 1:
        raise ValueError("Center no longer isolated")
    midi, expected = matching[0]
    a,b,_ = next(n for n in notes if n[0] <= first and n[1] >= last)
    estimates, _ = analyze(samples,center-start)
    candidate = estimates["combined"]
    if estimates["default"] is not None or not candidate:
        raise ValueError("Changed retry decision")
    hz = candidate["hz"]
    # Boundaries come from annotations. The common-order test uses only the three PCM windows.
    positions = [a-LONG,first,center,center+LONG,b]
    windows = [measure(samples,f-start,f,hz) for f in positions]
    orders = common(windows[1:4])
    adjacent = neighbors(notes,a,b,hz)
    return dict(center=center, annotation=[a,b], midi=midi, expectedHz=expected,
                estimatedHz=hz, score=score(expected,candidate), neighbors=adjacent, reviewSides=boundary_flags(adjacent, windows),
                windows=windows, commonOrders=orders)


def study(folder):
    takes = [t for name in ("musicnet","strings") for t in manifest(name+".json")]
    clips = []
    for key, centers in CENTERS.items():
        take, = [t for t in takes if t["id"] == key]
        notes = read_notes(folder,take)
        for start in sorted({f//END*END for f in centers}):
            samples, _ = read_take(folder,take,start=start)
            rows = [replay(samples,start,notes,f) for f in centers if start <= f < start+END]
            cursor, gaps = start, []
            for a,b in sorted(w["frames"] for r in rows for w in r["windows"]):
                if a > cursor:
                    gaps.append([cursor,a])
                cursor = max(cursor,b)
            if cursor < start+END:
                gaps.append([cursor,start+END])
            clips.append(dict(id=key, wavSha256=take["wavSha256"], csvSha256=take["csvSha256"],
                              requested=[start,start+END], unprocessed=gaps, rows=rows))
    rows = [r for c in clips for r in c["rows"]]
    counts = {}
    for threshold in (0,1,2):
        retained = [r for r in rows if len(r["commonOrders"]) >= threshold]
        counts[str(threshold)] = dict(retained=len(retained),
                                      matches=sum(r["score"]["outcome"]=="within25" for r in retained))
    flagged = [r for r in rows if r["reviewSides"]]
    review = dict(flagged=len(flagged), matches=sum(r["score"]["outcome"]=="within25" for r in flagged))
    return dict(contract="onset-period-harmonics/1", sampleRateHz=RATE, channels=1, windowFrames=LONG,
                peakToleranceCents=50, scoreToleranceCents=25, confidence=None,
                excerpts=clips, counts=counts, review=review)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
    print(report["counts"], report["review"])
