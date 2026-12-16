# SPDX-License-Identifier: MIT
"""Measure an independent native PCM reader against a saved OSTFP render alternative."""

import argparse
from hashlib import file_digest
import json
from pathlib import Path
import platform
import subprocess
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION
from ostfp_handoff_preview import LIMITS, PRESET_LIMIT, digest, inspect_preview, mono_pcm16


def read_bounded(path, limit):
    with path.open("rb") as stream:
        result = stream.read(limit + 1)
    if len(result) > limit:
        raise ValueError(f"{path.name} exceeds the acceptance input limit.")
    return result


def check(decoder, archive, receipt, wav, *, external_preset=None,
          expected_archive_sha256=None, expected_receipt_sha256=None):
    if (expected_archive_sha256 is None) != (expected_receipt_sha256 is None):
        raise ValueError("Supply both the reviewed archive and receipt SHA-256 values.")
    reviewed_receipt = None
    if expected_archive_sha256 is not None:
        if digest(archive) != expected_archive_sha256:
            raise ValueError("SDK.STALE_ARTIFACT: The source OSTFP differs from the reviewed archive.")
        if digest(receipt) != expected_receipt_sha256:
            raise ValueError("HANDOFF_RECEIPT_MISMATCH: The receipt differs from the reviewed receipt.")
        reviewed_receipt = receipt
    subjects = json.loads(receipt)["subjects"]
    preview, expected_wave, project = inspect_preview(
        archive, subjects, subjects["coverage"], external_preset=external_preset, check_portable_render=True,
        reviewed_receipt_bytes=reviewed_receipt,
    )
    if expected_wave is None:
        raise ValueError(json.dumps(preview))
    if wav != expected_wave:
        raise ValueError("The supplied WAV differs from the checked OSTFP alternative.")
    frames, expected_pcm = mono_pcm16(wav)
    with decoder.open("rb") as stream:
        decoder_digest = file_digest(stream, "sha256").hexdigest()
    with TemporaryDirectory() as temporary:
        checked_wave = Path(temporary) / "retained.wav"
        checked_wave.write_bytes(wav)
        capture = subprocess.run([decoder, checked_wave], capture_output=True, timeout=30, check=True)
    with decoder.open("rb") as stream:
        if file_digest(stream, "sha256").hexdigest() != decoder_digest:
            raise ValueError("The reader executable changed during the capture.")
    if capture.stdout != expected_pcm:
        raise ValueError("The native reader returned different PCM or a different frame count.")
    comparison = preview["portableRender"]
    clock = comparison["sourceClockBoundaries"]
    report = {
        "format": "OSTF-RetainedWaveNativeReaderObservation-1",
        "environment": {"os": platform.system(), "version": platform.version(), "machine": platform.machine()},
        "sdkVersion": SDK_VERSION,
        "readerSha256": decoder_digest, "archiveIdentity": project.original.identify().as_dict(),
        "receiptSha256": digest(receipt), "waveSha256": digest(wav), "pcmSha256": digest(capture.stdout),
        "alternativeId": preview["targetId"], "coverage": preview["coverage"], "sourceClockBoundaries": clock,
        "sourceFrameRange": [clock[0]["sampleFrame"], clock[-1]["sampleFrame"]],
        "retainedFrameRange": [0, frames], "retainedAssetFrameRange": preview["retainedAssetFrameRange"],
        "inputAssetFrameRange": comparison["inputAssetFrameRange"],
        "rawGraphFrameRange": comparison["comparedRawFrameRange"],
        "sampleRateHz": 48000, "channels": 1, "pcmEncoding": "s16le", "frames": frames,
        "scope": "offline-native-wav-source-reader",
    }
    if "suppliedPreset" in preview:
        report["suppliedPreset"] = preview["suppliedPreset"]
    if "reviewedRequiredCompanions" in preview:
        report["reviewedRequiredCompanions"] = preview["reviewedRequiredCompanions"]
    if "automation" in comparison:
        report["bakedAutomationLaneIds"] = [comparison["automation"]["laneId"]]
    return report, capture.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("decoder", type=Path, help="Trusted local Windows Media Foundation WAV reader executable")
    parser.add_argument("archive", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("wav", type=Path)
    parser.add_argument("output", type=Path, help="New directory for the verified PCM and report")
    parser.add_argument("--external-preset", type=Path, help="Host-authorized bytes for the declared preset")
    parser.add_argument("--expected-archive-sha256", help="SHA-256 of the previously reviewed source OSTFP")
    parser.add_argument("--receipt-sha256", help="SHA-256 of the previously reviewed handoff receipt")
    args = parser.parse_args()
    try:
        preset = read_bounded(args.external_preset, PRESET_LIMIT) if args.external_preset is not None else None
        report, pcm = check(args.decoder.resolve(strict=True), read_bounded(args.archive, LIMITS.max_archive_bytes),
                            read_bounded(args.receipt, 65536), read_bounded(args.wav, LIMITS.max_expanded_bytes),
                            external_preset=preset, expected_archive_sha256=args.expected_archive_sha256,
                            expected_receipt_sha256=args.receipt_sha256)
        args.output.mkdir()
        (args.output / "captured.s16le").write_bytes(pcm)
        (args.output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"Native reader rejected the WAV: {error.stderr.decode(errors='replace')}")
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
