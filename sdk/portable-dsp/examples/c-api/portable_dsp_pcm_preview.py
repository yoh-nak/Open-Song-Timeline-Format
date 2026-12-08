# SPDX-License-Identifier: MIT
"""Measure the integer PCM that a frame-addressed WAV processor would write."""

import math

from pcm16_wav import DEFAULT_BLOCK_FRAMES, _open_pcm_wav, _read_pcm_blocks, quantize_pcm_samples, resolve_pcm_frame_range

MAX_PREVIEW_WINDOWS = 256


def verify_pcm_levels(reader, width, channels, start, count, prefix, expected):
    """Recompute peak and RMS from the already quantized samples of a WAV."""
    scale = 1 << (min(width, 3) * 8 - 1)
    peaks = [0] * channels
    squares = [0] * channels
    reader.setpos(start)
    for block in _read_pcm_blocks(reader, count, width, channels, DEFAULT_BLOCK_FRAMES):
        for index, value in enumerate(block):
            channel = index % channels
            sample = int(value * scale)
            peaks[channel] = max(peaks[channel], abs(sample))
            squares[channel] += sample * sample
    peak = [value / scale for value in peaks]
    rms = [math.sqrt(value / max(1, count)) / scale for value in squares]
    if expected.get(f"{prefix}PeakLinear") != peak or expected.get(f"{prefix}RmsLinear") != rms:
        raise ValueError(f"The {prefix} measurements differ from PCM at frame {start}.")


def describe_pcm_plan_preview(renderer, *, name, description, plan_fields):
    inputs = renderer["inputSchema"]["properties"]
    output = renderer["outputSchema"]["properties"]
    fields = ("source", *plan_fields, "blockFrames")
    result = {field: output[field] for field in ("sampleRateHz", "channels", "sourceFrames")}
    result["sampleBits"] = {"enum": [16, 24]}
    levels = {"type": "array", "minItems": 1, "maxItems": 2,
              "items": {"type": "number", "minimum": 0, "maximum": 1}}
    level_fields = dict.fromkeys(("beforePeakLinear", "afterPeakLinear", "beforeRmsLinear", "afterRmsLinear"), levels)
    result.update(level_fields)
    positive = {"type": "integer", "minimum": 1}
    frames = {"type": "integer", "minimum": 0}
    clipped = {"type": "array", "minItems": 1, "maxItems": 2, "items": {"type": "integer", "minimum": 0}}
    window = {"startFrame": frames, "frames": positive} | level_fields
    return {"name": name, "readOnly": True, "audio": renderer["audio"],
            "description": description,
            "inputSchema": {"type": "object", "additionalProperties": False, "required": ["source", *plan_fields],
                            "properties": {field: inputs[field] for field in fields} | {
                                "includeClipping": {"type": "boolean", "default": False},
                                "startFrame": frames | {"description": "First source frame to measure. Defaults to frame zero."},
                                "frameCount": frames | {"description": "Frames to measure. Defaults to the remaining source frames."},
                                "framesPerWindow": positive | {
                                    "description": f"Optional source-frame window size. At most {MAX_PREVIEW_WINDOWS} windows.",
                                },
                            }},
            "outputSchema": {"type": "object", "additionalProperties": False,
                             "required": list(result),
                             "dependentRequired": {"framesPerWindow": ["windows"], "windows": ["framesPerWindow"],
                                                   "startFrame": ["frameCount"], "frameCount": ["startFrame"]},
                             "properties": result | {
                                 "sourceContainerBits": {"const": 32, "description": "Present for 24-bit PCM in a 32-bit container."},
                                 "framesPerWindow": positive,
                                 "clippedSamples": clipped,
                                 "startFrame": frames, "frameCount": frames,
                                 "windows": {"type": "array", "maxItems": MAX_PREVIEW_WINDOWS,
                                             "items": {"type": "object", "additionalProperties": False,
                                                       "required": list(window),
                                                       "properties": window | {"clippedSamples": clipped}}},
                             }}}



class _PcmLevels:
    def __init__(self, channels, scale, *, count_clipping=False):
        self.peaks = [0] * channels
        self.squares = [0] * channels
        self.scale = scale
        self.clipped = [0] * channels if count_clipping else None

    def update(self, block):
        samples = quantize_pcm_samples(block, self.scale, self.scale, clipped_counts=self.clipped)
        for index, sample in enumerate(samples):
            channel = index % len(self.peaks)
            self.peaks[channel] = max(self.peaks[channel], abs(sample))
            self.squares[channel] += sample * sample

    def report(self, prefix, frames):
        result = {f"{prefix}PeakLinear": [peak / self.scale for peak in self.peaks],
                  f"{prefix}RmsLinear": [math.sqrt(total / max(1, frames)) / self.scale for total in self.squares]}
        if self.clipped is not None:
            result["clippedSamples"] = self.clipped
        return result

    def merge(self, window):
        for channel in range(len(self.peaks)):
            self.peaks[channel] = max(self.peaks[channel], window.peaks[channel])
            self.squares[channel] += window.squares[channel]
            if self.clipped is not None:
                self.clipped[channel] += window.clipped[channel]


def measure_pcm_plan(source, *, prepare, block_frames, frames_per_window, include_clipping, start_frame, frame_count):
    if block_frames <= 0:
        raise ValueError("Block length must be a positive frame count.")
    if frames_per_window is not None and (type(frames_per_window) is not int or frames_per_window <= 0):
        raise ValueError("Window length must be a positive frame count.")
    ranged = start_frame is not None or frame_count is not None
    with _open_pcm_wav(source, (2, 3, 4)) as (wav, width, channels, rate):
        frames = wav.getnframes()
        first, measured_frames = resolve_pcm_frame_range(frames, start_frame, frame_count)
        stop = first + measured_frames
        window_frames = frames_per_window or max(1, measured_frames)
        if (measured_frames + window_frames - 1) // window_frames > MAX_PREVIEW_WINDOWS:
            raise ValueError(f"PCM preview supports at most {MAX_PREVIEW_WINDOWS} windows.")
        windows = []
        bits = min(width, 3) * 8
        scale = 1 << (bits - 1)
        before = _PcmLevels(channels, scale)
        after = _PcmLevels(channels, scale, count_clipping=include_clipping)
        with prepare(sample_rate_hz=rate, max_block_frames=block_frames, channels=channels) as stream:
            for block in _read_pcm_blocks(wav, first, width, channels, block_frames):
                stream.process(block)
            for start in range(first, stop, window_frames):
                count = min(window_frames, stop - start)
                before_window = _PcmLevels(channels, scale)
                after_window = _PcmLevels(channels, scale, count_clipping=include_clipping)
                for block in _read_pcm_blocks(wav, count, width, channels, block_frames):
                    before_window.update(block)
                    stream.process(block)
                    after_window.update(block)
                before.merge(before_window)
                after.merge(after_window)
                if frames_per_window is not None:
                    windows.append({"startFrame": start, "frames": count} |
                                   before_window.report("before", count) | after_window.report("after", count))
            for block in _read_pcm_blocks(wav, frames - stop, width, channels, block_frames):
                stream.process(block)
    result = {"sampleRateHz": rate, "channels": channels, "sourceFrames": frames, "sampleBits": bits} | (
        before.report("before", measured_frames) | after.report("after", measured_frames))
    if width == 4:
        result["sourceContainerBits"] = 32
    if ranged:
        result.update(startFrame=first, frameCount=measured_frames)
    if frames_per_window is not None:
        result.update(framesPerWindow=frames_per_window, windows=windows)
    return result
