# SPDX-License-Identifier: MIT
"""Compare a selected prepared graph's Float64 and native Float32 output."""

import argparse
from array import array
from contextlib import ExitStack
from hashlib import sha256
import json
from pathlib import Path
import struct
import sys

from ostf_sdk import OstfpLimits, SdkError, inspect_edition_ostfp, render_portable_dsp_serial

from native_dsp_preflight import check_graph


FRAMES = 257
CHANNELS = 2
PARTITION = (1, 31, 17, 64, 5, 139)
ABSOLUTE_TOLERANCE = 2 ** -23
LIMITS = OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000, max_members=32)


def encode(values, kind):
    return struct.pack(f"<{len(values)}{kind}", *values)


def native_replay(library, processor, rate, program, detector):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "sdk/portable-dsp/examples/c-api"))
    from portable_dsp_biquad import Biquad
    from portable_dsp_compressor import Compressor
    from portable_dsp_delay import FixedDelay
    from portable_dsp_gain_smoother import GainSmoother
    from portable_dsp_runtime_inventory import check_runtime

    runtime = check_runtime(library, processor)
    if runtime["status"] != "available":
        raise ValueError(runtime["findings"])
    options = {"sample_rate_hz": rate, "max_block_frames": FRAMES, "channels": CHANNELS}
    with ExitStack() as stack:
        if processor == "gain-filter-delay":
            gain = stack.enter_context(GainSmoother(library, max_block_frames=FRAMES, channels=CHANNELS,
                                                    max_events=0, initial_gain=0.5))
            biquad = stack.enter_context(Biquad(library, **options, coefficients=(0.5, 0.5, 0, 0, 0)))
            delay = stack.enter_context(FixedDelay(library, **options, delay_frames=3))
            stages = (gain, biquad, delay)
        else:
            compressor = stack.enter_context(Compressor(library, **options, threshold_db=0, ratio=2))

        def render(parts):
            output = array("f")
            start = 0
            for count in parts:
                end = start + count
                block = array("f", program[start * CHANNELS:end * CHANNELS])
                if detector is None:
                    for stage in stages:
                        stage.process(block)
                else:
                    key = array("f", detector[start:end])
                    compressor.process_sidechain(block, key, detector_channels=1)
                    if key.tolist() != detector[start:end]:
                        raise ValueError("The native callback changed the detector input.")
                output.extend(block)
                start = end
            return output

        whole = render((FRAMES,))
        if detector is None:
            gain.reset(0.5)
            biquad.reset()
            delay.reset()
        else:
            compressor.reset()
        split = render(PARTITION)
    if whole.tobytes() != split.tobytes():
        raise ValueError("Native PCM differs after reset and uneven block partitioning.")
    return whole, runtime


def check(source, library, processor, rate):
    binding = check_graph(source, LIMITS, processor, processor, rate, CHANNELS)
    if binding["status"] != "matched-configuration":
        raise ValueError(binding["findings"])
    project = inspect_edition_ostfp(source, LIMITS)
    program = [((frame * 17 + channel * 59) % 257 - 128) / 256
               for frame in range(FRAMES) for channel in range(CHANNELS)]
    detector = None if processor == "gain-filter-delay" else [[0.25, 1.0, 1.5, 3.0, 4.0][frame % 5]
                                                            for frame in range(FRAMES)]
    raw_program = encode(program, "d")
    options = {"sampleRateHz": rate, "channels": CHANNELS, "includeTail": False,
               "maxFrames": FRAMES, "maxNodeSamples": FRAMES * CHANNELS * 4, "maxDelaySamples": 6}
    files = {"input.f64le": raw_program}
    if detector is not None:
        files["detector.f64le"] = encode(detector, "d")
        options["sidechain"] = {"portId": "sidechain", "inputF64le": files["detector.f64le"]}
        try:
            render_portable_dsp_serial(project, processor, raw_program, {
                **options, "sidechain": {"portId": "sidechain", "inputF64le": encode(detector * 2, "d")},
            })
        except SdkError as error:
            if error.diagnostic.code != "SDK.INVALID_ARGUMENT" or error.pointer != "/invocation/sidechain/inputF64le":
                raise
        else:
            raise ValueError("The declared mono detector accepted the wrong buffer width.")
    reference = render_portable_dsp_serial(project, processor, raw_program, options)
    if reference["status"] != "complete" or reference["completedFrames"] != FRAMES:
        raise ValueError("The Float64 renderer did not complete the reference interval.")
    native, runtime = native_replay(library, processor, rate, program, detector)
    files.update({"reference.f64le": reference["output"].copy_bytes(), "native.f32le": encode(native, "f")})
    difference = max(abs(expected - actual) for (expected,), actual in
                     zip(struct.iter_unpack("<d", files["reference.f64le"]), native, strict=True))
    if difference > ABSOLUTE_TOLERANCE:
        raise ValueError(f"The Float32 output differs by {difference}, above {ABSOLUTE_TOLERANCE}.")
    return {
        "graphBinding": binding, "archiveIdentity": reference["archiveIdentity"], "runtime": runtime,
        "sampleRateHz": rate, "channels": CHANNELS, "frames": FRAMES, "nativeSplit": PARTITION,
        "maxAbsoluteError": difference, "absoluteTolerance": ABSOLUTE_TOLERANCE,
        "files": {name: {"byteLength": len(data), "sha256": sha256(data).hexdigest()} for name, data in files.items()},
    }, files


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("library", type=Path, help="Trusted local Portable DSP shared library")
    parser.add_argument("processor", choices=("gain-filter-delay", "mono-sidechain-compressor"))
    parser.add_argument("output", type=Path, help="New report directory")
    parser.add_argument("--rate", type=int, default=44100)
    args = parser.parse_args()
    with args.project.open("rb") as stream:
        report, files = check(stream.read(LIMITS.max_archive_bytes + 1), args.library, args.processor, args.rate)
    args.output.mkdir()
    for name, data in files.items():
        (args.output / name).write_bytes(data)
    (args.output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
