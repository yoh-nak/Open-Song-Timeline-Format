# SPDX-License-Identifier: MIT
"""Measure and verify quantized mixer WAV output."""

from argparse import ArgumentParser
from bisect import bisect_right
from collections import deque
from hashlib import sha256
import json
from os import fstat
from pathlib import Path
import sys
import wave


MAX_REPORT_BYTES = 16 * 1024 * 1024
READ_BYTES = 1024 * 1024


def describe_verifier():
    count = {"type": "integer", "minimum": 0}
    frame_range = {"type": "array", "items": count, "minItems": 2, "maxItems": 2}

    def record(**properties):
        return {"type": "object", "required": list(properties), "additionalProperties": False,
                "properties": properties}

    return {
        "descriptorVersion": 1,
        "name": "ostf_verify_mixer_wav_measurement",
        "description": "Check a WAV against an existing mixer measurement report.",
        "backend": {"language": "python", "requiresNativeLibrary": False},
        "readOnly": True,
        "audio": {"mediaType": "audio/wav", "sampleFormats": ["pcm16", "pcm24"]},
        "argumentOrder": ["report", "wav"],
        "inputSchema": record(
            report={"type": "string", "minLength": 1,
                    "description": "Path to JSON from an export using --measure-output (up to 16 MiB)."},
            wav={"type": "string", "minLength": 1, "description": "Path to the exported WAV or a copy."},
        ),
        "outputSchema": record(
            wavIdentity=record(sha256={"type": "string", "pattern": "^[a-f0-9]{64}$"}, bytes=count),
            pcmMeasurement=record(
                peakPcmByChannel={"type": "array", "minItems": 1, "items": count},
                silentFrames=count,
                nonzeroTimelineFrameRange={"anyOf": [frame_range, {"type": "null"}]},
            ),
            sourceRangeComparison=record(
                possibleTimelineFrameRanges={"type": "array", "items": frame_range},
                nonzeroFramesInside=count, nonzeroFramesOutside=count, zeroFramesInside=count,
            ),
        ),
    }


def wav_identity(source):
    digest = sha256()
    size = 0
    for block in iter(lambda: source.read(READ_BYTES), b""):
        digest.update(block)
        size += len(block)
    return {"sha256": digest.hexdigest(), "bytes": size}


class PcmOutputMeasurement:
    def __init__(self, channels, start_frame, possible_ranges=None):
        self.peaks = [0] * channels
        self.frame = start_frame
        self.silent = 0
        self.first_nonzero = None
        self.end_nonzero = None
        self.possible_ranges = possible_ranges
        self.range_starts = [start for start, _ in (possible_ranges or ())]
        self.nonzero_inside = 0
        self.nonzero_outside = 0
        self.wav_identity = None

    def inspect_wav(self, path):
        """Fingerprint the finalized RIFF bytes before the destination is published."""
        with path.open("rb") as source:
            self.wav_identity = wav_identity(source)

    def observe(self, samples):
        has_signal = False
        for index, sample in enumerate(samples):
            channel = index % len(self.peaks)
            self.peaks[channel] = max(self.peaks[channel], abs(sample))
            has_signal = has_signal or sample != 0
            if channel == len(self.peaks) - 1:
                if has_signal:
                    if self.first_nonzero is None:
                        self.first_nonzero = self.frame
                    self.end_nonzero = self.frame + 1
                    if self.possible_ranges is not None:
                        index = bisect_right(self.range_starts, self.frame) - 1
                        if index >= 0 and self.frame < self.possible_ranges[index][1]:
                            self.nonzero_inside += 1
                        else:
                            self.nonzero_outside += 1
                else:
                    self.silent += 1
                self.frame += 1
                has_signal = False
            yield sample

    def report(self):
        return {"peakPcmByChannel": self.peaks, "silentFrames": self.silent,
                "nonzeroTimelineFrameRange": None if self.first_nonzero is None else [self.first_nonzero, self.end_nonzero]}

    def output_report(self):
        result = {"pcmMeasurement": self.report()}
        if self.wav_identity is not None:
            result["wavIdentity"] = self.wav_identity
        if self.possible_ranges is not None:
            possible_frames = sum(end - start for start, end in self.possible_ranges)
            result["sourceRangeComparison"] = {
                "possibleTimelineFrameRanges": self.possible_ranges,
                "nonzeroFramesInside": self.nonzero_inside, "nonzeroFramesOutside": self.nonzero_outside,
                "zeroFramesInside": possible_frames - self.nonzero_inside,
            }
        return result


