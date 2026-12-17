# SPDX-License-Identifier: MIT
"""Check a saved threshold step and detector release in independent CLAP host captures."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
import json
from math import exp, isfinite
from pathlib import Path
from struct import iter_unpack, pack
import wave


DEVICE = import_module("check-clap-sidechain-device-callback")
RATE = 48000
START, CHANGE, RELEASE, END = 7200, 10560, 11040, 14400
TOLERANCE = 5e-8
CLAP_PARAM_VALUE = 5


def prepare(output):
    output.mkdir()
    for name, channels, samples in (
        ("program.wav", 2, pack("<hh", 16384, -8192) * RATE),
        ("detector.wav", 1, pack("<h", 16384) * RELEASE + bytes(2 * (RATE - RELEASE))),
    ):
        with wave.open(str(output / name), "wb") as stream:
            stream.setparams((channels, 2, RATE, 0, "NONE", "not compressed"))
            stream.writeframes(samples)


def verify_trace(trace_path):
    trace, _, blocks, pcm = DEVICE.read_playback_window(trace_path, RATE, START, END - START)
    events = trace.get("events")
    if trace.get("omitted") != 0 or not isinstance(events, list):
        raise ValueError("A complete event trace is required.")
    origin = blocks[0][1] - blocks[0][0]
    boundaries = {callback: frames for _, callback, frames, _, _ in blocks}
    first_change = None
    for event in events:
        if event["type"] != CLAP_PARAM_VALUE:
            continue
        frame = event["frame"] - origin
        if not START <= frame < END:
            continue
        offset = event["offset"]
        if (type(offset) is not int or not 0 <= offset < boundaries.get(event["frame"] - offset, 0)
                or event.get("paramId") != 0
                or any(event.get(field) != -1 for field in ("noteId", "port", "channel", "key"))):
            raise ValueError(f"Unexpected parameter event at project frame {frame}.")
        if event["value"] != (-12 if frame < CHANGE else -24):
            raise ValueError(f"Threshold automation differs at project frame {frame}.")
        if event["value"] == -24 and first_change is None:
            first_change = (frame, offset)
    if first_change is None or first_change[0] != CHANGE:
        raise ValueError(f"Expected the first -24 dBFS event at project frame {CHANGE}; observed {first_change}.")

    maximum = 0.0
    if len(pcm) != (END - START) * 8:
        raise ValueError("The selected stereo PCM window is incomplete.")
    for frame, (left, right) in enumerate(iter_unpack("<ff", pcm), START):
        envelope = 0.5 * exp(-max(0, frame + 1 - RELEASE) / (RATE * 0.05))
        threshold = 10 ** ((-12 if frame < CHANGE else -24) / 20)
        gain = min(1, (threshold / envelope) ** (2 / 3))
        if not (isfinite(left) and isfinite(right)):
            raise ValueError(f"Non-finite output at project frame {frame}.")
        error = max(abs(left - 0.5 * gain), abs(right + 0.25 * gain))
        if error > TOLERANCE:
            raise ValueError(f"Callback PCM differs at project frame {frame}, absolute error {error:.9g}.")
        maximum = max(maximum, error)
    return ({
        "sampleRateHz": RATE, "projectFrameRange": [START, END], "curveChangeFrame": CHANGE,
        "curveChangeCallbackOffset": first_change[1], "detectorReleaseFrame": RELEASE,
        "activeCallbackCount": len(blocks), "blockSizes": sorted({row[2] for row in blocks}),
        "maxAbsoluteError": maximum, "pcmSha256": sha256(pcm).hexdigest(),
        "callbackResources": DEVICE.CALLBACK.callback_resources(trace, blocks),
    }, pcm)


def main():
    parser = ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prepare", type=Path, help="Create WAV inputs in a new directory")
    mode.add_argument("--trace", type=Path, help="First host playback trace")
    parser.add_argument("--reopened", type=Path, help="Second playback trace after reopening the saved session")
    args = parser.parse_args()
    if args.reopened is not None and args.trace is None:
        parser.error("--reopened requires --trace")
    try:
        if args.prepare is not None:
            prepare(args.prepare)
            return
        original, pcm = verify_trace(args.trace)
        result = {"scope": "native-host-sidechain-automation-callback-pcm", "original": original}
        if args.reopened is not None:
            if args.trace.samefile(args.reopened):
                raise ValueError("Supply a separate playback capture after reopening.")
            reopened, reopened_pcm = verify_trace(args.reopened)
            if pcm != reopened_pcm:
                raise ValueError("Reopened session PCM differs from the first playback capture.")
            result["reopened"] = reopened
        print(json.dumps(result, indent=2, allow_nan=False))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify sidechain automation capture: {error}\n")


if __name__ == "__main__":
    main()
