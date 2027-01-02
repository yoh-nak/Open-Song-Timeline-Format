# SPDX-License-Identifier: MIT
"""Read-only Source Tick lookup for verified stereo review boundaries."""
import json

from analysis import bounded, identity, integer, read_core_source_tick_positions, sha
from onset_ms_pcm import recheck_wav


def _boundaries(report):
    frames = {0}
    for key in ("requestedFrames", "processedFrames", "pendingFrames"):
        frames.update(report[key] or ())
    for group in report["groups"]:
        for key in ("auditionFrames", "contextFrames", "measuredFrames"):
            frames.update(group.get(key, ()))
        for alert in group["evidence"]:
            frames.update(alert["reviewFrames"])
            frames.update(alert["firstReadingFrames"])
            frames.add(alert["activatedAtFrame"])
            if alert["endDecisionFrame"] is not None:
                frames.add(alert["endDecisionFrame"])
                frames.update(alert["endReadingFrames"])
    return sorted(frames)


def map_review_ticks(wav, record, score, *, origin, expected_id=None, expected_mapping_id=None):
    """Map absolute WAV frames through the written score without quantization."""
    checked = recheck_wav(wav, record, expected_id=expected_id)
    return _map_checked(checked, score, origin, expected_mapping_id)


def _map_checked(checked, score, origin, expected_mapping_id=None):
    report = checked["report"]
    rate = report["sampleRate"]
    frames = _boundaries(report)
    mapping, ticks = _map_frames(score, origin, rate, frames)
    result = dict(contract="stereo-review-ticks/1", reviewId=checked["reviewId"],
                  mapping=mapping, sourceTicks=ticks, report=report)
    mapping_id = identity(result)
    if expected_mapping_id is not None and expected_mapping_id != mapping_id:
        raise ValueError("Stereo review placement changed")
    return dict(result, mappingId=mapping_id)


def _map_frames(score, origin, rate, frames):
    integer(origin, 0, 2**53-1)
    data = bounded(score, 1_000_000)
    positions = read_core_source_tick_positions(data, frames, rate, origin, 1_000_000, 50_000)
    core = json.loads(data)
    duration = core["timeline"].get("duration")
    last = positions[-1]
    if duration is not None and int(last.numerator) > duration * int(last.denominator):
        raise ValueError("Selection exceeds authored score duration")
    mapping = dict(scoreSha256=sha(data), frameZeroSourceTick=origin, ppq=core["ppq"],
                   tempoChanges=core["timeline"]["tempoChanges"], mode="written-unwarped",
                   rounding="none", sourceTickUnit="global-PPQ")
    ticks = {str(f): [p.numerator, p.denominator] for f, p in zip(frames, positions, strict=True)}
    return mapping, ticks
