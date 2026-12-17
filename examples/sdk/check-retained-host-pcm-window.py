# SPDX-License-Identifier: MIT
"""Compare a receiving host's frame-zero PCM16 WAV with a reviewed checkpoint window."""

from argparse import ArgumentParser
from base64 import b64decode
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import re
import wave

from ostfp_handoff_preview import PCM_FRAME_LIMIT
from retained_playback_host import PlaybackRefused, byte_identity, refuse


def read_window(path, checkpoint_sha256, report_sha256, archive_identity=None):
    if re.fullmatch(r"[a-f0-9]{64}", checkpoint_sha256) is None:
        refuse("SDK.INVALID_ARGUMENT", "project", "/checkpointIdentity/sha256", "Expected an exact SHA-256 digest.")
    if report_sha256 is not None and re.fullmatch(r"[a-f0-9]{64}", report_sha256) is None:
        refuse("SDK.INVALID_ARGUMENT", "window-report", "/windowReportIdentity/sha256", "Expected an exact SHA-256 digest.")
    try:
        with path.open("rb") as stream:
            data = stream.read(512_001)
    except OSError:
        refuse("SDK.UNRESOLVED_RESOURCE", "project", "/pcmWindow", "The checkpoint window report could not be read.")
    if len(data) > 512_000:
        refuse("SDK.RESOURCE_LIMIT", "project", "/pcmWindow", "The checkpoint window report exceeds the byte limit.")
    report_identity = byte_identity(data) if report_sha256 is not None else None
    if report_identity is not None and report_identity["sha256"] != report_sha256:
        refuse("SDK.STALE_ARTIFACT", "window-report", "/windowReportIdentity/sha256",
               "The PCM window report changed since review.")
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
        saved_archive = report.get("archiveIdentity")
    except (KeyError, TypeError, ValueError, RecursionError):
        refuse("SDK.INVALID_STRUCTURE", "project", "/pcmWindow", "Expected a reviewed mono PCM16 window.")
    if saved_sha256 != checkpoint_sha256:
        refuse("SDK.STALE_ARTIFACT", "project", "/checkpointIdentity/sha256",
               "The PCM window belongs to a different checkpoint.")
    if archive_identity is not None and saved_archive != archive_identity:
        refuse("SDK.STALE_ARTIFACT", "window-report", "/archiveIdentity",
               "The PCM window and the receiving project refer to different OSTFP archives.")
    return (first, end, clip_start, clip_end, rate, expected), report_identity


