# SPDX-License-Identifier: MIT
"""Bounded PCM16 WAV I/O for the standalone native processor examples."""

from array import array
from contextlib import contextmanager
import math
import operator
import os
from pathlib import Path
import struct
import tempfile
import wave


DEFAULT_BLOCK_FRAMES = 4096


def describe_pcm16_wav(name, description, backend, *, required, optional, output):
    positive = {"type": "integer", "minimum": 1}
    frame_count = {"type": "integer", "minimum": 0}
    result = {
        "sampleRateHz": positive, "channels": {"enum": [1, 2]},
        "sourceFrames": frame_count, "outputFrames": frame_count,
        "tailFrames": frame_count,
    } | output
    return {
        "descriptorVersion": 1, "name": name, "description": description, "backend": backend,
        "audio": {"mediaType": "audio/wav", "sampleFormat": "pcm16", "channels": [1, 2]},
        "inputSchema": {
            "type": "object", "required": ["source", "destination", *required], "additionalProperties": False,
            "properties": {
                "source": {"type": "string", "minLength": 1, "description": "Input PCM16 WAV path."},
                "destination": {"type": "string", "minLength": 1, "description": "Unused output WAV path."},
                "blockFrames": positive | {
                    "default": DEFAULT_BLOCK_FRAMES, "description": "Maximum processing block in whole audio frames.",
                },
            } | required | optional,
        },
        "outputSchema": {
            "type": "object", "required": list(result), "additionalProperties": False, "properties": result,
        },
    }


def process_pcm16_wav(source, destination, *, prepare, block_frames, requested_tail_frames=0, sample_limit=32768,
                      compensate_latency=False):
    block_frames = operator.index(block_frames)
    if block_frames <= 0:
        raise ValueError("Block length must be a positive frame count.")
    sample_limit = operator.index(sample_limit)
    if not 0 <= sample_limit <= 32768:
        raise ValueError("PCM16 amplitude limit must be between 0 and 32768.")
    if compensate_latency and requested_tail_frames:
        raise ValueError("Latency compensation retains the source duration.")
    destination = Path(destination)
    if os.path.lexists(destination):
        raise FileExistsError(f"Destination already exists: {destination}")

    with wave.open(str(source), "rb") as original:
        channels = original.getnchannels()
        if channels not in (1, 2) or original.getsampwidth() != 2 or original.getcomptype() != "NONE":
            raise ValueError("Expected an uncompressed mono or stereo PCM16 WAV.")
        rate = original.getframerate()
        source_frames = original.getnframes()
        tail_frames = requested_tail_frames if source_frames else 0
        output_frames = source_frames + tail_frames
        bytes_per_frame = 2 * channels
        with new_pcm16_wav(destination, channels=channels, rate=rate, frames=output_frames) as output:
            with prepare(sample_rate_hz=rate, max_block_frames=block_frames, channels=channels) as processor:
                blocks = _read_pcm16_blocks(original, source_frames, bytes_per_frame, block_frames)
                if compensate_latency:
                    _write_aligned_pcm16(processor, output, blocks, source_frames, channels, block_frames, sample_limit)
                else:
                    for block in blocks:
                        write_pcm16_block(processor, output, block, sample_limit)
                for start in range(0, tail_frames, block_frames):
                    frames = min(block_frames, tail_frames - start)
                    write_pcm16_block(processor, output, array("f", [0]) * (frames * channels), sample_limit)

    return {"sampleRateHz": rate, "channels": channels, "sourceFrames": source_frames,
            "outputFrames": output_frames, "tailFrames": tail_frames}


def write_pcm16_block(processor, output, block, sample_limit):
    processor.process(block)
    write_pcm16_samples(output, block, sample_limit)


@contextmanager
def new_pcm16_wav(destination, *, channels, rate, frames):
    """Publish a WAV only after the writer completes, without replacing a path."""
    destination = Path(destination)
    if os.path.lexists(destination):
        raise FileExistsError(f"Destination already exists: {destination}")
    if frames > (0xFFFFFFFF - 36) // (2 * channels):
        raise ValueError("The output exceeds the PCM16 RIFF size limit.")
    with tempfile.TemporaryDirectory(prefix=".portable-dsp-", dir=destination.parent) as stage:
        candidate = Path(stage) / "output.wav"
        with wave.open(str(candidate), "wb") as output:
            output.setparams((channels, 2, rate, frames, "NONE", "not compressed"))
            yield output
        if os.name == "nt":
            candidate.rename(destination)
        else:
            os.link(candidate, destination)


def _read_pcm16_blocks(original, source_frames, bytes_per_frame, block_frames):
    for start in range(0, source_frames, block_frames):
        frames = min(block_frames, source_frames - start)
        raw = original.readframes(frames)
        if len(raw) != frames * bytes_per_frame:
            raise ValueError("The input WAV ends before its declared frame count.")
        yield array("f", (value / 32768 for (value,) in struct.iter_unpack("=h", raw)))


def _write_aligned_pcm16(processor, output, blocks, source_frames, channels, block_frames, sample_limit):
    if source_frames == 0:
        return
    latency = processor.latency_frames
    discard = latency

    def write_aligned(block):
        nonlocal discard
        skip = min(discard, len(block) // channels)
        discard -= skip
        if skip * channels < len(block):
            write_pcm16_samples(output, memoryview(block)[skip * channels:], sample_limit)

    for block in blocks:
        processor.process(block)
        write_aligned(block)
    for start in range(0, latency, block_frames):
        frames = min(block_frames, latency - start)
        tail = array("f", [0]) * (frames * channels)
        if processor.drain(tail) != frames:
            raise RuntimeError("The native processor returned an incomplete latency tail.")
        write_aligned(tail)


def write_pcm16_samples(output, block, sample_limit=32768):
    # Round to the nearest integer with ties away from zero and keep PCM16 bounds.
    upper = min(32767, sample_limit)
    pcm = (max(-sample_limit, min(upper, math.trunc(value * 32768 + math.copysign(0.5, value)))) for value in block)
    output.writeframesraw(struct.pack(f"={len(block)}h", *pcm))
