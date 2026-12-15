# SPDX-License-Identifier: MIT
"""Reproduce a launch assessment and verify retained offline renders without a DAW."""

import argparse
from importlib import import_module
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory

native = import_module("check-two-region-native")
LIMITS = native.LIMITS
read_bounded = native.read_bounded
digest = native.digest


def check_asset_scope(consumer, original, repacked, audio, source, receipt, receipt_pin, scan, approved_review):
    consumer = consumer.resolve(strict=True)
    audio_path = audio.resolve(strict=True)
    audio_bytes = read_bounded(audio_path, LIMITS.max_expanded_bytes)

    def preflight(archive, *extra):
        completed = subprocess.run([str(consumer), str(archive.resolve(strict=True)), "--external-assets", *extra],
                                   cwd=consumer.parent, capture_output=True, timeout=30)
        if completed.returncode:
            raise ValueError(f"The Package C consumer refused the archive: {completed.stderr.decode(errors='replace')}")
        report = json.loads(completed.stdout)
        if archive == original and report["originalIdentity"] != approved_review["archiveIdentity"]:
            raise ValueError("The Package C consumer used a different archive.")
        return report

    def retained_report(assets=None):
        return native.bundle_example.receiver.prepare(source, receipt, receipt_pin, scan, external_assets=assets)

    results = {}
    for case, assets, args in (
        ("missingOptionalAudio", None, ()),
        ("authorizedAudio", {"optional-audio": audio_bytes}, ("optional-audio", str(audio_path))),
    ):
        c_report = preflight(original, *args)
        receiving, wav = retained_report(assets)
        unresolved = [row["targetId"] for row in receiving["externalAssetFindings"]
                      if row["code"] == "unresolved-external-asset"]
        expected_missing = ["optional-preset", "optional-audio"] if assets is None else ["optional-preset"]
        if (c_report["findings"] or c_report["unresolvedOptionalAssetIds"] != expected_missing
                or unresolved != expected_missing or receiving["status"] != "retained-audio" or wav is None
                or digest(wav) != approved_review["retained"]["waveSha256"]):
            raise ValueError(f"The two readers disagree on eligible retained audio: {case}")
        results[case] = {"unresolvedOptionalAssetIds": unresolved, "retainedWaveSha256": digest(wav),
                         "externalRegion": "unresolved" if "optional-audio" in unresolved else "verified"}

    changed = audio_bytes[:-1] + bytes([audio_bytes[-1] ^ 1])
    with TemporaryDirectory(prefix="ostf-asset-scope-") as temporary:
        wrong_wave = Path(temporary) / "altered.wav"
        wrong_wave.write_bytes(changed)
        c_report = preflight(original, "optional-audio", str(wrong_wave))
    receiving, wav = retained_report({"optional-audio": changed})
    findings = receiving["findings"]
    expected_finding = {"code": "SDK.STALE_ARTIFACT", "targetId": "optional-audio",
                        "pointer": "/externalAssets/1/sha256"}
    if (receiving["status"] != "refused" or wav is not None or len(findings) != 1
            or findings[0].get("memberPath") != "manifest.json"
            or [{key: item[key] for key in expected_finding} for item in findings] != [expected_finding]
            or c_report["findings"] != [{key: value for key, value in findings[0].items() if key != "memberPath"}]):
        raise ValueError("The two readers disagree on the modified external WAV.")
    repacked_bytes = read_bounded(repacked, LIMITS.max_archive_bytes)
    repacked_report = preflight(repacked, "optional-audio", str(audio_path))
    repacked_identity = {"sha256": digest(repacked_bytes), "byteLength": len(repacked_bytes)}
    if (repacked_report != {"originalIdentity": repacked_identity, "findings": [],
                            "unresolvedOptionalAssetIds": ["optional-preset"]}
            or repacked_identity == approved_review["archiveIdentity"]):
        raise ValueError("The Package C result does not distinguish the repacked source bytes.")
    if (read_bounded(original, LIMITS.max_archive_bytes) != source
            or read_bounded(audio_path, LIMITS.max_expanded_bytes) != audio_bytes):
        raise ValueError("The cross-reader asset assessment modified the selected input.")
    results["changedAudio"] = {"status": "refused", **expected_finding}
    results["repackedArchive"] = {"packagePreflight": "matched", "archiveIdentity": repacked_identity,
                                  "priorReview": "stale"}
    return results


