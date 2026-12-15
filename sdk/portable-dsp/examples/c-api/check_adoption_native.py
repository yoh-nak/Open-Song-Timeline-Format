# SPDX-License-Identifier: MIT
"""Replay shared adoption PCM through the standalone Portable DSP C ABI."""

from array import array
import argparse
import ctypes
import hashlib
from itertools import count, takewhile
import json
from pathlib import Path
import platform
import sysconfig

from portable_dsp_biquad import Biquad
from portable_dsp_compressor import Compressor
from portable_dsp_delay import FixedDelay
from portable_dsp_gain import FixedGain
from portable_dsp_native import ABI_VERSION, load_library


def check_capabilities(library_path, *, include_sidechain):
    library = load_library(library_path)
    capability = library.portable_dsp_c_capability_id
    capability.argtypes = [ctypes.c_size_t]
    capability.restype = ctypes.c_char_p
    advertised = set(takewhile(lambda identifier: identifier is not None, map(capability, count())))
    required = {b"gain", b"biquad", b"delay"}
    if include_sidechain:
        required.add(b"compressor-sidechain")
    if not required <= advertised:
        raise RuntimeError(f"Missing native capabilities: {sorted(required - advertised)}")
    return sorted(identifier.decode("ascii") for identifier in required)


def run_case(library_path, sample_rate, stereo_source, case):
    channels = case["channels"]
    native = case["native"]
    expected = array("f", case["output"])
    for index in native.get("negativeZeroSampleIndices", []):
        if expected[index] != 0:
            raise ValueError("A signed-zero override can only refer to an expected zero.")
        expected[index] = -0.0
    source = list(stereo_source if channels == 2 else stereo_source[::2])
    source.extend([0] * (len(expected) - len(source)))
    frames = len(source) // channels
    if sum(native["splits"]) != frames or len(source) != len(expected):
        raise ValueError(f"Fixture lengths disagree for {case['graphId']}.")
    options = dict(sample_rate_hz=sample_rate, max_block_frames=frames, channels=channels)
    gain = None
    if "delayFrames" in native:
        gain = FixedGain(library_path)
        processor = FixedDelay(library_path, delay_frames=native["delayFrames"], **options)
    else:
        processor = Biquad(library_path, coefficients=native["coefficients"], **options)

    def replay(partition, *, check_rejection=False):
        rendered = array("f")
        offset = 0
        for index, block_frames in enumerate(partition):
            end = offset + block_frames * channels
            block = array("f", source[offset:end])
            if gain is not None:
                gain.apply(block, native["gain"])
            processor.process(block)
            rendered.extend(block)
            offset = end
            if index == 0 and check_rejection:
                oversized = array("f", [0.25]) * ((frames + 1) * channels)
                saved = oversized.tobytes()
                try:
                    processor.process(oversized)
                except ValueError:
                    if oversized.tobytes() != saved:
                        raise AssertionError("The refused block changed its caller buffer.")
                else:
                    raise AssertionError("The ABI accepted an oversized block.")
        if rendered.tobytes() != expected.tobytes():
            raise AssertionError(f"{case['graphId']} at {sample_rate} Hz, {partition}: {list(rendered)}")

    with processor:
        replay([frames])
        processor.reset()
        replay(native["splits"], check_rejection=True)
        processor.reset()
        replay([1] * frames)
    return {
        "graphId": case["graphId"],
        "sampleRateHz": sample_rate,
        "channels": channels,
        "partitions": [[frames], native["splits"], [1] * frames],
        "output": list(expected),
        "resetCount": 2,
        "oversizedBlockRejectedWithoutBufferOrOutputChange": True,
    }


def run_sidechain(library_path, sample_rate, case):
    channels = case["channels"]
    program = array("f", case["program"])
    detector = array("f", case["monoDetector"])
    expected = array("f", case["output"])
    frames = len(detector)
    if sum(case["splits"]) != frames or len(program) != frames * channels:
        raise ValueError("Sidechain fixture lengths disagree.")
    with Compressor(library_path, sample_rate_hz=sample_rate, max_block_frames=frames,
                    channels=channels, threshold_db=case["thresholdDb"], ratio=case["ratio"]) as compressor:
        whole = program[:]
        compressor.process_sidechain(whole, detector)
        compressor.reset()
        rendered = array("f")
        offset = 0
        for length in case["splits"]:
            end = offset + length
            block = program[offset * channels:end * channels]
            key = detector[offset:end]
            if offset == 0:
                before = block.tobytes()
                try:
                    compressor.process_sidechain(block, block, detector_channels=channels)
                except ValueError:
                    if block.tobytes() != before:
                        raise AssertionError("Refusing the aliased route changed the program.")
                else:
                    raise AssertionError("The ABI accepted the aliased sidechain route.")
            compressor.process_sidechain(block, key)
            rendered.extend(block)
            offset = end
        if whole.tobytes() != expected.tobytes() or rendered.tobytes() != expected.tobytes():
            raise AssertionError(f"Unexpected sidechain PCM at {sample_rate} Hz: {list(rendered)}")
    return {
        "sampleRateHz": sample_rate,
        "programChannels": channels,
        "detectorChannels": 1,
        "partitions": [[frames], case["splits"]],
        "output": list(rendered),
        "aliasedRouteRejectedWithoutBufferOrOutputChange": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="Trusted local Portable DSP shared library")
    parser.add_argument("fixture", type=Path, help="examples/sdk/adoption-vectors.json")
    parser.add_argument("--sidechain", action="store_true", help="Also require and test the external detector port")
    args = parser.parse_args()
    vectors = json.loads(args.fixture.read_text(encoding="utf-8"))
    fixture = vectors["offlineDsp"]
    capabilities = check_capabilities(args.library, include_sidechain=args.sidechain)
    print(json.dumps({
        "abiVersion": ABI_VERSION,
        "librarySha256": hashlib.sha256(args.library.read_bytes()).hexdigest(),
        "operatingSystem": platform.platform(),
        "architecture": platform.machine() or sysconfig.get_platform().removeprefix("win-"),
        "pythonVersion": platform.python_version(),
        "scope": "offline native interleaved float32 processor replay",
        "capabilities": capabilities,
        "cases": [
            run_case(args.library, rate, fixture["input"], case)
            for rate in fixture["nativeSampleRatesHz"] for case in fixture["cases"]
        ],
        "sidechainCases": [
            run_sidechain(args.library, rate, vectors["nativeSidechain"])
            for rate in fixture["nativeSampleRatesHz"]
        ] if args.sidechain else [],
    }, indent=2))


if __name__ == "__main__":
    main()
