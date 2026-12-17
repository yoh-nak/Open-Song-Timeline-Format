# SPDX-License-Identifier: MIT
"""Bounded integer PCM WAV I/O for the standalone native processor examples."""

from array import array
from contextlib import contextmanager
from functools import partial
import math
import operator
import os
from pathlib import Path
import struct
import sys
import tempfile
import wave


DEFAULT_BLOCK_FRAMES = 4096
_PCM_SUBFORMAT = bytes.fromhex("0100000000001000800000aa00389b71")


class PcmClippingError(ValueError):
    """A sample would have to be clamped to the output PCM range."""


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
    return _process_pcm_wav(source, destination, prepare=prepare, block_frames=block_frames, widths=(2,),
                            requested_tail_frames=requested_tail_frames, sample_limit=sample_limit,
                            sample_limit_pcm24=8388608, compensate_latency=compensate_latency)


def describe_pcm16_or_pcm24_wav(name, description, backend, *, required, optional, output):
    extensible = sys.version_info >= (3, 12)
    if extensible:
        description += " Also accepts WAVE_FORMAT_EXTENSIBLE 24-in-32 PCM and writes packed PCM24."
    descriptor = describe_pcm16_wav(name, description, backend, required=required, optional=optional, output=output)
    audio = {"container": "riff-wave", "encoding": "pcm-s16le",
             "encodings": ["pcm-s16le", "pcm-s24le"], "channels": [1, 2]}
    descriptor["audio"].update(audio | {"sampleFormats": ["pcm16", "pcm24"]})
    output_by_input = {"pcm-s16le": "pcm-s16le", "pcm-s24le": "pcm-s24le"}
    descriptor["outputAudio"] = audio | {"waveFormatTag": 1, "encodingByInputEncoding": output_by_input}
    formats = "PCM16 or packed PCM24"
    descriptor["outputSchema"]["properties"]["sampleBits"] = {"const": 24}
    if extensible:
        descriptor["audio"]["sampleFormats"].append("pcm24-in-32")
        descriptor["audio"]["inputOnlyEncodings"] = ["pcm-s24-in-s32le"]
        descriptor["audio"]["extensibleValidBitsByContainerBits"] = {"16": [16], "24": [24], "32": [24]}
        output_by_input["pcm-s24-in-s32le"] = "pcm-s24le"
        descriptor["outputSchema"]["properties"]["sourceContainerBits"] = {"const": 32}
        formats = "PCM16, packed PCM24 or 24-in-32 PCM"
    descriptor["inputSchema"]["properties"]["source"]["description"] = f"Input {formats} WAV path."
    return descriptor


def process_pcm16_or_pcm24_wav(source, destination, *, prepare, block_frames, requested_tail_frames=0,
                              sample_limit_pcm16=32768, sample_limit_pcm24=8388608, compensate_latency=False,
                              measure_output_peaks=False, reject_clipping=False, include_clipping=False,
                              start_frame=None, frame_count=None,
                              inspect_staged=None):
    """Process PCM16 or PCM24, writing 24-bit samples in three bytes."""
    return _process_pcm_wav(source, destination, prepare=prepare, block_frames=block_frames, widths=(2, 3, 4),
                            requested_tail_frames=requested_tail_frames, sample_limit=sample_limit_pcm16,
                            sample_limit_pcm24=sample_limit_pcm24, compensate_latency=compensate_latency,
                            measure_output_peaks=measure_output_peaks, reject_clipping=reject_clipping,
                            include_clipping=include_clipping,
                            start_frame=start_frame, frame_count=frame_count, inspect_staged=inspect_staged)


def preview_aligned_pcm_wav(source, *, prepare, block_frames, sample_limit_pcm16, sample_limit_pcm24):
    """Measure the exact quantized output of an aligned WAV render without writing it."""
    return _process_pcm_wav(source, None, prepare=prepare, block_frames=block_frames, widths=(2, 3, 4),
                            requested_tail_frames=0, sample_limit=sample_limit_pcm16,
                            sample_limit_pcm24=sample_limit_pcm24, compensate_latency=True,
                            measure_output_peaks=True, preview=True)


def scale_pcm_range(samples, gain, start, end):
    if gain != 1:
        for index in range(start, end):
            samples[index] *= gain


