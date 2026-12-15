"""Compare independently verified CLAP sidechain exports from platform jobs."""

from argparse import ArgumentParser
from io import BytesIO
import json
from math import isclose
from pathlib import Path
import struct
from zipfile import ZipFile

from check_clap_sidechain_evidence import (
    NATIVE_CLAP_RATES, PRODUCTION, identity, read_saved_sidechain_automation_evidence, read_verified_native_detector,
    verify_host_capture_receipt, verify_saved_reopen,
    verify_native_host_reopen, verify_retained_reference_binaries,
)
from check_sidechain_automation_partitions import verify_capture as verify_variable_automation

NATIVE_CASES = {
    "nativeDetector": "native-detector-regions",
    "nativeDetectorTempoChange": "native-detector-tempo-change",
    "nativeDetectorFractional": "native-detector-fractional",
    "nativeDetector44100": "native-detector-rate-44100",
    "nativeDetectorRegionGain": "native-detector-region-gain",
    "nativeDetectorPreFader": "native-detector-preFader",
    "nativeDetectorPostFader": "native-detector-postFader",
    "nativeDetectorFollowsMute": "native-detector-postFader-muted-follow",
    "nativeDetectorIgnoresMute": "native-detector-postFader-muted-independent",
    "nativeDetectorDisabled": "native-detector-postFader-disabled",
    "nativeDetectorDisabledUnbound": "native-detector-postFader-disabled-unbound",
    "nativeDetectorUnboundGainEdited": "native-detector-unbound-gain-edited",
    "nativeDetectorUnboundGainUndone": "native-detector-unbound-gain-undone",
    "nativeDetectorReboundDisabled": "native-detector-rebound-disabled",
    "nativeDetectorReboundEnabled": "native-detector-rebound-enabled",
}
NATIVE_REOPENS = {
    "nativeAdapter": ("nativeDetectorFractional", "native-regions"),
    "nativeAdapter44100": ("nativeDetector44100", "native-regions-44100"),
    "nativeAdapterRegionGain": ("nativeDetectorRegionGain", "native-regions-gain"),
    "nativeAdapterPreFader": ("nativeDetectorPreFader", "native-regions-preFader"),
    "nativeAdapterPostFader": ("nativeDetectorPostFader", "native-regions-postFader"),
    "nativeAdapterFollowsMute": ("nativeDetectorFollowsMute", "native-regions-postFader-muted-follow"),
    "nativeAdapterIgnoresMute": ("nativeDetectorIgnoresMute", "native-regions-postFader-muted-independent"),
    "nativeAdapterDisabled": ("nativeDetectorDisabled", "native-regions-postFader-disabled"),
    "nativeAdapterDisabledUnbound": ("nativeDetectorDisabledUnbound", "native-regions-postFader-disabled-unbound"),
    "nativeAdapterUnboundGainEdited": ("nativeDetectorUnboundGainEdited", "native-regions-unbound-gain-edited"),
    "nativeAdapterUnboundGainUndone": ("nativeDetectorUnboundGainUndone", "native-regions-unbound-gain-undone"),
    "nativeAdapterReboundDisabled": ("nativeDetectorReboundDisabled", "native-regions-rebound-disabled"),
    "nativeAdapterReboundEnabled": ("nativeDetectorReboundEnabled", "native-regions-rebound-enabled"),
}


def comparable_members(data):
    with ZipFile(BytesIO(data)) as archive:
        members = {path: archive.read(path) for path in archive.namelist()}
    production = json.loads(members[PRODUCTION])
    manifest = json.loads(members["manifest.json"])
    document, = [row for row in manifest["documents"] if row["path"] == PRODUCTION]
    del document["sha256"]  # The validated member digest may reflect different JSON serialization.
    members[PRODUCTION] = production
    members["manifest.json"] = manifest
    return members