def replay(root, *, package_consumer=None):
    report = json.loads(read_bounded(root / "verification.json", 65536))
    original, receipt, inventory, audio, reviewed_path, repacked = (
        root / name for name in ("handoff.ostfp", "receipt.json", "scan.json", "external-audio.wav",
                                 "reviewed.json", "repacked.ostfp")
    )
    source = read_bounded(original, LIMITS.max_archive_bytes)
    receipt_bytes = read_bounded(receipt, 65536)
    pin = report["reviewedReportSha256"]
    reviewed = native.load_reviewed_native_report(reviewed_path, pin, source, receipt_bytes)
    if (report["sdkVersion"] != native.SDK_VERSION or reviewed["sdkVersion"] != native.SDK_VERSION
            or report["hostBinarySha256"] != reviewed["host"]["hostBinarySha256"]
            or reviewed["host"]["driver"] != "null"
            or reviewed["host"]["sampleRateHz"] != native.RATE
            or reviewed["host"]["exportFrameRange"] != [0, native.FRAMES]):
        raise ValueError("The capture does not match the reviewed SDK, host, device or render range.")
    receipt_pin = reviewed["receiptSha256"]
    scan_bytes = read_bounded(inventory, 65536)
    audio_bytes = read_bounded(audio, LIMITS.max_expanded_bytes)
    review, bundle, expected = native.bundle_example.prepare(
        source, receipt_bytes, receipt_pin, scan_bytes, audio_bytes, "optional-audio", "external-region")
    _, alternate, alternate_pcm = native.bundle_example.prepare(
        read_bounded(repacked, LIMITS.max_archive_bytes), receipt_bytes, receipt_pin,
        scan_bytes, audio_bytes, "optional-audio", "external-region")
    if bundle is None or alternate != bundle or alternate_pcm != expected:
        raise ValueError("The repacked input did not preserve the reviewed export and expected PCM.")

    def assess(path):
        command = [sys.executable, "-B", str(Path(native.__file__).resolve()),
                   str(path), str(receipt), str(inventory), str(audio), "--receipt-sha256", receipt_pin,
                   "--assess-only", "--reviewed-native-report", str(reviewed_path),
                   "--reviewed-native-report-sha256", pin]
        result = subprocess.run(command, capture_output=True, timeout=30)
        return result.returncode, json.loads(result.stdout)

    ready = {"status": "ready", "scope": "reviewed-handoff-inputs", "archiveIdentity": review["archiveIdentity"],
             "receiptSha256": receipt_pin, "nativeReviewSha256": pin, "dawprojectSha256": review["dawprojectSha256"]}
    if assess(original) != (0, ready):
        raise ValueError("The original input did not pass the launch assessment.")
    clips = native.bundle_clips(bundle, review)
    renders = {}
    for phase, name in (("saved", "initial.transit"), ("reopened", "reopened.transit")):
        project = native.project_media(root / "native", name, clips)
        rendered = read_bounded(root / f"{phase}.wav", LIMITS.max_expanded_bytes)
        frames, pcm = native.audio_check.float32_wave(rendered, 2)
        observed = {"frames": frames, "float32Sha256": native.digest(pcm), "wavSha256": native.digest(rendered),
                    "projectSha256": project["projectSha256"]}
        baseline = reviewed["runs"][phase]
        if (frames != native.FRAMES or observed != report[phase]
                or project != {key: baseline[key] for key in project}
                or observed["float32Sha256"] != baseline["float32Sha256"]):
            raise ValueError(f"The {phase} capture differs from the reviewed project or render.")
        reference = expected + bytes(frames * 2 - len(expected))
        errors = [native.audio_check.compare_float_render(pcm, reference, 0, 0, frames, -3, channel)
                  for channel in ("left", "right")]
        gaps = ((0, clips[0][0]), (clips[0][1], clips[1][0]), (clips[1][1], frames))
        if (any(frame is not None for frame, _ in errors)
                or any(left or right for start, end in gaps
                       for left, right in struct.iter_unpack("<ff", pcm[start * 8:end * 8]))):
            raise ValueError(f"The {phase} capture differs from expected audio or silence.")
        renders[phase] = observed

    exit_code, refusal = assess(repacked)
    if (exit_code != 1 or refusal != report["refusal"] or refusal.get("status") != "refused"
            or refusal.get("code") != "SDK.STALE_ARTIFACT" or refusal.get("pointer") != "/nativeReview/archiveIdentity"):
        raise ValueError("The repacked input did not reproduce the stale archive refusal.")
    for phase, row in renders.items():
        retained = read_bounded(root / f"{phase}.wav", LIMITS.max_expanded_bytes)
        if native.digest(retained) != row["wavSha256"]:
            raise ValueError("The launch assessment modified a retained render.")
    result = {"status": "verified", "sdkVersion": native.SDK_VERSION, "readiness": ready,
              "refusal": refusal, "retainedRenders": renders, "nativeExecution": "not-run"}
    if package_consumer is not None:
        result["packageCAssetScope"] = check_asset_scope(
            package_consumer, original, repacked, audio, source, receipt_bytes, receipt_pin, scan_bytes, review)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--package-consumer", type=Path, help="Run the local Package C sample on the same fixture")
    args = parser.parse_args()
    try:
        print(json.dumps(replay(args.capture.resolve(strict=True), package_consumer=args.package_consumer), indent=2))
    except (OSError, ValueError, KeyError, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