def process_pcm16_or_pcm24_wav_with_sidechain(source, detector, destination, *, prepare, block_frames, detector_gain=1,
                                              last_event_frame=None, inspect_staged=None):
    """Read two synchronized PCM streams and publish a new program WAV."""
    block_frames = operator.index(block_frames)
    if block_frames <= 0:
        raise ValueError("Block length must be a positive frame count.")
    with (_open_pcm_wav(source, (2, 3, 4)) as (program, width, channels, rate),
          _open_pcm_wav(detector, (2, 3, 4)) as (key, key_width, key_channels, key_rate)):
        frames = program.getnframes()
        if key_rate != rate or key.getnframes() != frames:
            raise ValueError("The program and sidechain WAVs must have the same sample rate and frame count.")
        if last_event_frame is not None and last_event_frame >= frames:
            raise ValueError("Every sidechain curve event must be inside the input WAV.")
        writer = write_pcm16_samples if width == 2 else write_pcm24_samples
        with _new_pcm_wav(destination, channels=channels, rate=rate, frames=frames, width=min(width, 3),
                          inspect_staged=inspect_staged) as output:
            with prepare(sample_rate_hz=rate, max_block_frames=block_frames, channels=channels) as processor:
                if not processor.supports_sidechain:
                    raise RuntimeError("The loaded Portable DSP library does not expose interleaved compressor sidechain processing.")
                program_blocks = _read_pcm_blocks(program, frames, width, channels, block_frames)
                key_blocks = _read_pcm_blocks(key, frames, key_width, key_channels, block_frames)
                for samples, detection in zip(program_blocks, key_blocks, strict=True):
                    scale_pcm_range(detection, detector_gain, 0, len(detection))
                    processor.process_sidechain(samples, detection, detector_channels=key_channels)
                    writer(output, samples)

    result = _wav_result(width, channels, rate, frames, frames, 0)
    result.update({"detectorChannels": key_channels, "detectorSampleBits": min(key_width, 3) * 8})
    if key_width == 4:
        result["detectorContainerBits"] = 32
    return result


@contextmanager
def _open_pcm_wav(source, widths):
    with open(source, "rb") as source_stream, wave.open(source_stream, "rb") as original:
        channels = original.getnchannels()
        width = original.getsampwidth()
        if channels not in (1, 2) or width not in widths or original.getcomptype() != "NONE":
            formats = "PCM16, packed PCM24 or 24-in-32 PCM" if 3 in widths else "PCM16"
            raise ValueError(f"Expected an uncompressed mono or stereo {formats} WAV.")
        rate = original.getframerate()
        _validate_pcm_chunks(source_stream, width, channels, rate)
        yield original, width, channels, rate


def inspect_pcm16_or_pcm24_wav(source):
    """Validate raw PCM in bounded blocks and report its stream configuration."""
    with _open_pcm_wav(source, (2, 3, 4)) as (original, width, channels, rate):
        source_frames = original.getnframes()
        for _ in _read_pcm_frame_bytes(original, source_frames, width, channels, DEFAULT_BLOCK_FRAMES):
            pass
    return {"sampleRateHz": rate, "channels": channels, "sourceFrames": source_frames,
            "sampleBits": min(width, 3) * 8, "sourceContainerBits": width * 8}


def _read_selection(source, channel, start_frame, frame_count):
    with _open_pcm_wav(source, (2,)) as (wav, _, channels, rate):
        start, count = resolve_pcm_frame_range(wav.getnframes(), start_frame, frame_count)
        if type(channel) is not int or not 0 <= channel < channels:
            raise ValueError("Select an existing zero-based channel.")
        if not 8000 <= rate <= 48000 or not 0 < count <= 60 * rate:
            raise ValueError("Select up to 60 seconds of 8–48 kHz PCM16.")
        wav.setpos(start)
        raw = wav.readframes(count)
        if len(raw) != count * channels * 2:
            raise ValueError("Truncated WAV selection.")
        if channels == 2:
            mono = bytearray(count * 2)
            mono[::2], mono[1::2] = raw[2 * channel::4], raw[2 * channel + 1::4]
            raw = bytes(mono)

    return raw, rate, start, count


def resolve_pcm_frame_range(source_frames, start_frame, frame_count):
    if type(start_frame) not in (int, type(None)) or type(frame_count) not in (int, type(None)):
        raise ValueError("Frame range positions and counts must be integers.")
    start = 0 if start_frame is None else start_frame
    count = source_frames - start if frame_count is None else frame_count
    if start < 0 or count < 0 or start + count > source_frames:
        raise ValueError("The frame range must be inside the input WAV.")
    return start, count


