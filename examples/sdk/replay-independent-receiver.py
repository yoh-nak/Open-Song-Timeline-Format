# SPDX-License-Identifier: MIT
"""Check retained stereo renders and native project bytes against a two-region handoff."""

from argparse import ArgumentParser
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import re
import struct
import wave

native = import_module("check-two-region-native")
read = native.read_bounded
digest = native.digest
LIMITS = native.LIMITS
PHASES = ("initial", "reopened", "relocated")


def replay(capture, inputs):
    observation = json.loads(read(capture / "report.json", 65536))
    project = read(capture / "project-name.txt", 512).decode("utf-8").strip()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", project):
        raise ValueError("Expected a local project filename.")
    source = read(inputs / "handoff.ostfp", LIMITS.max_archive_bytes)
    receipt = read(inputs / "receipt.json", 65536)
    pin = observation["nativeReviewSha256"]
    reviewed = native.load_reviewed_native_report(inputs / "reviewed.json", pin, source, receipt)
    review, bundle, expected = native.bundle_example.prepare(
        source, receipt, digest(receipt), read(inputs / "scan.json", 65536),
        read(inputs / "external-audio.wav", LIMITS.max_expanded_bytes), "optional-audio", "external-region")
    if (bundle is None or observation["sdkVersion"] != native.SDK_VERSION
            or reviewed["sdkVersion"] != native.SDK_VERSION
            or observation["archiveIdentity"] != review["archiveIdentity"]
            or observation["receiptSha256"] != review["receiptSha256"]
            or observation["dawprojectSha256"] != review["dawprojectSha256"]
            or reviewed["host"]["dawprojectSha256"] != review["dawprojectSha256"]):
        raise ValueError("The independent capture belongs to different handoff inputs.")

    clips = native.bundle_clips(bundle, review)
    projects = {}
    for phase in ("saved", "relocated"):
        project_bytes = read(capture / phase / project, 131072)
        projects[phase] = digest(project_bytes)
        if projects[phase] != observation[f"{phase}ProjectSha256"]:
            raise ValueError(f"The {phase} native project differs from the capture.")
        for name, (first, stop, pcm) in zip(("retained.wav", "external.wav"), clips, strict=True):
            asset = read(capture / phase / "resources" / name, LIMITS.max_expanded_bytes)
            recorded = observation["media"][name]
            if (native.bundle_example.mono_pcm16(asset) != (stop - first, pcm)
                    or digest(asset) != recorded["sha256"] or recorded["range"] != [first, stop]):
                raise ValueError(f"The {phase} media for frame {first} differs from the handoff.")

    comparisons = {}
    pcm_by_phase = {}
    frames = observation["frames"]
    for phase in PHASES:
        raw = read(capture / f"{phase}-render.wav", LIMITS.max_expanded_bytes)
        comparisons[phase] = native.bundle_example.compare_render(expected, raw, review, stereo=True)
        with wave.open(BytesIO(raw), "rb") as stream:
            if stream.getparams()[:4] != (2, 2, native.RATE, frames):
                raise ValueError(f"The {phase} render does not match the recorded stereo extent.")
            pcm_by_phase[phase] = stream.readframes(frames)
    if (observation["sampleRateHz"] != native.RATE or observation["reopenAndRelocatePcmExact"] is not True
            or not all(digest(pcm) == observation["pcm16Sha256"] for pcm in pcm_by_phase.values())):
        raise ValueError("The retained PCM differs across save, reopening or relocation.")
    strict = json.loads(read(capture / "strict.json", 65536))["renders"]
    if (any(comparison.get("code") != "HANDOFF_PCM_MISMATCH" for comparison in comparisons.values())
            or comparisons["reopened"] != strict["saved"] or comparisons["relocated"] != strict["reopened"]
            or comparisons["initial"] != comparisons["reopened"]):
        raise ValueError("The retained exports did not reproduce the recorded strict placement refusal.")
    samples = list(struct.iter_unpack("<hh", pcm_by_phase["relocated"]))
    if any(left != right for left, right in samples):
        raise ValueError("The retained render no longer has equal stereo channels.")
    gaps = ((0, clips[0][0]), (clips[0][1], clips[1][0]), (clips[1][1], frames))
    silence = [{"range": [first, stop], "nonzeroSamples": sum(left != 0 for left, _ in samples[first:stop])}
               for first, stop in gaps]
    if silence != observation["silence"] or any(row["nonzeroSamples"] for row in silence):
        raise ValueError("The silence intervals differ from the retained observation.")

    regions = []
    for first, stop, source_pcm in clips:
        reference = [value for (value,) in struct.iter_unpack("<h", source_pcm)]
        error_at_placement = max(abs(value - samples[first + offset][0]) for offset, value in enumerate(reference))
        interior_errors = {
            lag: max(abs(reference[offset] - samples[first + offset + lag][0])
                     for offset in range(32, len(reference) - 32))
            for lag in range(-3, 4)
        }
        best = min(interior_errors, key=interior_errors.get)
        regions.append({"range": [first, stop], "maxErrorAtExpectedPlacement": error_at_placement,
                        "bestInteriorLagFrames": best, "bestInteriorMaxPcm16Error": interior_errors[best]})
    if regions != observation["regions"]:
        raise ValueError("The measured differences from the handoff WAVs changed.")
    return {"status": "verified", "host": observation["host"], "frames": frames, "sampleRateHz": native.RATE,
            "pcm16Sha256": observation["pcm16Sha256"], "projectSha256": projects,
            "strictPlacement": comparisons["reopened"], "silence": silence, "regions": regions,
            "nativeExecution": "not-run"}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("launch_inputs", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(replay(args.capture, args.launch_inputs), indent=2))
    except (OSError, ValueError, KeyError, wave.Error) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
