"""Inspect exact digital silence in supported IPA vowel spans of trusted local stems."""
import argparse
import json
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


def inspect_stem(job, pcm):
    origin = job["pcm"]["startFrame"]
    gaps = []
    checked = 0
    for span in _spans(job):
        start, end = span[0]["startFrame"], span[-1]["endFrame"]
        checked += end - start
        index = 0
        for left, right in _silence(pcm, start - origin, end - origin):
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
            gaps.append(dict(kind=kind, unitId=span[0]["unit_id"], symbol=span[0]["symbol"],
                             startFrame=a, endFrame=b, wavStartFrame=left, wavEndFrame=right,
                             frameCount=b-a, events=events))
    return dict(voiceId=job["voice"]["id"], engineId=job["capabilities"]["engineId"],
                requestId=job["requestId"], pcm=job["pcm"], checkedVowelFrames=checked,
                unsupported=job["unsupported"], gaps=gaps)


def inspect_render(folder):
    stems = previous_by_voice(folder)
    voices = [inspect_stem(job, pcm) for job, pcm, _ in stems.values()]
    return dict(format="offline-vowel-gaps/1", sourceSha256=next(iter(stems.values()))[0]["sourceSha256"],
                rateHz=48000, minimumFrames=MIN_FRAMES, voices=voices)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(inspect_render(args.folder), indent=2))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
