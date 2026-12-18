# SPDX-License-Identifier: MIT
"""Compare complete v1 WAV reports. Print candidate minus reference, with no pass threshold."""
import argparse
import json
import math
from pathlib import Path
import re


def compare(reference, candidate):
    spec = json.loads((Path(__file__).resolve().parents[2] / "loudness-v1.json").read_text())
    for r in (reference, candidate):
        rate, channels = r["sampleRateHz"], r["channels"]
        first, end = r["processed"]
        if (type(rate) is not int or rate not in spec["sampleRatesHz"] or
                type(channels) is not int or channels not in (1, 2) or
                r["layout"] != "".join(spec["layouts"][str(channels)]) or
                type(first) is not int or type(end) is not int or not 0 <= first < end < 2**53 or
                r["requested"] != [first, end] or not 0 < end-first < 2**32 or
                r["frames"] != end-first or r["mode"] != "offline" or
                not re.fullmatch("[0-9a-f]{64}", r["pcmF32LeSha256"])):
            raise ValueError("Invalid or incomplete selection")
        for key in ("contract", "units", "playbackMask", "offlineMask"):
            if r[key] != spec[key]:
                raise ValueError(key)
        for ms in (10, 100):
            hop = rate*ms//1000
            if r[f"grid{ms}msEnd"] != end-(end-first)%hop:
                raise ValueError("Inconsistent grid")
        if r["loudnessEndFrame"] != r["grid100msEnd"]-first:
            raise ValueError("Inconsistent relative end")
    for key in ("sampleRateHz", "layout", "processed", "pcmF32LeSha256"):
        if reference[key] != candidate[key]:
            raise ValueError(f"Different {key}")
    deltas = {}
    for key in (*spec["metrics"], "truePeakDbtp", "lraLowLufs", "lraHighLufs",
                "maxMomentaryStartFrame", "maxShortTermStartFrame", "blocks", "gatedBlocks",
                "lraWindows", "lraGatedWindows"):
        a, b = reference[key], candidate[key]
        if a is None and b is None:
            deltas[key] = None
        elif not all(type(x) in (int, float) and math.isfinite(x) for x in (a, b)):
            raise ValueError(f"Invalid or unmatched value for {key}")
        else:
            deltas[key] = b-a
    return deltas


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(compare(*(json.loads(p.read_text(encoding="utf-8-sig"))
                                   for p in (args.reference, args.candidate))), allow_nan=False, indent=2))
    except (OSError, TypeError, KeyError, ValueError, OverflowError) as error:
        parser.error(str(error))
