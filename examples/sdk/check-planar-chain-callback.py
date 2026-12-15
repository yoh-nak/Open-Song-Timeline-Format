# SPDX-License-Identifier: MIT
"""Prepare and check the common planar DSP chain in a traced CLAP host."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
import json
from math import isfinite, sqrt
import os
from pathlib import Path
import struct
import subprocess
from tempfile import TemporaryDirectory
import wave

from preset_map_inputs import read_bounded

callback = import_module("check-basic-graph-callback")
SAMPLE_RATES = (44100, 48000, 96000)
TOLERANCE = 2e-7
PCM_FRAME_BYTES = 8


def fixture(rate):
    # Match examples/common/prepared_chain_fixture.h. A second burst checks that
    # restarting the gain pattern after silence does not restart the audio clock.
    origins = (140, rate)
    source = [(0.0, 0.0)] * (2 * rate)
    changes = {}
    for origin in origins:
        for frame in range(12):
            source[origin + frame] = ((frame % 5 + 1) / 8, -(frame % 3 + 1) / 16)
        changes.update({origin: 1.0, origin + 2: 0.5, origin + 9: 0.25})
    return source, changes


def expected_frames(source, changes):
    alpha = sqrt(3) - 1
    level = 1.0
    left = right = 0.0
    filtered = []
    for frame, (dry_left, dry_right) in enumerate(source):
        level = changes.get(frame, level)
        left += alpha * (level * dry_left - left)
        right += alpha * (level * dry_right - right)
        filtered.append((left, right))
    return [(0.0, 0.0)] * 3 + filtered[:-3]


def prepare(directory, rate):
    source, changes = fixture(rate)
    directory.mkdir()
    with wave.open(str(directory / "dry.wav"), "wb") as dry:
        dry.setparams((2, 2, rate, 0, "NONE", "not compressed"))
        dry.writeframes(b"".join(struct.pack("<hh", int(left * 32768), int(right * 32768))
                                 for left, right in source))
    lines = [f"OSTF-Gain-Steps-1 {rate} 1 {len(changes)}",
             *(f"{frame} {level}" for frame, level in changes.items())]
    (directory / "gain-steps.txt").write_text("\n".join(lines) + "\n", encoding="ascii")
    return {"sampleRateHz": rate, "frames": len(source), "gainEventFrames": list(changes)}


def verify(rate, trace_path, pcm_path):
    source, changes = fixture(rate)
    trace = json.loads(read_bounded(trace_path, 256_000))
    if trace["sampleRate"] != rate:
        raise ValueError("The capture sample rate differs from the fixture.")
    timing = callback.mpe.compare_callback_timing(trace, rate)
    pcm = callback.capture.read_callback_pcm(pcm_path, trace["callbackPcm"])
    blocks = trace["callbackTiming"]["blocks"]
    if any(status != 1 for _, _, status in blocks) or sum(n for n, _, _ in blocks) * PCM_FRAME_BYTES != len(pcm):
        raise ValueError("Successful callback blocks must account for the captured samples.")
    start = callback.timeline_start(trace["playingTimeline"], blocks, rate, len(source))
    actual = pcm[start * PCM_FRAME_BYTES:(start + len(source)) * PCM_FRAME_BYTES]
    expected = expected_frames(source, changes)
    maximum = 0.0
    for frame, ((left, right), (want_left, want_right)) in enumerate(
            zip(struct.iter_unpack("<ff", actual), expected, strict=True)):
        if not isfinite(left) or not isfinite(right):
            raise ValueError(f"Nonfinite sample at project frame {frame}.")
        error = max(abs(left - want_left), abs(right - want_right))
        if error > TOLERANCE:
            raise ValueError(f"PCM differs at project frame {frame}: absolute error {error}.")
        maximum = max(maximum, error)
    return {"sampleRateHz": rate, "matchedFrames": len(expected), "captureStartFrame": start,
            "gainEventFrames": list(changes), "maxAbsError": maximum, "tolerance": TOLERANCE,
            "projectPcmSha256": sha256(actual).hexdigest(), "timing": timing}


def run_reference(host, module):
    rate = 48000
    with TemporaryDirectory(prefix="ostf-planar-chain-") as directory:
        root = Path(directory)
        fixture, trace = root / "fixture", root / "trace"
        prepare(fixture, rate)
        trace.mkdir()
        environment = os.environ | {
            "OSTF_CLAP_PREPARED_GAIN_STEPS": str(fixture / "gain-steps.txt"),
            "OSTF_CLAP_NOTE_TRACE_DIR": str(trace),
            "OSTF_CLAP_CALLBACK_TIMING": "1",
            "OSTF_CLAP_CALLBACK_PCM": "1",
        }
        subprocess.run([str(host.resolve(strict=True)), str(module.resolve(strict=True)), "--planar-chain-transport"],
                       env=environment, check=True, timeout=30)
        traces, pcms = list(trace.glob("*.json")), list(trace.glob("*.f32"))
        if len(traces) != 1 or len(pcms) != 1:
            raise ValueError("Expected one callback trace and one Float32 sidecar.")
        return verify(rate, traces[0], pcms[0])


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--rate", type=int, choices=SAMPLE_RATES, default=48000)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prepare", type=Path, metavar="NEW_DIRECTORY")
    mode.add_argument("--capture", type=Path, nargs=2, metavar=("TRACE", "PCM"))
    mode.add_argument("--reference", type=Path, nargs=2, metavar=("HOST", "MODULE"))
    args = parser.parse_args()
    if args.reference:
        if args.rate != 48000:
            parser.error("The reference host uses 48 kHz.")
        result = run_reference(*args.reference)
    elif args.prepare:
        result = prepare(args.prepare, args.rate)
    else:
        result = verify(args.rate, *args.capture)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
