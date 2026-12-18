"""Compare two local 48 kHz singing stems at absolute song frames, without rendering."""
import argparse
import json
import math
from pathlib import Path
import struct

from negotiate import _pitch_plan
from reuse import previous_by_voice
from vowel_gaps import inspect_stem


def _window(offset, target):
    period = 48000 / target
    return offset - 2400 - round(period / 2), math.floor(.9 * period), math.ceil(1.1 * period)


def _estimate(pcm, offset, target):
    # Probe a narrow band around the expected period. Never search for another octave.
    start, lo, hi = _window(offset, target)
    samples = struct.unpack_from(f"<{4800+hi}h", pcm, start * 2)
    if max(samples) == min(samples):
        return dict(status="flat")

    def difference(lag):
        return sum((samples[i] - samples[i+lag])**2 for i in range(4800))

    errors = {lag: difference(lag) for lag in range(lo, hi + 1)}
    best = min(errors, key=errors.get)
    if best in (lo, hi):
        return dict(status="outside-search")
    a, b, c = (errors[i] for i in (best-1, best, best+1))
    # Subtract the mean from the reference energy. A constant offset cancels
    # in the differences and must not make an aperiodic signal look periodic.
    window = samples[:4800]
    energy = sum(x*x for x in window) - sum(window)**2 / len(window)
    if not energy or b > .2 * energy:
        return dict(status="uncertain", reason="weak-periodicity")
    if a + c <= 2*b or list(errors.values()).count(b) > 1:
        return dict(status="uncertain", reason="ambiguous-minimum")
    lag = best + .5*(a-c)/(a-2*b+c)
    # A tone at twice or three times the target also repeats at the target
    # period. Check adjacent integer delays without declaring a new pitch.
    for divisor in (2, 3):
        short = lag / divisor
        if min(difference(math.floor(short)), difference(math.ceil(short))) <= b + .02 * energy:
            return dict(status="uncertain", reason="shorter-period", periodDivisor=divisor)
    hz = 48000 / lag
    return dict(status="estimated", measuredHz=hz, errorCents=1200*math.log2(hz/target))


def compare(left, right, voice, frames):
    if not 1 <= len(frames) <= 64 or any(type(f) is not int for f in frames):
        raise ValueError("expected 1 to 64 integer song frames")
    stems = []
    for folder in (left, right):
        voices = previous_by_voice(folder)
        if voice not in voices:
            raise ValueError("missing voice: " + voice)
        stems.append(voices[voice])
    jobs = [stem[0] for stem in stems]
    plan = _pitch_plan(jobs[0])
    if jobs[0]["sourceSha256"] != jobs[1]["sourceSha256"] or plan != _pitch_plan(jobs[1]):
        raise ValueError("different source or projected pitch/phoneme plan")
    outputs = [dict(engineId=j["capabilities"]["engineId"], requestId=j["requestId"],
                    startFrame=j["pcm"]["startFrame"], frameCount=len(pcm)//2,
                    timing=j["capabilities"]["timing"], unsupported=j["unsupported"])
               for j, pcm, _ in stems]
    gaps = [inspect_stem(j, pcm)["gaps"] for j, pcm, _ in stems]
    rows = []
    for frame in frames:
        event = next((p for p in plan["phonemes"] if p["startFrame"] <= frame < p["endFrame"]), None)
        if not event:
            raise ValueError(f"no phoneme at frame {frame}")
        note = next(n for n in plan["notes"] if n["id"] == event["noteId"])
        segment = next((s for s in note["segments"] if s["startFrame"] <= frame < s["endFrame"]), None)
        if not segment:
            raise ValueError(f"outside note gate at frame {frame}")
        a, b = segment["startFrame"], segment["endFrame"]
        cents = segment["firstCents"] + (segment["lastCents"] - segment["firstCents"]) * (
            frame - a) / max(1, b - a - 1)
        target = 440 * 2 ** ((note["midi"] - 69 + cents/100) / 12)
        if not 250 <= target <= 500:
            raise ValueError("probe supports targets from 250 to 500 Hz")
        # Include the delayed comparison window inside the same phoneme and segment.
        if frame - 2600 < max(a, event["startFrame"]) or frame + 2600 > min(b, event["endFrame"]):
            raise ValueError(f"measurement crosses a pitch or phoneme boundary at frame {frame}")
        results = []
        start, _, hi = _window(frame, target)
        end = start + 4800 + hi
        for output, (_, pcm, _), silent in zip(outputs, stems, gaps, strict=True):
            offset = frame - output["startFrame"]
            if any(u["eventId"] == event["eventId"] for u in output["unsupported"]):
                result = dict(status="unsupported")
            else:
                overlaps = [g for g in silent if g["startFrame"] < end and start < g["endFrame"]]
                if overlaps:
                    result = dict(status="uncertain", reason="vowel-silence", gaps=overlaps)
                else:
                    result = _estimate(pcm, offset, target)
            results.append(dict(wavFrame=offset, **result))
        row = dict(frame=frame, noteId=note["id"], eventId=event["eventId"], targetHz=target,
                   left=results[0], right=results[1])
        if all(r["status"] == "estimated" for r in results):
            row["rightMinusLeftCents"] = results[1]["errorCents"] - results[0]["errorCents"]
        rows.append(row)
    return dict(format="offline-pitch-comparison/1", voiceId=voice, rateHz=48000,
                sourceSha256=jobs[0]["sourceSha256"], left=outputs[0], right=outputs[1], measurements=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left", type=Path)
    parser.add_argument("right", type=Path)
    parser.add_argument("voice")
    parser.add_argument("frames", nargs="+", type=int)
    args = parser.parse_args()
    try:
        print(json.dumps(compare(args.left, args.right, args.voice, args.frames), indent=2))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
