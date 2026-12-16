# SPDX-License-Identifier: MIT
"""Compare a restored sidechain's live callback PCM with a reference render."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path

CAPTURE = import_module("check-clap-sidechain-device-callback")


def verify(trace_path, reference_path, rate, start):
    reference = CAPTURE.PACKETS.read_bounded(reference_path, CAPTURE.MAX_CAPTURE_BYTES)
    if rate <= 0 or not reference or len(reference) % 8:
        raise ValueError("Expected a positive sample rate and complete stereo Float32 frames.")
    frames = len(reference) // 8
    trace, _, selected, pcm = CAPTURE.read_playback_window(trace_path, rate, start, frames)
    if pcm != reference:
        raise ValueError("Callback PCM differs from the reference render.")
    resources = CAPTURE.CALLBACK.callback_resources(trace, selected)
    if resources["status"] == "not-measured":
        raise ValueError("Expected a calibrated callback resource observation.")
    return {
        "scope": "processor-callback-pcm",
        "sampleRateHz": rate,
        "projectFrameWindow": [start, start + frames],
        "pcmSha256": sha256(pcm).hexdigest(),
        "callbackCount": len(selected),
        "blockSizes": sorted({size for _, _, size, _, _ in selected}),
        "maxCallbackNs": max(duration for _, _, _, duration, _ in selected),
        "callsExceedingBlockDuration": sum(
            duration * rate > size * 1_000_000_000 for _, _, size, duration, _ in selected
        ),
        "resources": resources,
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("trace_path", type=Path)
    parser.add_argument("reference_path", type=Path)
    parser.add_argument("--rate", type=int, required=True)
    parser.add_argument("--start", type=int, default=0)
    try:
        result = verify(**vars(parser.parse_args()))
        print(json.dumps(result, indent=2))
        return int(result["callsExceedingBlockDuration"] > 0)
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify the restored sidechain callbacks: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
