# SPDX-License-Identifier: MIT
"""Build a reviewable lyric lane on the source frame clock of one vocal take."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import wave

from pcm16_wav import _read_selection
from portable_dsp_activity import _gate_settings, _regions
from portable_dsp_transcribe import _label, transcribe_wav, windows_provider


def lyric_candidates_wav(source, *, layer_id, language, provider=None, lines=None,
                         channel=0, start_frame=0, frame_count=None, threshold=0.01, gap_ms=300,
                         release=None, min_active_ms=0):
    """Use exactly one text source. Never infer phonemes or adopt score alignments."""
    if (provider is None) == (lines is None):
        raise ValueError("Choose either a recognition provider or supplied lines.")
    _label(layer_id)
    _label(language)
    if provider is not None:
        if threshold != 0.01 or gap_ms != 300 or release is not None or min_active_ms != 0:
            raise ValueError("RMS gate settings apply only to supplied lines.")
        report = transcribe_wav(source, layer_id=layer_id, language=language, provider=provider,
                                channel=channel, start_frame=start_frame, frame_count=frame_count)
        events = report.pop("phrases")
        report["textOrigin"] = "recognizer"
    else:
        if not isinstance(lines, (list, tuple)) or not lines:
            raise ValueError("Supply one nonempty line per audible region.")
        close = _gate_settings(threshold, release, gap_ms, min_active_ms)
        raw, rate, start, count = _read_selection(source, channel, start_frame, frame_count)
        regions = list(_regions(raw, rate, threshold, gap_ms, close, min_active_ms))
        if len(regions) != len(lines):
            raise ValueError(f"Found {len(regions)} active regions for {len(lines)} lines. Review the selection.")
        events = [dict(text=_label(text), startFrame=start+a, endFrameExclusive=start+b, words=[])
                  for text, (a, b) in zip(lines, regions, strict=True)]
        report = dict(resultVersion=1, status="candidate", textOrigin="supplied",
                      engine="rms-regions-v1", threshold=threshold, gapMs=gap_ms,
                      layerId=layer_id, language=language, sampleRateHz=rate, channel=channel,
                      startFrame=start, endFrameExclusive=start+count,
                      pcmSha256=hashlib.sha256(raw).hexdigest())
        if release is not None or min_active_ms:
            report.update(engine="rms-regions-v2", release=close, minActiveMs=min_active_ms)
    for index, event in enumerate(events, 1):
        if event["text"].splitlines() != [event["text"]]:
            raise ValueError("Each candidate must contain one lyric line.")
        event["lineId"] = f"line-{index}"
    return dict(report, kind="lyric-track-candidate", lines=events)


def lyric_lrc(track):
    """Lossy basic LRC preview. Keep JSON for exact ends, words, confidence and source binding."""
    if track["status"] != "candidate" or not track["lines"]:
        raise ValueError("No lines to export.")
    rate = track["sampleRateHz"]
    rows = []
    previous = -1
    for line in track["lines"]:
        text = _label(line["text"])
        if text.splitlines() != [text] or "[" in text or "]" in text:
            raise ValueError("Unsafe LRC text. Keep the JSON candidate.")
        cs = (line["startFrame"] * 200 + rate) // (2 * rate)
        if cs <= previous or cs >= 600000:
            raise ValueError("LRC requires distinct increasing starts below 100 minutes.")
        previous = cs
        rows.append(f"[{cs//6000:02d}:{cs//100%60:02d}.{cs%100:02d}]{text}")
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("--layer-id", required=True)
    parser.add_argument("--language", required=True)
    parser.add_argument("--channel", type=int, default=0)
    parser.add_argument("--start-frame", type=int, default=0)
    parser.add_argument("--frame-count", type=int)
    parser.add_argument("--lines", type=Path, help="UTF-8 lyrics, one line per separated region")
    parser.add_argument("--threshold", type=float, default=0.01)
    parser.add_argument("--release", type=float)
    parser.add_argument("--min-active-ms", type=int, default=0)
    parser.add_argument("--gap-ms", type=int, default=300)
    parser.add_argument("--lrc", type=Path, help="Also create a new UTF-8 line-start preview")
    args = vars(parser.parse_args())
    target = args.pop("lrc")
    try:
        if args["lines"] is None:
            args["provider"] = windows_provider
        else:
            args["lines"] = args["lines"].read_text(encoding="utf-8-sig").splitlines()
        result = lyric_candidates_wav(**args)
        if target:
            preview = lyric_lrc(result)
            with target.open("x", encoding="utf-8", newline="\n") as stream:
                stream.write(preview)
        print(json.dumps(result, allow_nan=False))
    except (OSError, ValueError, wave.Error, subprocess.SubprocessError) as error:
        parser.error(str(error))
