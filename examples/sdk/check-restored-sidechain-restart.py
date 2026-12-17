# SPDX-License-Identifier: MIT
"""Verify a restored sidechain after stopping and replaying from frame zero."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
from struct import iter_unpack


CAPTURE = import_module("check-clap-sidechain-device-callback")


def phases(trace, pcm, rate):
    timeline = trace["playingTimeline"]
    blocks = timeline["blocks"]
    zeros = [index for index, (_, seconds) in enumerate(blocks) if seconds == 0]
    if len(zeros) != 2 or zeros[0] != 0:
        raise ValueError("Expected exactly two playing phases starting at project frame zero.")
    first, restart = (
        CAPTURE.CALLBACK.playing_callbacks(
            {**trace, "playingTimeline": {**timeline, "blocks": phase}},
            pcm,
            rate,
        )
        for phase in (blocks[:zeros[1]], blocks[zeros[1]:])
    )
    if first[-1][1] + first[-1][2] > restart[0][1]:
        raise ValueError("The two playback phases overlap in the retained callback capture.")
    return first, restart


def verify(trace_path, reference_path, rate, start):
    packet_io = CAPTURE.PACKETS
    trace = json.loads(packet_io.read_bounded(trace_path, 2_000_000))
    name = trace["callbackPcm"]["file"]
    if Path(name).name != name or "/" in name or "\\" in name or not name.endswith(".f32"):
        raise ValueError("Expected a sibling Float32 callback recording.")
    pcm = packet_io.read_bounded(trace_path.with_name(name), CAPTURE.MAX_CAPTURE_BYTES)
    reference = packet_io.read_bounded(reference_path, CAPTURE.MAX_CAPTURE_BYTES)
    if rate <= 0 or start < 0 or not reference or len(reference) % 8:
        raise ValueError("Expected a complete stereo Float32 reference and a nonnegative start frame.")
    end = start + len(reference) // 8
    first, restart = phases(trace, pcm, rate)
    first_end = first[-1][0] + first[-1][2]
    restart_end = restart[-1][0] + restart[-1][2]
    if not start < first_end < end <= restart_end:
        raise ValueError("Expected a stop inside the reference window followed by a complete replay.")
    reset = trace["resetTrace"]
    reset_frames = reset["frames"]
    if reset["omitted"] or any(type(frame) is not int or not 0 <= frame <= len(pcm) // 8 for frame in reset_frames):
        raise ValueError("Expected a complete processor reset observation.")
    result = {}
    for label, rows, comparison_end in (("interrupted", first, first_end), ("restarted", restart, end)):
        if any(status != 1 or duration * rate > size * 1_000_000_000
               for _, _, size, duration, status in rows):
            raise ValueError(f"The processor returned an error or missed a block deadline: {label}.")
        origin = rows[0][1]
        silence = pcm[origin * 8:(origin + start) * 8]
        if any(sample != 0.0 for sample, in iter_unpack("<f", silence)):
            raise ValueError(f"Unexpected signal before the reference window: {label}.")
        captured = pcm[(origin + start) * 8:(origin + comparison_end) * 8]
        if captured != reference[:(comparison_end - start) * 8]:
            raise ValueError(f"Callback PCM differs from the reference: {label}.")
        result[label] = {
            "projectFrameWindow": [start, comparison_end],
            "callbackCount": len(rows),
            "pcmSha256": sha256(captured).hexdigest(),
            "resources": CAPTURE.CALLBACK.callback_resources(trace, rows),
        }
    return {"scope": "restored-sidechain-transport-restart", "sampleRateHz": rate,
            "processorResetFrames": reset_frames, "phases": result}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("reference", type=Path)
    parser.add_argument("--rate", type=int, required=True)
    parser.add_argument("--start", type=int, required=True, help="Project frame of the reference audio")
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.trace, args.reference, args.rate, args.start), indent=2, allow_nan=False))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify restarted sidechain playback: {error}\n")


if __name__ == "__main__":
    main()