def converted_window(source, path, digest, rounding, tail_frames):
    first, end, clip_start, clip_end, source_rate, _ = source
    if re.fullmatch(r"[a-f0-9]{64}", digest) is None:
        refuse("SDK.INVALID_ARGUMENT", "converted-media", "/conversion/sha256", "Expected an exact SHA-256 digest.")
    try:
        with path.open("rb") as stream:
            wav = stream.read(2_000_001)
    except OSError:
        refuse("SDK.UNRESOLVED_RESOURCE", "converted-media", "/conversion/wav", "The converted WAV could not be read.")
    if len(wav) > 2_000_000:
        refuse("SDK.RESOURCE_LIMIT", "converted-media", "/conversion/wav", "The converted WAV exceeds the byte limit.")
    identity = byte_identity(wav)
    if identity["sha256"] != digest:
        refuse("SDK.STALE_ARTIFACT", "converted-media", "/conversion/sha256", "The converted WAV changed since review.")
    try:
        with wave.open(BytesIO(wav), "rb") as audio:
            rate = audio.getframerate()
            if (audio.getnchannels(), audio.getsampwidth()) != (1, 2) or not 1 <= rate <= 384_000:
                raise ValueError("Expected mono PCM16 at a supported rate.")
            frames = audio.getnframes()
            pcm = audio.readframes(frames)
        if len(pcm) != frames * 2:
            raise ValueError("Incomplete converted WAV.")
    except (EOFError, ValueError, wave.Error):
        refuse("SDK.INVALID_STRUCTURE", "converted-media", "/conversion/wav", "Expected a complete mono PCM16 WAV.")
    if rate == source_rate or not first <= clip_start < clip_end <= end:
        refuse("SDK.INVALID_ARGUMENT", "converted-media", "/conversion/frameRange",
               "Review the full retained clip and provide a converted WAV at a different rate.")
    output_range = import_module("check-retained-rate-conversion").output_range
    try:
        start, stop = output_range(clip_start, clip_end, rate, rounding, source_rate=source_rate)
        begin, finish = output_range(first, end, rate, rounding, source_rate=source_rate)
    except ValueError:
        refuse("SDK.INVALID_ARGUMENT", "timeline", "/conversion/frameRange",
               "The receiving rate must map each start to a whole output frame.")
    if finish - begin > 1_000_000:
        refuse("SDK.RESOURCE_LIMIT", "timeline", "/conversion/frameRange", "The converted window exceeds the frame limit.")
    if frames != stop - start + tail_frames or stop + tail_frames > finish:
        refuse("SDK.INVALID_STRUCTURE", "converted-media", "/conversion/frameRange",
               "The converted PCM must cover the rounded clip and declared tail within the requested window.")
    output = bytearray((finish - begin) * 2)
    offset = (start - begin) * 2
    output[offset:offset + len(pcm)] = pcm
    comparison = (begin, finish, start, stop, rate, output)
    conversion = {"sourceRateHz": source_rate, "sourceClipFrameRange": [clip_start, clip_end],
                  "convertedClipFrameRange": [start, stop], "convertedMedia": identity,
                  "endRounding": rounding, "tailFrames": tail_frames}
    return comparison, conversion


def compare_window(report_path, wave_path, checkpoint_sha256, *, convert=None, report_sha256=None,
                   archive_identity=None):
    window, report_identity = read_window(report_path, checkpoint_sha256, report_sha256, archive_identity)
    conversion = None
    if convert is not None:
        window, conversion = converted_window(window, *convert)
    first, end, clip_start, clip_end, rate, expected = window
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
        if conversion and clip_end <= frame < clip_end + conversion["tailFrames"]:
            zone = "declared-tail"
        raise PlaybackRefused({"status": "refused", "code": "HANDOFF_PCM_MISMATCH", "targetId": "mixdown",
                               "pointer": "/pcmWindow", "frame": frame, "zone": zone,
                               "cause": "The measured PCM differs at the indicated absolute frame."})
    result = {"status": "matched", "checkpointSha256": checkpoint_sha256, "sampleRateHz": rate,
              "frameRange": [first, end], "pcmIdentity": byte_identity(measured)}
    if report_identity is not None:
        result["windowReportIdentity"] = report_identity
    if conversion is not None:
        result["conversion"] = conversion
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("window_report", type=Path)
    parser.add_argument("mixdown", type=Path)
    parser.add_argument("--expected-checkpoint-sha256", required=True)
    parser.add_argument("--expected-window-report-sha256",
                        help="Require the exact reviewed bytes before opening the mixdown or converted media")
    parser.add_argument("--converted-media", type=Path)
    parser.add_argument("--expected-converted-sha256")
    parser.add_argument("--end-rounding", choices=("up", "down"))
    parser.add_argument("--tail-frames", type=int, default=0)
    args = parser.parse_args()
    conversion = (args.converted_media, args.expected_converted_sha256, args.end_rounding)
    if (any(v is not None for v in conversion) != all(v is not None for v in conversion)
            or args.tail_frames < 0 or (args.tail_frames and args.converted_media is None)):
        parser.error("Pass converted media, its SHA-256 and end rounding together. A declared tail must be nonnegative.")
    try:
        result = compare_window(args.window_report, args.mixdown, args.expected_checkpoint_sha256,
                                convert=(*conversion, args.tail_frames) if args.converted_media is not None else None,
                                report_sha256=args.expected_window_report_sha256)
    except PlaybackRefused as error:
        parser.exit(1, json.dumps(error.report) + "\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
