# SPDX-License-Identifier: MIT
"""Review a native restore audition before switching away from retained sidechain audio."""

from argparse import ArgumentParser
import json
from pathlib import Path
import struct

from ostf_sdk import OstfpNativeSidechainPort, SdkError
from check_clap_sidechain_evidence import identity
from check_sidechain_daw_wave import MAX_HOST_ARTIFACT_BYTES, MAX_WAVE_BYTES, TOLERANCE, decode_wave
from prepare_native_sidechain_host_inputs import LIMITS, bounded_file
from stage_native_sidechain_fallback import REVIEW_FORMAT, encode, render_subjects, stage_retained_restore

OBSERVATION_FORMAT = "OSTF-NativeSidechainResumeObservation-1"


def review_resume(folder, port, observed, project, readback, audition, *, archive_sha256, review_sha256):
    def refused(code, pointer):
        return {"status": "refused", "selectedSource": "retained-audio",
                "diagnostic": {"code": code, "pointer": pointer, "targetId": port.device_id}}

    def read(name, limit=65536):
        return bounded_file(folder / name, limit)

    review = read("render-review.json")
    if identity(review)["sha256"] != review_sha256:
        return refused("SDK.STALE_ARTIFACT", "/review")
    approval = json.loads(review)
    if approval.get("format") != REVIEW_FORMAT:
        return refused("SDK.INVALID_DOCUMENT", "/review/format")
    subjects = approval["subjects"]
    archived = read("source.ostfp", LIMITS.max_archive_bytes)
    retained = read("retained.wav", MAX_WAVE_BYTES)
    previous = json.loads(read("receipt.json"))
    channels = previous["playback"]["channels"]
    clock = subjects["clock"]
    fallback, files = stage_retained_restore(
        archived, subjects["routeId"], port, channels, clock["sampleRateHz"], clock["frames"], review, retained,
        expected_sha256=archive_sha256, review_sha256=review_sha256, unavailable=previous["diagnostic"]["code"],
    )
    for name, content in {**files, "receipt.json": encode(fallback)}.items():
        if read(name, len(content)) != content:
            return refused("SDK.STALE_ARTIFACT", "/retained/" + name)

    if observed.get("format") != OBSERVATION_FORMAT or observed.get("subjects") != render_subjects(
        json.loads(files["native-plan.json"])
    ):
        return refused("SDK.STALE_ARTIFACT", "/observation/subjects")
    for name, payload in (("preparedProject", project), ("deviceState", readback), ("audition", audition)):
        if observed.get(name) != identity(payload):
            return refused("SDK.STALE_ARTIFACT", "/observation/" + name)
    native_port = OstfpNativeSidechainPort(**observed["port"])
    if native_port != port:
        return refused("RECEIVER.PORT_MISMATCH", "/observation/port")
    if readback != files["device-state.bin"]:
        return refused("RECEIVER.STATE_MISMATCH", "/observation/deviceState")
    expected_rate, expected, _, _ = decode_wave(retained, channels)
    actual_rate, actual, _, _ = decode_wave(audition, channels)
    if actual_rate != expected_rate or len(actual) != len(expected):
        return refused("RECEIVER.CLOCK_MISMATCH", "/observation/audition")
    peak = max(abs(a - b) for a, b in zip(actual, expected, strict=True))
    if peak > TOLERANCE:
        return refused("RECEIVER.OUTPUT_MISMATCH", "/observation/audition")
    pcm = struct.pack(f"<{len(actual)}f", *actual)
    return {"status": "eligible", "selectedSource": "retained-audio",
            "nativeCandidate": {"preparedProject": identity(project), "subjects": subjects,
                                "deviceState": identity(readback), "auditionPcm": identity(pcm),
                                "maxAbsoluteError": peak, "absoluteTolerance": TOLERANCE}}


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("staged", "port", "observation", "project", "readback", "audition"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--review-sha256", required=True)
    args = parser.parse_args()
    try:
        result = review_resume(
            args.staged, OstfpNativeSidechainPort(**json.loads(bounded_file(args.port, 65536))),
            json.loads(bounded_file(args.observation, 65536)),
            bounded_file(args.project, MAX_HOST_ARTIFACT_BYTES),
            bounded_file(args.readback, LIMITS.max_archive_bytes), bounded_file(args.audition, MAX_WAVE_BYTES),
            archive_sha256=args.sha256, review_sha256=args.review_sha256,
        )
    except (KeyError, OSError, SdkError, TypeError, ValueError) as error:
        parser.exit(2, f"Could not review the native resume: {error}\n")
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "eligible" else 1


if __name__ == "__main__":
    raise SystemExit(main())
