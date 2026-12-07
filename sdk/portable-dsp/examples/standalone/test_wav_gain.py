# SPDX-License-Identifier: MIT
"""Check the installed-library consumer with independent WAV I/O."""

import json
import math
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import uuid
import wave
from unittest.mock import patch
from xml.etree import ElementTree as ET

import wav_gain_local_tool as local_tool


def chunk(tag, payload):
    return tag + struct.pack("<I", len(payload)) + payload + bytes(len(payload) % 2)


def write_pcm24(path, channels, samples, rate=48000):
    align = channels * 3
    fmt = struct.pack("<HHIIHH", 1, channels, rate, rate * align, align, 24)
    pcm = b"".join(sample.to_bytes(3, "little", signed=True) for sample in samples)
    path.write_bytes(chunk(b"RIFF", b"WAVE" + chunk(b"fmt ", fmt) + chunk(b"data", pcm)))


def extensible_wav(channels, width, samples, *, valid_bits=None, mask=None, subtype=1, extra=b"", extension_size=None):
    align = channels * width
    bits = width * 8
    if valid_bits is None:
        valid_bits = bits
    if mask is None:
        mask = {1: 4, 2: 3}[channels]
    subformat = uuid.UUID(f"{subtype:08x}-0000-0010-8000-00aa00389b71").bytes_le
    extension = struct.pack("<HI", valid_bits, mask) + subformat + extra
    if extension_size is None:
        extension_size = len(extension)
    fmt = struct.pack("<HHIIHHH", 0xfffe, channels, 48000, 48000 * align, align, bits, extension_size)
    pcm = b"".join(sample.to_bytes(width, "little", signed=True) for sample in samples)
    return chunk(b"RIFF", b"WAVE" + chunk(b"fmt ", fmt + extension) + chunk(b"data", pcm))


def check_extensible_wave(tool, root):
    for label, channels, width, samples in (
        ("mono16", 1, 2, (-32768, 1, 32767)),
        ("stereo16", 2, 2, (-32768, 32767, 1, -1)),
        ("mono24", 1, 3, (-8388608, 1, 8388607)),
        ("stereo24", 2, 3, (-8388608, 8388607, 1, -1)),
    ):
        source = root / f"extensible-{label}.wav"
        classic = source.with_suffix(".classic.wav")
        original = extensible_wav(channels, width, samples, extra=b"test")
        source.write_bytes(original)
        pcm = b"".join(value.to_bytes(width, "little", signed=True) for value in samples)
        fmt = struct.pack("<HHIIHH", 1, channels, 48000, 48000 * channels * width, channels * width, width * 8)
        classic.write_bytes(chunk(b"RIFF", b"WAVE" + chunk(b"fmt ", fmt) + chunk(b"data", pcm)))
        flags = ("--frames-per-window", "2", "--include-dc-offset", "--include-window-rms")
        assert subprocess.check_output([tool, "--inspect", source, *flags]) == subprocess.check_output(
            [tool, "--inspect", classic, *flags],
        )
        rendered = source.with_suffix(".rendered.wav")
        report = json.loads(subprocess.check_output([tool, source, rendered, "1"]))
        assert report.get("sampleBits", 16) == width * 8 and report["clippedSamples"] == 0
        assert rendered.read_bytes() == classic.read_bytes() and source.read_bytes() == original
        clipped = source.with_suffix(".excerpt.wav")
        subprocess.check_output([tool, "--extract", source, clipped, "1", "1"])
        assert clipped.read_bytes()[44:44 + channels * width] == pcm[channels * width:2 * channels * width]

    # Reusing supported layouts is safe; ambiguous or different speaker assignments must not be relabelled.
    failures = (
        ("unsupported_wave", extensible_wav(1, 3, (), subtype=3)),
        ("unsupported_wave", extensible_wav(1, 4, (), valid_bits=32)),
        ("unsupported_wave", extensible_wav(1, 3, (), valid_bits=20)),
        ("unsupported_wave", extensible_wav(2, 3, (), mask=0)),
        ("unsupported_wave", extensible_wav(2, 3, (), mask=5)),
        ("unsupported_wave", extensible_wav(1, 3, (), mask=1)),
        ("invalid_wave", extensible_wav(1, 3, (), extension_size=21)),
        ("invalid_wave", extensible_wav(1, 3, (), extension_size=23)),
    )
    rejected = root / "extensible-rejected.wav"
    destination = root / "extensible-never-written.wav"
    for code, data in failures:
        rejected.write_bytes(data)
        result = subprocess.run([tool, "--json-errors", rejected, destination, "1"], capture_output=True)
        assert result.returncode == 1 and json.loads(result.stderr)["code"] == code
        assert not destination.exists() and rejected.read_bytes() == data