def _process_pcm_wav(source, destination, *, prepare, block_frames, widths, requested_tail_frames, sample_limit,
                     sample_limit_pcm24, compensate_latency, measure_output_peaks=False, reject_clipping=False,
                     include_clipping=False, start_frame=None, frame_count=None, inspect_staged=None, preview=False):
    block_frames = operator.index(block_frames)
    if block_frames <= 0:
        raise ValueError("Block length must be a positive frame count.")
    sample_limit = operator.index(sample_limit)
    if not 0 <= sample_limit <= 32768:
        raise ValueError("PCM16 amplitude limit must be between 0 and 32768.")
    sample_limit_pcm24 = operator.index(sample_limit_pcm24)
    if not 0 <= sample_limit_pcm24 <= 8388608:
        raise ValueError("PCM24 amplitude limit must be between 0 and 8388608.")
    if compensate_latency and requested_tail_frames:
        raise ValueError("Latency compensation retains the source duration.")
    ranged = start_frame is not None or frame_count is not None
    if ranged and (compensate_latency or requested_tail_frames):
        raise ValueError("Frame selection requires a processor without delay compensation or a render tail.")
    if not preview:
        destination = Path(destination)
        if os.path.lexists(destination):
            raise FileExistsError(f"Destination already exists: {destination}")

    with _open_pcm_wav(source, widths) as (original, width, channels, rate):
        source_frames = original.getnframes()
        first, count = resolve_pcm_frame_range(source_frames, start_frame, frame_count)
        tail_frames = requested_tail_frames if source_frames else 0
        output_frames = count + tail_frames
        peaks = [0] * channels if measure_output_peaks else None
        clipped = [0] * channels if include_clipping else None
        writer = (partial(write_pcm16_samples, sample_limit=sample_limit, peaks=peaks, reject_clipping=reject_clipping,
                          clipped_counts=clipped)
                  if width == 2 else
                  partial(write_pcm24_samples, sample_limit=sample_limit_pcm24, peaks=peaks, reject_clipping=reject_clipping,
                          clipped_counts=clipped))
        output_shape = {"channels": channels, "frames": output_frames, "width": min(3, width)}
        target = (_discard_pcm_wav(**output_shape) if preview else
                  _new_pcm_wav(destination, rate=rate, inspect_staged=inspect_staged, **output_shape))
        with target as output:
            with prepare(sample_rate_hz=rate, max_block_frames=block_frames, channels=channels) as processor:
                blocks = _read_pcm_blocks(original, source_frames, width, channels, block_frames)
                if ranged:
                    for block in _read_pcm_blocks(original, first, width, channels, block_frames):
                        processor.process(block)
                    for block in _read_pcm_blocks(original, count, width, channels, block_frames):
                        processor.process(block)
                        writer(output, block)
                    for block in _read_pcm_blocks(original, source_frames - first - count, width, channels, block_frames):
                        processor.process(block)
                elif compensate_latency:
                    _write_aligned_pcm(processor, output, blocks, source_frames, channels, block_frames, writer)
                elif width != 2 or measure_output_peaks or reject_clipping or include_clipping:
                    for block in blocks:
                        processor.process(block)
                        writer(output, block)
                    for start in range(0, tail_frames, block_frames):
                        frames = min(block_frames, tail_frames - start)
                        block = array("f", [0]) * (frames * channels)
                        processor.process(block)
                        writer(output, block)
                else:
                    for block in blocks:
                        write_pcm16_block(processor, output, block, sample_limit)
                    for start in range(0, tail_frames, block_frames):
                        frames = min(block_frames, tail_frames - start)
                        write_pcm16_block(processor, output, array("f", [0]) * (frames * channels), sample_limit)

    result = _wav_result(width, channels, rate, source_frames, output_frames, tail_frames)
    if ranged:
        result.update(startFrame=first, frameCount=count)
    if peaks is not None:
        full_scale = 32768 if width == 2 else 8388608
        result["outputPeakLinear"] = [peak / full_scale for peak in peaks]
    if clipped is not None:
        result["clippedSamples"] = clipped
    return result


def _wav_result(width, channels, rate, source_frames, output_frames, tail_frames):
    result = {"sampleRateHz": rate, "channels": channels, "sourceFrames": source_frames,
              "outputFrames": output_frames, "tailFrames": tail_frames}
    if width != 2:
        result["sampleBits"] = 24
    if width == 4:
        result["sourceContainerBits"] = 32
    return result