def read_platform(directory, *, require_reference_binaries=False, require_variable_automation=False):
    replay = directory / "sidechain-replay"
    host = directory / "sidechain-host-run"
    frames = verify_saved_reopen(replay)
    capture = verify_host_capture_receipt(replay, host / "reopened.f32le", host / "host-input.ostfp", host / "capture.json",
                                         host / "routing.json", saved_archive=host / "host-save.ostfp")
    before = json.loads((replay / "receipt.json").read_bytes())
    after = json.loads((replay / "after-save" / "receipt.json").read_bytes())
    retained = replay / "reference-binaries"
    verified_binaries = (verify_retained_reference_binaries(retained, before["reference"])
                         if require_reference_binaries or retained.exists() else None)
    archives = {"before": (replay / "release.ostfp").read_bytes(),
                "after": (replay / "after-save" / "release.ostfp").read_bytes(),
                "adapter": (host / "host-save.ostfp").read_bytes()}
    pcm = {"before": (replay / "reference.f32le").read_bytes(),
           "after": (replay / "after-save" / "reference.f32le").read_bytes(),
           "adapter": (host / "reopened.f32le").read_bytes()}
    native_inputs = {}
    native_references = {}
    for stage, folder in NATIVE_CASES.items():
        native_path = replay / folder
        if native_path.exists():
            observed, archive, pcm[stage] = read_verified_native_detector(native_path)
            archives[stage] = archive
            native_references[stage] = observed, archive, pcm[stage]
            native_inputs[stage] = {key: observed[key] for key in ("device", "program", "detector")}
            if stage == "nativeDetectorTempoChange":
                with ZipFile(BytesIO(archive)) as bundle:
                    manifest = json.loads(bundle.read("manifest.json"))
                    score = json.loads(bundle.read(manifest["score"]["path"]))
                tempos = score["timeline"]["tempoChanges"]
                assert tempos == [{"at": 0, "bpm": 128}, {"at": 64, "bpm": 96}], "tempo change fixture differs"
                native_inputs[stage]["tempoChanges"] = tempos
            if stage == "nativeDetectorFractional":
                assert any("exactStartFrame" in crop for crop in observed["detector"]["crops"]), "fractional fixture differs"
            if stage == "nativeDetector44100":
                if observed["capture"].get("sampleRate") != 44_100:
                    raise ValueError(f"{native_path}: expected 44.1 kHz reference evidence")
                native_inputs[stage]["sampleRate"] = 44_100
    receipts = {}
    for stage, (reference_stage, folder) in NATIVE_REOPENS.items():
        adapter_path = host / folder
        if adapter_path.exists():
            if reference_stage not in native_references:
                raise ValueError(f"{adapter_path}: native adapter evidence requires {reference_stage}")
            receipts[stage], request, archives[stage], pcm[stage] = verify_native_host_reopen(
                native_references[reference_stage], adapter_path,
            )
            # Each adapter reopened the exact archive on its own platform. ZIP bytes can differ across platforms.
            native_inputs[stage] = {key: value for key, value in request.items() if key != "openedArchive"}
    automation = {}
    automation_root = directory / "sidechain-automation"
    if automation_root.exists():
        for rate in NATIVE_CLAP_RATES:
            receipt, archive, output = read_saved_sidechain_automation_evidence(automation_root, rate)
            stage = f"savedAutomation{rate}"
            archives[stage] = archive
            pcm[stage] = output
            automation[stage] = {key: receipt[key] for key in ("sampleRate", "frames", "channelId", "deviceId", "events")}
    variable_path = replay / "variable-detector-automation"
    variable = None
    if require_variable_automation or variable_path.exists():
        variable, pcm["variableDetectorAutomation"] = verify_variable_automation(
            replay / NATIVE_CASES["nativeDetectorRegionGain"], variable_path)
        if "seekFrame" in variable:
            expected = variable["checks"]["restoredSeek"]["output"]
            with (variable_path / "seek-restored.f32le").open("rb") as stream:
                seek_pcm = stream.read(expected["byteLength"] + 1)
            if identity(seek_pcm) != expected:
                raise ValueError("The verified seek output changed before comparison.")
            pcm["nativeDetectorSeek"] = seek_pcm
    return {"frames": frames, "inputs": [before["inputs"], after["inputs"]], "referenceBinaries": before["reference"],
            "host": capture["host"], "archives": archives, "pcm": pcm, "nativeDetectorInputs": native_inputs,
            "nativeAdapterReceipts": receipts, "savedAutomation": automation,
            "verifiedReferenceBinaries": verified_binaries, "variableDetectorAutomation": variable}