def check_pcm24_in_32_import(tool, root):
    for operation in ("--describe", "--describe-inspection", "--describe-extraction"):
        descriptor = json.loads(subprocess.check_output([tool, operation]))
        assert descriptor["audio"]["inputOnlyEncodings"] == ["pcm-s24-in-s32le"]
    for label, channels, samples in (
        ("mono", 1, (-8388608, 8388607, 1, -1, 0)),
        ("stereo", 2, (-8388608, 8388607, -1, 1) * 2050),
        ("empty", 1, ()),
    ):
        source = root / f"pcm24-in-32-{label}.wav"
        classic = source.with_suffix(".packed.wav")
        original = extensible_wav(channels, 4, (value * 256 for value in samples), valid_bits=24)
        source.write_bytes(original)
        write_pcm24(classic, channels, samples)
        flags = ("--frames-per-window", "4096", "--include-dc-offset", "--include-mid-side-rms")
        info = json.loads(subprocess.check_output([tool, "--inspect", source, *flags]))
        assert info.pop("sourceContainerBits") == 32
        assert info == json.loads(subprocess.check_output([tool, "--inspect", classic, *flags]))

        for gain in ("1", "0.5", "2"):
            rendered = source.with_suffix(f".gain-{gain}.wav")
            expected = rendered.with_suffix(".expected.wav")
            report = json.loads(subprocess.check_output([tool, source, rendered, gain]))
            packed_report = json.loads(subprocess.check_output([tool, classic, expected, gain]))
            assert report.pop("sourceContainerBits") == 32
            assert report == packed_report and report["sampleBits"] == 24
            assert rendered.read_bytes() == expected.read_bytes() and source.read_bytes() == original
            if gain == "1":
                assert rendered.read_bytes() == classic.read_bytes()

        source_frames = len(samples) // channels
        for start, count in ((0, source_frames), (source_frames, 0), (1, 3)) if source_frames > 3 else ((0, 0),):
            output = source.with_suffix(f".{start}-{count}.wav")
            expected = output.with_suffix(".expected.wav")
            write_pcm24(expected, channels, samples[start * channels:(start + count) * channels])
            report = json.loads(subprocess.check_output([tool, "--extract", source, output, str(start), str(count)]))
            assert report == {
                "operation": "extract", "resultVersion": 1, "sampleRateHz": 48000, "channels": channels,
                "frames": count, "startFrame": start, "sourceFrames": source_frames, "sampleBits": 24,
                "sourceContainerBits": 32,
            }
            assert output.read_bytes() == expected.read_bytes() and source.read_bytes() == original

    source = root / "pcm24-in-32-bad-padding.wav"
    source.write_bytes(extensible_wav(1, 4, (256,) * 8193 + (-255,), valid_bits=24))
    out = root / "pcm24-in-32-refused.wav"
    for operation in (("--inspect", source), ("--extract", source, out, "0", "8194"), (source, out, "1"),
                      ("--fade", source, out, "3", "2"), ("--normalize", source, out, "0.5")):
        denied = subprocess.run([tool, "--json-errors", *operation], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "invalid_wave" and not denied.stdout
        assert not out.exists()


def check_pcm24_inspection(tool, root):
    source = root / "mono24.wav"
    full = 2**23
    write_pcm24(source, 1, (-full, full - 1, 1))
    original = source.read_bytes()
    flags = ("--frames-per-window", "2", "--include-dc-offset", "--include-crest-factor",
             "--include-window-peak-frames", "--include-window-rms")
    measured = json.loads(subprocess.check_output([tool, "--inspect", source, *flags]))
    assert measured["sampleBits"] == 24 and measured["frames"] == 3
    levels, = measured["levels"]
    expected_rms = math.sqrt((full**2 + (full - 1)**2 + 1) / 3) / full
    assert levels == {"peakLinear": 1, "rmsLinear": expected_rms, "dcOffsetLinear": 0,
                      "crestFactorLinear": math.sqrt(full**2 * 3 / (full**2 + (full - 1)**2 + 1))}
    assert measured["windows"][1] == {"startFrame": 2, "frames": 1, "peakLinear": [1 / full],
                                      "rmsLinear": [1 / full], "peakFrames": [2]}
    descriptor = json.loads(subprocess.check_output([tool, "--describe-inspection"]))
    assert descriptor["audio"]["encodings"] == ["pcm-s16le", "pcm-s24le"]
    for command in (("--inspect", source, "--include-pcm16-limits"),
                    ("--inspect", source, "--frames-per-window", "2", "--include-window-pcm16-limits")):
        denied = subprocess.run([tool, "--json-errors", *command], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "unsupported_wave"
        assert source.read_bytes() == original
    partial = root / "partial-frame24.wav"
    body = b"WAVE" + original[12:36] + chunk(b"data", original[44:52])
    partial.write_bytes(chunk(b"RIFF", body))
    rejected = subprocess.run([tool, "--json-errors", "--inspect", partial], capture_output=True)
    assert rejected.returncode == 1 and json.loads(rejected.stderr)["code"] == "invalid_wave"

    # With 2^18 full-scale samples the squared sum reaches 2^64.
    long_source = root / "full-scale24.wav"
    write_pcm24(long_source, 1, (-full,) * (2**18 + 1))
    long_report = json.loads(subprocess.check_output([tool, "--inspect", long_source, "--include-crest-factor"]))
    assert long_report["levels"] == [{"peakLinear": 1, "rmsLinear": 1, "crestFactorLinear": 1}]

    stereo = root / "stereo24.wav"
    write_pcm24(stereo, 2, (full - 1, full - 1) * 4097 + (-full, -full + 1))
    stereo_flags = ("--frames-per-window", "4097", "--include-mid-side-rms", "--include-mid-side-peak-frames",
                    "--include-stereo-similarity",
                    "--include-mid-side-window-rms", "--include-stereo-window-similarity")
    report = json.loads(subprocess.check_output([tool, "--inspect", stereo, *stereo_flags]))
    assert report["frames"] == 4098 and report["midSidePeakFrames"]["sideFrame"] == 4097
    assert report["midSideRms"]["sideLinear"] == math.sqrt(1 / 4098) / (2 * full)
    assert report["windows"][0]["midSideRms"]["sideLinear"] == 0
    assert report["windows"][1]["midSideRms"]["sideLinear"] == 1 / (2 * full)
    assert math.isclose(report["stereoSimilarity"], 1, abs_tol=1e-14)
    subset = json.loads(subprocess.check_output([tool, "--inspect", stereo, "4097", "1", *stereo_flags]))
    assert subset["startFrame"] == 4097 and subset["sourceFrames"] == 4098
    assert subset["levels"][0]["rmsLinear"] == 1 and subset["levels"][1]["peakLinear"] == 1 - 1 / full


def check_pcm24_extraction(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-extraction"]))
    assert descriptor["audio"]["encodings"] == ["pcm-s16le", "pcm-s24le"]
    full = 2**23
    for channels, samples, ranges in (
        (1, (0, -full, full - 1, -1, 1), ((1, 3), (2, 2), (5, 0))),
        (2, (0, -1, full - 1, -full) * 2050, ((1, 4097),)),
    ):
        source = root / f"extract{channels}-source.wav"
        write_pcm24(source, channels, samples)
        original = chunk(b"RIFF", b"WAVE" + chunk(b"JUNK", b"test!") + source.read_bytes()[12:])
        source.write_bytes(original)
        for start, count in ranges:
            extracted = root / f"extract{channels}-{start}-{count}.wav"
            expected = extracted.with_suffix(".expected.wav")
            write_pcm24(expected, channels, samples[start * channels:(start + count) * channels])
            command = [tool, "--json-errors", "--extract", source, extracted, str(start), str(count)]
            assert json.loads(subprocess.check_output(command)) == {
                "operation": "extract", "resultVersion": 1, "sampleRateHz": 48000, "channels": channels,
                "frames": count, "startFrame": start, "sourceFrames": len(samples) // channels, "sampleBits": 24,
            }
            assert extracted.read_bytes() == expected.read_bytes()
            with wave.open(str(extracted), "rb") as audio:
                assert audio.getparams()[:4] == (channels, 3, 48000, count)
                assert audio.readframes(count) == expected.read_bytes()[44:44 + 3 * channels * count]
            denied = subprocess.run(command, capture_output=True)
            assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "output_open"
            assert extracted.read_bytes() == expected.read_bytes()
        missing = root / "out-of-range24.wav"
        rejected = subprocess.run([tool, "--json-errors", "--extract", source, missing,
                                   str(len(samples) // channels), "1"], capture_output=True)
        assert rejected.returncode == 1 and json.loads(rejected.stderr)["code"] == "invalid_frame_range"
        assert not missing.exists() and source.read_bytes() == original


def check_pcm24_gain(tool, root):
    full = 2**23
    source = root / "gain24-mono.wav"
    samples = (-full, full - 1, -1, 1, 0, full // 2, -full // 2)
    write_pcm24(source, 1, samples)
    original = source.read_bytes()
    for label, gain, clipped, expected_samples in (
        ("unity", "1", 0, samples),
        ("half", "0.5", 0, (-4194304, 4194304, -1, 1, 0, 2097152, -2097152)),
        ("double", "2", 3, (-full, full - 1, -2, 2, 0, full - 1, -full)),
        ("mute", "0", 0, (0,) * len(samples)),
        ("maximum", "3.4028234663852886e38", 6, (-full, full - 1, -full, full - 1, 0, full - 1, -full)),
    ):
        output = root / f"gain24-{label}.wav"
        reference = output.with_suffix(".reference.wav")
        write_pcm24(reference, 1, expected_samples)
        report = json.loads(subprocess.check_output([tool, source, output, gain]))
        assert struct.pack("<f", report.pop("linearGain")) == struct.pack("<f", float(gain))
        assert report == {"operation": "gain", "resultVersion": 1, "sampleRateHz": 48000, "channels": 1,
                          "frames": len(samples), "clippedSamples": clipped, "sampleBits": 24}
        assert output.read_bytes() == reference.read_bytes()
        assert source.read_bytes() == original

    stereo = root / "gain24-stereo.wav"
    rendered = root / "gain24-stereo-out.wav"
    write_pcm24(stereo, 2, (-full, full - 1, 1, -1) * 4097)
    result = json.loads(subprocess.check_output([tool, stereo, rendered, "1"]))
    assert result["frames"] == 8194 and result["clippedSamples"] == 0 and result["sampleBits"] == 24
    assert stereo.read_bytes() == rendered.read_bytes()


def check_pcm24_normalization(tool, root):
    full = 2**23
    descriptor = json.loads(subprocess.check_output([tool, "--describe-normalization"]))
    assert descriptor["audio"]["encodings"] == ["pcm-s16le", "pcm-s24le"]
    assert descriptor["audio"]["inputOnlyEncodings"] == ["pcm-s24-in-s32le"]
    for label, channels, samples, target, expected_samples, gain, clips in (
        ("positive", 1, (full // 2,), 1, (full - 1,), 2, 1),
        ("negative", 1, (-full // 2,), 1, (-full,), 2, 0),
        ("quiet", 1, (2, -1), 0.25, (full // 4, -full // 8), full // 8, 0),
        ("silent", 1, (0,), 0.75, (0,), 1, 0),
        ("empty", 2, (), 0.75, (), 1, 0),
        ("stereo", 2, (1, 0) * 4096 + (-full // 2, full // 4), 0.25,
         (1, 0) * 4096 + (-full // 4, full // 8), 0.5, 0),
    ):
        source = root / f"normalize24-{label}.wav"
        output = source.with_suffix(".output.wav")
        expected = source.with_suffix(".expected.wav")
        write_pcm24(source, channels, samples)
        write_pcm24(expected, channels, expected_samples)
        original = source.read_bytes()
        report = json.loads(subprocess.check_output([tool, "--normalize", source, output, str(target)]))
        assert report == {
            "operation": "normalize", "resultVersion": 1, "sampleRateHz": 48000, "channels": channels,
            "frames": len(samples) // channels, "targetPeakLinear": target, "sampleBits": 24,
            "sourcePeakLinear": max(map(abs, samples), default=0) / full,
            "outputPeakLinear": max(map(abs, expected_samples), default=0) / full,
            "linearGain": gain, "clippedSamples": clips,
        }
        assert output.read_bytes() == expected.read_bytes() and source.read_bytes() == original

        padded = source.with_suffix(".in32.wav")
        padded_output = source.with_suffix(".in32-output.wav")
        padded_bytes = extensible_wav(channels, 4, (value * 256 for value in samples), valid_bits=24)
        padded.write_bytes(padded_bytes)
        padded_report = json.loads(subprocess.check_output([tool, "--normalize", padded, padded_output, str(target)]))
        assert padded_report.pop("sourceContainerBits") == 32 and padded_report == report
        assert padded_output.read_bytes() == expected.read_bytes() and padded.read_bytes() == padded_bytes


def check_gain(tool, root, descriptor):
    source = root / "入力.wav"
    output = root / "出力.wav"
    samples = (8192, -4096, 1, -1) * 2050
    with wave.open(str(source), "wb") as stream:
        stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack(f"<{len(samples)}h", *samples))
    original = source.read_bytes()
    # Include an odd-sized unknown chunk to exercise chunk offsets and padding.
    body = original[8:12] + chunk(b"JUNK", b"x") + original[12:]
    original = chunk(b"RIFF", body)
    source.write_bytes(original)
    result = subprocess.run([tool, source, output, "0.5"], check=True, capture_output=True)
    assert json.loads(result.stdout) == {
        "operation": descriptor["operation"], "resultVersion": descriptor["resultVersion"], "linearGain": 0.5,
        "sampleRateHz": 48000, "channels": 2, "frames": 4100, "clippedSamples": 0,
    }
    with wave.open(str(output), "rb") as stream:
        assert stream.getparams()[:4] == (2, 2, 48000, 4100)
        assert stream.readframes(4100) == struct.pack("<hhhh", 4096, -2048, 1, -1) * 2050
    assert source.read_bytes() == original
    unchanged = output.read_bytes()
    for occupied in (source, output):
        assert subprocess.run([tool, source, occupied, "1"], capture_output=True).returncode == 1
    assert source.read_bytes() == original and output.read_bytes() == unchanged

    rejected = root / "rejected.wav"
    for gain in ("-1", "nan", "1junk", "1e99999"):
        assert subprocess.run([tool, source, rejected, gain], capture_output=True).returncode == 1
        assert not rejected.exists()
    source.write_bytes(original[:-1])
    assert subprocess.run([tool, source, rejected, "1"], capture_output=True).returncode == 1
    assert not rejected.exists()


def expected_wav_output(channels):
    return {
        "container": "riff-wave", "encoding": "pcm-s16le", "encodings": ["pcm-s16le", "pcm-s24le"],
        "channels": channels, "waveFormatTag": 1,
        "encodingByInputEncoding": {
            "pcm-s16le": "pcm-s16le", "pcm-s24le": "pcm-s24le", "pcm-s24-in-s32le": "pcm-s24le",
        },
    }


def check_descriptor(tool, root):
    result = subprocess.run([tool, "--describe"], check=True, capture_output=True)
    assert not result.stderr
    descriptor = json.loads(result.stdout)
    max_float32 = struct.unpack("<f", bytes.fromhex("ffff7f7f"))[0]
    parameter = {
        "type": "number", "representation": "float32", "unit": "linear-amplitude",
        "required": True, "minimum": 0, "maximum": max_float32,
    }
    assert descriptor == {
        "descriptorVersion": 1, "operation": "gain", "resultVersion": 1, "errorVersion": 1,
        "audio": {"container": "riff-wave", "encoding": "pcm-s16le", "encodings": ["pcm-s16le", "pcm-s24le"],
                  "inputOnlyEncodings": ["pcm-s24-in-s32le"], "channels": [1, 2],
                  "extensibleChannelMasks": {"1": [4], "2": [3]},
                  "extensibleValidBitsByContainerBits": {"16": [16], "24": [24], "32": [24]}},
        "outputAudio": expected_wav_output([1, 2]),
        "parameters": {"linearGain": parameter},
    }
    source = root / "limits.wav"
    with wave.open(str(source), "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack("<h", 1))
    for label, gain, expected in (("minimum", parameter["minimum"], 0), ("maximum", parameter["maximum"], 32767)):
        output = root / f"{label}.wav"
        subprocess.run([tool, source, output, str(gain)], check=True, capture_output=True)
        with wave.open(str(output), "rb") as stream:
            assert stream.readframes(1) == struct.pack("<h", expected)
    return descriptor


def check_clipping(tool, root):
    source = root / "mono.wav"
    output = root / "clipped.wav"
    with wave.open(str(source), "wb") as stream:
        stream.setparams((1, 2, 44100, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack("<hhh", 20000, -20000, 0))
    result = subprocess.run([tool, source, output, "2"], check=True, capture_output=True)
    assert json.loads(result.stdout)["clippedSamples"] == 2
    with wave.open(str(output), "rb") as stream:
        assert stream.getparams()[:4] == (1, 2, 44100, 3)
        assert stream.readframes(3) == struct.pack("<hhh", 32767, -32768, 0)


def check_external_client(tool, root, descriptor):
    client = [sys.executable, Path(__file__).with_name("wav_gain_client.py"), tool]
    discovery = subprocess.run([*client, "describe"], check=True, capture_output=True)
    assert json.loads(discovery.stdout) == descriptor
    source = root / "limits.wav"
    output = root / "client output.wav"
    render = subprocess.run([*client, "render", source, output, "2"], check=True, capture_output=True)
    assert json.loads(render.stdout) == {
        "operation": "gain", "resultVersion": 1, "linearGain": 2,
        "sampleRateHz": 48000, "channels": 1, "frames": 1, "clippedSamples": 0,
    }
    with wave.open(str(output), "rb") as stream:
        assert stream.readframes(1) == struct.pack("<h", 2)
    original = output.read_bytes()
    rejected = root / "no result.wav"
    malformed = root / "truncated.wav"
    malformed.write_bytes(source.read_bytes()[:-1])
    unsupported = root / "8-bit.wav"
    with wave.open(str(unsupported), "wb") as stream:
        stream.setparams((1, 1, 48000, 0, "NONE", "not compressed"))
        stream.writeframes(bytes([128, 128]))
    for arguments, code in (
        ((source, rejected, "-1"), "invalid_gain"),
        ((root / "absent.wav", rejected, "1"), "input_open"),
        ((malformed, rejected, "1"), "invalid_wave"),
        ((unsupported, rejected, "1"), "unsupported_wave"),
        ((source, output, "1"), "output_open"),
    ):
        result = subprocess.run([*client, "render", *arguments], capture_output=True)
        assert result.returncode == 1 and not result.stdout
        assert json.loads(result.stderr) == {"errorVersion": 1, "code": code}
        assert not rejected.exists()
    assert output.read_bytes() == original
    missing = subprocess.run([*client[:2], root / "missing executable", "describe"], capture_output=True)
    assert missing.returncode == 1 and not missing.stdout
    assert json.loads(missing.stderr) == {"errorVersion": 1, "code": "backend_unavailable"}
    usage = subprocess.run([tool, "--json-errors"], capture_output=True)
    assert usage.returncode == 2 and not usage.stdout
    assert json.loads(usage.stderr) == {"errorVersion": 1, "code": "usage"}


def check_comparison_source_changes(root):
    root = root.resolve()
    before = root / "changing-before.wav"
    after = root / "changing-after.wav"
    summary = {"sampleRateHz": 48000, "channels": 1, "frames": 4}
    arguments = {"before": before.name, "after": after.name, "framesPerWindow": 1}
    for stage, path, remove, expected in (("summary", before, False, []), (0, after, False, [0]),
                                         (2, before, True, [0, 2])):
        write_pcm24(before, 1, [1, 2, 3, 4])
        write_pcm24(after, 1, [2, 4, 6, 8])
        original = path.stat()
        batches = []

        def change():
            if remove:
                path.unlink()
            else:
                write_pcm24(path, 1, [11, 12, 13, 14])
                assert path.stat().st_size == original.st_size
                os.utime(path, ns=(original.st_atime_ns, original.st_mtime_ns + 2_000_000_000))

        def execute(_, directory, request):
            assert directory == root
            if request["method"] == "describe_comparison":
                return {"maxWindows": 2}
            if request["method"] == "inspect":
                if stage == "summary" and request["arguments"]["source"] == after.name:
                    change()
                return summary
            options = request["arguments"]
            if "startFrame" not in options:
                raise local_tool.ToolError("window_limit")
            start = options["startFrame"]
            batches.append(start)
            if stage == start:
                change()
            return summary | {"startFrame": start, "frames": options["frameCount"], "windows": []}

        with patch.object(local_tool, "execute", execute):
            try:
                local_tool.compare_cli(None, root, arguments)
            except local_tool.ToolError as error:
                assert error.code == "input_changed", error
            else:
                raise AssertionError("Expected the batched comparison to reject a changed source.")
        assert batches == expected


def check_local_tool(tool, root, descriptor):
    audio = root / "tool-audio"
    audio.mkdir()
    (audio / "limits.wav").write_bytes((root / "limits.wav").read_bytes())
    adapter = [sys.executable, Path(__file__).with_name("wav_gain_local_tool.py"), tool, audio]

    def request(payload, error=None):
        reply = subprocess.run(adapter, input=json.dumps(payload, ensure_ascii=False).encode("utf-8"), capture_output=True)
        assert not reply.stderr
        body = json.loads(reply.stdout)
        if error:
            assert reply.returncode == 1
            assert body == {"error": {"errorVersion": 1, "code": error}}
            return body
        assert reply.returncode == 0
        return body["result"]

    discovered = request({"method": "describe"})
    assert discovered["audio"] == descriptor["audio"]
    assert discovered["outputAudio"] == descriptor["outputAudio"]
    gain = discovered["inputSchema"]["properties"]["linearGain"]
    assert gain["minimum"] == descriptor["parameters"]["linearGain"]["minimum"]
    assert gain["maximum"] == descriptor["parameters"]["linearGain"]["maximum"]
    destination = "ローカル出力.wav"
    arguments = {"source": "limits.wav", "destination": destination, "linearGain": 2}
    rendered = request({"method": "render", "arguments": arguments})
    assert rendered["artifact"] == {"name": destination, "mediaType": "audio/wav"}
    assert rendered["audioResult"]["frames"] == 1
    output = audio / destination
    with wave.open(str(output), "rb") as stream:
        assert stream.readframes(1) == struct.pack("<h", 2)
    original = output.read_bytes()
    request({"method": "render", "arguments": arguments}, "output_open")
    assert output.read_bytes() == original

    for changed, error in (
        ({"source": "../limits.wav"}, "invalid_audio_name"),
        ({"source": str(root / "limits.wav")}, "invalid_audio_name"),
        ({"destination": "..\\outside.wav"}, "invalid_audio_name"),
        ({"destination": "NUL.wav"}, "invalid_audio_name"),
        ({"source": "missing.wav"}, "input_open"),
        ({"linearGain": True}, "invalid_gain"),
        ({"linearGain": -1}, "invalid_gain"),
        ({"extra": True}, "invalid_request"),
    ):
        request({"method": "render", "arguments": arguments | {"destination": "unused.wav"} | changed}, error)
    if os.name != "nt":
        (audio / "link.wav").symlink_to(root / "limits.wav")
        request({"method": "render", "arguments": arguments | {"source": "link.wav", "destination": "unused.wav"}},
                "invalid_audio_name")
    assert not (audio / "unused.wav").exists()
    assert not (root / "outside.wav").exists()
    inspection = request({"method": "describe_inspection"})
    assert inspection["inputSchema"]["required"] == ["source"]
    assert inspection["inputSchema"]["dependentRequired"]["startFrame"] == ["frameCount"]
    assert inspection["inputSchema"]["properties"]["framesPerWindow"]["minimum"] == 1
    assert inspection["inputSchema"]["properties"]["includeDcOffset"]["type"] == "boolean"
    assert inspection["inputSchema"]["properties"]["includeDcOffset"]["default"] is False
    assert inspection["maxWindows"] == 4096
    measured = request({"method": "inspect", "arguments": {"source": "limits.wav"}})
    assert measured["levels"] == [{"peakLinear": 1 / 32768, "rmsLinear": 1 / 32768}]
    request_args = {"source": "limits.wav", "includeDcOffset": False}
    assert request({"method": "inspect", "arguments": request_args}) == measured
    with_dc = request({"method": "inspect", "arguments": request_args | {"includeDcOffset": True}})
    assert with_dc["levels"] == [measured["levels"][0] | {"dcOffsetLinear": 1 / 32768}]
    request({"method": "inspect", "arguments": request_args | {"includeDcOffset": 1}}, "invalid_request")
    assert inspection["inputSchema"]["properties"]["includePcm16Limits"]["type"] == "boolean"
    assert inspection["inputSchema"]["properties"]["includePcm16Limits"]["default"] is False
    params = request_args | {"includePcm16Limits": True}
    at_limits = request({"method": "inspect", "arguments": params})
    assert at_limits["levels"] == [measured["levels"][0] | {"pcm16Limits": {"negativeSamples": 0, "positiveSamples": 0}}]
    request({"method": "inspect", "arguments": params | {"includePcm16Limits": 1}}, "invalid_request")
    stereo_option = inspection["inputSchema"]["properties"]["includeStereoSimilarity"]
    assert stereo_option["type"] == "boolean" and stereo_option["default"] is False
    assert request({"method": "inspect", "arguments": request_args | {"includeStereoSimilarity": True}}) == (
        measured | {"stereoSimilarity": None}
    )
    request({"method": "inspect", "arguments": request_args | {"includeStereoSimilarity": 1}}, "invalid_request")
    mid_side_option = inspection["inputSchema"]["properties"]["includeMidSideRms"]
    assert mid_side_option["type"] == "boolean" and mid_side_option["default"] is False
    assert request({"method": "inspect", "arguments": request_args | {"includeMidSideRms": True}}) == (
        measured | {"midSideRms": None}
    )
    request({"method": "inspect", "arguments": request_args | {"includeMidSideRms": 1}}, "invalid_request")
    peak_option = inspection["inputSchema"]["properties"]["includeMidSidePeak"]
    assert peak_option["type"] == "boolean" and peak_option["default"] is False
    assert request({"method": "inspect", "arguments": request_args | {"includeMidSidePeak": True}}) == (
        measured | {"midSidePeak": None}
    )
    request({"method": "inspect", "arguments": request_args | {"includeMidSidePeak": 1}}, "invalid_request")
    peak_frames = inspection["inputSchema"]["properties"]["includeMidSidePeakFrames"]
    assert peak_frames["type"] == "boolean" and peak_frames["default"] is False
    assert request({"method": "inspect", "arguments": request_args | {"includeMidSidePeakFrames": True}}) == (
        measured | {"midSidePeakFrames": None}
    )
    request({"method": "inspect", "arguments": request_args | {"includeMidSidePeakFrames": 1}}, "invalid_request")
    envelope = request({"method": "inspect", "arguments": {"source": "limits.wav", "framesPerWindow": 1}})
    assert envelope["windows"] == [{"startFrame": 0, "frames": 1, "peakLinear": [1 / 32768]}]
    window_args = {"source": "limits.wav", "includeMidSideWindowPeaks": True}
    request({"method": "inspect", "arguments": window_args}, "invalid_window_size")
    assert request({"method": "inspect", "arguments": window_args | {"includeMidSideWindowPeaks": False}}) == measured
    mono = request({"method": "inspect", "arguments": window_args | {"framesPerWindow": 1}})
    assert mono["windows"] == [envelope["windows"][0] | {"midSidePeak": None}]
    rms_args = {"source": "limits.wav", "includeMidSideWindowRms": True}
    request({"method": "inspect", "arguments": rms_args}, "invalid_window_size")
    mono = request({"method": "inspect", "arguments": rms_args | {"framesPerWindow": 1}})
    assert mono["windows"] == [envelope["windows"][0] | {"midSideRms": None}]
    similarity_args = {"source": "limits.wav", "includeStereoWindowSimilarity": True}
    request({"method": "inspect", "arguments": similarity_args}, "invalid_window_size")
    mono = request({"method": "inspect", "arguments": similarity_args | {"framesPerWindow": 1}})
    assert mono["windows"] == [envelope["windows"][0] | {"stereoSimilarity": None}]
    dc_args = {"source": "limits.wav", "includeWindowDcOffset": True}
    request({"method": "inspect", "arguments": dc_args}, "invalid_window_size")
    assert request({"method": "inspect", "arguments": dc_args | {"includeWindowDcOffset": False}}) == measured
    mono_dc = request({"method": "inspect", "arguments": dc_args | {"framesPerWindow": 1}})
    assert mono_dc["windows"] == [envelope["windows"][0] | {"dcOffsetLinear": [1 / 32768]}]
    channel_rms_args = {"source": "limits.wav", "includeWindowRms": True}
    request({"method": "inspect", "arguments": channel_rms_args}, "invalid_window_size")
    mono_rms = request({"method": "inspect", "arguments": channel_rms_args | {"framesPerWindow": 1}})
    assert mono_rms["windows"] == [envelope["windows"][0] | {"rmsLinear": [1 / 32768]}]
    window_limits_args = {"source": "limits.wav", "includeWindowPcm16Limits": True}
    request({"method": "inspect", "arguments": window_limits_args}, "invalid_window_size")
    mono_limits = request({"method": "inspect", "arguments": window_limits_args | {"framesPerWindow": 1}})
    assert mono_limits["windows"] == [envelope["windows"][0] | {
        "pcm16Limits": [{"negativeSamples": 0, "positiveSamples": 0}],
    }]
    peak_frame_args = {"source": "limits.wav", "includeWindowPeakFrames": True}
    request({"method": "inspect", "arguments": peak_frame_args}, "invalid_window_size")
    mono_frames = request({"method": "inspect", "arguments": peak_frame_args | {"framesPerWindow": 1}})
    assert mono_frames["windows"] == [envelope["windows"][0] | {"peakFrames": [0]}]
    request({"method": "inspect", "arguments": {"source": "limits.wav", "framesPerWindow": True}},
            "invalid_window_size")
    empty = request({"method": "inspect", "arguments": {"source": "limits.wav", "startFrame": 1, "frameCount": 0}})
    assert empty["frames"] == 0 and empty["startFrame"] == 1 and empty["sourceFrames"] == 1
    for invalid in ({"startFrame": 0}, {"startFrame": True, "frameCount": 0}, {"startFrame": 0, "frameCount": 1.0}):
        request({"method": "inspect", "arguments": {"source": "limits.wav", **invalid}}, "invalid_frame_range")
    request({"method": "inspect", "arguments": {"source": "limits.wav", "destination": "unused.wav"}},
            "invalid_request")
    assert not (audio / "unused.wav").exists()
    compare_tool = request({"method": "describe_comparison"})
    assert compare_tool["inputSchema"]["required"] == ["before", "after", "framesPerWindow"]
    assert "includeDcOffset" not in compare_tool["inputSchema"]["properties"]
    assert "includePcm16Limits" not in compare_tool["inputSchema"]["properties"]
    assert "includeStereoSimilarity" not in compare_tool["inputSchema"]["properties"]
    assert "includeMidSideRms" not in compare_tool["inputSchema"]["properties"]
    assert "includeMidSidePeak" not in compare_tool["inputSchema"]["properties"]
    assert "includeMidSidePeakFrames" not in compare_tool["inputSchema"]["properties"]
    assert compare_tool["inputSchema"]["properties"]["includeMidSideWindowPeaks"]["default"] is False
    assert compare_tool["inputSchema"]["properties"]["includeMidSideWindowRms"]["default"] is False
    assert compare_tool["inputSchema"]["properties"]["includeStereoWindowSimilarity"]["default"] is False
    assert compare_tool["inputSchema"]["properties"]["includeWindowDcOffset"]["default"] is False
    assert compare_tool["inputSchema"]["properties"]["includeWindowRms"]["default"] is False
    assert compare_tool["inputSchema"]["properties"]["includeWindowPcm16Limits"]["default"] is False
    assert compare_tool["inputSchema"]["properties"]["includeWindowPeakFrames"]["default"] is False
    inputs = {"before": "limits.wav", "after": destination, "framesPerWindow": 1}
    compared = request({"method": "compare", "arguments": inputs})
    assert compared["windows"] == [{
        "startFrame": 0, "frames": 1, "beforePeakLinear": [1 / 32768], "afterPeakLinear": [2 / 32768],
        "peakDeltaLinear": [1 / 32768],
    }]
    rms = request({"method": "compare", "arguments": inputs | {"includeRms": True}})
    assert rms["windows"] == compared["windows"]
    assert rms["beforeRmsLinear"] == [1 / 32768] and rms["afterRmsLinear"] == [2 / 32768]
    assert rms["rmsDeltaLinear"] == [1 / 32768]
    window_rms = request({"method": "compare", "arguments": inputs | {"includeRms": True, "includeWindowRms": True}})
    assert window_rms["windows"] == [compared["windows"][0] | {
        "beforeRmsLinear": [1 / 32768], "afterRmsLinear": [2 / 32768], "rmsDeltaLinear": [1 / 32768],
    }]
    assert window_rms["rmsDeltaLinear"] == rms["rmsDeltaLinear"]
    files_before = {path.name: path.read_bytes() for path in audio.iterdir() if not path.is_symlink()}
    cli = [*adapter, "compare", "limits.wav", destination, "--frames-per-window", "1"]
    description = subprocess.check_output([*adapter, "describe-comparison"], stdin=subprocess.DEVNULL)
    assert json.loads(description) == {"result": compare_tool}
    command = [*cli, "--start-frame", "0", "--frame-count", "1", "--include-rms", "--include-window-rms"]
    result = subprocess.check_output(command, stdin=subprocess.DEVNULL)
    expected = request({"method": "compare", "arguments": inputs | {
        "startFrame": 0, "frameCount": 1, "includeRms": True, "includeWindowRms": True,
    }})
    assert json.loads(result) == {"result": expected}
    invalid = subprocess.run([*cli, "--start-frame", "0"], stdin=subprocess.DEVNULL, capture_output=True)
    assert invalid.returncode == 1 and not invalid.stderr
    assert json.loads(invalid.stdout) == {"error": {"errorVersion": 1, "code": "invalid_frame_range"}}
    assert {path.name: path.read_bytes() for path in audio.iterdir() if not path.is_symlink()} == files_before

    window_limit = compare_tool["maxWindows"]
    start = 3
    count = 2 * window_limit + 1
    for name, value in (("long-before.wav", 100), ("long-after.wav", 200)):
        with wave.open(str(audio / name), "wb") as stream:
            stream.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
            stream.writeframes(bytes((start + count - 1) * 2) + struct.pack("<h", value))
    long_inputs = {"before": "long-before.wav", "after": "long-after.wav", "startFrame": start,
                   "frameCount": count, "framesPerWindow": 2, "includeRms": True, "includeWindowRms": True}
    request({"method": "compare", "arguments": long_inputs}, "window_limit")
    long_cli = [*adapter, "compare", long_inputs["before"], long_inputs["after"], "--frames-per-window", "2",
                "--include-rms", "--include-window-rms"]
    result = json.loads(subprocess.check_output([
        *long_cli, "--start-frame", str(start), "--frame-count", str(count),
    ], stdin=subprocess.DEVNULL))["result"]
    assert (result["startFrame"], result["frames"], result["framesPerWindow"]) == (start, count, 2)
    assert [(item["startFrame"], item["frames"]) for item in result["windows"]] == [
        (start + offset, min(2, count - offset)) for offset in range(0, count, 2)
    ]
    last = result["windows"][-1]
    assert last["afterPeakLinear"] == last["afterRmsLinear"] == [200 / 32768]
    whole_rms = request({"method": "compare", "arguments": long_inputs | {"framesPerWindow": count}})
    for key in ("beforeRmsLinear", "afterRmsLinear", "rmsDeltaLinear"):
        assert result[key] == whole_rms[key]
    summary_cli = [*adapter, "compare", long_inputs["before"], long_inputs["after"], "--summary-only"]
    summary = json.loads(subprocess.check_output([
        *summary_cli, "--start-frame", str(start), "--frame-count", str(count),
    ], stdin=subprocess.DEVNULL))["result"]
    assert summary == {
        "operation": "comparePeaksSummary", "resultVersion": 1, "startFrame": start,
        "frames": count, "sampleRateHz": 48000, "channels": 1,
    } | {key: whole_rms[key] for key in ("beforeRmsLinear", "afterRmsLinear", "rmsDeltaLinear")} | {
        key: whole_rms["windows"][0][key] for key in ("beforePeakLinear", "afterPeakLinear", "peakDeltaLinear")
    }
    summary_tool = request({"method": "describe_comparison_summary"})
    assert summary_tool["name"] == "portable_dsp_wav_compare_summary"
    assert summary_tool["inputSchema"]["required"] == ["before", "after"]
    summary_args = {key: long_inputs[key] for key in ("before", "after", "startFrame", "frameCount")}
    assert request({"method": "compare_summary", "arguments": summary_args}) == summary
    request({"method": "compare_summary", "arguments": summary_args | {"framesPerWindow": 1}}, "invalid_request")
    request({"method": "compare_summary", "arguments": {"before": summary_args["before"]}}, "invalid_request")
    empty_summary = json.loads(subprocess.check_output([
        *summary_cli, "--start-frame", str(start + count), "--frame-count", "0",
    ], stdin=subprocess.DEVNULL))["result"]
    assert empty_summary["frames"] == 0 and empty_summary["peakDeltaLinear"] == empty_summary["rmsDeltaLinear"] == [0]
    whole_summary = json.loads(subprocess.check_output(summary_cli, stdin=subprocess.DEVNULL))["result"]
    assert (whole_summary["startFrame"], whole_summary["frames"]) == (0, start + count)
    invalid_summary = subprocess.run([*summary_cli, "--frames-per-window", "2"],
                                     capture_output=True, stdin=subprocess.DEVNULL)
    assert invalid_summary.returncode == 2 and not invalid_summary.stdout
    full = json.loads(subprocess.check_output(long_cli, stdin=subprocess.DEVNULL))["result"]
    assert (full["startFrame"], full["frames"], len(full["windows"])) == (0, start + count, window_limit + 2)
    mismatch = subprocess.run([*adapter, "compare", "long-before.wav", "limits.wav", "--frames-per-window", "2"],
                              stdin=subprocess.DEVNULL, capture_output=True)
    assert mismatch.returncode == 1 and not mismatch.stderr
    assert json.loads(mismatch.stdout) == {"error": {"errorVersion": 1, "code": "incompatible_inspections"}}
    request({"method": "compare", "arguments": inputs | {"includeWindowRms": 1}}, "invalid_request")
    dc = request({"method": "compare", "arguments": inputs | {"includeWindowDcOffset": True}})
    assert dc["windows"] == [compared["windows"][0] | {
        "beforeDcOffsetLinear": [1 / 32768], "afterDcOffsetLinear": [2 / 32768], "dcOffsetDeltaLinear": [1 / 32768],
    }]
    request({"method": "compare", "arguments": inputs | {"includeWindowDcOffset": 1}}, "invalid_request")
    zero = [{"negativeSamples": 0, "positiveSamples": 0}]
    limits = request({"method": "compare", "arguments": inputs | {"includeWindowPcm16Limits": True}})
    assert limits["windows"] == [compared["windows"][0] | {
        "beforePcm16Limits": zero, "afterPcm16Limits": zero, "pcm16LimitsDelta": zero,
    }]
    request({"method": "compare", "arguments": inputs | {"includeWindowPcm16Limits": 1}}, "invalid_request")
    frames = request({"method": "compare", "arguments": inputs | {"includeWindowPeakFrames": True}})
    assert frames["windows"] == [compared["windows"][0] | {
        "beforePeakFrames": [0], "afterPeakFrames": [0], "peakFrameDelta": [0],
    }]
    request({"method": "compare", "arguments": inputs | {"includeWindowPeakFrames": 1}}, "invalid_request")
    similarity = request({"method": "compare", "arguments": inputs | {"includeStereoWindowSimilarity": True}})
    assert similarity["windows"] == [compared["windows"][0] | {
        "beforeStereoSimilarity": None, "afterStereoSimilarity": None, "stereoSimilarityDelta": None,
    }]
    request({"method": "compare", "arguments": inputs | {"includeStereoWindowSimilarity": 1}}, "invalid_request")
    mid_side = request({"method": "compare", "arguments": inputs | {"includeMidSideWindowRms": True}})
    assert mid_side["windows"] == [compared["windows"][0] | {
        "beforeMidSideRms": None, "afterMidSideRms": None, "midSideRmsDelta": None,
    }]
    request({"method": "compare", "arguments": inputs | {"includeMidSideWindowRms": 1}}, "invalid_request")
    mid_side = request({"method": "compare", "arguments": inputs | {"includeMidSideWindowPeaks": True}})
    assert mid_side["windows"] == [compared["windows"][0] | {
        "beforeMidSidePeak": None, "afterMidSidePeak": None, "midSidePeakDelta": None,
    }]
    request({"method": "compare", "arguments": inputs | {"includeMidSideWindowPeaks": 1}}, "invalid_request")
    request({"method": "compare", "arguments": inputs | {"includeRms": 1}}, "invalid_request")
    request({"method": "compare", "arguments": inputs | {"includeDcOffset": True}}, "invalid_request")
    request({"method": "compare", "arguments": inputs | {"after": "../limits.wav"}}, "invalid_audio_name")
    with wave.open(str(audio / "other-rate.wav"), "wb") as stream:
        stream.setparams((1, 2, 44100, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack("<h", 2))
    request({"method": "compare", "arguments": inputs | {"after": "other-rate.wav"}}, "incompatible_inspections")
    extraction = request({"method": "describe_extraction"})
    assert extraction["inputSchema"]["required"] == ["source", "destination", "startFrame", "frameCount"]
    selection = {"source": "limits.wav", "destination": "抜粋.wav", "startFrame": 0, "frameCount": 1}
    excerpt = request({"method": "extract", "arguments": selection})
    assert excerpt["artifact"] == {"name": "抜粋.wav", "mediaType": "audio/wav"}
    with wave.open(str(audio / "抜粋.wav"), "rb") as stream:
        assert stream.readframes(1) == struct.pack("<h", 1)
    request({"method": "extract", "arguments": selection}, "output_open")
    request({"method": "extract", "arguments": selection | {"destination": "../unscoped.wav"}}, "invalid_audio_name")
    request({"method": "extract", "arguments": selection | {"destination": "invalid.wav", "frameCount": 2}},
            "invalid_frame_range")
    assert not (audio / "invalid.wav").exists() and not (root / "unscoped.wav").exists()
    normalization = request({"method": "describe_normalization"})
    assert normalization["inputSchema"]["required"] == ["source", "destination", "targetPeakLinear"]
    arguments = {"source": "limits.wav", "destination": "正規化.wav", "targetPeakLinear": 0.5}
    normalized = request({"method": "normalize", "arguments": arguments})
    assert normalized["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
    assert normalized["audioResult"] == {
        "operation": "normalize", "resultVersion": 1, "sampleRateHz": 48000, "channels": 1, "frames": 1,
        "targetPeakLinear": 0.5, "sourcePeakLinear": 1 / 32768, "outputPeakLinear": 0.5,
        "linearGain": 16384, "clippedSamples": 0,
    }
    with wave.open(str(audio / arguments["destination"]), "rb") as stream:
        assert stream.readframes(1) == struct.pack("<h", 16384)
    request({"method": "normalize", "arguments": arguments}, "output_open")
    request({"method": "normalize", "arguments": arguments | {"destination": "../outside.wav"}}, "invalid_audio_name")
    for invalid in (True, "0.5", -0.1, 1.01):
        request({"method": "normalize", "arguments": arguments | {"targetPeakLinear": invalid}}, "invalid_target_peak")
    assert not (root / "outside.wav").exists()

    fade = request({"method": "describe_fade"})
    assert fade["inputSchema"]["required"] == ["source", "destination", "fadeInFrames", "fadeOutFrames"]
    assert fade["inputSchema"]["properties"]["fadeInFrames"]["not"] == {"const": 1}
    arguments = {"source": "limits.wav", "destination": "フェード.wav", "fadeInFrames": 0, "fadeOutFrames": 0}
    for bad_count in (1, 2, True, -1):
        request({"method": "fade", "arguments": arguments | {"fadeInFrames": bad_count}}, "invalid_fade_frames")
    assert not (audio / arguments["destination"]).exists()
    request({"method": "fade", "arguments": arguments | {"destination": "../outside.wav"}}, "invalid_audio_name")
    faded = request({"method": "fade", "arguments": arguments})
    assert faded["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
    assert faded["audioResult"]["outputPeakLinear"] == 1 / 32768
    with wave.open(str(audio / arguments["destination"]), "rb") as stream:
        assert stream.readframes(1) == struct.pack("<h", 1)
    request({"method": "fade", "arguments": arguments}, "output_open")
    assert not (root / "outside.wav").exists()

    downmix = request({"method": "describe_downmix"})
    assert downmix["inputSchema"]["required"] == ["source", "destination"]
    assert downmix["audio"]["channels"] == [2] and downmix["outputAudio"]["channels"] == [1]
    stereo = audio / "stereo.wav"
    with wave.open(str(stereo), "wb") as stream:
        stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack("<4h", 2000, 2001, -10000, 10000))
    stereo_bytes = stereo.read_bytes()
    arguments = {"source": stereo.name, "destination": "モノラル.wav"}
    request({"method": "downmix", "arguments": arguments | {"source": "limits.wav"}}, "unsupported_wave")
    request({"method": "downmix", "arguments": arguments | {"destination": "../outside.wav"}}, "invalid_audio_name")
    mixed = request({"method": "downmix", "arguments": arguments})
    assert mixed["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
    assert mixed["audioResult"] == {
        "operation": "downmix", "resultVersion": 1, "sampleRateHz": 48000, "sourceChannels": 2, "channels": 1,
        "frames": 2, "outputPeakLinear": 2001 / 32768,
    }
    mixed_path = audio / arguments["destination"]
    with wave.open(str(mixed_path), "rb") as stream:
        assert stream.getparams()[:4] == (1, 2, 48000, 2)
        assert stream.readframes(2) == struct.pack("<2h", 2001, 0)
    mixed_bytes = mixed_path.read_bytes()
    request({"method": "downmix", "arguments": arguments}, "output_open")
    assert mixed_path.read_bytes() == mixed_bytes and stereo.read_bytes() == stereo_bytes
    assert not (root / "outside.wav").exists()

    selection = request({"method": "describe_channel_selection"})
    assert selection["inputSchema"]["required"] == ["source", "destination", "sourceChannel"]
    assert selection["inputSchema"]["properties"]["sourceChannel"]["enum"] == ["left", "right"]
    arguments = {"source": stereo.name, "destination": "右.wav", "sourceChannel": "right"}
    request({"method": "selectChannel", "arguments": arguments | {"sourceChannel": 1}}, "invalid_channel")
    request({"method": "selectChannel", "arguments": arguments | {"destination": "../outside.wav"}},
            "invalid_audio_name")
    selected = request({"method": "selectChannel", "arguments": arguments})
    assert selected["artifact"] == {"name": "右.wav", "mediaType": "audio/wav"}
    assert selected["audioResult"] == {
        "operation": "selectChannel", "resultVersion": 1, "sampleRateHz": 48000, "sourceChannels": 2, "channels": 1,
        "frames": 2, "sourceChannel": "right", "outputPeakLinear": 10000 / 32768,
    }
    with wave.open(str(audio / "右.wav"), "rb") as stream:
        assert stream.getparams()[:4] == (1, 2, 48000, 2)
        assert stream.readframes(2) == struct.pack("<2h", 2001, 10000)
    request({"method": "selectChannel", "arguments": arguments}, "output_open")
    assert stereo.read_bytes() == stereo_bytes and not (root / "outside.wav").exists()

    polarity = request({"method": "describe_polarity"})
    assert polarity["inputSchema"]["required"] == ["source", "destination", "sourceChannel"]
    assert polarity["inputSchema"]["properties"]["sourceChannel"]["enum"] == ["all", "left", "right"]
    arguments = {"source": stereo.name, "destination": "極性反転.wav", "sourceChannel": "right"}
    inversion = {"method": "invertPolarity", "arguments": arguments}
    request(inversion | {"arguments": arguments | {"sourceChannel": "middle"}}, "invalid_channel")
    request(inversion | {"arguments": arguments | {"destination": "../outside.wav"}}, "invalid_audio_name")
    inverted = request(inversion)
    assert inverted["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
    assert inverted["audioResult"] == {
        "operation": "invertPolarity", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2,
        "frames": 2, "sourceChannel": "right", "saturatedSamples": 0,
    }
    with wave.open(str(audio / arguments["destination"]), "rb") as stream:
        assert stream.getparams()[:4] == (2, 2, 48000, 2)
        assert stream.readframes(2) == struct.pack("<4h", 2000, -2001, -10000, -10000)
    request(inversion, "output_open")
    assert stereo.read_bytes() == stereo_bytes and not (root / "outside.wav").exists()

    join = request({"method": "describe_stereo_join"})
    assert join["inputSchema"]["required"] == ["left", "right", "destination"]
    assert join["audio"]["channels"] == [1] and join["outputAudio"]["channels"] == [2]
    assert join["inputCompatibility"] == {
        "equal": ["sampleRateHz", "sampleBits", "frames"], "defaults": {"sampleBits": 16},
    }
    arguments = {"left": mixed_path.name, "right": "右.wav", "destination": "結合.wav"}
    for name in ("left", "right"):
        request({"method": "joinStereo", "arguments": arguments | {name: "../outside.wav"}}, "invalid_audio_name")
    request({"method": "joinStereo", "arguments": arguments | {"right": "limits.wav"}}, "incompatible_waves")
    assert not (audio / "結合.wav").exists()
    joined = request({"method": "joinStereo", "arguments": arguments})
    assert joined["artifact"] == {"name": "結合.wav", "mediaType": "audio/wav"}
    assert joined["audioResult"] == {
        "operation": "joinStereo", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 2,
    }
    with wave.open(str(audio / "結合.wav"), "rb") as stream:
        assert stream.getparams()[:4] == (2, 2, 48000, 2)
        assert stream.readframes(2) == struct.pack("<4h", 2001, 2001, 0, 10000)
    request({"method": "joinStereo", "arguments": arguments}, "output_open")

    concatenate = request({"method": "describe_concatenation"})
    assert concatenate["inputSchema"]["required"] == ["first", "second", "destination"]
    assert concatenate["inputCompatibility"] == {
        "equal": ["sampleRateHz", "sampleBits", "channels"], "defaults": {"sampleBits": 16},
    }
    empty = audio / "連結-空.wav"
    with wave.open(str(empty), "wb") as stream:
        stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    arguments = {"first": empty.name, "second": stereo.name, "destination": "連結.wav"}
    request({"method": "concatenate", "arguments": arguments | {"second": "../outside.wav"}}, "invalid_audio_name")
    request({"method": "concatenate", "arguments": arguments | {"second": mixed_path.name}}, "incompatible_waves")
    assert not (audio / arguments["destination"]).exists()
    appended = request({"method": "concatenate", "arguments": arguments})
    assert appended["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
    assert appended["audioResult"] == {
        "operation": "concatenate", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2,
        "frames": 2, "firstFrames": 0, "secondFrames": 2,
    }
    with wave.open(str(audio / arguments["destination"]), "rb") as stream:
        assert stream.getparams()[:4] == (2, 2, 48000, 2)
        assert stream.readframes(2) == struct.pack("<4h", 2000, 2001, -10000, 10000)
    request({"method": "concatenate", "arguments": arguments}, "output_open")

    reverse = request({"method": "describe_reverse"})
    assert reverse["inputSchema"]["required"] == ["source", "destination"]
    assert reverse["audio"]["channels"] == [1, 2]
    arguments = {"source": stereo.name, "destination": "逆順.wav"}
    request({"method": "reverse", "arguments": arguments | {"source": "../outside.wav"}}, "invalid_audio_name")
    request({"method": "reverse", "arguments": arguments | {"destination": "../outside.wav"}}, "invalid_audio_name")
    reversed_audio = request({"method": "reverse", "arguments": arguments})
    assert reversed_audio["audioResult"] == {
        "operation": "reverse", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 2,
    }
    assert reversed_audio["artifact"] == {"name": "逆順.wav", "mediaType": "audio/wav"}
    retry = {"source": reversed_audio["artifact"]["name"], "destination": "復元.wav"}
    restored = request({"method": "reverse", "arguments": retry})
    assert restored["audioResult"] == reversed_audio["audioResult"]
    assert (audio / restored["artifact"]["name"]).read_bytes() == stereo_bytes
    request({"method": "reverse", "arguments": arguments}, "output_open")
    assert stereo.read_bytes() == stereo_bytes and not (root / "outside.wav").exists()

    padding = request({"method": "describe_padding"})
    assert padding["inputSchema"]["required"] == ["source", "destination", "prefixFrames", "suffixFrames"]
    arguments = {"source": stereo.name, "destination": "無音付き.wav", "prefixFrames": 1, "suffixFrames": 2}
    for invalid in (True, 1.5, -1, 4294967296):
        request({"method": "padSilence", "arguments": arguments | {"prefixFrames": invalid}}, "invalid_padding_frames")
    request({"method": "padSilence", "arguments": arguments | {"suffixFrames": 4294967295}}, "output_limit")
    assert not (audio / arguments["destination"]).exists()
    request({"method": "padSilence", "arguments": arguments | {"destination": "../outside.wav"}}, "invalid_audio_name")
    padded = request({"method": "padSilence", "arguments": arguments})
    assert padded["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
    assert padded["audioResult"] == {
        "operation": "padSilence", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2,
        "frames": 5, "sourceFrames": 2, "prefixFrames": 1, "suffixFrames": 2,
    }
    output = audio / padded["artifact"]["name"]
    with wave.open(str(output), "rb") as stream:
        assert stream.getparams()[:4] == (2, 2, 48000, 5)
        assert stream.readframes(5) == bytes(4) + struct.pack("<4h", 2000, 2001, -10000, 10000) + bytes(8)
    padded_bytes = output.read_bytes()
    request({"method": "padSilence", "arguments": arguments}, "output_open")
    assert output.read_bytes() == padded_bytes and stereo.read_bytes() == stereo_bytes

    correction = request({"method": "describe_dc_removal"})
    assert correction["inputSchema"]["required"] == ["source", "destination"]
    assert correction["audio"]["channels"] == [1, 2]
    mono = audio / "biased.wav"
    with wave.open(str(mono), "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack("<4h", 1, 2, 3, 4))
    mono_bytes = mono.read_bytes()
    arguments = {"source": mono.name, "destination": "補正済み.wav"}
    request({"method": "removeDcOffset", "arguments": arguments | {"destination": "../outside.wav"}},
            "invalid_audio_name")
    result = request({"method": "removeDcOffset", "arguments": arguments})
    assert result["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
    assert result["audioResult"] == {
        "operation": "removeDcOffset", "resultVersion": 1, "sampleRateHz": 48000, "channels": 1, "frames": 4,
        "sourceDcOffsetLinear": [5 / 65536], "outputDcOffsetLinear": [0], "clippedSamples": 0,
    }
    path = audio / arguments["destination"]
    with wave.open(str(path), "rb") as stream:
        assert stream.getparams()[:4] == (1, 2, 48000, 4)
        assert stream.readframes(4) == struct.pack("<4h", -2, -1, 1, 2)
    output_bytes = path.read_bytes()
    request({"method": "removeDcOffset", "arguments": arguments}, "output_open")
    assert path.read_bytes() == output_bytes and mono.read_bytes() == mono_bytes
    assert not (root / "outside.wav").exists()

    trim = request({"method": "describe_trim"})
    assert trim["inputSchema"]["required"] == ["source", "destination", "thresholdLinear"]
    threshold = trim["inputSchema"]["properties"]["thresholdLinear"]
    assert threshold["type"] == "number" and threshold["minimum"] == 0 and threshold["maximum"] == 1
    arguments = {"source": stereo.name, "destination": "トリム.wav", "thresholdLinear": 0.125}
    for value in (True, -0.01, 1.01, "0.125"):
        request({"method": "trim", "arguments": arguments | {"thresholdLinear": value}}, "invalid_threshold")
    assert not (audio / arguments["destination"]).exists()
    request({"method": "trim", "arguments": arguments | {"destination": "../outside.wav"}}, "invalid_audio_name")
    result = request({"method": "trim", "arguments": arguments})
    assert result["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
    assert result["audioResult"] == {
        "operation": "trim", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 1,
        "startFrame": 1, "sourceFrames": 2, "thresholdLinear": 0.125,
    }
    path = audio / arguments["destination"]
    with wave.open(str(path), "rb") as stream:
        assert stream.getparams()[:4] == (2, 2, 48000, 1)
        assert stream.readframes(1) == struct.pack("<2h", -10000, 10000)
    output_bytes = path.read_bytes()
    request({"method": "trim", "arguments": arguments}, "output_open")
    assert path.read_bytes() == output_bytes and stereo.read_bytes() == stereo_bytes


def check_inspection(tool, root):
    path = root / "measure.wav"
    samples = (16384, -32768, -16384, 0, 0, 0, 0, 0)
    with wave.open(str(path), "wb") as stream:
        stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack("<8h", *samples) * 1025)
    original = path.read_bytes()
    measured = json.loads(subprocess.check_output([tool, "--inspect", path]))
    assert {k: v for k, v in measured.items() if k != "levels"} == {
        "operation": "inspect", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 4100,
    }
    left, right = measured["levels"]
    assert left["peakLinear"] == 0.5 and math.isclose(left["rmsLinear"], math.sqrt(0.125), rel_tol=1e-15)
    assert right == {"peakLinear": 1, "rmsLinear": 0.5}
    selected = json.loads(subprocess.check_output([tool, "--inspect", path, "4095", "3"]))
    assert selected["startFrame"] == 4095 and selected["sourceFrames"] == 4100 and selected["frames"] == 3
    left, right = selected["levels"]
    assert left["peakLinear"] == 0.5 and math.isclose(left["rmsLinear"], math.sqrt(1 / 6), rel_tol=1e-15)
    assert right["peakLinear"] == 1 and math.isclose(right["rmsLinear"], math.sqrt(1 / 3), rel_tol=1e-15)
    envelope = json.loads(subprocess.check_output([tool, "--inspect", path, "4095", "5", "--frames-per-window", "2"]))
    assert envelope["framesPerWindow"] == 2 and envelope["frames"] == 5
    assert envelope["windows"] == [
        {"startFrame": 4095, "frames": 2, "peakLinear": [0.5, 1]},
        {"startFrame": 4097, "frames": 2, "peakLinear": [0.5, 0]},
        {"startFrame": 4099, "frames": 1, "peakLinear": [0, 0]},
    ]
    check_preview(root, envelope)
    check_preview_comparison(tool, root, path, envelope)
    # One window spans the file reader's internal 4096-stereo-frame block.
    spans_block = json.loads(subprocess.check_output([tool, "--inspect", path, "--frames-per-window", "4097"]))
    assert spans_block["windows"] == [
        {"startFrame": 0, "frames": 4097, "peakLinear": [0.5, 1]},
        {"startFrame": 4097, "frames": 3, "peakLinear": [0.5, 0]},
    ]
    empty_envelope = json.loads(
        subprocess.check_output([tool, "--inspect", path, "4100", "0", "--frames-per-window", "1"])
    )
    assert empty_envelope["windows"] == []
    for width, code in (("0", "invalid_window_size"), ("1", "window_limit")):
        rejected = subprocess.run([tool, "--json-errors", "--inspect", path, "--frames-per-window", width],
                                  capture_output=True)
        assert rejected.returncode == 1 and not rejected.stdout
        assert json.loads(rejected.stderr) == {"errorVersion": 1, "code": code}
    empty_tail = json.loads(subprocess.check_output([tool, "--inspect", path, "4100", "0"]))
    assert empty_tail["frames"] == 0 and empty_tail["startFrame"] == empty_tail["sourceFrames"] == 4100
    assert empty_tail["levels"] == [{"peakLinear": 0, "rmsLinear": 0}] * 2
    for start, length in (("4100", "1"), ("4101", "0"), ("4095", "6"), ("-1", "1"), ("0", "4294967296")):
        rejected = subprocess.run([tool, "--json-errors", "--inspect", path, start, length], capture_output=True)
        assert rejected.returncode == 1 and not rejected.stdout
        assert json.loads(rejected.stderr) == {"errorVersion": 1, "code": "invalid_frame_range"}
    assert path.read_bytes() == original
    check_extraction(tool, root, path)
    with wave.open(str(path), "wb") as stream:
        stream.setparams((1, 2, 44100, 0, "NONE", "not compressed"))
    empty = json.loads(subprocess.check_output([tool, "--inspect", path]))
    assert empty["frames"] == 0 and empty["levels"] == [{"peakLinear": 0, "rmsLinear": 0}]
    path.write_bytes(original[:-1])
    rejected = subprocess.run([tool, "--json-errors", "--inspect", path], capture_output=True)
    assert rejected.returncode == 1 and not rejected.stdout
    assert json.loads(rejected.stderr) == {"errorVersion": 1, "code": "invalid_wave"}


def check_extraction(tool, root, source):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-extraction"]))
    assert descriptor["operation"] == "extract" and descriptor["resultVersion"] == 1
    assert set(descriptor["parameters"]) == {"startFrame", "frameCount"}
    source_bytes = source.read_bytes()
    for start, frames in ((4095, 3), (0, 4100), (4100, 0)):
        output = root / f"切り出し-{start}-{frames}.wav"
        result = subprocess.check_output([tool, "--extract", source, output, str(start), str(frames)])
        assert json.loads(result) == {
            "operation": "extract", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2,
            "frames": frames, "startFrame": start, "sourceFrames": 4100,
        }
        with wave.open(str(source), "rb") as original, wave.open(str(output), "rb") as extracted:
            original.setpos(start)
            assert extracted.getparams()[:4] == (2, 2, 48000, frames)
            assert extracted.readframes(frames) == original.readframes(frames)
        saved = output.read_bytes()
        refused = subprocess.run([tool, "--json-errors", "--extract", source, output, "0", "1"], capture_output=True)
        assert refused.returncode == 1 and json.loads(refused.stderr)["code"] == "output_open"
        assert output.read_bytes() == saved
    rejected = root / "no-extraction.wav"
    for destination, first, frames, code in (
        (source, "0", "1", "output_open"),
        (rejected, "4099", "2", "invalid_frame_range"),
        (rejected, "-1", "1", "invalid_frame_range"),
    ):
        failed = subprocess.run([tool, "--json-errors", "--extract", source, destination, first, frames],
                                capture_output=True)
        assert failed.returncode == 1 and not failed.stdout
        assert json.loads(failed.stderr) == {"errorVersion": 1, "code": code}
    assert source.read_bytes() == source_bytes and not rejected.exists()


def check_normalization(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-normalization"]))
    assert descriptor["operation"] == "normalize"
    assert descriptor["parameters"]["targetPeakLinear"] == {
        "type": "number", "unit": "linear-amplitude", "minimum": 0, "maximum": 1,
    }
    source = root / "normalize.wav"
    output = root / "正規化.wav"
    with wave.open(str(source), "wb") as stream:
        stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack("<4h", 8192, -16384, -8192, 0) * 2050)
    before = source.read_bytes()
    result = json.loads(subprocess.check_output([tool, "--normalize", source, output, "0.75"]))
    assert result == {
        "operation": "normalize", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 4100,
        "targetPeakLinear": 0.75, "sourcePeakLinear": 0.5, "outputPeakLinear": 0.75,
        "linearGain": 1.5, "clippedSamples": 0,
    }
    with wave.open(str(output), "rb") as stream:
        assert stream.getparams()[:4] == (2, 2, 48000, 4100)
        assert stream.readframes(4100) == struct.pack("<4h", 12288, -24576, -12288, 0) * 2050
    saved = output.read_bytes()
    failed = subprocess.run([tool, "--json-errors", "--normalize", source, output, "1"], capture_output=True)
    assert failed.returncode == 1 and json.loads(failed.stderr)["code"] == "output_open"
    assert output.read_bytes() == saved and source.read_bytes() == before

    for name, samples, setting, expected, peak, gain, clipped in (
        ("positive", (8192, 0), "1", (32767, 0), 32767 / 32768, 4, 1),
        ("negative", (-8192,), "1", (-32768,), 1, 4, 0),
        ("silent", (0, 0), "0.75", (0, 0), 0, 1, 0),
        ("empty", (), "0.75", (), 0, 1, 0),
        ("mute", (8192, -8192), "0", (0, 0), 0, 0, 0),
    ):
        with wave.open(str(source), "wb") as stream:
            stream.setparams((1, 2, 44100, 0, "NONE", "not compressed"))
            stream.writeframes(struct.pack(f"<{len(samples)}h", *samples))
        output = root / f"{name}.wav"
        report = json.loads(subprocess.check_output([tool, "--normalize", source, output, setting]))
        assert (report["outputPeakLinear"], report["linearGain"], report["clippedSamples"]) == (peak, gain, clipped)
        with wave.open(str(output), "rb") as stream:
            assert stream.getparams()[:4] == (1, 2, 44100, len(samples))
            assert stream.readframes(len(samples)) == struct.pack(f"<{len(expected)}h", *expected)

    rejected = root / "no-normalization.wav"
    for target in ("-0.01", "1.01", "nan", "inf"):
        failed = subprocess.run([tool, "--json-errors", "--normalize", source, rejected, target], capture_output=True)
        assert failed.returncode == 1 and not failed.stdout
        assert json.loads(failed.stderr) == {"errorVersion": 1, "code": "invalid_target_peak"}
    assert not rejected.exists()


def check_preview(root, envelope):
    command = [sys.executable, Path(__file__).with_name("wav_preview.py")]
    inspection = root / "inspection.json"
    preview = root / "preview.svg"
    inspection.write_text(json.dumps(envelope), encoding="utf-8")
    subprocess.run([*command, inspection, preview], check=True)
    image = ET.parse(preview)
    namespace = {"s": "http://www.w3.org/2000/svg"}
    for channel, heights in ((1, [28, 28, 0]), (2, [56, 0, 0])):
        marks = image.findall(f".//s:g[@data-channel='{channel}']/s:rect", namespace)
        assert [int(mark.attrib["data-start-frame"]) for mark in marks] == [4095, 4097, 4099]
        assert [float(mark.attrib["x"]) for mark in marks] == [72, 272, 472]
        assert [float(mark.attrib["width"]) for mark in marks] == [200, 200, 100]
        assert [float(mark.attrib["height"]) for mark in marks] == heights
    saved = preview.read_bytes()
    reference = Path(__file__).with_name("wav-preview-example.svg")
    assert preview.read_text(encoding="utf-8") == reference.read_text(encoding="utf-8")
    assert subprocess.run([*command, inspection, preview], capture_output=True).returncode == 1
    assert preview.read_bytes() == saved

    marker_file = root / "markers.json"
    marked = root / "marked.svg"
    markers = [{"frame": 4095, "label": "Verse <A>"}, {"frame": 4098, "label": "Change"}, {"frame": 4100, "label": "End"}]
    marker_file.write_text(json.dumps(markers), encoding="utf-8")
    subprocess.run([*command, inspection, marked, "--markers", marker_file], check=True)
    positions = ET.parse(marked).findall(".//s:g[@data-markers='single']/s:line", namespace)
    assert [float(line.attrib["x1"]) for line in positions] == [72, 372, 572]
    assert positions[0].findtext("s:title", namespaces=namespace) == "Verse <A> · frame 4,095"
    invalid_marker = root / "invalid-markers.svg"
    for bad_markers in (markers[::-1], [{"frame": 4101, "label": "Out of range"}]):
        marker_file.write_text(json.dumps(bad_markers), encoding="utf-8")
        failure = subprocess.run([*command, inspection, invalid_marker, "--markers", marker_file], capture_output=True)
        assert failure.returncode == 1 and b"ordered within the measured frame range" in failure.stderr
        assert not invalid_marker.exists()

    empty = envelope | {"frames": 0, "startFrame": 4100, "windows": []}
    inspection.write_text(json.dumps(empty), encoding="utf-8")
    blank = root / "empty.svg"
    subprocess.run([*command, inspection, blank], check=True)
    assert not ET.parse(blank).findall(".//s:g[@data-channel]/s:rect", namespace)

    broken = envelope | {"windows": envelope["windows"][:-1]}
    inspection.write_text(json.dumps(broken), encoding="utf-8")
    rejected = root / "broken.svg"
    assert subprocess.run([*command, inspection, rejected], capture_output=True).returncode == 1
    assert not rejected.exists()


def check_preview_comparison(tool, root, source, original):
    processed = root / "half-gain.wav"
    subprocess.run([tool, source, processed, "0.5"], check=True, capture_output=True)
    with wave.open(str(processed), "rb") as stream:
        stream.setpos(4095)
        assert stream.readframes(5) == struct.pack("<10h", 0, 0, 8192, -16384, -8192, 0, 0, 0, 0, 0)
    before = root / "compare-before.json"
    after = root / "compare-after.json"
    before.write_text(json.dumps(original), encoding="utf-8")
    after.write_bytes(subprocess.check_output([tool, "--inspect", processed, "4095", "5", "--frames-per-window", "2"]))
    command = [sys.executable, Path(__file__).with_name("wav_preview.py"), before]
    result = root / "comparison.svg"
    subprocess.run([*command, result, "--compare", after], check=True)
    namespace = {"s": "http://www.w3.org/2000/svg"}
    image = ET.parse(result)
    for channel, heights in ((1, [28, 28, 0]), (2, [56, 0, 0])):
        before_marks = image.findall(f".//s:g[@data-series='before'][@data-channel='{channel}']/s:rect", namespace)
        after_marks = image.findall(f".//s:g[@data-series='after'][@data-channel='{channel}']/s:rect", namespace)
        assert [float(mark.attrib["height"]) for mark in before_marks] == heights
        assert [float(mark.attrib["height"]) for mark in after_marks] == [height / 2 for height in heights]
        for key in ("x", "width", "data-start-frame", "data-frames"):
            assert [mark.attrib[key] for mark in before_marks] == [mark.attrib[key] for mark in after_marks]
    reference = Path(__file__).with_name("wav-preview-comparison.svg")
    assert result.read_text(encoding="utf-8") == reference.read_text(encoding="utf-8")
    before_bytes, after_bytes = before.read_bytes(), after.read_bytes()
    delta = root / "comparison.json"
    options = ["--compare", after, "--format", "json"]
    subprocess.run([*command, delta, *options], check=True)
    delta_bytes = delta.read_bytes()
    report = json.loads(delta_bytes)
    assert {key: value for key, value in report.items() if key != "windows"} == {
        "operation": "comparePeaks", "resultVersion": 1, "sampleRateHz": 48000,
        "channels": 2, "startFrame": 4095, "frames": 5, "framesPerWindow": 2,
    }
    assert report["windows"] == [
        {"startFrame": 4095, "frames": 2, "beforePeakLinear": [0.5, 1], "afterPeakLinear": [0.25, 0.5],
         "peakDeltaLinear": [-0.25, -0.5]},
        {"startFrame": 4097, "frames": 2, "beforePeakLinear": [0.5, 0], "afterPeakLinear": [0.25, 0],
         "peakDeltaLinear": [-0.25, 0]},
        {"startFrame": 4099, "frames": 1, "beforePeakLinear": [0, 0], "afterPeakLinear": [0, 0],
         "peakDeltaLinear": [0, 0]},
    ]
    assert subprocess.run([*command, delta, *options], capture_output=True).returncode == 1
    assert delta.read_bytes() == delta_bytes and before.read_bytes() == before_bytes and after.read_bytes() == after_bytes
    rms = root / "rms-comparison.json"
    subprocess.run([*command, rms, *options, "--include-rms"], check=True)
    measured_rms = json.loads(rms.read_bytes())
    expected_before = [math.sqrt(0.1), math.sqrt(0.2)]
    assert measured_rms["windows"] == report["windows"]
    for field, factor in (("beforeRmsLinear", 1), ("afterRmsLinear", 0.5), ("rmsDeltaLinear", -0.5)):
        assert len(measured_rms[field]) == 2
        assert all(math.isclose(value, reference * factor, rel_tol=1e-15)
                   for value, reference in zip(measured_rms[field], expected_before))
    window_json = root / "window-rms-comparison.json"
    failed = subprocess.run([*command, window_json, *options, "--include-window-rms"], capture_output=True)
    assert failed.returncode == 1 and b"RMS" in failed.stderr and not window_json.exists()
    for path, wav in ((before, source), (after, processed)):
        path.write_bytes(subprocess.check_output([
            tool, "--inspect", wav, "4095", "5", "--frames-per-window", "2", "--include-window-rms",
            "--include-window-dc-offset", "--include-window-pcm16-limits", "--include-window-peak-frames",
            "--include-stereo-window-similarity", "--include-mid-side-window-rms", "--include-mid-side-window-peaks",
        ]))
    subprocess.run([*command, window_json, *options, "--include-window-rms"], check=True)
    result = json.loads(window_json.read_bytes())
    assert "rmsDeltaLinear" not in result
    for window, baseline, expected in zip(
        result["windows"], report["windows"],
        ([math.sqrt(0.125), math.sqrt(0.5)], [math.sqrt(0.125), 0], [0, 0]), strict=True,
    ):
        assert window.pop("beforeRmsLinear") == expected
        assert window.pop("afterRmsLinear") == [value / 2 for value in expected]
        assert window.pop("rmsDeltaLinear") == [-value / 2 for value in expected]
        assert window == baseline
    window_dc_json = root / "window-dc-comparison.json"
    subprocess.run([*command, window_dc_json, *options, "--include-window-dc-offset"], check=True)
    dc = json.loads(window_dc_json.read_bytes())
    for window, baseline, expected in zip(dc["windows"], report["windows"], ([0.25, -0.5], [-0.25, 0], [0, 0]), strict=True):
        assert window.pop("beforeDcOffsetLinear") == expected
        assert window.pop("afterDcOffsetLinear") == [value / 2 for value in expected]
        assert window.pop("dcOffsetDeltaLinear") == [-value / 2 for value in expected]
        assert window == baseline
    endpoint_json = root / "window-endpoint-comparison.json"
    subprocess.run([*command, endpoint_json, *options, "--include-window-pcm16-limits"], check=True)
    endpoint = json.loads(endpoint_json.read_bytes())
    zeros = [{"negativeSamples": 0, "positiveSamples": 0}] * 2
    assert endpoint["windows"][0]["pcm16LimitsDelta"] == [
        zeros[0], {"negativeSamples": -1, "positiveSamples": 0},
    ]
    assert endpoint["windows"][1]["pcm16LimitsDelta"] == endpoint["windows"][2]["pcm16LimitsDelta"] == zeros
    malformed = json.loads(after.read_bytes())
    malformed["windows"][-1]["pcm16Limits"][0] = {"negativeSamples": 1, "positiveSamples": 1}
    after.write_text(json.dumps(malformed), encoding="utf-8")
    invalid = root / "invalid-endpoint-counts.json"
    failed = subprocess.run([*command, invalid, *options, "--include-window-pcm16-limits"], capture_output=True)
    assert failed.returncode == 1 and b"PCM16" in failed.stderr and not invalid.exists()
    peak_json = root / "window-peak-comparison.json"
    subprocess.run([*command, peak_json, *options, "--include-window-peak-frames"], check=True)
    assert json.loads(peak_json.read_bytes())["windows"] == [
        baseline | {"beforePeakFrames": peaks, "afterPeakFrames": peaks, "peakFrameDelta": change}
        for baseline, peaks, change in zip(
            report["windows"], ([4096, 4096], [4097, None], [None, None]),
            ([0, 0], [0, None], [None, None]), strict=True,
        )
    ]
    malformed["windows"][0]["peakFrames"][0] = 4097
    after.write_text(json.dumps(malformed), encoding="utf-8")
    invalid = root / "invalid-peak-frames.json"
    failed = subprocess.run([*command, invalid, *options, "--include-window-peak-frames"], capture_output=True)
    assert failed.returncode == 1 and b"in-window peak frame" in failed.stderr and not invalid.exists()
    similarity_json = root / "window-stereo-similarity-comparison.json"
    subprocess.run([*command, similarity_json, *options, "--include-stereo-window-similarity"], check=True)
    assert json.loads(similarity_json.read_bytes())["windows"] == [
        window | {"beforeStereoSimilarity": value, "afterStereoSimilarity": value,
                  "stereoSimilarityDelta": change}
        for window, value, change in zip(report["windows"], [-1, None, None], [0, None, None], strict=True)
    ]
    del malformed["windows"][-1]["stereoSimilarity"]
    after.write_text(json.dumps(malformed), encoding="utf-8")
    invalid = root / "invalid-stereo-similarity.json"
    failed = subprocess.run([*command, invalid, *options, "--include-stereo-window-similarity"], capture_output=True)
    assert failed.returncode == 1 and b"Expected stereo similarity" in failed.stderr and not invalid.exists()
    mid_side_json = root / "window-mid-side-rms-comparison.json"
    subprocess.run([*command, mid_side_json, *options, "--include-mid-side-window-rms"], check=True)
    root_mid = math.sqrt(0.03125)
    for window, baseline, (mid, side) in zip(
        json.loads(mid_side_json.read_bytes())["windows"], report["windows"],
        ((root_mid, math.sqrt(0.28125)), (root_mid, root_mid), (0, 0)), strict=True,
    ):
        for field, factor in (("beforeMidSideRms", 1), ("afterMidSideRms", 0.5), ("midSideRmsDelta", -0.5)):
            levels = window.pop(field)
            assert math.isclose(levels["midLinear"], mid * factor, rel_tol=1e-15)
            assert math.isclose(levels["sideLinear"], side * factor, rel_tol=1e-15)
        assert window == baseline
    malformed["windows"][-1]["midSideRms"] = None
    after.write_text(json.dumps(malformed), encoding="utf-8")
    invalid = root / "invalid-mid-side-rms.json"
    failed = subprocess.run([*command, invalid, *options, "--include-mid-side-window-rms"], capture_output=True)
    assert failed.returncode == 1 and b"Expected linear Mid/Side RMS" in failed.stderr and not invalid.exists()
    mid_side_peaks_json = root / "window-mid-side-peak-comparison.json"
    subprocess.run([*command, mid_side_peaks_json, *options, "--include-mid-side-window-peaks"], check=True)
    for window, baseline, (mid, side) in zip(
        json.loads(mid_side_peaks_json.read_bytes())["windows"], report["windows"],
        ((0.25, 0.75), (0.25, 0.25), (0, 0)), strict=True,
    ):
        assert window == baseline | {
            "beforeMidSidePeak": {"midLinear": mid, "sideLinear": side},
            "afterMidSidePeak": {"midLinear": mid / 2, "sideLinear": side / 2},
            "midSidePeakDelta": {"midLinear": -mid / 2, "sideLinear": -side / 2},
        }
    malformed["windows"][-1]["midSidePeak"] = {"midLinear": 1.01, "sideLinear": 0}
    after.write_text(json.dumps(malformed), encoding="utf-8")
    invalid = root / "invalid-mid-side-peak.json"
    failed = subprocess.run([*command, invalid, *options, "--include-mid-side-window-peaks"], capture_output=True)
    assert failed.returncode == 1 and b"Expected linear Mid/Side peak" in failed.stderr and not invalid.exists()
    before.write_bytes(before_bytes)
    after.write_bytes(after_bytes)
    reverse = root / "reverse.json"
    subprocess.run([*command[:2], after, reverse, "--compare", before, "--format", "json"], check=True)
    assert [window["peakDeltaLinear"] for window in json.loads(reverse.read_bytes())["windows"]] == [
        [0.25, 0.5], [0.25, 0], [0, 0],
    ]

    measured = json.loads(after_bytes)
    missing_levels = measured.copy()
    del missing_levels["levels"]
    after.write_text(json.dumps(missing_levels), encoding="utf-8")
    no_rms = root / "missing-rms.json"
    failed = subprocess.run([*command, no_rms, *options, "--include-rms"], capture_output=True)
    assert failed.returncode == 1 and not no_rms.exists()
    mono = measured | {"channels": 1, "levels": measured["levels"][:1],
                       "windows": [window | {"peakLinear": window["peakLinear"][:1]} for window in measured["windows"]]}
    mismatches = [measured | {"sampleRateHz": 44100}, mono]
    for start, frames, window in ((4094, 5, 2), (4095, 4, 2), (4095, 5, 1)):
        mismatches.append(json.loads(subprocess.check_output(
            [tool, "--inspect", processed, str(start), str(frames), "--frames-per-window", str(window)]
        )))
    for mismatched in mismatches:
        after.write_text(json.dumps(mismatched), encoding="utf-8")
        rejected = root / "mismatched.svg"
        failed = subprocess.run([*command, rejected, "--compare", after], capture_output=True)
        assert failed.returncode == 1 and b"matching sample rates" in failed.stderr and not rejected.exists()
    rejected_json = root / "mismatched.json"
    failed = subprocess.run([*command, rejected_json, *options], capture_output=True)
    assert failed.returncode == 1 and b"matching sample rates" in failed.stderr and not rejected_json.exists()


def check_fade(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-fade"]))
    assert descriptor["operation"] == "fade" and descriptor["resultVersion"] == 1
    for name in ("fadeInFrames", "fadeOutFrames"):
        assert descriptor["parameters"][name] == {
            "type": "integer", "unit": "frames", "minimum": 0, "maximum": 4294967295, "not": {"const": 1},
        }

    source = root / "fade-source.wav"
    output = root / "fade-result.wav"
    frame = struct.pack("<hh", 16384, -8192)
    with wave.open(str(source), "wb") as stream:
        stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        stream.writeframes(frame * 4100)
    source_bytes = source.read_bytes()
    result = json.loads(subprocess.check_output([tool, "--fade", source, output, "5", "9"]))
    assert result == {
        "operation": "fade", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 4100,
        "fadeInFrames": 5, "fadeOutFrames": 9, "outputPeakLinear": 0.5,
    }
    begin = b"".join(struct.pack("<hh", 4096 * index, -2048 * index) for index in range(5))
    end = b"".join(struct.pack("<hh", 2048 * index, -1024 * index) for index in range(8, -1, -1))
    with wave.open(str(output), "rb") as stream:
        assert stream.getparams()[:4] == (2, 2, 48000, 4100)
        assert stream.readframes(4100) == begin + frame * (4100 - 5 - 9) + end

    output_bytes = output.read_bytes()
    for existing in (source, output):
        failed = subprocess.run([tool, "--json-errors", "--fade", source, existing, "5", "9"], capture_output=True)
        assert failed.returncode == 1 and json.loads(failed.stderr)["code"] == "output_open"
    assert source.read_bytes() == source_bytes and output.read_bytes() == output_bytes
    rejected = root / "fade-rejected.wav"
    for fade_in, fade_out in (("1", "0"), ("0", "1"), ("4099", "2"), ("-1", "0"), ("4294967296", "0")):
        failed = subprocess.run(
            [tool, "--json-errors", "--fade", source, rejected, fade_in, fade_out], capture_output=True,
        )
        assert failed.returncode == 1 and json.loads(failed.stderr)["code"] == "invalid_fade_frames"
        assert not rejected.exists()

    for frames, fade_in, fade_out, expected in (
        (0, 0, 0, ()),
        (4, 0, 0, (-32768,) * 4),
        (4, 0, 2, (-32768, -32768, -32768, 0)),
        (4, 2, 0, (0, -32768, -32768, -32768)),
        (4, 2, 2, (0, -32768, -32768, 0)),
    ):
        mono = root / "fade-mono.wav"
        faded = root / f"fade-mono-{frames}-{fade_in}-{fade_out}.wav"
        with wave.open(str(mono), "wb") as stream:
            stream.setparams((1, 2, 44100, 0, "NONE", "not compressed"))
            stream.writeframes(struct.pack("<h", -32768) * frames)
        subprocess.check_output([tool, "--fade", mono, faded, str(fade_in), str(fade_out)])
        with wave.open(str(faded), "rb") as stream:
            assert stream.getparams()[:4] == (1, 2, 44100, frames)
            assert stream.readframes(frames) == struct.pack(f"<{frames}h", *expected)


def check_pcm24_fade(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-fade"]))
    assert descriptor["audio"]["encodings"] == ["pcm-s16le", "pcm-s24le"]
    assert descriptor["audio"]["inputOnlyEncodings"] == ["pcm-s24-in-s32le"]
    full = 2**23
    for label, channels, samples, fade_in, fade_out, expected_samples in (
        ("mono", 1, (-full,) * 5, 3, 2, (0, -full // 2, -full, -full, 0)),
        ("empty", 1, (), 0, 0, ()),
        ("no-fades", 1, (full - 1, -1, 1), 0, 0, (full - 1, -1, 1)),
        ("cross-block", 2, (-full, full // 2) * 8194, 4097, 4097,
         tuple(value for step in (*range(4097), *range(4096, -1, -1)) for value in (-2048 * step, 1024 * step))),
    ):
        source = root / f"fade24-{label}.wav"
        faded = source.with_suffix(".faded.wav")
        expected = source.with_suffix(".expected.wav")
        write_pcm24(source, channels, samples)
        write_pcm24(expected, channels, expected_samples)
        original = source.read_bytes()
        measured = json.loads(subprocess.check_output(
            [tool, "--fade", source, faded, str(fade_in), str(fade_out)],
        ))
        assert measured == {
            "operation": "fade", "resultVersion": 1, "sampleRateHz": 48000, "channels": channels,
            "frames": len(samples) // channels, "fadeInFrames": fade_in, "fadeOutFrames": fade_out,
            "outputPeakLinear": max(map(abs, expected_samples), default=0) / full, "sampleBits": 24,
        }
        assert faded.read_bytes() == expected.read_bytes() and source.read_bytes() == original

        padded = source.with_suffix(".in32.wav")
        padded_faded = source.with_suffix(".in32-faded.wav")
        padded_bytes = extensible_wav(channels, 4, (value * 256 for value in samples), valid_bits=24)
        padded.write_bytes(padded_bytes)
        padded_report = json.loads(subprocess.check_output(
            [tool, "--fade", padded, padded_faded, str(fade_in), str(fade_out)],
        ))
        assert padded_report.pop("sourceContainerBits") == 32 and padded_report == measured
        assert padded_faded.read_bytes() == expected.read_bytes() and padded.read_bytes() == padded_bytes

    rejected = root / "rejected-fade24.wav"
    for fade_in, fade_out in (("1", "0"), ("4", "2")):
        failure = subprocess.run([tool, "--json-errors", "--fade", root / "fade24-mono.wav", rejected,
                                  fade_in, fade_out], capture_output=True)
        assert failure.returncode == 1 and json.loads(failure.stderr)["code"] == "invalid_fade_frames"
        assert not rejected.exists()


def check_downmix(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-downmix"]))
    stereo = {"container": "riff-wave", "encoding": "pcm-s16le", "encodings": ["pcm-s16le", "pcm-s24le"], "channels": [2]}
    assert descriptor == {
        "operation": "downmix", "descriptorVersion": 1, "resultVersion": 1, "errorVersion": 1,
        "audio": stereo | {
            "inputOnlyEncodings": ["pcm-s24-in-s32le"], "extensibleChannelMasks": {"2": [3]},
            "extensibleValidBitsByContainerBits": {"16": [16], "24": [24], "32": [24]},
        },
        "outputAudio": expected_wav_output([1]), "parameters": {},
    }

    source = root / "stereo.wav"
    output = root / "モノラル.wav"
    pairs = (32767, 32767, -32768, -32768, 15000, -15000, 32767, -32768,
             2000, 2001, -2000, -2001, 8192, 0, 0, -8192)
    mono = (32767, -32768, 0, -1, 2001, -2001, 4096, -4096)
    frames = 4101
    with wave.open(str(source), "wb") as stream:
        stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack("<16h", *pairs) * 512 + struct.pack("<10h", *pairs[:10]))
    original = source.read_bytes()
    result = json.loads(subprocess.check_output([tool, "--downmix", source, output]))
    assert result == {
        "operation": "downmix", "resultVersion": 1, "sampleRateHz": 48000, "sourceChannels": 2, "channels": 1,
        "frames": frames, "outputPeakLinear": 1,
    }
    with wave.open(str(output), "rb") as stream:
        assert stream.getparams()[:4] == (1, 2, 48000, frames)
        assert stream.readframes(frames) == struct.pack("<8h", *mono) * 512 + struct.pack("<5h", *mono[:5])
    output_bytes = output.read_bytes()
    for destination in (source, output):
        denied = subprocess.run([tool, "--json-errors", "--downmix", source, destination], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "output_open"
    assert source.read_bytes() == original and output.read_bytes() == output_bytes

    rejected = root / "rejected-downmix.wav"
    denied = subprocess.run([tool, "--json-errors", "--downmix", output, rejected], capture_output=True)
    assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "unsupported_wave"
    assert not rejected.exists()

    empty = root / "empty-stereo.wav"
    with wave.open(str(empty), "wb") as stream:
        stream.setparams((2, 2, 44100, 0, "NONE", "not compressed"))
    silent = root / "empty-mono.wav"
    result = json.loads(subprocess.check_output([tool, "--downmix", empty, silent]))
    assert result["frames"] == 0 and result["outputPeakLinear"] == 0
    with wave.open(str(silent), "rb") as stream:
        assert stream.getparams()[:4] == (1, 2, 44100, 0)


def check_dc_offset(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-inspection"]))
    assert descriptor["parameters"]["includeDcOffset"] == {"type": "boolean", "default": False}
    path = root / "dc-offset.wav"
    pattern = (16384, -8192, -4096, -16384, 8192, -4096, 0, 4096)
    with wave.open(str(path), "wb") as stream:
        stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack("<8h", *pattern) * 1025 + struct.pack("<2h", *pattern[:2]))
    source = path.read_bytes()
    for options, expected in (
        ([], [5129 / 32808, -769 / 4101]),
        (["4094", "5", "--frames-per-window", "2"], [7 / 40, -7 / 40]),
        (["4101", "0"], [0, 0]),
    ):
        command = [tool, "--inspect", path, *options]
        default = json.loads(subprocess.check_output(command))
        measured = json.loads(subprocess.check_output([*command, "--include-dc-offset"]))
        assert [level.pop("dcOffsetLinear") for level in measured["levels"]] == expected
        assert measured == default
    assert path.read_bytes() == source

    mono = root / "dc-offset-mono.wav"
    with wave.open(str(mono), "wb") as stream:
        stream.setparams((1, 2, 44100, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack("<2h", -32768, 32767))
    for index, expected in enumerate((-1, 32767 / 32768)):
        measured = json.loads(subprocess.check_output(
            [tool, "--inspect", mono, str(index), "1", "--include-dc-offset"],
        ))
        assert measured["levels"][0]["dcOffsetLinear"] == expected


def check_pcm16_limits(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-inspection"]))
    assert descriptor["parameters"]["includePcm16Limits"] == {"type": "boolean", "default": False}
    path = root / "pcm16-limits.wav"
    pattern = (-32768, 0, 32767, -32768, 0, 32767, -32767, -32768, 32766, 32767)
    with wave.open(str(path), "wb") as stream:
        stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack("<10h", *pattern) * 820 + struct.pack("<6h", *pattern[:6]))
    source = path.read_bytes()
    for options, negative, positive in (
        ([], [821, 1641], [821, 1641]),
        (["4094", "9", "--frames-per-window", "2", "--include-dc-offset"], [2, 3], [2, 4]),
        (["4103", "0"], [0, 0], [0, 0]),
    ):
        command = [tool, "--inspect", path, *options]
        default = json.loads(subprocess.check_output(command))
        measured = json.loads(subprocess.check_output([*command, "--include-pcm16-limits"]))
        assert [level.pop("pcm16Limits") for level in measured["levels"]] == [
            {"negativeSamples": low, "positiveSamples": high} for low, high in zip(negative, positive)
        ]
        assert measured == default
    assert path.read_bytes() == source


def check_stereo_similarity(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-inspection"]))
    assert descriptor["parameters"]["includeStereoSimilarity"] == {"type": "boolean", "default": False}
    source = root / "stereo-similarity.wav"
    cases = (
        ([(8192, 8192), (-8192, -8192)], 1),
        ([(8192, -8192), (-8192, 8192)], -1),
        ([(8192, 8192), (8192, -8192), (-8192, 8192), (-8192, -8192)], 0),
        ([(8192, 0), (-8192, 0)], None),
        ([(8192, 16384), (16384, 24576)], 8 / math.sqrt(65)),
        ([(-32768, 32767)] * 4103, -1),
        ([], None),
    )
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(b"".join(struct.pack("<hh", *frame) for frames, _ in cases for frame in frames))
    original = source.read_bytes()
    start = 0
    for frames, expected in cases:
        command = [tool, "--inspect", source, str(start), str(len(frames)), "--frames-per-window", "1024",
                   "--include-pcm16-limits", "--include-dc-offset"]
        default = json.loads(subprocess.check_output(command))
        measured = json.loads(subprocess.check_output([*command, "--include-stereo-similarity"]))
        similarity = measured.pop("stereoSimilarity")
        if expected is None:
            assert similarity is None
        else:
            assert math.isclose(similarity, expected, abs_tol=1e-15)
        assert measured == default
        start += len(frames)
    assert source.read_bytes() == original


def check_mid_side_rms(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-inspection"]))
    assert descriptor["parameters"]["includeMidSideRms"] == {"type": "boolean", "default": False}
    source = root / "mid-side-rms.wav"
    cases = (
        ([(8192, 8192), (-8192, -8192)], 0.25, 0),
        ([(8192, -8192), (-8192, 8192)], 0, 0.25),
        ([(1, 0)], 1 / 65536, 1 / 65536),
        ([(-32768, 32767)] * 4103, 1 / 65536, 65535 / 65536),
        ([(-32768, -32768)] * 2, 1, 0),
        ([(0, 0)], 0, 0),
        ([], 0, 0),
    )
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(b"".join(struct.pack("<hh", *frame) for frames, _, _ in cases for frame in frames))
    original = source.read_bytes()
    start = 0
    for frames, mid, side in cases:
        command = [tool, "--inspect", source, str(start), str(len(frames)), "--frames-per-window", "1024",
                   "--include-stereo-similarity", "--include-dc-offset"]
        default = json.loads(subprocess.check_output(command))
        measured = json.loads(subprocess.check_output([*command, "--include-mid-side-rms"]))
        assert measured.pop("midSideRms") == {"midLinear": mid, "sideLinear": side}
        assert measured == default
        start += len(frames)
    assert source.read_bytes() == original


def check_mid_side_peak(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-inspection"]))
    assert descriptor["parameters"]["includeMidSidePeak"] == {"type": "boolean", "default": False}
    assert descriptor["parameters"]["includeMidSidePeakFrames"] == {"type": "boolean", "default": False}
    source = root / "mid-side-peak.wav"
    cases = (
        ([(0, 0)] * 4096 + [(32767, 32767), (-32767, -32767)] + [(0, 0)] * 5, 32767 / 32768, 0, 4096, None),
        ([(0, 0), (-32768, 32767), (32767, -32768)], 1 / 65536, 65535 / 65536, 4104, 4104),
        ([(-32768, -32768)], 1, 0, 4106, None),
        ([(1, 0)], 1 / 65536, 1 / 65536, 4107, 4107),
        ([(0, 0), (0, 0)], 0, 0, None, None),
        ([], 0, 0, None, None),
    )
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(b"".join(struct.pack("<hh", *frame) for frames, *_ in cases for frame in frames))
    original = source.read_bytes()
    start = 0
    for frames, mid, side, mid_frame, side_frame in cases:
        command = [tool, "--inspect", source, str(start), str(len(frames)), "--frames-per-window", "1024",
                   "--include-mid-side-rms", "--include-stereo-similarity"]
        default = json.loads(subprocess.check_output(command))
        measured = json.loads(subprocess.check_output([*command, "--include-mid-side-peak"]))
        assert measured.pop("midSidePeak") == {"midLinear": mid, "sideLinear": side}
        assert measured == default
        report = json.loads(subprocess.check_output([*command, "--include-mid-side-peak-frames"]))
        assert report.pop("midSidePeakFrames") == {"midFrame": mid_frame, "sideFrame": side_frame}
        assert report == default
        start += len(frames)
    assert source.read_bytes() == original


def check_mid_side_window_peaks(tool, root):
    source = root / "mid-side-windows.wav"
    frames = [(0, 0)] * 4110
    frames[5], frames[6] = (8192, 8192), (4096, -4096)
    frames[2053], frames[4095], frames[4101] = (-32768, 32767), (-32768, -32768), (1, 0)
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(b"".join(struct.pack("<hh", *frame) for frame in frames))
    original = source.read_bytes()
    command = [tool, "--inspect", source, "5", "4099", "--frames-per-window", "2048"]
    baseline = json.loads(subprocess.check_output(command))
    measured = json.loads(subprocess.check_output([*command, "--include-mid-side-window-peaks"]))
    assert [(w["startFrame"], w["frames"], w.pop("midSidePeak")) for w in measured["windows"]] == [
        (5, 2048, {"midLinear": 0.25, "sideLinear": 0.125}),
        (2053, 2048, {"midLinear": 1, "sideLinear": 65535 / 65536}),
        (4101, 3, {"midLinear": 1 / 65536, "sideLinear": 1 / 65536}),
    ]
    assert measured == baseline
    rms = json.loads(subprocess.check_output([*command, "--include-mid-side-window-rms"]))
    expected_rms = (
        (0.25 / math.sqrt(2048), 0.125 / math.sqrt(2048)),
        (math.sqrt((1 + (1 / 65536) ** 2) / 2048), (65535 / 65536) / math.sqrt(2048)),
        (1 / (65536 * math.sqrt(3)), 1 / (65536 * math.sqrt(3))),
    )
    for window, (mid, side) in zip(rms["windows"], expected_rms, strict=True):
        levels = window.pop("midSideRms")
        assert math.isclose(levels["midLinear"], mid, rel_tol=1e-15)
        assert math.isclose(levels["sideLinear"], side, rel_tol=1e-15)
    assert rms == baseline
    empty = json.loads(subprocess.check_output([
        tool, "--inspect", source, "4110", "0", "--frames-per-window", "3", "--include-mid-side-window-rms",
    ]))
    assert empty["windows"] == []
    assert source.read_bytes() == original


def check_window_similarity(tool, root):
    source = root / "stereo-window-similarity.wav"
    same = [(8192, 8192), (-8192, -8192)] * 1024
    opposite = [(8192, -8192), (-8192, 8192)] * 1024
    orthogonal = [(8192, 8192), (8192, -8192), (-8192, 8192), (-8192, -8192)] * 512
    silent = [(8192, 0), (-8192, 0), (0, 0)]
    frames = [(0, 0)] * 5 + same + opposite + orthogonal + silent
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(b"".join(struct.pack("<hh", *frame) for frame in frames))
    original = source.read_bytes()
    for start, count, width, expected in (
        (5, len(frames) - 5, 2048, [(5, 2048, 1), (2053, 2048, -1), (4101, 2048, 0), (6149, 3, None)]),
        (2052, 5, 2, [(2052, 2, 0), (2054, 2, -1), (2056, 1, -1)]),
        (len(frames), 0, 64, []),
    ):
        command = [tool, "--inspect", source, str(start), str(count), "--frames-per-window", str(width),
                   "--include-stereo-similarity", "--include-mid-side-window-rms"]
        baseline = json.loads(subprocess.check_output(command))
        measured = json.loads(subprocess.check_output([*command, "--include-stereo-window-similarity"]))
        assert [(w["startFrame"], w["frames"], w.pop("stereoSimilarity")) for w in measured["windows"]] == expected
        assert measured == baseline
    assert source.read_bytes() == original


def check_window_dc_offset(tool, root):
    source = root / "window-dc-offset.wav"
    frames = [(32767, 32767)] * 5 + [(8192, -4096)] * 2048 + [(-8192, 4096)] * 2048
    frames += [(0, 0), (1, -1), (0, 0)]
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(b"".join(struct.pack("<hh", *frame) for frame in frames))
    original = source.read_bytes()
    for start, count, width, expected in (
        (5, 4099, 2048, [(5, 2048, [0.25, -0.125]), (2053, 2048, [-0.25, 0.125]),
                         (4101, 3, [1 / 98304, -1 / 98304])]),
        (2052, 4, 3, [(2052, 3, [-1 / 12, 1 / 24]), (2055, 1, [-0.25, 0.125])]),
        (len(frames), 0, 16, []),
    ):
        command = [tool, "--inspect", source, str(start), str(count), "--frames-per-window", str(width),
                   "--include-dc-offset", "--include-stereo-window-similarity"]
        baseline = json.loads(subprocess.check_output(command))
        measured = json.loads(subprocess.check_output([*command, "--include-window-dc-offset"]))
        assert [(w["startFrame"], w["frames"], w.pop("dcOffsetLinear")) for w in measured["windows"]] == expected
        assert measured == baseline
    assert source.read_bytes() == original


def check_channel_window_rms(tool, root):
    source = root / "channel-window-rms.wav"
    frames = [(32767, -32768)] * 5 + [(8192, 0)] * 2048 + [(0, -16384)] * 2048
    frames += [(1, -1), (0, 0), (0, 0)]
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(b"".join(struct.pack("<hh", *frame) for frame in frames))
    original = source.read_bytes()
    for start, count, width, expected in (
        (5, 4099, 2048, [(5, 2048, [0.25, 0]), (2053, 2048, [0, 0.5]),
                         (4101, 3, [math.sqrt(1 / 3) / 32768] * 2)]),
        (2052, 5, 2, [(2052, 2, [0.25 / math.sqrt(2), 0.5 / math.sqrt(2)]),
                      (2054, 2, [0, 0.5]), (2056, 1, [0, 0.5])]),
        (len(frames), 0, 16, []),
    ):
        command = [tool, "--inspect", source, str(start), str(count), "--frames-per-window", str(width),
                   "--include-mid-side-window-rms"]
        baseline = json.loads(subprocess.check_output(command))
        measured = json.loads(subprocess.check_output([*command, "--include-window-rms"]))
        for window, (begin, size, rms) in zip(measured["windows"], expected, strict=True):
            assert (window["startFrame"], window["frames"]) == (begin, size)
            assert all(math.isclose(a, b, rel_tol=1e-15) for a, b in zip(window.pop("rmsLinear"), rms, strict=True))
        assert measured == baseline
    assert source.read_bytes() == original


def check_window_pcm16_limits(tool, root):
    source = root / "window-pcm16-limits.wav"
    frames = [(32767, -32768)] * 5
    frames += [(-32768, 32766), (32767, -32768), (0, 0), (-32767, 32767)] * 1024
    frames += [(-32768, 32767), (-32768, 0), (0, -32768)]
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(b"".join(struct.pack("<hh", *frame) for frame in frames))
    original = source.read_bytes()
    for start, count, width, expected in (
        (5, 4099, 2048, [(5, 2048, [(512, 512), (512, 512)]), (2053, 2048, [(512, 512), (512, 512)]),
                         (4101, 3, [(2, 0), (1, 1)])]),
        (4100, 4, 3, [(4100, 3, [(2, 0), (0, 2)]), (4103, 1, [(0, 0), (1, 0)])]),
        (len(frames), 0, 32, []),
    ):
        command = [tool, "--inspect", source, str(start), str(count), "--frames-per-window", str(width),
                   "--include-pcm16-limits", "--include-window-rms"]
        baseline = json.loads(subprocess.check_output(command))
        measured = json.loads(subprocess.check_output([*command, "--include-window-pcm16-limits"]))
        for window, (begin, size, limits) in zip(measured["windows"], expected, strict=True):
            assert (window["startFrame"], window["frames"]) == (begin, size)
            assert window.pop("pcm16Limits") == [
                {"negativeSamples": negative, "positiveSamples": positive} for negative, positive in limits
            ]
        assert measured == baseline
    assert source.read_bytes() == original


def check_channel_window_peak_frames(tool, root):
    source = root / "channel-window-peak-frames.wav"
    frames = [(32767, 32767)] * 5 + [(0, 0)] * 4099
    for frame, samples in {
        5: (8192, 0), 6: (-8192, 0), 7: (0, -16384), 4096: (32767, -32768),
        4097: (-32768, 32767), 4101: (0, 1), 4103: (0, -1),
    }.items():
        frames[frame] = samples
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(b"".join(struct.pack("<hh", *frame) for frame in frames))
    original = source.read_bytes()
    for start, count, width, expected in (
        (5, 4099, 2048, [(5, 2048, [5, 7]), (2053, 2048, [4097, 4096]), (4101, 3, [None, 4101])]),
        (4095, 8, 3, [(4095, 3, [4097, 4096]), (4098, 3, [None, None]), (4101, 2, [None, 4101])]),
        (len(frames), 0, 64, []),
    ):
        command = [tool, "--inspect", source, str(start), str(count), "--frames-per-window", str(width),
                   "--include-mid-side-peak-frames"]
        baseline = json.loads(subprocess.check_output(command))
        measured = json.loads(subprocess.check_output([*command, "--include-window-peak-frames"]))
        assert [(w["startFrame"], w["frames"], w.pop("peakFrames")) for w in measured["windows"]] == expected
        assert measured == baseline
    assert source.read_bytes() == original


def check_dc_removal(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-dc-removal"]))
    assert descriptor["operation"] == "removeDcOffset" and descriptor["resultVersion"] == 1
    assert descriptor["audio"]["channels"] == [1, 2] and descriptor["parameters"] == {}
    for channels, count, input_pattern, output_pattern, source_offset, output_offset, clipped in (
        (2, 1025, (32767, -32768) + (-32768, 32767) * 3,
         (32767, -32768) + (-16384, 16384) * 3, [-65537 / 131072, 65533 / 131072], [-16385 / 131072, 1 / 8], 2050),
        (1, 1, (1, 2, 3, 4), (-2, -1, 1, 2), [5 / 65536], [0], 0),
        (2, 0, (), (), [0, 0], [0, 0], 0),
    ):
        source = root / f"biased-{channels}-{count}.wav"
        output = root / f"centered-{channels}-{count}.wav"
        with wave.open(str(source), "wb") as stream:
            stream.setparams((channels, 2, 48000, 0, "NONE", "not compressed"))
            stream.writeframes(struct.pack(f"<{len(input_pattern)}h", *input_pattern) * count)
        original = source.read_bytes()
        frames = len(input_pattern) * count // channels
        report = json.loads(subprocess.check_output([tool, "--remove-dc-offset", source, output]))
        assert report == {
            "operation": "removeDcOffset", "resultVersion": 1, "sampleRateHz": 48000, "channels": channels,
            "frames": frames, "sourceDcOffsetLinear": source_offset, "outputDcOffsetLinear": output_offset,
            "clippedSamples": clipped,
        }
        with wave.open(str(output), "rb") as stream:
            assert stream.getparams()[:4] == (channels, 2, 48000, frames)
            assert stream.readframes(frames) == struct.pack(f"<{len(output_pattern)}h", *output_pattern) * count
        measured = json.loads(subprocess.check_output([tool, "--inspect", output, "--include-dc-offset"]))
        assert [level["dcOffsetLinear"] for level in measured["levels"]] == output_offset
        output_bytes = output.read_bytes()
        for destination in (source, output):
            denied = subprocess.run([tool, "--json-errors", "--remove-dc-offset", source, destination],
                                    capture_output=True)
            assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "output_open"
        assert source.read_bytes() == original and output.read_bytes() == output_bytes


def check_pcm24_dc_removal(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-dc-removal"]))
    assert descriptor["audio"]["encodings"] == ["pcm-s16le", "pcm-s24le"]
    assert descriptor["audio"]["inputOnlyEncodings"] == ["pcm-s24-in-s32le"]
    full = 2**23
    for label, channels, samples, expected_samples, clipped in (
        ("odd-saturation", 2, (full - 1, -full, -full, full - 1, -full, full - 1),
         (full - 1, -full, -5592405, 5592405, -5592405, 5592405), 2),
        ("mono-saturation", 1, (-full, full - 1, full - 1), (-full, 5592405, 5592405), 1),
        ("half-ties", 1, (0, 1), (-1, 1), 0),
        ("cross-block", 2, (57, -7, 61, -5) * 2050, (-2, -1, 2, 1) * 2050, 0),
        ("empty", 2, (), (), 0),
    ):
        source = root / f"dc24-{label}.wav"
        output = source.with_suffix(".out.wav")
        reference = source.with_suffix(".reference.wav")
        write_pcm24(source, channels, samples)
        write_pcm24(reference, channels, expected_samples)
        original = source.read_bytes()
        original_peak = json.loads(subprocess.check_output([tool, "--inspect", source, "--include-dc-offset"]))
        frames = len(samples) // channels
        measured = json.loads(subprocess.check_output([tool, "--remove-dc-offset", source, output]))
        assert measured == {
            "operation": "removeDcOffset", "resultVersion": 1, "sampleRateHz": 48000, "channels": channels,
            "frames": frames, "sampleBits": 24, "clippedSamples": clipped,
            "sourceDcOffsetLinear": [level["dcOffsetLinear"] for level in original_peak["levels"]],
            "outputDcOffsetLinear": [
                sum(expected_samples[channel::channels]) / (full * frames) if frames else 0
                for channel in range(channels)
            ],
        }
        assert output.read_bytes() == reference.read_bytes() and source.read_bytes() == original
        padded = source.with_suffix(".in32.wav")
        packed_output = output.with_suffix(".from-in32.wav")
        padded_bytes = extensible_wav(channels, 4, (value * 256 for value in samples), valid_bits=24)
        padded.write_bytes(padded_bytes)
        packed_report = json.loads(subprocess.check_output([tool, "--remove-dc-offset", padded, packed_output]))
        assert packed_report == measured | {"sourceContainerBits": 32}
        assert packed_output.read_bytes() == reference.read_bytes() and padded.read_bytes() == padded_bytes
        output_bytes = output.read_bytes()
        refused = subprocess.run([tool, "--json-errors", "--remove-dc-offset", source, output], capture_output=True)
        assert refused.returncode == 1 and json.loads(refused.stderr)["code"] == "output_open"
        assert output.read_bytes() == output_bytes

    invalid = root / "dc24-invalid-padding.wav"
    absent = root / "dc24-invalid-output.wav"
    invalid.write_bytes(extensible_wav(2, 4, (256, -256) * 4096 + (0, 1), valid_bits=24))
    denied = subprocess.run([tool, "--json-errors", "--remove-dc-offset", invalid, absent], capture_output=True)
    assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "invalid_wave"
    assert not absent.exists()


def check_pcm24_trim(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-trim"]))
    assert descriptor["audio"]["encodings"] == ["pcm-s16le", "pcm-s24le"]
    assert descriptor["audio"]["inputOnlyEncodings"] == ["pcm-s24-in-s32le"]
    for label, channels, leading, retained, trailing in (
        ("odd-mono", 1, (-1,), (2, 0, -8388608), (1,)),
        ("stereo-boundary", 2, (1, -1) * 4096, (0, 2, 0, 0, -2, 1), (0, 1)),
        ("quiet", 1, (-1, 1, 0), (), ()),
        ("empty", 1, (), (), ()),
    ):
        source = root / f"trim24-{label}.wav"
        output = source.with_suffix(".out.wav")
        expected = source.with_suffix(".expected.wav")
        write_pcm24(source, channels, leading + retained + trailing)
        write_pcm24(expected, channels, retained)
        original = source.read_bytes()
        measured = json.loads(subprocess.check_output([tool, "--trim", source, output, str(1 / 2**23)]))
        assert measured == {
            "operation": "trim", "resultVersion": 1, "sampleRateHz": 48000, "channels": channels,
            "frames": len(retained) // channels, "startFrame": len(leading) // channels,
            "sourceFrames": (len(leading) + len(retained) + len(trailing)) // channels,
            "thresholdLinear": 1 / 2**23, "sampleBits": 24,
        }
        assert output.read_bytes() == expected.read_bytes() and source.read_bytes() == original

        padded = source.with_suffix(".in32.wav")
        padded_output = source.with_suffix(".in32-output.wav")
        padded_bytes = extensible_wav(channels, 4, (value * 256 for value in leading + retained + trailing),
                                      valid_bits=24)
        padded.write_bytes(padded_bytes)
        report = json.loads(subprocess.check_output([tool, "--trim", padded, padded_output, str(1 / 2**23)]))
        assert report.pop("sourceContainerBits") == 32 and report == measured
        assert padded_output.read_bytes() == expected.read_bytes() and padded.read_bytes() == padded_bytes

    invalid = root / "trim24-padding.wav"
    absent = root / "trim24-padding-output.wav"
    invalid.write_bytes(extensible_wav(2, 4, (0, 0) * 4096 + (512, 0, 0, 1), valid_bits=24))
    result = subprocess.run([tool, "--json-errors", "--trim", invalid, absent, str(1 / 2**23)], capture_output=True)
    assert result.returncode == 1 and json.loads(result.stderr)["code"] == "invalid_wave"
    assert not absent.exists()


def check_trim(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-trim"]))
    assert descriptor["operation"] == "trim" and descriptor["resultVersion"] == 1
    assert descriptor["parameters"]["thresholdLinear"] == {
        "type": "number", "unit": "linear-amplitude", "minimum": 0, "maximum": 1,
    }
    input_path = root / "trim-source.wav"
    active = struct.pack("<6h", 0, -8192, 4096, 0, 16384, 0)
    edge = struct.pack("<2h", -4096, 4096)
    with wave.open(str(input_path), "wb") as stream:
        stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        stream.writeframes(edge * 4095 + active + edge * 4102)
    original = input_path.read_bytes()
    for threshold, begin, count, expected in (
        ("0.125", 4095, 3, active),
        ("0", 0, 8200, edge * 4095 + active + edge * 4102),
        ("0.5", 8200, 0, b""),
    ):
        output = root / f"trim-{threshold}.wav"
        result = json.loads(subprocess.check_output([tool, "--trim", input_path, output, threshold]))
        assert result == {
            "operation": "trim", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": count,
            "startFrame": begin, "sourceFrames": 8200, "thresholdLinear": float(threshold),
        }
        with wave.open(str(output), "rb") as stream:
            assert stream.getparams()[:4] == (2, 2, 48000, count)
            assert stream.readframes(count) == expected
        before_retry = output.read_bytes()
        refused = subprocess.run([tool, "--json-errors", "--trim", input_path, output, threshold], capture_output=True)
        assert refused.returncode == 1 and json.loads(refused.stderr)["code"] == "output_open"
        assert output.read_bytes() == before_retry
    assert input_path.read_bytes() == original

    mono = root / "trim-mono.wav"
    with wave.open(str(mono), "wb") as stream:
        stream.setparams((1, 2, 44100, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack("<3h", 0, -32768, 0))
    result = json.loads(subprocess.check_output([tool, "--trim", mono, root / "trim-one.wav", "0"]))
    assert result["startFrame"] == 1 and result["frames"] == 1 and result["channels"] == 1
    with wave.open(str(root / "trim-one.wav"), "rb") as stream:
        assert stream.readframes(1) == struct.pack("<h", -32768)
    empty = root / "trim-empty.wav"
    with wave.open(str(empty), "wb") as stream:
        stream.setparams((1, 2, 44100, 0, "NONE", "not compressed"))
    result = json.loads(subprocess.check_output([tool, "--trim", empty, root / "trim-empty-out.wav", "1"]))
    assert result["startFrame"] == result["frames"] == result["sourceFrames"] == 0
    rejected = root / "trim-rejected.wav"
    for threshold in ("-0.01", "1.01", "nan", "inf", "0.5 extra"):
        refused = subprocess.run([tool, "--json-errors", "--trim", input_path, rejected, threshold],
                                 capture_output=True)
        assert refused.returncode == 1 and json.loads(refused.stderr)["code"] == "invalid_threshold"
        assert not rejected.exists()


def check_channel_selection(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-channel-selection"]))
    assert descriptor["operation"] == "selectChannel" and descriptor["resultVersion"] == 1
    assert descriptor["audio"]["channels"] == [2] and descriptor["outputAudio"]["channels"] == [1]
    assert descriptor["parameters"] == {"sourceChannel": {"type": "string", "enum": ["left", "right"]}}
    source = root / "stereo-channels.wav"
    left = (-32768, 1, 1000, 2000) * 1025 + (1500, -5, 17)
    right = (32767, -7, -2000, -1000) * 1025 + (-1600, 8, -23)
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 44100, 0, "NONE", "not compressed"))
        audio.writeframes(b"".join(struct.pack("<hh", l, r) for l, r in zip(left, right)))
    original = source.read_bytes()
    for name, expected in (("left", left), ("right", right)):
        output = root / f"チャンネル-{name}.wav"
        args = [tool, "--select-channel", source, output, name]
        result = json.loads(subprocess.check_output(args))
        assert result == {
            "operation": "selectChannel", "resultVersion": 1, "sampleRateHz": 44100, "sourceChannels": 2, "channels": 1,
            "frames": 4103, "sourceChannel": name, "outputPeakLinear": max(map(abs, expected)) / 32768,
        }
        with wave.open(str(output), "rb") as audio:
            assert audio.getparams()[:4] == (1, 2, 44100, 4103)
            assert audio.readframes(4103) == struct.pack("<4103h", *expected)
        output_bytes = output.read_bytes()
        denied = subprocess.run([tool, "--json-errors", *args[1:]], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "output_open"
        assert output.read_bytes() == output_bytes
    assert source.read_bytes() == original
    empty = root / "empty-channel-source.wav"
    with wave.open(str(empty), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    result = json.loads(subprocess.check_output([tool, "--select-channel", empty, root / "empty-channel.wav", "right"]))
    assert result["frames"] == 0 and result["outputPeakLinear"] == 0
    rejected = root / "channel-rejected.wav"
    for path, name, code in ((source, "middle", "invalid_channel"),
                             (root / "チャンネル-right.wav", "right", "unsupported_wave")):
        denied = subprocess.run([tool, "--json-errors", "--select-channel", path, rejected, name], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == code
        assert not rejected.exists()


def check_stereo_join(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-stereo-join"]))
    assert descriptor["operation"] == "joinStereo" and descriptor["resultVersion"] == 1
    assert descriptor["audio"]["channels"] == [1] and descriptor["outputAudio"]["channels"] == [2]

    def write_mono(name, rate, samples):
        path = root / name
        with wave.open(str(path), "wb") as audio:
            audio.setparams((1, 2, rate, 0, "NONE", "not compressed"))
            audio.writeframes(struct.pack(f"<{len(samples)}h", *samples))
        return path

    left_samples = (-32768, 1, 8192, 2000) * 1025 + (1500, -5, 17)
    right_samples = (32767, -7, -2000, -4096) * 1025 + (-1600, 8, -23)
    left = write_mono("結合-左.wav", 48000, left_samples)
    right = write_mono("結合-右.wav", 48000, right_samples)
    originals = (left.read_bytes(), right.read_bytes())
    output = root / "結合.wav"
    result = json.loads(subprocess.check_output([tool, "--join-stereo", left, right, output]))
    assert result == {
        "operation": "joinStereo", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 4103,
    }
    with wave.open(str(output), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 4103)
        pcm = audio.readframes(4103)
        assert list(struct.iter_unpack("<hh", pcm)) == list(zip(left_samples, right_samples))
    output_bytes = output.read_bytes()
    for destination in (output, left, right):
        denied = subprocess.run([tool, "--json-errors", "--join-stereo", left, right, destination], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "output_open"
    assert (left.read_bytes(), right.read_bytes()) == originals and output.read_bytes() == output_bytes

    wrong_rate = write_mono("join-wrong-rate.wav", 44100, right_samples)
    short = write_mono("join-short.wav", 48000, right_samples[:-1])
    high_rate = write_mono("join-high-rate.wav", 1 << 30, (0,))
    refused = root / "join-refused.wav"
    for first, second, code in (
        (left, wrong_rate, "incompatible_waves"), (left, short, "incompatible_waves"),
        (left, output, "unsupported_wave"), (high_rate, high_rate, "output_limit"),
    ):
        denied = subprocess.run([tool, "--json-errors", "--join-stereo", first, second, refused], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == code
        assert not refused.exists()
    empty = write_mono("join-empty-mono.wav", 48000, ())
    empty_output = root / "join-empty-stereo.wav"
    result = json.loads(subprocess.check_output([tool, "--join-stereo", empty, empty, empty_output]))
    assert result["frames"] == 0
    with wave.open(str(empty_output), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 0)


def check_pcm24_downmix(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-downmix"]))
    assert descriptor["audio"]["inputOnlyEncodings"] == ["pcm-s24-in-s32le"]
    assert "inputOnlyEncodings" not in descriptor["outputAudio"]
    full = 2**23
    pairs = (-full, -full, full - 1, full - 1, full - 1, -full, 1, 0, -1, 0, 123, -123)
    mono = (-full, full - 1, -1, 1, -1, 0)
    for label, samples, expected_samples in (
        ("boundary", pairs * 684 + (0, 3), mono * 684 + (2,)),
        ("empty", (), ()),
    ):
        source = root / f"downmix24-{label}.wav"
        output = source.with_suffix(".mono.wav")
        reference = source.with_suffix(".expected.wav")
        write_pcm24(source, 2, samples)
        write_pcm24(reference, 1, expected_samples)
        original = source.read_bytes()
        result = json.loads(subprocess.check_output([tool, "--downmix", source, output]))
        assert result == {
            "operation": "downmix", "resultVersion": 1, "sampleRateHz": 48000, "sourceChannels": 2,
            "channels": 1, "frames": len(expected_samples), "sampleBits": 24,
            "outputPeakLinear": max(map(abs, expected_samples), default=0) / full,
        }
        assert output.read_bytes() == reference.read_bytes() and source.read_bytes() == original
        padded = source.with_suffix(".in32.wav")
        padded_output = source.with_suffix(".in32-mono.wav")
        padded_bytes = extensible_wav(2, 4, (value * 256 for value in samples), valid_bits=24)
        padded.write_bytes(padded_bytes)
        report = json.loads(subprocess.check_output([tool, "--downmix", padded, padded_output]))
        assert report.pop("sourceContainerBits") == 32 and report == result
        assert padded_output.read_bytes() == reference.read_bytes() and padded.read_bytes() == padded_bytes
    missing = root / "downmix24-mono-refused.wav"
    refused = subprocess.run([tool, "--json-errors", "--downmix", root / "downmix24-boundary.mono.wav", missing],
                             capture_output=True)
    assert refused.returncode == 1 and json.loads(refused.stderr)["code"] == "unsupported_wave"
    assert not missing.exists()
    invalid = root / "downmix24-late-right-padding.wav"
    invalid.write_bytes(extensible_wav(2, 4, (256, -256) * 4096 + (0, 1), valid_bits=24))
    for operation, arguments in (("--downmix", ()), ("--select-channel", ("left",))):
        denied = subprocess.run([tool, "--json-errors", operation, invalid, missing, *arguments], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "invalid_wave"
        assert not missing.exists()


def check_pcm24_stereo_round_trip(tool, root):
    for flag in ("--describe-channel-selection", "--describe-stereo-join"):
        descriptor = json.loads(subprocess.check_output([tool, flag]))
        for stream in ("audio", "outputAudio"):
            assert descriptor[stream]["encodings"] == ["pcm-s16le", "pcm-s24le"]
        assert descriptor["audio"]["inputOnlyEncodings"] == ["pcm-s24-in-s32le"]
        assert "inputOnlyEncodings" not in descriptor["outputAudio"]
    full = 2**23
    for count in (0, 4103):
        source = root / f"stereo24-{count}.wav"
        values = {
            "left": [index - full for index in range(count)],
            "right": [full - 1 - 2 * index for index in range(count)],
        }
        write_pcm24(source, 2, (sample for pair in zip(values["left"], values["right"]) for sample in pair))
        original = source.read_bytes()
        padded = source.with_suffix(".in32.wav")
        padded.write_bytes(extensible_wav(2, 4, (sample * 256 for pair in zip(*values.values()) for sample in pair),
                                          valid_bits=24))
        outputs = []
        padded_inputs = []
        for channel, samples in values.items():
            out = root / f"mono24-{count}-{channel}.wav"
            reference = out.with_suffix(".reference.wav")
            write_pcm24(reference, 1, samples)
            report = json.loads(subprocess.check_output([tool, "--select-channel", source, out, channel]))
            assert report == {
                "operation": "selectChannel", "resultVersion": 1, "sampleRateHz": 48000, "sourceChannels": 2,
                "channels": 1, "frames": count, "sourceChannel": channel, "sampleBits": 24,
                "outputPeakLinear": max(map(abs, samples), default=0) / full,
            }
            assert out.read_bytes() == reference.read_bytes()
            padded_out = out.with_suffix(".in32-selected.wav")
            padded_report = json.loads(subprocess.check_output([tool, "--select-channel", padded, padded_out, channel]))
            assert padded_report.pop("sourceContainerBits") == 32 and padded_report == report
            assert padded_out.read_bytes() == reference.read_bytes()
            outputs.append(out)
            padded_mono = out.with_suffix(".in32-mono.wav")
            padded_mono.write_bytes(extensible_wav(1, 4, (value * 256 for value in samples), valid_bits=24))
            padded_inputs.append(padded_mono)
        restored = source.with_suffix(".restored.wav")
        report = json.loads(subprocess.check_output([tool, "--join-stereo", *outputs, restored]))
        assert report == {"operation": "joinStereo", "resultVersion": 1, "sampleRateHz": 48000,
                          "channels": 2, "frames": count, "sampleBits": 24}
        assert restored.read_bytes() == original == source.read_bytes()
        for padded_sides in ((True, False), (False, True), (True, True)):
            inputs = [padded_inputs[index] if wide else outputs[index] for index, wide in enumerate(padded_sides)]
            widths = {f"{side}SourceContainerBits": 32 for side, wide in zip(values, padded_sides) if wide}
            dest = source.with_suffix(f".join-{int(padded_sides[0])}{int(padded_sides[1])}.wav")
            padded_report = json.loads(subprocess.check_output([tool, "--join-stereo", *inputs, dest]))
            assert padded_report == report | widths
            assert dest.read_bytes() == original

    packed = root / "join24-four-frames.wav"
    short = root / "join24-short-padded.wav"
    write_pcm24(packed, 1, (0,) * 4)
    short.write_bytes(extensible_wav(1, 4, (0,) * 3, valid_bits=24))
    denied_output = root / "join24-incompatible.wav"
    denied = subprocess.run([tool, "--json-errors", "--join-stereo", packed, short, denied_output], capture_output=True)
    assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "incompatible_waves"
    assert not denied_output.exists()
    valid = root / "join24-valid-padded.wav"
    corrupt = root / "join24-corrupt-padded.wav"
    valid.write_bytes(extensible_wav(1, 4, (256,) * 4097, valid_bits=24))
    corrupt.write_bytes(extensible_wav(1, 4, (256,) * 4096 + (257,), valid_bits=24))
    for inputs in ((valid, corrupt), (corrupt, valid)):
        denied = subprocess.run([tool, "--json-errors", "--join-stereo", *inputs, denied_output], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "invalid_wave"
        assert not denied_output.exists()

    fast = root / "mono24-rate-limit.wav"
    write_pcm24(fast, 1, (), rate=(2**32 - 1) // 6 + 1)
    refused = root / "join24-refused.wav"
    rate_denied = subprocess.run([tool, "--json-errors", "--join-stereo", fast, fast, refused], capture_output=True)
    assert rate_denied.returncode == 1 and json.loads(rate_denied.stderr)["code"] == "output_limit"
    mono16 = root / "mono16-width-mismatch.wav"
    with wave.open(str(mono16), "wb") as audio:
        audio.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    mono24 = root / "mono24-0-left.wav"
    mixed = subprocess.run([tool, "--json-errors", "--join-stereo", mono16, mono24, refused], capture_output=True)
    assert mixed.returncode == 1 and json.loads(mixed.stderr)["code"] == "incompatible_waves"
    assert not refused.exists()


def check_concatenation(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-concatenation"]))
    assert descriptor["operation"] == "concatenate" and descriptor["resultVersion"] == 1
    assert descriptor["audio"]["channels"] == [1, 2] and descriptor["parameters"] == {}

    def write_input(name, channels, rate, pcm):
        path = root / name
        with wave.open(str(path), "wb") as audio:
            audio.setparams((channels, 2, rate, 0, "NONE", "not compressed"))
            audio.writeframes(pcm)
        return path

    first_pcm = struct.pack("<2h", -32768, 32767) * 4096 + struct.pack("<2h", 10, 20)
    second_pcm = struct.pack("<12h", *range(-6, 6))
    first = write_input("前.wav", 2, 48000, first_pcm)
    second = write_input("後.wav", 2, 48000, second_pcm)
    originals = first.read_bytes(), second.read_bytes()
    empty = write_input("concat-empty.wav", 2, 48000, b"")
    for name, a, b, n, m, expected in (
        ("concat.wav", first, second, 4097, 6, first_pcm + second_pcm),
        ("concat-reverse.wav", second, first, 6, 4097, second_pcm + first_pcm),
        ("concat-empty-first.wav", empty, second, 0, 6, second_pcm),
        ("concat-empty-last.wav", first, empty, 4097, 0, first_pcm),
    ):
        output = root / name
        result = json.loads(subprocess.check_output([tool, "--concatenate", a, b, output]))
        assert result == {
            "operation": "concatenate", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2,
            "frames": n + m, "firstFrames": n, "secondFrames": m,
        }
        with wave.open(str(output), "rb") as audio:
            assert audio.getparams()[:4] == (2, 2, 48000, n + m)
            assert audio.readframes(n + m) == expected
    mono_pcm = struct.pack("<2h", -32768, 5)
    mono = write_input("concat-mono.wav", 1, 48000, mono_pcm)
    mono_output = root / "concat-mono-output.wav"
    subprocess.check_output([tool, "--concatenate", mono, mono, mono_output])
    with wave.open(str(mono_output), "rb") as audio:
        assert audio.getparams()[:4] == (1, 2, 48000, 4)
        assert audio.readframes(4) == mono_pcm * 2
    wrong_rate = write_input("concat-wrong-rate.wav", 2, 44100, second_pcm)
    rejected = root / "concat-refused.wav"
    for other in (wrong_rate, mono):
        denied = subprocess.run([tool, "--json-errors", "--concatenate", first, other, rejected], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "incompatible_waves"
        assert not rejected.exists()
    for destination in (root / "concat.wav", first, second):
        denied = subprocess.run([tool, "--json-errors", "--concatenate", first, second, destination], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "output_open"
    assert (first.read_bytes(), second.read_bytes()) == originals
    with wave.open(str(root / "concat.wav"), "rb") as audio:
        assert audio.readframes(4103) == first_pcm + second_pcm


def check_pcm24_concatenation(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-concatenation"]))
    assert descriptor["audio"]["encodings"] == ["pcm-s16le", "pcm-s24le"]
    assert descriptor["audio"]["inputOnlyEncodings"] == ["pcm-s24-in-s32le"]
    for label, channels, first_samples, second_samples in (
        ("odd-total", 1, (-8388608,), (1, 8388607)),
        ("even-total", 1, (-8388608,), (8388607,)),
        ("stereo", 2, (-8388608, 8388607) * 4097, (256, -257)),
        ("empty", 2, (), (8388607, -8388608)),
    ):
        files = [root / f"concat24-{label}-{role}.wav" for role in ("first", "second", "joined", "expected")]
        first, second, joined, expected = files
        write_pcm24(first, channels, first_samples)
        write_pcm24(second, channels, second_samples)
        write_pcm24(expected, channels, first_samples + second_samples)
        originals = first.read_bytes(), second.read_bytes()
        first_frames = len(first_samples) // channels
        second_frames = len(second_samples) // channels
        report = json.loads(subprocess.check_output([tool, "--concatenate", first, second, joined]))
        assert report == {
            "operation": "concatenate", "resultVersion": 1, "sampleRateHz": 48000, "channels": channels,
            "frames": first_frames + second_frames, "firstFrames": first_frames, "secondFrames": second_frames,
            "sampleBits": 24,
        }
        assert joined.read_bytes() == expected.read_bytes()
        for index, (start, count) in enumerate(((0, first_frames), (first_frames, second_frames))):
            restored = joined.with_suffix(f".restored-{index}.wav")
            subprocess.check_output([tool, "--extract", joined, restored, str(start), str(count)])
            assert restored.read_bytes() == originals[index]
        assert (first.read_bytes(), second.read_bytes()) == originals
        padded = [file.with_suffix(".in32.wav") for file in (first, second)]
        for file, samples in zip(padded, (first_samples, second_samples)):
            file.write_bytes(extensible_wav(channels, 4, (value * 256 for value in samples), valid_bits=24))
        for wide in ((True, False), (False, True), (True, True)):
            inputs = [padded[index] if use_padded else files[index] for index, use_padded in enumerate(wide)]
            widths = {f"{side}SourceContainerBits": 32 for side, flag in zip(("first", "second"), wide) if flag}
            dest = joined.with_suffix(f".in32-{int(wide[0])}{int(wide[1])}.wav")
            measured = json.loads(subprocess.check_output([tool, "--concatenate", *inputs, dest]))
            assert measured == report | widths
            assert dest.read_bytes() == expected.read_bytes()

    mono16 = root / "concat16-format-mismatch.wav"
    with wave.open(str(mono16), "wb") as audio:
        audio.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<h", 1))
    mono24 = root / "concat24-odd-total-first.wav"
    refused = root / "mixed-width-refused.wav"
    originals = mono16.read_bytes(), mono24.read_bytes()
    for left, right in ((mono16, mono24), (mono24, mono16)):
        denied = subprocess.run([tool, "--json-errors", "--concatenate", left, right, refused], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "incompatible_waves"
        assert not refused.exists()
    assert (mono16.read_bytes(), mono24.read_bytes()) == originals
    invalid = root / "concat24-late-padding.wav"
    invalid.write_bytes(extensible_wav(1, 4, (256,) * 4096 + (257,), valid_bits=24))
    for left, right in ((mono24, invalid), (invalid, mono24)):
        denied = subprocess.run([tool, "--json-errors", "--concatenate", left, right, refused], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "invalid_wave"
        assert not refused.exists()


def check_reverse(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-reverse"]))
    assert descriptor["operation"] == "reverse" and descriptor["resultVersion"] == 1
    assert descriptor["audio"]["channels"] == [1, 2] and descriptor["parameters"] == {}
    assert descriptor["audio"]["encodings"] == ["pcm-s16le", "pcm-s24le"]
    for label, channels, frames in (
        ("stereo", 2, [(index - 4000, 1000 - 2 * index) for index in range(8201)]),
        ("odd-mono", 1, [(-32768,), (17,), (32767,)]),
        ("empty", 2, []),
    ):
        source = root / f"逆再生-{label}.wav"
        output = root / f"reversed-{label}.wav"
        frame_format = "<" + "h" * channels
        with wave.open(str(source), "wb") as audio:
            audio.setparams((channels, 2, 44100, 0, "NONE", "not compressed"))
            audio.writeframes(b"".join(struct.pack(frame_format, *frame) for frame in frames))
        original = source.read_bytes()
        result = json.loads(subprocess.check_output([tool, "--reverse", source, output]))
        assert result == {
            "operation": "reverse", "resultVersion": 1, "sampleRateHz": 44100, "channels": channels,
            "frames": len(frames),
        }
        with wave.open(str(output), "rb") as audio:
            assert audio.getparams()[:4] == (channels, 2, 44100, len(frames))
            pcm = audio.readframes(len(frames))
            assert list(struct.iter_unpack(frame_format, pcm)) == frames[::-1]
        round_trip = root / f"restored-{label}.wav"
        subprocess.check_output([tool, "--reverse", output, round_trip])
        assert round_trip.read_bytes() == original
        output_bytes = output.read_bytes()
        for destination in (output, source):
            denied = subprocess.run([tool, "--json-errors", "--reverse", source, destination], capture_output=True)
            assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "output_open"
        assert source.read_bytes() == original and output.read_bytes() == output_bytes


def check_pcm24_reverse(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-reverse"]))
    assert descriptor["audio"]["inputOnlyEncodings"] == ["pcm-s24-in-s32le"]
    full = 2**23
    for label, channels, frames in (
        ("odd-mono", 1, [(-full,), (1,), (full - 1,)]),
        ("stereo", 2, [(index - full, full - 1 - 2 * index) for index in range(8201)]),
        ("empty", 1, []),
    ):
        source = root / f"source24-{label}.wav"
        output = root / f"reverse24-{label}.wav"
        expected = root / f"expected24-{label}.wav"
        restored = root / f"restore24-{label}.wav"
        write_pcm24(source, channels, (sample for frame in frames for sample in frame))
        write_pcm24(expected, channels, (sample for frame in reversed(frames) for sample in frame))
        original = source.read_bytes()
        report = json.loads(subprocess.check_output([tool, "--reverse", source, output]))
        assert report == {"operation": "reverse", "resultVersion": 1, "sampleRateHz": 48000, "channels": channels,
                          "frames": len(frames), "sampleBits": 24}
        expected_bytes = expected.read_bytes()
        assert output.read_bytes() == expected_bytes
        assert json.loads(subprocess.check_output([tool, "--reverse", output, restored])) == report
        assert restored.read_bytes() == original
        denied = subprocess.run([tool, "--json-errors", "--reverse", source, output], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "output_open"
        assert source.read_bytes() == original and output.read_bytes() == expected_bytes
        padded_source = source.with_suffix(".in32.wav")
        padded_output = output.with_suffix(".from-in32.wav")
        padded_restored = restored.with_suffix(".from-in32.wav")
        padded_bytes = extensible_wav(channels, 4, (sample * 256 for frame in frames for sample in frame), valid_bits=24)
        padded_source.write_bytes(padded_bytes)
        padded_report = json.loads(subprocess.check_output([tool, "--reverse", padded_source, padded_output]))
        assert padded_report == report | {"sourceContainerBits": 32}
        assert padded_output.read_bytes() == expected_bytes and padded_source.read_bytes() == padded_bytes
        assert json.loads(subprocess.check_output([tool, "--reverse", padded_output, padded_restored])) == report
        assert padded_restored.read_bytes() == original

    invalid = root / "reverse24-invalid-source.wav"
    absent = root / "reverse24-invalid-output.wav"
    invalid.write_bytes(extensible_wav(2, 4, (0, 257) + (256, -256) * 4096, valid_bits=24))
    denied = subprocess.run([tool, "--json-errors", "--reverse", invalid, absent], capture_output=True)
    assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "invalid_wave"
    assert not absent.exists()


def check_padding(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-padding"]))
    assert descriptor["operation"] == "padSilence" and descriptor["resultVersion"] == 1
    assert descriptor["audio"]["channels"] == [1, 2]
    count_schema = {"type": "integer", "unit": "frames", "minimum": 0, "maximum": 4294967295}
    assert descriptor["parameters"] == {"prefixFrames": count_schema, "suffixFrames": count_schema}
    for label, channels, pcm, prefix, suffix in (
        ("stereo", 2, struct.pack("<2h", -32768, 32767) * 4103, 7, 4100),
        ("mono", 1, struct.pack("<2h", -1, 2), 0, 3),
        ("empty", 1, b"", 2, 0),
        ("unchanged", 2, struct.pack("<2h", 10, -20), 0, 0),
    ):
        source = root / f"無音前-{label}.wav"
        output = root / f"padded-{label}.wav"
        with wave.open(str(source), "wb") as audio:
            audio.setparams((channels, 2, 44100, 0, "NONE", "not compressed"))
            audio.writeframes(pcm)
        original = source.read_bytes()
        result = json.loads(subprocess.check_output([tool, "--pad-silence", source, output, str(prefix), str(suffix)]))
        frame_size = channels * 2
        frames = len(pcm) // frame_size
        assert result == {
            "operation": "padSilence", "resultVersion": 1, "sampleRateHz": 44100, "channels": channels,
            "sourceFrames": frames, "frames": frames + prefix + suffix, "prefixFrames": prefix, "suffixFrames": suffix,
        }
        with wave.open(str(output), "rb") as audio:
            assert audio.getparams()[:4] == (channels, 2, 44100, frames + prefix + suffix)
            assert audio.readframes(audio.getnframes()) == bytes(prefix * frame_size) + pcm + bytes(suffix * frame_size)
        output_bytes = output.read_bytes()
        refused = subprocess.run([tool, "--json-errors", "--pad-silence", source, output, "0", "0"], capture_output=True)
        assert refused.returncode == 1 and json.loads(refused.stderr)["code"] == "output_open"
        assert output.read_bytes() == output_bytes and source.read_bytes() == original
    rejected = root / "padding-rejected.wav"
    for prefix, suffix, code in (
        ("-1", "0", "invalid_padding_frames"), ("0", "4294967296", "invalid_padding_frames"),
        ("4294967295", "0", "output_limit"), ("0", "4294967295", "output_limit"),
    ):
        refused = subprocess.run([tool, "--json-errors", "--pad-silence", source, rejected, prefix, suffix],
                                 capture_output=True)
        assert refused.returncode == 1 and json.loads(refused.stderr)["code"] == code
        assert not rejected.exists()


def check_polarity(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-polarity"]))
    assert descriptor["operation"] == "invertPolarity" and descriptor["resultVersion"] == 1
    assert descriptor["parameters"]["sourceChannel"]["enum"] == ["all", "left", "right"]
    pattern = (-32768, 32767, 1, -1, 0, -32768, 123, -456, 32767, 12345)
    source = root / "極性元.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<10h", *pattern) * 820 + struct.pack("<6h", *pattern[:6]))
    original = source.read_bytes()
    for side, samples, saturated in (
        ("left", (32767, 32767, -1, -1, 0, -32768, -123, -456, -32767, 12345), 821),
        ("right", (-32768, -32767, 1, 1, 0, 32767, 123, 456, 32767, -12345), 821),
        ("all", (32767, -32767, -1, 1, 0, 32767, -123, 456, -32767, -12345), 1642),
    ):
        output = root / f"polarity-{side}.wav"
        report = json.loads(subprocess.check_output([tool, "--invert-polarity", source, output, side]))
        assert report == {
            "operation": "invertPolarity", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2,
            "frames": 4103, "sourceChannel": side, "saturatedSamples": saturated,
        }
        with wave.open(str(output), "rb") as audio:
            assert audio.getparams()[:4] == (2, 2, 48000, 4103)
            assert audio.readframes(4103) == struct.pack("<10h", *samples) * 820 + struct.pack("<6h", *samples[:6])
        output_bytes = output.read_bytes()
        denied = subprocess.run([tool, "--json-errors", "--invert-polarity", source, output, side], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "output_open"
        assert output.read_bytes() == output_bytes
    assert source.read_bytes() == original
    for name, samples, saturated in (("mono", (32767, -32768, 3), 1), ("empty", (), 0)):
        mono = root / f"polarity-input-{name}.wav"
        with wave.open(str(mono), "wb") as audio:
            audio.setparams((1, 2, 44100, 0, "NONE", "not compressed"))
            audio.writeframes(struct.pack(f"<{len(samples)}h", *samples))
        output = root / f"polarity-output-{name}.wav"
        report = json.loads(subprocess.check_output([tool, "--invert-polarity", mono, output, "all"]))
        assert report["frames"] == len(samples) and report["saturatedSamples"] == saturated
        expected = (-32767, 32767, -3) if samples else ()
        with wave.open(str(output), "rb") as audio:
            assert audio.getparams()[:4] == (1, 2, 44100, len(samples))
            assert audio.readframes(len(samples)) == struct.pack(f"<{len(expected)}h", *expected)
    rejected = root / "polarity-rejected.wav"
    for path, side, code in ((source, "middle", "invalid_channel"), (mono, "right", "unsupported_wave")):
        denied = subprocess.run([tool, "--json-errors", "--invert-polarity", path, rejected, side], capture_output=True)
        assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == code
        assert not rejected.exists()


def check_pcm24_polarity(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-polarity"]))
    assert descriptor["audio"]["encodings"] == ["pcm-s16le", "pcm-s24le"]
    assert descriptor["audio"]["inputOnlyEncodings"] == ["pcm-s24-in-s32le"]
    full = 2**23
    for label, channels, samples, side, expected_samples, saturation in (
        ("mono", 1, (-full, full - 1, 1), "all", (full - 1, -full + 1, -1), 1),
        ("left", 2, (-full, 256, full - 1, -full) * 2050, "left", (full - 1, 256, -full + 1, -full) * 2050, 2050),
        ("right", 2, (-full, 1, 0, full - 1), "right", (-full, -1, 0, -full + 1), 0),
        ("empty", 2, (), "all", (), 0),
    ):
        source = root / f"polarity24-{label}.wav"
        output = source.with_suffix(".out.wav")
        expected = source.with_suffix(".expected.wav")
        write_pcm24(source, channels, samples)
        write_pcm24(expected, channels, expected_samples)
        original = source.read_bytes()
        result = json.loads(subprocess.check_output([tool, "--invert-polarity", source, output, side]))
        assert result == {
            "operation": "invertPolarity", "resultVersion": 1, "sampleRateHz": 48000,
            "channels": channels, "frames": len(samples) // channels, "sourceChannel": side,
            "saturatedSamples": saturation, "sampleBits": 24,
        }
        assert output.read_bytes() == expected.read_bytes() and source.read_bytes() == original
        padded = source.with_suffix(".in32.wav")
        packed_output = output.with_suffix(".from-in32.wav")
        padded_bytes = extensible_wav(channels, 4, (value * 256 for value in samples), valid_bits=24)
        padded.write_bytes(padded_bytes)
        measured = json.loads(subprocess.check_output([tool, "--invert-polarity", padded, packed_output, side]))
        assert measured == result | {"sourceContainerBits": 32}
        assert packed_output.read_bytes() == expected.read_bytes() and padded.read_bytes() == padded_bytes
        if side == "right":
            restored = source.with_suffix(".restored.wav")
            subprocess.check_output([tool, "--invert-polarity", output, restored, side])
            assert restored.read_bytes() == original

    invalid = root / "polarity24-invalid-right-padding.wav"
    absent = root / "polarity24-invalid-output.wav"
    invalid.write_bytes(extensible_wav(2, 4, (256, -256) * 4096 + (0, 1), valid_bits=24))
    denied = subprocess.run([tool, "--json-errors", "--invert-polarity", invalid, absent, "left"], capture_output=True)
    assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "invalid_wave"
    assert not absent.exists()


def check_pcm24_padding(tool, root):
    descriptor = json.loads(subprocess.check_output([tool, "--describe-padding"]))
    assert descriptor["audio"]["encodings"] == ["pcm-s16le", "pcm-s24le"]
    assert descriptor["audio"]["inputOnlyEncodings"] == ["pcm-s24-in-s32le"]
    for label, channels, samples, prefix, suffix in (
        ("odd-mono", 1, (-8388608, 1), 1, 2),
        ("stereo", 2, (-1, 3, 8388607, -8388608), 4103, 1),
        ("empty", 1, (), 1, 0),
        ("unchanged", 1, (1,), 0, 0),
    ):
        source = root / f"padding24-source-{label}.wav"
        output = root / f"padding24-output-{label}.wav"
        expected = root / f"padding24-expected-{label}.wav"
        restored = root / f"padding24-restored-{label}.wav"
        write_pcm24(source, channels, samples)
        write_pcm24(expected, channels, (0,) * (prefix * channels) + samples + (0,) * (suffix * channels))
        original = source.read_bytes()
        frames = len(samples) // channels
        report = json.loads(subprocess.check_output([tool, "--pad-silence", source, output, str(prefix), str(suffix)]))
        assert report == {
            "operation": "padSilence", "resultVersion": 1, "sampleRateHz": 48000, "channels": channels,
            "frames": prefix + frames + suffix, "sourceFrames": frames, "prefixFrames": prefix,
            "suffixFrames": suffix, "sampleBits": 24,
        }
        assert output.read_bytes() == expected.read_bytes()
        subprocess.check_output([tool, "--extract", output, restored, str(prefix), str(frames)])
        assert restored.read_bytes() == original and source.read_bytes() == original
        padded = source.with_suffix(".in32.wav")
        packed_output = output.with_suffix(".from-in32.wav")
        padded_bytes = extensible_wav(channels, 4, (value * 256 for value in samples), valid_bits=24)
        padded.write_bytes(padded_bytes)
        measured = json.loads(subprocess.check_output(
            [tool, "--pad-silence", padded, packed_output, str(prefix), str(suffix)],
        ))
        assert measured == report | {"sourceContainerBits": 32}
        assert packed_output.read_bytes() == expected.read_bytes() and padded.read_bytes() == padded_bytes
        restored_padded = restored.with_suffix(".from-in32.wav")
        subprocess.check_output([tool, "--extract", packed_output, restored_padded, str(prefix), str(frames)])
        assert restored_padded.read_bytes() == original

    invalid = root / "padding24-invalid-source.wav"
    absent = root / "padding24-invalid-output.wav"
    invalid.write_bytes(extensible_wav(1, 4, (256,) * 4096 + (1,), valid_bits=24))
    denied = subprocess.run([tool, "--json-errors", "--pad-silence", invalid, absent, "2", "3"], capture_output=True)
    assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "invalid_wave"
    assert not absent.exists()

    empty = root / "padding24-source-empty.wav"
    existing = root / "padding24-expected-empty.wav"
    before = existing.read_bytes()
    # The data alone fits the RIFF size field; the required pad byte does not.
    limit = (2**32 - 1 - 36) // 3
    denied = subprocess.run([tool, "--json-errors", "--pad-silence", empty, existing, str(limit), "0"],
                            capture_output=True)
    assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "output_limit"
    assert existing.read_bytes() == before


def check_crest_factor(tool, root):
    source = root / "crest-factor.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<10h", 16384, 0, 0, 0, 0, -8192, 0, 8192, 0, 0))
    original = source.read_bytes()
    flags = ("--frames-per-window", "2", "--include-crest-factor", "--include-window-crest-factor")
    report = json.loads(subprocess.check_output([tool, "--inspect", source, *flags]))
    assert [channel["crestFactorLinear"] for channel in report["levels"]] == [math.sqrt(5), math.sqrt(2.5)]
    assert [window["crestFactorLinear"] for window in report["windows"]] == [[math.sqrt(2), None], [None, 1], [None, None]]
    assert "rmsLinear" not in report["windows"][0]
    empty = json.loads(subprocess.check_output([tool, "--inspect", source, "5", "0", *flags]))
    assert empty["windows"] == [] and all(channel["crestFactorLinear"] is None for channel in empty["levels"])
    denied = subprocess.run([tool, "--json-errors", "--inspect", source, "--include-window-crest-factor"], capture_output=True)
    assert denied.returncode == 1 and json.loads(denied.stderr)["code"] == "invalid_window_size"
    assert source.read_bytes() == original


def check_crest_factor_comparison(tool, root):
    source = root / "crest-before.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<8h", 24576, 0, 8192, 0, 0, 0, 0, 0))
    scaled = root / "crest-scaled.wav"
    clipped = root / "crest-clipped.wav"
    muted = root / "crest-muted.wav"
    for output, gain, expected_clips in ((scaled, "0.5", 0), (clipped, "2", 1), (muted, "0", 0)):
        rendered = json.loads(subprocess.check_output([tool, source, output, gain]))
        assert rendered["clippedSamples"] == expected_clips

    adapter = [sys.executable, Path(__file__).with_name("wav_gain_local_tool.py"), tool, root]
    flags = ("--include-crest-factor", "--include-window-crest-factor")

    def inspect_for_preview(path):
        report = path.with_suffix(".json")
        report.write_bytes(subprocess.check_output([tool, "--inspect", path, "--frames-per-window", "2", *flags]))
        return report

    before = inspect_for_preview(source)
    for processed, expected_ratio in ((scaled, 24576 / math.sqrt((24576**2 + 8192**2) / 4)),
                                      (clipped, 32767 / math.sqrt((32767**2 + 16384**2) / 4)), (muted, None)):
        args = {"before": source.name, "after": processed.name, "framesPerWindow": 2,
                "includeCrestFactor": True, "includeWindowCrestFactor": True}
        reply = subprocess.check_output(adapter, input=json.dumps({"method": "compare", "arguments": args}).encode())
        compared = json.loads(reply)["result"]
        ratio, silent = compared["afterCrestFactorLinear"]
        assert silent is None
        change, silent_change = compared["crestFactorDeltaLinear"]
        assert silent_change is None
        if expected_ratio is None:
            assert ratio is None and change is None
        else:
            assert math.isclose(ratio, expected_ratio, rel_tol=1e-15)
            assert change == 0 if processed == scaled else change < 0
        assert compared["windows"][1]["crestFactorDeltaLinear"] == [None, None]

        preview = Path(__file__).with_name("wav_preview.py")
        result = processed.with_name(processed.stem + "-comparison.json")
        subprocess.run([sys.executable, preview, before, result, "--compare", inspect_for_preview(processed),
                        "--format", "json", *flags], check=True)
        assert json.loads(result.read_bytes()) == compared


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        check_comparison_source_changes(root)
        descriptor = check_descriptor(sys.argv[1], root)
        check_gain(sys.argv[1], root, descriptor)
        check_pcm24_gain(sys.argv[1], root)
        check_clipping(sys.argv[1], root)
        check_external_client(sys.argv[1], root, descriptor)
        check_local_tool(sys.argv[1], root, descriptor)
        check_inspection(sys.argv[1], root)
        check_pcm24_inspection(sys.argv[1], root)
        check_extensible_wave(sys.argv[1], root)
        check_pcm24_in_32_import(sys.argv[1], root)
        check_pcm24_extraction(sys.argv[1], root)
        check_normalization(sys.argv[1], root)
        check_pcm24_normalization(sys.argv[1], root)
        check_fade(sys.argv[1], root)
        check_pcm24_fade(sys.argv[1], root)
        check_downmix(sys.argv[1], root)
        check_pcm24_downmix(sys.argv[1], root)
        check_dc_offset(sys.argv[1], root)
        check_pcm16_limits(sys.argv[1], root)
        check_stereo_similarity(sys.argv[1], root)
        check_mid_side_rms(sys.argv[1], root)
        check_mid_side_peak(sys.argv[1], root)
        check_mid_side_window_peaks(sys.argv[1], root)
        check_window_similarity(sys.argv[1], root)
        check_window_dc_offset(sys.argv[1], root)
        check_channel_window_rms(sys.argv[1], root)
        check_crest_factor(sys.argv[1], root)
        check_crest_factor_comparison(sys.argv[1], root)
        check_window_pcm16_limits(sys.argv[1], root)
        check_channel_window_peak_frames(sys.argv[1], root)
        check_dc_removal(sys.argv[1], root)
        check_pcm24_dc_removal(sys.argv[1], root)
        check_trim(sys.argv[1], root)
        check_pcm24_trim(sys.argv[1], root)
        check_channel_selection(sys.argv[1], root)
        check_stereo_join(sys.argv[1], root)
        check_pcm24_stereo_round_trip(sys.argv[1], root)
        check_concatenation(sys.argv[1], root)
        check_pcm24_concatenation(sys.argv[1], root)
        check_reverse(sys.argv[1], root)
        check_pcm24_reverse(sys.argv[1], root)
        check_padding(sys.argv[1], root)
        check_pcm24_padding(sys.argv[1], root)
        check_polarity(sys.argv[1], root)
        check_pcm24_polarity(sys.argv[1], root)