def write_pcm16_block(processor, output, block, sample_limit):
    processor.process(block)
    write_pcm16_samples(output, block, sample_limit)


def new_pcm16_wav(destination, *, channels, rate, frames, inspect_staged=None):
    return _new_pcm_wav(destination, channels=channels, rate=rate, frames=frames, width=2,
                        inspect_staged=inspect_staged)


def new_pcm24_wav(destination, *, channels, rate, frames, inspect_staged=None):
    return _new_pcm_wav(destination, channels=channels, rate=rate, frames=frames, width=3,
                        inspect_staged=inspect_staged)


def _pcm_output_size(frames, width, channels):
    size = frames * width * channels
    if 36 + size + size % 2 > 0xFFFFFFFF:
        raise ValueError(f"The output exceeds the PCM{width * 8} RIFF size limit.")
    return size


@contextmanager
def _discard_pcm_wav(*, channels, frames, width):
    expected = _pcm_output_size(frames, width, channels)
    written = 0

    class Output:
        def writeframesraw(self, block):
            nonlocal written
            written += len(block)

    yield Output()
    if written != expected:
        raise ValueError("The preview does not match the declared PCM data size.")


@contextmanager
def _new_pcm_wav(destination, *, channels, rate, frames, width, inspect_staged=None):
    """Publish a WAV only after the writer completes, without replacing a path."""
    destination = Path(destination)
    if os.path.lexists(destination):
        raise FileExistsError(f"Destination already exists: {destination}")
    data_bytes = _pcm_output_size(frames, width, channels)
    pad = data_bytes % 2
    with tempfile.TemporaryDirectory(prefix=".portable-dsp-", dir=destination.parent) as stage:
        candidate = Path(stage) / "output.wav"
        with wave.open(str(candidate), "wb") as output:
            output.setparams((channels, width, rate, frames, "NONE", "not compressed"))
            yield output
        # The wave writer emits a 44-byte PCM header and no alignment byte.
        # It rewrites the frame count on close, so check the staged file size
        # against the original declaration before padding or publishing it.
        if candidate.stat().st_size != 44 + data_bytes:
            raise ValueError("The staged WAV does not match the declared PCM data size.")
        if pad:
            # wave writes the data bytes without RIFF word alignment.
            with candidate.open("r+b") as container:
                container.seek(4)
                container.write(struct.pack("<I", 36 + data_bytes + pad))
                container.seek(0, os.SEEK_END)
                container.write(b"\x00")
        if inspect_staged is not None:
            inspect_staged(candidate)
        if os.name == "nt":
            candidate.rename(destination)
        else:
            os.link(candidate, destination)


def _validate_pcm_chunks(stream, width, channels, rate):
    # wave rounds the frame count down and does not expose the format's valid-bit count.
    offset = stream.tell()
    try:
        stream.seek(4)
        riff_size = stream.read(4)
        if len(riff_size) != 4:
            raise ValueError("Incomplete PCM WAV header.")
        riff_end = 8 + struct.unpack("<I", riff_size)[0]
        stream.seek(12)
        while stream.tell() + 8 <= riff_end:
            header = stream.read(8)
            if len(header) != 8:
                break
            tag, size = struct.unpack("<4sI", header)
            end = stream.tell() + size + size % 2
            if tag == b"data":
                if size % (width * channels):
                    raise ValueError(f"The input WAV ends with a partial PCM{min(width, 3) * 8} frame.")
                return
            if end > riff_end:
                break
            if tag == b"fmt ":
                _validate_pcm_format(stream.read(min(size, 40)), size, width, channels, rate)
            stream.seek(end)
    finally:
        stream.seek(offset)
    raise ValueError("The input WAV has no complete data chunk header.")


def _validate_pcm_format(payload, size, width, channels, rate):
    if len(payload) < 16:
        raise ValueError("Incomplete PCM WAV format chunk.")
    encoding, count, sample_rate, byte_rate, align, bits = struct.unpack_from("<HHIIHH", payload)
    if (count != channels or sample_rate != rate or bits != width * 8
            or align != channels * width or byte_rate != rate * align):
        raise ValueError("Inconsistent PCM WAV format: expected byte-aligned samples and matching frame and byte rates.")
    if encoding == 1 and width in (2, 3):
        return
    if encoding != 0xFFFE or len(payload) < 40 or payload[24:] != _PCM_SUBFORMAT:
        raise ValueError("Expected an integer PCM WAV format matching the supported sample widths.")
    extension, valid = struct.unpack_from("<HH", payload, 16)
    if extension < 22 or size < 18 + extension:
        raise ValueError("Invalid extensible PCM WAV format chunk length.")
    expected_valid = min(width, 3) * 8
    if valid != expected_valid:
        raise ValueError(f"Expected {expected_valid} valid bits in a {bits}-bit PCM WAV container.")


