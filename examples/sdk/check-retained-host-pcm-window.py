# SPDX-License-Identifier: MIT
"""Compare a receiving host's frame-zero PCM16 WAV with a reviewed checkpoint window."""

from argparse import ArgumentParser
from base64 import b64decode
import json
from pathlib import Path
import re
import wave

from ostfp_handoff_preview import PCM_FRAME_LIMIT
from retained_playback_host import PlaybackRefused, byte_identity, refuse


def read_window(path, checkpoint_sha256):
    if re.fullmatch(r"[a-f0-9]{64}", checkpoint_sha256) is None:
        refuse("SDK.INVALID_ARGUMENT", "project", "/checkpointIdentity/sha256", "Expected an exact SHA-256 digest.")
    try:
        with path.open("rb") as stream:
            data = stream.read(512_001)
    except OSError:
        refuse("SDK.UNRESOLVED_RESOURCE", "project", "/pcmWindow", "The checkpoint window report could not be read.")
    if len(data) > 512_000:
        refuse("SDK.RESOURCE_LIMIT", "project", "/pcmWindow", "The checkpoint window report exceeds the byte limit.")
    try:
        report = json.loads(data.decode("utf-8"))
        checkpoint = report["checkpointIdentity"]
        window = report["pcmWindow"]
        first, end = window["frameRange"]
        clip_start, clip_end = report["targetFrameRange"]
        rate = window["sampleRateHz"]
        expected = b64decode(window["pcm16leBase64"], validate=True)
        if (any(type(frame) is not int or not 0 <= frame < 2**53 for frame in (first, end, clip_start, clip_end))
                or not 0 <= end - first <= PCM_FRAME_LIMIT or clip_start >= clip_end
                or clip_end - clip_start != report["playbackAudio"]["frameCount"]
                or type(rate) is not int or not 1 <= rate <= 384_000
                or rate != report["playbackAudio"]["sampleRateHz"]
                or len(expected) != (end - first) * 2 or byte_identity(expected) != window["pcmIdentity"]):
            raise ValueError("Inconsistent PCM window.")
        saved_sha256 = checkpoint["sha256"]
    except (KeyError, TypeError, ValueError, RecursionError):
        refuse("SDK.INVALID_STRUCTURE", "project", "/pcmWindow", "Expected a reviewed mono PCM16 window.")
    if saved_sha256 != checkpoint_sha256:
        refuse("SDK.STALE_ARTIFACT", "project", "/checkpointIdentity/sha256",
               "The PCM window belongs to a different checkpoint.")
    return first, end, clip_start, clip_end, rate, expected


def compare_window(report_path, wave_path, checkpoint_sha256):
    first, end, clip_start, clip_end, rate, expected = read_window(report_path, checkpoint_sha256)
    try:
        with wave.open(str(wave_path), "rb") as audio:
            if (audio.getnchannels(), audio.getsampwidth()) != (1, 2):
                refuse("SDK.INVALID_STRUCTURE", "mixdown", "/wav", "Expected a mono PCM16 mixdown.")
            if audio.getframerate() != rate:
                refuse("HANDOFF_PLAYBACK_RATE_MISMATCH", "mixdown", "/timeline/sampleRateHz",
                       "The rendered WAV uses a different sample rate.")
            if end > audio.getnframes():
                refuse("SDK.INVALID_STRUCTURE", "mixdown", "/pcmWindow/frameRange",
                       "The mixdown from frame zero does not cover the requested window.")
            audio.setpos(first)
            measured = audio.readframes(end - first)
    except (OSError, EOFError, ValueError, wave.Error):
        refuse("SDK.INVALID_STRUCTURE", "mixdown", "/wav", "The rendered WAV could not be read.")
    if len(measured) != len(expected):
        refuse("SDK.INVALID_STRUCTURE", "mixdown", "/pcmWindow/frameRange", "The requested PCM window is truncated.")
    if measured != expected:
        offset = next(i for i in range(0, len(expected), 2) if measured[i:i + 2] != expected[i:i + 2])
        frame = first + offset // 2
        zone = "retained-clip" if clip_start <= frame < clip_end else "outside-clip"
        raise PlaybackRefused({"status": "refused", "code": "HANDOFF_PCM_MISMATCH", "targetId": "mixdown",
                               "pointer": "/pcmWindow", "frame": frame, "zone": zone,
                               "cause": "The measured PCM differs at the indicated absolute frame."})
    return {"status": "matched", "checkpointSha256": checkpoint_sha256, "sampleRateHz": rate,
            "frameRange": [first, end], "pcmIdentity": byte_identity(measured)}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("window_report", type=Path)
    parser.add_argument("mixdown", type=Path)
    parser.add_argument("--expected-checkpoint-sha256", required=True)
    args = parser.parse_args()
    try:
        result = compare_window(args.window_report, args.mixdown, args.expected_checkpoint_sha256)
    except PlaybackRefused as error:
        parser.exit(1, json.dumps(error.report) + "\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
