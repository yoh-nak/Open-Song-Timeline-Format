# SPDX-License-Identifier: MIT
"""Receive reviewed sidechain audio when the native device or port is unavailable."""

from argparse import ArgumentParser
import json
from pathlib import Path

from ostf_sdk import OstfpNativeSidechainPort, SdkError
from check_clap_sidechain_evidence import identity
from check_sidechain_daw_wave import MAX_WAVE_BYTES, decode_wave
from prepare_native_sidechain_host_inputs import LIMITS, bounded_file
from stage_native_sidechain_restore import stage_native_restore, write_new_stage

REVIEW_FORMAT = "OSTF-NativeSidechainRenderReview-1"
UNAVAILABLE = ("device-unavailable", "port-unavailable")


def encode(document):
    return (json.dumps(document, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")


def render_subjects(plan):
    """Identify the selected coverage, both prepared inputs and the native state."""
    return {
        "archive": plan["archive"],
        "plan": identity(encode(plan)),
        "routeId": plan["connection"]["id"],
        "sourceChannelId": plan["device"]["trackId"],
        "clock": plan["clock"],
        "inputsAndState": plan["files"],
    }


def stage_retained_restore(archive, route, port, channels, rate, frames, review, retained,
                           *, expected_sha256, review_sha256, unavailable):
    """Qualify a reviewed render and retain the full OSTFP and editable native inputs."""
    if unavailable not in UNAVAILABLE:
        raise SdkError("SDK.INVALID_ARGUMENT", "A receiver must report the unavailable device or port.",
                       pointer="/availability")
    if identity(review)["sha256"] != review_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "The reviewed render receipt has changed.", pointer="/review")
    plan, media = stage_native_restore(
        archive, route, port, channels, rate, frames, expected_sha256=expected_sha256,
    )
    expected = {"format": REVIEW_FORMAT, "subjects": render_subjects(plan), "renderWav": identity(retained)}
    if json.loads(review) != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "The render review differs from the restored inputs or WAV.",
                       pointer="/review/subjects")
    try:
        actual_rate, samples, _, encoding = decode_wave(retained, channels)
    except ValueError as error:
        raise SdkError("SDK.INVALID_DOCUMENT", str(error), pointer="/retained") from error
    if actual_rate != rate or len(samples) != frames * channels:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The render must cover the exact native frame window.",
                       pointer="/retained/clock")
    media.update({"source.ostfp": archive, "native-plan.json": encode(plan),
                  "render-review.json": review, "retained.wav": retained})
    result = {
        "format": "OSTF-NativeSidechainRetainedRestore-1",
        "sdkVersion": plan["sdkVersion"],
        "selectedSource": "retained-audio",
        "diagnostic": {"code": unavailable, "targetId": port.device_id, "pointer": "/availability"},
        "playback": {"media": "retained.wav", "channels": channels, "clock": plan["clock"],
                     "encoding": encoding},
        "nativeRestore": {"archive": "source.ostfp", "plan": "native-plan.json"},
        "files": {name: identity(data) for name, data in media.items()},
    }
    return result, media


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("archive", "port_observation", "review", "retained", "output"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--route", required=True)
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--review-sha256", required=True)
    parser.add_argument("--unavailable", choices=UNAVAILABLE, required=True)
    parser.add_argument("--frames", type=int, required=True)
    parser.add_argument("--rate", type=int, default=48000)
    parser.add_argument("--channels", type=int, choices=(1, 2), default=2)
    parser.add_argument("--verify", action="store_true", help="verify existing staged fallback bytes without writing")
    args = parser.parse_args()
    try:
        port = OstfpNativeSidechainPort(**json.loads(bounded_file(args.port_observation, 65536)))
        report, files = stage_retained_restore(
            bounded_file(args.archive, LIMITS.max_archive_bytes), args.route, port, args.channels, args.rate,
            args.frames, bounded_file(args.review, 65536), bounded_file(args.retained, MAX_WAVE_BYTES),
            expected_sha256=args.sha256, review_sha256=args.review_sha256, unavailable=args.unavailable,
        )
        receipt = encode(report)
        if args.verify:
            for name, expected in {**files, "receipt.json": receipt}.items():
                if bounded_file(args.output / name, len(expected)) != expected:
                    raise ValueError(f"{name} differs from the verified retained restore.")
        else:
            write_new_stage(args.output, "receipt.json", receipt, files)
        print(receipt.decode("utf-8"), end="")
    except SdkError as error:
        parser.exit(2, json.dumps({"code": error.diagnostic.code, "pointer": error.pointer,
                                   "message": error.diagnostic.message}) + "\n")
    except (OSError, TypeError, ValueError) as error:
        parser.exit(2, f"Could not stage the retained sidechain fallback: {error}\n")


if __name__ == "__main__":
    main()