def _read_pcm_frame_bytes(original, source_frames, width, channels, block_frames):
    # wave.readframes returns samples in native byte order.
    low_byte = 0 if sys.byteorder == "little" else 3
    for start in range(0, source_frames, block_frames):
        frames = min(block_frames, source_frames - start)
        raw = original.readframes(frames)
        if len(raw) != frames * width * channels:
            raise ValueError("The input WAV ends before its declared frame count.")
        if width == 4 and any(raw[low_byte::4]):
            raise ValueError("Nonzero padding bits in a 24-in-32 PCM sample.")
        yield raw


def _read_pcm_blocks(original, source_frames, width, channels, block_frames):
    for raw in _read_pcm_frame_bytes(original, source_frames, width, channels, block_frames):
        if width == 2:
            yield array("f", (value / 32768 for (value,) in struct.iter_unpack("=h", raw)))
        elif width == 3:
            yield array("f", (int.from_bytes(raw[index:index + 3], sys.byteorder, signed=True) / 8388608
                              for index in range(0, len(raw), 3)))
        else:
            yield array("f", (value / 2147483648 for (value,) in struct.iter_unpack("=i", raw)))


def _write_aligned_pcm(processor, output, blocks, source_frames, channels, block_frames, write_samples):
    if source_frames == 0:
        return
    latency = processor.latency_frames
    discard = latency

    def write_aligned(block):
        nonlocal discard
        skip = min(discard, len(block) // channels)
        discard -= skip
        if skip * channels < len(block):
            write_samples(output, memoryview(block)[skip * channels:])

    for block in blocks:
        processor.process(block)
        write_aligned(block)
    for start in range(0, latency, block_frames):
        frames = min(block_frames, latency - start)
        tail = array("f", [0]) * (frames * channels)
        if processor.drain(tail) != frames:
            raise RuntimeError("The native processor returned an incomplete latency tail.")
        write_aligned(tail)


def _measure_pcm_peaks(samples, peaks):
    for index, value in enumerate(samples):
        channel = index % len(peaks)
        peaks[channel] = max(peaks[channel], abs(value))
        yield value


def quantize_pcm_samples(block, full_scale, sample_limit, *, clipped_counts=None, reject_clipping=False):
    # Round to nearest with ties away from zero, then apply the signed PCM bounds.
    upper = min(full_scale - 1, sample_limit)
    rounded = (math.trunc(value * full_scale + math.copysign(0.5, value)) for value in block)
    if clipped_counts is not None or reject_clipping:
        rounded = _check_pcm_clipping(rounded, -sample_limit, upper, clipped_counts, reject_clipping)
    return (max(-sample_limit, min(upper, value)) for value in rounded)


def _check_pcm_clipping(samples, lower, upper, counts, reject):
    for index, value in enumerate(samples):
        if value < lower or value > upper:
            if reject:
                raise PcmClippingError("The rendered WAV would exceed the PCM sample range.")
            counts[index % len(counts)] += 1
        yield value


def write_pcm16_samples(output, block, sample_limit=32768, *, peaks=None, observe=None, reject_clipping=False,
                        clipped_counts=None):
    pcm = quantize_pcm_samples(block, 32768, sample_limit, reject_clipping=reject_clipping, clipped_counts=clipped_counts)
    if peaks is not None:
        pcm = _measure_pcm_peaks(pcm, peaks)
    if observe is not None:
        pcm = observe(pcm)
    output.writeframesraw(struct.pack(f"={len(block)}h", *pcm))


def write_pcm24_samples(output, block, sample_limit=8388608, *, peaks=None, observe=None, reject_clipping=False,
                        clipped_counts=None):
    pcm = quantize_pcm_samples(block, 8388608, sample_limit, reject_clipping=reject_clipping, clipped_counts=clipped_counts)
    if peaks is not None:
        pcm = _measure_pcm_peaks(pcm, peaks)
    if observe is not None:
        pcm = observe(pcm)
    output.writeframesraw(b"".join(value.to_bytes(3, sys.byteorder, signed=True) for value in pcm))