def compare_pcm(reference, candidate, label):
    assert len(reference) == len(candidate), f"{label} PCM length differs"
    maximum = 0.0
    for sample, ((left,), (right,)) in enumerate(zip(struct.iter_unpack("<f", reference),
                                                     struct.iter_unpack("<f", candidate), strict=True)):
        assert isclose(left, right, rel_tol=2e-7, abs_tol=2e-8), (label, sample // 2, sample % 2, left, right)
        maximum = max(maximum, abs(left - right))
    return {"byteIdentical": reference == candidate, "maximumAbsoluteDifference": maximum}


def compare_platforms(platforms, *, require_native_regions=False, require_tempo_change=False, require_fractional=False,
                      require_native_reopen=False, require_native_44100=False, require_saved_automation=False,
                      require_reference_binaries=False, require_variable_automation=False, require_seek_automation=False):
    require_variable_automation |= require_seek_automation
    reference_label, reference_dir = platforms[0]
    reference = read_platform(reference_dir, require_reference_binaries=require_reference_binaries,
                              require_variable_automation=require_variable_automation)
    native = reference["nativeDetectorInputs"]
    if require_native_regions and "nativeDetector" not in native:
        raise ValueError(f"{reference_label}: missing multi-Region detector evidence")
    if require_tempo_change and "nativeDetectorTempoChange" not in native:
        raise ValueError(f"{reference_label}: missing tempo change detector evidence")
    if require_fractional and "nativeDetectorFractional" not in native:
        raise ValueError(f"{reference_label}: missing fractional detector evidence")
    if require_native_reopen and "nativeAdapter" not in native:
        raise ValueError(f"{reference_label}: missing native adapter reopen evidence")
    if require_native_44100 and "nativeAdapter44100" not in native:
        raise ValueError(f"{reference_label}: missing native 44.1 kHz adapter reopen evidence")
    automation = reference["savedAutomation"]
    if require_saved_automation and not automation:
        raise ValueError(f"{reference_label}: missing saved sidechain automation evidence")
    platforms_evidence = {}
    for label, directory in platforms:
        candidate = reference if label == reference_label else read_platform(
            directory, require_reference_binaries=require_reference_binaries,
            require_variable_automation=require_variable_automation)
        assert candidate["frames"] == reference["frames"] and candidate["inputs"] == reference["inputs"], label
        candidate_native = candidate["nativeDetectorInputs"]
        if candidate_native.keys() != native.keys():
            raise ValueError(f"{label}: inconsistent multi-Region detector evidence across exports")
        assert candidate_native == native, (label, "multi-Region detector input identity differs")
        if candidate["savedAutomation"] != automation:
            raise ValueError(f"{label}: saved sidechain automation events or target differ across exports")
        audio = {}
        for stage, archive in candidate["archives"].items():
            assert comparable_members(archive) == comparable_members(reference["archives"][stage]), (label, stage)
            audio[stage] = compare_pcm(reference["pcm"][stage], candidate["pcm"][stage], f"{label}/{stage}")
        variable, reference_variable = candidate["variableDetectorAutomation"], reference["variableDetectorAutomation"]
        if (variable is None) != (reference_variable is None):
            raise ValueError(f"{label}: inconsistent variable detector automation evidence across exports")
        if variable is not None:
            seek = variable.get("seekFrame")
            if require_seek_automation and seek is None:
                raise ValueError(f"{label}: missing in-span detector seek evidence")
            if seek != reference_variable.get("seekFrame"):
                raise ValueError(f"{label}: inconsistent detector seek frame across exports")
            for field in ("sdkVersion", "abiVersion", "sampleRateHz", "frames", "route", "detector"):
                if variable[field] != reference_variable[field]:
                    raise ValueError(f"{label}: variable detector automation differs at {field}")
            expected_system = {"linux": "Linux", "macos": "Darwin", "windows": "Windows"}.get(label)
            if expected_system is not None and variable["environment"]["system"] != expected_system:
                raise ValueError(f"{label}: variable detector automation capture comes from another operating system")
            stage = "variableDetectorAutomation"
            audio[stage] = compare_pcm(reference["pcm"][stage], candidate["pcm"][stage], f"{label}/{stage}")
            if seek is not None:
                stage = "nativeDetectorSeek"
                audio[stage] = compare_pcm(reference["pcm"][stage], candidate["pcm"][stage], f"{label}/{stage}")
        platforms_evidence[label] = {"host": candidate["host"], "referenceBinaries": candidate["referenceBinaries"],
                                     "archiveIdentities": {stage: identity(data) for stage, data in candidate["archives"].items()},
                                     "audioAgainstReferencePlatform": audio}
        if candidate["verifiedReferenceBinaries"] is not None:
            platforms_evidence[label]["verifiedReferenceBinaries"] = candidate["verifiedReferenceBinaries"]
        if variable is not None:
            platforms_evidence[label]["variableDetectorAutomationReceipt"] = variable
        for stage, receipt in candidate["nativeAdapterReceipts"].items():
            platforms_evidence[label][stage + "Receipt"] = receipt
    result = {"format": "OSTF-CLAP-Sidechain-Platform-Comparison-1", "referencePlatform": reference_label,
              "frames": reference["frames"], "platforms": platforms_evidence}
    for stage, inputs in native.items():
        result[stage + "Inputs"] = inputs
    if automation:
        result["savedAutomation"] = automation
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new JSON report file")
    parser.add_argument("--platform", nargs=2, action="append", required=True, metavar=("LABEL", "DIRECTORY"))
    parser.add_argument("--require-native-regions", action="store_true", help="require the multi-Region export from every platform")
    parser.add_argument("--require-tempo-change", action="store_true", help="require the tempo change export from every platform")
    parser.add_argument("--require-fractional", action="store_true", help="require the fractional export from every platform")
    parser.add_argument("--require-native-reopen", action="store_true",
                        help="require the separate native adapter capture from every platform")
    parser.add_argument("--require-native-44100", action="store_true",
                        help="require the separate 44.1 kHz native adapter capture from every platform")
    parser.add_argument("--require-saved-automation", action="store_true",
                        help="require saved sidechain automation evidence at 44.1 and 48 kHz from every platform")
    parser.add_argument("--require-reference-binaries", action="store_true",
                        help="require and check retained native CLAP probe and module bytes for every export")
    parser.add_argument("--require-variable-automation", action="store_true",
                        help="require variable C ABI detector automation and its retained PCM from every platform")
    parser.add_argument("--require-seek-automation", action="store_true",
                        help="require in-span detector seek output and failure controls from every platform")
    args = parser.parse_args()
    platforms = [(label, Path(path)) for label, path in args.platform]
    if len(platforms) < 2 or len({label for label, _ in platforms}) != len(platforms) or args.output.exists():
        parser.error("provide distinct labels for at least two exports and a new output file")
    result = compare_platforms(platforms, require_native_regions=args.require_native_regions,
                               require_tempo_change=args.require_tempo_change, require_fractional=args.require_fractional,
                               require_native_reopen=args.require_native_reopen, require_native_44100=args.require_native_44100,
                               require_saved_automation=args.require_saved_automation,
                               require_reference_binaries=args.require_reference_binaries,
                               require_variable_automation=args.require_variable_automation,
                               require_seek_automation=args.require_seek_automation)
    with args.output.open("x", encoding="utf-8") as report:
        json.dump(result, report, indent=2)
        report.write("\n")
    print(f"Compared {result['frames']} stereo frames per capture across {len(platforms)} platform exports.")
    if "nativeDetectorInputs" in result:
        native_frames = result["nativeDetectorInputs"]["detector"]["frames"]
        print(f"Compared multi-Region inputs and {native_frames} stereo frames across {len(platforms)} platform exports.")
    if "nativeDetectorTempoChangeInputs" in result:
        tempo_frames = result["nativeDetectorTempoChangeInputs"]["detector"]["frames"]
        print(f"Compared tempo change inputs and {tempo_frames} stereo frames across {len(platforms)} platform exports.")
    if "nativeDetectorFractionalInputs" in result:
        fractional_frames = result["nativeDetectorFractionalInputs"]["detector"]["frames"]
        print(f"Compared fractional inputs and {fractional_frames} stereo frames across {len(platforms)} platform exports.")
    if "nativeAdapterInputs" in result:
        native_frames = result["nativeAdapterInputs"]["frames"]
        print(f"Compared native adapter requests and {native_frames} reopened stereo frames across {len(platforms)} platform exports.")
    if "nativeAdapter44100Inputs" in result:
        native_frames = result["nativeAdapter44100Inputs"]["frames"]
        print(f"Compared 44.1 kHz adapter requests and {native_frames} reopened stereo frames across {len(platforms)} platform exports.")
    if "savedAutomation" in result:
        print(f"Compared saved sidechain events and PCM at 44.1 and 48 kHz across {len(platforms)} platform exports.")


if __name__ == "__main__":
    main()
