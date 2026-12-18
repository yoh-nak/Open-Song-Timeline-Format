"""Inspect digital silence and optional relative level dips in supported IPA vowel spans of trusted local stems."""
import argparse
import json
import math
from pathlib import Path
import struct

from ostf_sdk._offline_singing import _HOLD_VOWELS
from reuse import previous_by_voice

MIN_FRAMES = 96  # 2 ms at the offline host's fixed 48 kHz rate.


def _spans(job):
    missing = {u["eventId"] for u in job["unsupported"]}
    span = []
    for event in job["phonemes"]:
        eligible = (event["id"] not in missing and event["alphabet"] == "ipa"
                    and event.get("namespace") is None and event["symbol"] in _HOLD_VOWELS)
        if span and (not eligible or span[-1]["endFrame"] != event["startFrame"]
                     or span[-1]["unit_id"] != event["unit_id"] or span[-1]["symbol"] != event["symbol"]):
            yield span
            span = []
        if eligible:
            span.append(event)
    if span:
        yield span


def _silence(pcm, start, end):
    first = None
    for i, (sample,) in enumerate(struct.iter_unpack("<h", memoryview(pcm)[2*start:2*end]), start):
        if sample == 0:
            if first is None:
                first = i
        elif first is not None:
            if i - first >= MIN_FRAMES:
                yield first, i
            first = None
    if first is not None and end - first >= MIN_FRAMES:
        yield first, end


BLOCK = 240  # 5 ms, anchored at the start of the supported vowel span
MAX_BLOCKS = 8
MIN_DROP_DB = 18
MIN_REFERENCE_DBFS = -50


def _level_dips(pcm, start, end, zeros):
    """Compare a short low run with two full blocks on each side."""
    powers = []
    for pos in range(start, end - BLOCK + 1, BLOCK):
        samples = struct.unpack_from(f"<{BLOCK}h", pcm, 2 * pos)
        # Mean-centered power, normalized to signed 16-bit full scale.
        powers.append((BLOCK * sum(x*x for x in samples) - sum(samples)**2)
                      / (BLOCK * 32768)**2)
    floor = 10 ** (MIN_REFERENCE_DBFS / 10)
    ratio = 10 ** (MIN_DROP_DB / 10)
    gap = 0
    i = 2
    while i + 2 < len(powers):
        before = min(powers[i-2:i])
        peak = 0
        for j in range(i, min(i + MAX_BLOCKS, len(powers) - 2)):
            peak = max(peak, powers[j])
            if powers[j] <= 0 or before < floor or peak * ratio > before:
                break
            reference = min(before, powers[j+1], powers[j+2])
            if reference < floor or peak * ratio > reference:
                continue
            left, right = start + i * BLOCK, start + (j+1) * BLOCK
            while gap < len(zeros) and zeros[gap][1] <= left:
                gap += 1
            if gap == len(zeros) or zeros[gap][0] >= right:
                yield left, right, dict(dropDb=10 * math.log10(reference / peak),
                                        referenceDbfs=10 * math.log10(reference),
                                        peakBlockRmsDbfs=10 * math.log10(peak))
            i = j
            break
        i += 1


def _locations(span, origin, runs):
    start, end = span[0]["startFrame"], span[-1]["endFrame"]
    index = 0
    for left, right, details in runs:
        a, b = left + origin, right + origin
        while span[index]["endFrame"] <= a:
            index += 1
        events = []
        for i in range(index, len(span)):
            event = span[i]
            if event["startFrame"] >= b:
                break
            events.append(dict(eventId=event["id"], noteId=event["resolvedNoteId"]))
        if a == start:
            kind = "whole" if b == end else "leading"
        else:
            kind = "trailing" if b == end else "internal"
        yield dict(kind=kind, unitId=span[0]["unit_id"], symbol=span[0]["symbol"],
                   startFrame=a, endFrame=b, wavStartFrame=left, wavEndFrame=right,
                   frameCount=b-a, events=events, **details)


def inspect_stem(job, pcm, level_dips=False):
    origin = job["pcm"]["startFrame"]
    gaps, dips = [], []
    checked = 0
    for span in _spans(job):
        start, end = span[0]["startFrame"], span[-1]["endFrame"]
        checked += end - start
        zeros = list(_silence(pcm, start - origin, end - origin))
        gaps.extend(_locations(span, origin, ((a, b, {}) for a, b in zeros)))
        if level_dips:
            dips.extend(_locations(span, origin, _level_dips(pcm, start - origin, end - origin, zeros)))
    report = dict(voiceId=job["voice"]["id"], engineId=job["capabilities"]["engineId"],
                  requestId=job["requestId"], pcm=job["pcm"], checkedVowelFrames=checked,
                  unsupported=job["unsupported"], gaps=gaps)
    if level_dips:
        report["levelDips"] = dips
    return report


def inspect_render(folder, level_dips=False):
    stems = previous_by_voice(folder)
    voices = [inspect_stem(job, pcm, level_dips) for job, pcm, _ in stems.values()]
    report = dict(format="offline-vowel-gaps/1", sourceSha256=next(iter(stems.values()))[0]["sourceSha256"],
                  rateHz=48000, minimumFrames=MIN_FRAMES, voices=voices)
    if level_dips:
        report["levelDipSettings"] = dict(blockFrames=BLOCK, maxBlocks=MAX_BLOCKS,
                                          minimumDropDb=MIN_DROP_DB, minimumReferenceDbfs=MIN_REFERENCE_DBFS)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--level-dips", action="store_true", help="also report brief relative RMS drops")
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(inspect_render(args.folder, args.level_dips), indent=2))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
