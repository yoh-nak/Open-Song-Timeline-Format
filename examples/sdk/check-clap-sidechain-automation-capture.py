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
RATES = (44100, 48000, 96000)
TOLERANCE = 5e-8
CLAP_PARAM_VALUE = 5


def fixture_frames(rate):
    # The fixture uses fixed wall-clock times and rates divisible by 100 Hz.
    unit = rate // 100
    return 15 * unit, 22 * unit, 23 * unit, 30 * unit


def prepare(output, rate=48000):
    _, _, release, _ = fixture_frames(rate)
    output.mkdir()
    for name, channels, samples in (
        ("program.wav", 2, pack("<hh", 16384, -8192) * rate),
        ("detector.wav", 1, pack("<h", 16384) * release + bytes(2 * (rate - release))),
    ):
        with wave.open(str(output / name), "wb") as stream:
            stream.setparams((channels, 2, rate, 0, "NONE", "not compressed"))
            stream.writeframes(samples)


def verify_trace(trace_path, rate=48000):
    start, change, release, end = fixture_frames(rate)
    trace, _, blocks, pcm = DEVICE.read_playback_window(trace_path, rate, start, end - start)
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
        if not start <= frame < end:
            continue
        offset = event["offset"]
        if (type(offset) is not int or not 0 <= offset < boundaries.get(event["frame"] - offset, 0)
                or event.get("paramId") != 0
                or any(event.get(field) != -1 for field in ("noteId", "port", "channel", "key"))):
            raise ValueError(f"Unexpected parameter event at project frame {frame}.")
        if event["value"] != (-12 if frame < change else -24):
            raise ValueError(f"Threshold automation differs at project frame {frame}.")
        if event["value"] == -24 and first_change is None:
            first_change = (frame, offset)
    if first_change is None or first_change[0] != change:
        raise ValueError(f"Expected the first -24 dBFS event at project frame {change}; observed {first_change}.")

    maximum = 0.0
    if len(pcm) != (end - start) * 8:
        raise ValueError("The selected stereo PCM window is incomplete.")
    for frame, (left, right) in enumerate(iter_unpack("<ff", pcm), start):
        envelope = 0.5 * exp(-max(0, frame + 1 - release) / (rate * 0.05))
        threshold = 10 ** ((-12 if frame < change else -24) / 20)
        gain = min(1, (threshold / envelope) ** (2 / 3))
        if not (isfinite(left) and isfinite(right)):
            raise ValueError(f"Non-finite output at project frame {frame}.")
        error = max(abs(left - 0.5 * gain), abs(right + 0.25 * gain))
        if error > TOLERANCE:
            raise ValueError(f"Callback PCM differs at project frame {frame}, absolute error {error:.9g}.")
        maximum = max(maximum, error)
    return ({
        "sampleRateHz": rate, "projectFrameRange": [start, end], "curveChangeFrame": change,
        "curveChangeCallbackOffset": first_change[1], "detectorReleaseFrame": release,
        "activeCallbackCount": len(blocks), "blockSizes": sorted({row[2] for row in blocks}),
        "maxAbsoluteError": maximum, "pcmSha256": sha256(pcm).hexdigest(),
        "callbackResources": DEVICE.CALLBACK.callback_resources(trace, blocks),
    }, pcm)


def verify_mixdown(path, rate, callback_pcm):
    """Compare a frame-zero Float32 mixdown against the verified callback window."""
    wave_reader = import_module("check-retained-dawproject-capture")
    payload = DEVICE.PACKETS.read_bounded(path, DEVICE.MAX_CAPTURE_BYTES)
    frames, samples = wave_reader.float32_wave(payload, 2, rate)
    start, _, _, end = fixture_frames(rate)
    if frames < end:
        raise ValueError("The rendered WAV does not cover the verified callback window.")
    actual = samples[start * 8:end * 8]
    if actual != callback_pcm:
        for frame, (rendered, observed) in enumerate(
                zip(iter_unpack("<Q", actual), iter_unpack("<Q", callback_pcm), strict=True), start):
            if rendered != observed:
                raise ValueError(f"Rendered WAV differs from callback PCM at project frame {frame}.")
    return {"waveSha256": sha256(payload).hexdigest(), "frames": frames, "projectFrameRange": [start, end]}


def main():
    parser = ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prepare", type=Path, help="Create WAV inputs in a new directory")
    mode.add_argument("--trace", type=Path, help="First host playback trace")
    parser.add_argument("--reopened", type=Path, help="Second playback trace after reopening the saved session")
    parser.add_argument("--peer-trace", type=Path, help="Playback trace from a second host at the same rate")
    parser.add_argument("--rate", type=int, choices=RATES, default=48000, help="Project and callback sample rate")
    parser.add_argument("--rendered-wav", type=Path, help="Optional frame-zero stereo Float32 mixdown")
    args = parser.parse_args()
    if args.trace is None and any((args.reopened, args.peer_trace, args.rendered_wav)):
        parser.error("--reopened, --peer-trace and --rendered-wav require --trace")
    try:
        if args.prepare is not None:
            prepare(args.prepare, args.rate)
            return
        original, pcm = verify_trace(args.trace, args.rate)
        result = {"scope": "native-host-sidechain-automation-callback-pcm", "original": original}
        if args.reopened is not None:
            if args.trace.samefile(args.reopened):
                raise ValueError("Supply a separate playback capture after reopening.")
            reopened, reopened_pcm = verify_trace(args.reopened, args.rate)
            if pcm != reopened_pcm:
                raise ValueError("Reopened session PCM differs from the first playback capture.")
            result["reopened"] = reopened
        if args.peer_trace is not None:
            if args.trace.samefile(args.peer_trace) or (args.reopened and args.reopened.samefile(args.peer_trace)):
                raise ValueError("Supply a separate playback capture for the second host.")
            peer, peer_pcm = verify_trace(args.peer_trace, args.rate)
            if pcm != peer_pcm:
                raise ValueError("Peer host callback PCM differs from the first capture.")
            result["peer"] = peer
        if args.rendered_wav is not None:
            result["renderedWav"] = verify_mixdown(args.rendered_wav, args.rate, pcm)
        print(json.dumps(result, indent=2, allow_nan=False))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify sidechain automation capture: {error}\n")


if __name__ == "__main__":
    main()