def check_ranges(ranges, start, end):
    if not isinstance(ranges, list):
        raise ValueError("Expected a list of possible source ranges.")
    previous_end = start
    for span in ranges:
        if (not isinstance(span, list) or len(span) != 2 or any(type(frame) is not int for frame in span)
                or not previous_end <= span[0] < span[1] <= end):
            raise ValueError("Expected ordered, nonoverlapping source ranges within the exported WAV.")
        previous_end = span[1]


def verify_measurement(report, wav_path):
    audio = report["audioResult"]
    start, end = report["timelineStartFrame"], report["timelineEndFrame"]
    if type(start) is not int or type(end) is not int or not 0 <= start <= end:
        raise ValueError("Expected a valid exported timeline frame interval.")
    ranges = audio["sourceRangeComparison"]["possibleTimelineFrameRanges"]
    check_ranges(ranges, start, end)

    with wav_path.open("rb") as source:
        before = fstat(source.fileno())
        identity = wav_identity(source)
        if identity != audio["wavIdentity"]:
            raise ValueError("WAV identity does not match the measurement report.")
        source.seek(0)
        with wave.open(source, "rb") as wav:
            channels = wav.getnchannels()
            width = wav.getsampwidth()
            frames = wav.getnframes()
            if width not in (2, 3) or channels < 1 or wav.getcomptype() != "NONE":
                raise ValueError("Expected an uncompressed PCM16 or PCM24 WAV.")
            metadata = {"channels": channels, "sampleBits": 8 * width, "sampleRateHz": wav.getframerate(),
                        "outputFrames": frames}
            if frames != end - start or any(type(audio[key]) is not int or audio[key] != value
                                           for key, value in metadata.items()):
                raise ValueError("WAV metadata does not match the measurement report.")
            measurement = PcmOutputMeasurement(channels, start, ranges)
            frame_bytes = channels * width
            block_frames = max(1, READ_BYTES // frame_bytes)
            for first_frame in range(0, frames, block_frames):
                count = min(block_frames, frames - first_frame)
                raw = wav.readframes(count)
                if len(raw) != count * frame_bytes:
                    raise ValueError("WAV audio ended before the reported frame count.")
                samples = (int.from_bytes(raw[index:index + width], "little", signed=True)
                           for index in range(0, len(raw), width))
                deque(measurement.observe(samples), maxlen=0)
        after = fstat(source.fileno())
        if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
            raise ValueError("WAV changed during verification.")

    observed = measurement.output_report()
    for key, result in observed.items():
        if json.dumps(audio[key], sort_keys=True) != json.dumps(result, sort_keys=True):
            raise ValueError(f"WAV samples do not match {key} in the measurement report.")
    return {"wavIdentity": identity, **observed}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    parser = ArgumentParser(description="Verify a saved mixer measurement against its exported WAV.",
                            epilog="Run with --describe alone to print the input and output schemas.")
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor without opening files.")
    if argv == ["--describe"]:
        print(json.dumps(describe_verifier()))
        return
    parser.add_argument("report", type=Path, help="JSON from a mixer export using --measure-output")
    parser.add_argument("wav", type=Path, help="Exported or copied WAV")
    arguments = parser.parse_args(argv)
    if arguments.describe:
        parser.error("--describe must be used on its own")
    try:
        with arguments.report.open("rb") as source:
            content = source.read(MAX_REPORT_BYTES + 1)
        if len(content) > MAX_REPORT_BYTES:
            raise ValueError("Measurement report exceeds 16 MiB.")
        verified = verify_measurement(json.loads(content), arguments.wav)
    except (KeyError, TypeError, ValueError, OSError, EOFError, wave.Error) as error:
        parser.exit(1, f"Measurement verification failed: {error}\n")
    print(json.dumps(verified))


if __name__ == "__main__":
    main()
