# SPDX-License-Identifier: MIT
"""Verify archived decoder inputs and reference audition PCM with no native plug-in loaded."""

from argparse import ArgumentParser
from fractions import Fraction
from importlib import import_module
import json
from math import isclose
from pathlib import Path
import plistlib
import re
import struct
import sys

from ostf_sdk import SDK_VERSION, OstfpNativeSidechainPort, SdkError, inspect_edition_ostfp, replace_ostfp_sidechain_gain
from preset_map_inputs import unique_object

sys.path.insert(0, str(Path(__file__).with_name("tools-editing")))
from check_au_sidechain_evidence import float32, verify_capture
from check_clap_sidechain_evidence import PROCESSOR, REFERENCE_PORT, reference_sidechain_frames
from check_sidechain_callback_clock import bounded_file
from receive_ostfp_sidechain import (
    AU_BLOCK, AU_MAX_STATE, AU_REFERENCE_PLUGIN, MAX_BLOCK, RATES, REFERENCE_PLUGIN, VST3_BLOCK, VST3_REFERENCE_PLUGIN,
    identify_component, identity, prepare, read_reviewed_preset, require_compatible_receipt_version, reviewed_preset_options,
    vst3_route_layout,
)
from native_plugin_state_package import LIMITS

evidence = import_module("replay-basic-graph-callback")
FORMAT = "OSTF-Direct-Sidechain-Auditions-1"
DETECTOR_PORTS = {"clap": REFERENCE_PORT, "vst3": "vst3-input.1", "au": "au-input.1"}


def read_json(data):
    return json.loads(data, object_pairs_hook=unique_object)


def read_member(root, relative, limit):
    path = root / relative
    if path.resolve().parent != root.resolve() / path.parent.relative_to(root):
        raise ValueError(f"Evidence member is outside the capture directory: {relative}.")
    return bounded_file(evidence.evidence_file(path.parent, path.name), limit)


def clap_processor(state, sample_rate):
    if len(state) != 12 or state[:8] != b"PDSC\x01\0\0\0":
        raise ValueError("Expected the CLAP fixture's compressor state.")
    threshold_steps, ratio_steps = struct.unpack_from("<HH", state, 8)
    threshold, ratio = threshold_steps / 256 - 120, 1 + ratio_steps / 64
    if not -120 <= threshold <= 24 or not 1 <= ratio <= 1000:
        raise ValueError("The CLAP compressor state is outside the reference range.")
    return {**PROCESSOR, "thresholdDbFs": threshold, "ratio": ratio, "releaseFrames": sample_rate // 20}


def clap_reference(state, program, detector, clock):
    stereo = zip(program[::2], program[1::2], strict=True)
    processor = clap_processor(state, clock["sampleRateHz"])
    return (sample for frame in reference_sidechain_frames(stereo, detector, processor) for sample in frame)


def vst3_reference(state, program, detector, channels):
    if len(state) != 16 or state[:8] != b"V3GP\x01\0\0\0":
        raise ValueError("Expected the VST3 fixture's saved gain.")
    gain, = struct.unpack_from("<d", state, 8)
    if not 0 <= gain <= 1:
        raise ValueError("The VST3 fixture gain is invalid.")
    return (sample * gain * (1 - min(abs(detector[index // channels]), 1)) for index, sample in enumerate(program))


def check_native(receipt, port, clock, channels, state):
    fields = ("environment", "live", "blockFrames", "binaries", "output")
    environment, live, blocks, binaries, output = (receipt[key] for key in fields)
    if set(environment) != {"os", "release", "architecture"} or not all(
            isinstance(value, str) and value and value.isprintable() for value in environment.values()):
        raise ValueError("The native capture needs its recorded environment.")
    if set(binaries) != ({"host"} if port["format"] == "au" else {"host", "module"}):
        raise ValueError("The native capture needs the matching binary identities.")
    for value in (*binaries.values(), output):
        evidence.receipt_identity(value)
    if (not blocks or any(type(block) is not int or not 1 <= block <= MAX_BLOCK for block in blocks)
            or sum(blocks) != clock["frames"] or live["detectorPort"] != port):
        raise ValueError("The live detector port or processing blocks differ from the audition.")
    kind = port["format"]
    if kind in ("au", "vst3"):
        block_size = live.get("requestedBlockFrames", AU_BLOCK) if kind == "au" else VST3_BLOCK
        if kind == "au" and (type(block_size) is not int or not 1 <= block_size <= AU_BLOCK):
            raise ValueError("The AU block request exceeds the reference fixture limit.")
        expected_blocks = [min(block_size, clock["frames"] - start) for start in range(0, clock["frames"], block_size)]
        if (blocks != expected_blocks or live["programChannels"] != channels
                or live["sampleRateHz"] != clock["sampleRateHz"]):
            raise ValueError("The native format's recorded program layout or block partition differs.")
    if kind == "au":
        restored = evidence.receipt_identity(live["restoredState"])
        if (environment["os"] != "Darwin" or live["leadGainPercent"] != 50 or live["stateRestoredSemantically"] is not True
                or live["stateRestoredExactly"] is not (restored == identity(state))):
            raise ValueError("The AU capture does not record the reference state readback on macOS.")
    elif live["stateRestoredExactly"] is not True or (kind == "vst3" and environment["os"] != "Windows"):
        raise ValueError("The native capture does not record exact state restoration for this adapter.")
    if kind == "vst3" and {"activeBusLayout", "postProcessStateHex"} & live.keys():
        if live.get("activeBusLayout") != vst3_route_layout(channels, port["port_id"]):
            raise ValueError("The retained active VST3 bus layout differs from the saved route.")
        if live.get("postProcessStateHex") != state.hex():
            raise ValueError("The retained VST3 post-render state differs from the archived state.")
        if type(live.get("processId")) is not int or not 0 < live["processId"] < 2**32:
            raise ValueError("The retained VST3 route does not identify its host process.")


def verify_au_readback(receipt, state, restored):
    live = receipt["live"]
    rate = receipt["clock"]["sampleRateHz"]
    layout = live["busLayout"]
    if (identify_component(layout) != receipt["port"]["plugin_id"]
            or layout["buses"] != [{"index": 0, "channels": 1}, {"index": 1, "channels": 1}]
            or layout["inputSampleRatesHz"] != [rate, rate] or layout["outputs"] != [{"channels": 1, "sampleRateHz": rate}]):
        raise ValueError("The retained AU bus layout does not match the audition at its project rate.")
    state_data = plistlib.loads(state, fmt=plistlib.FMT_BINARY)
    if (identity(restored) != live["restoredState"] or not isinstance(state_data, dict)
            or plistlib.loads(restored, fmt=plistlib.FMT_BINARY) != state_data):
        raise ValueError("The retained AU state readback differs from the archive's property list.")


def verify_case(receipt, archive, data, prior, restored=None, *, external_preset=None):
    require_compatible_receipt_version(receipt.get("sdkVersion"))
    clock, port = receipt["clock"], receipt["port"]
    channels = receipt["program"]["channels"]
    recorded = receipt.get("verifiedPreset")
    if recorded is not None and external_preset is None:
        raise ValueError("The recorded external preset requires local authorization for replay.")
    if external_preset is not None and (recorded is None or recorded.get("assetId") != external_preset[0]):
        raise ValueError("The authorized preset ID differs from the recorded audition.")
    prepared, state, program, detector = prepare(
        archive, receipt["connection"]["id"], OstfpNativeSidechainPort(**port),
        channels, clock["sampleRateHz"], clock["frames"], expected_sha256=receipt["archive"]["sha256"],
        **reviewed_preset_options(external_preset),
    )
    status = receipt["status"]
    if status not in ("prepared", "auditioned"):
        raise ValueError("Expected a prepared reference or an auditioned receipt.")
    native_fields = {"environment", "live", "blockFrames", "binaries", "output"}
    expected_fields = set(prepared) | (native_fields if status == "auditioned" else set())
    if set(receipt) != expected_fields or any(prepared[key] != receipt[key] for key in prepared if key not in ("status", "sdkVersion")):
        raise ValueError("The receipt does not match the inputs recovered from the OSTFP.")
    if len(data) != len(program) * 4:
        raise ValueError("The retained PCM does not match the recovered frame count and width.")
    kind = state.format
    if port["port_id"] != DETECTOR_PORTS[kind]:
        raise ValueError("The saved detector port is outside the reference adapter layout.")
    if kind == "clap" and state.plugin_id == REFERENCE_PLUGIN and channels == 2:
        expected = clap_reference(state.data, program, detector, clock)
        relative, absolute = 1e-7, 1e-8
    elif kind == "vst3" and state.plugin_id == VST3_REFERENCE_PLUGIN and len(detector) <= MAX_BLOCK:
        expected = vst3_reference(state.data, program, detector, channels)
        relative, absolute = 0, 1e-7
    elif kind == "au" and state.plugin_id == AU_REFERENCE_PLUGIN and channels == 1 and clock["sampleRateHz"] in RATES:
        if prior is None or prior["device"]["state"] != identity(state.data):
            raise ValueError("The AU reference requires the state from its verified prior capture.")
        expected = (float32(float32(float32(sample) * 0.5) * float32(1 - min(abs(float32(key)), 1)))
                    for sample, key in zip(program, detector, strict=True))
        relative, absolute = 0, 0
    else:
        raise ValueError("The saved device or layout is outside the supported audition references.")
    if status == "auditioned":
        check_native(receipt, port, clock, channels, state.data)
        if receipt["output"] != identity(data):
            raise ValueError("The recorded native PCM digest differs.")
    if restored is not None:
        if status != "auditioned" or kind != "au":
            raise ValueError("AU state readback belongs to a native AU capture.")
        verify_au_readback(receipt, state.data, restored)
    peak = 0.0
    for index, ((actual,), target) in enumerate(zip(struct.iter_unpack("<f", data), expected, strict=True)):
        if not isclose(actual, target, rel_tol=relative, abs_tol=absolute):
            raise ValueError(f"The PCM differs from the reference at sample {index}.")
        peak = max(peak, abs(actual - target))
    return {"scope": "native-capture-replay" if status == "auditioned" else "reference-pcm",
            "format": kind, "archive": prepared["archive"], "clock": clock, "port": port, "pcm": identity(data),
            "maxAbsoluteError": peak,
            **({"verifiedPreset": prepared["verifiedPreset"]} if recorded is not None else {}),
            **({"environment": receipt["environment"], "binaries": receipt["binaries"]}
               if status == "auditioned" else {})}


def check_au_partitions(rows, receipts, files):
    case_names = {"prior-crop"} | {f"{phase}-{rate}{suffix}" for phase in ("original", "edited")
                                  for rate in RATES for suffix in ("", "-257")}
    if set(rows) != case_names or any(
            row["format"] != "au" or row["scope"] != "native-capture-replay"
            or f"{name}/restored-state.plist" not in files for name, row in rows.items()):
        raise ValueError("Expected the nine native AU auditions with their restored state files.")
    prior = rows["prior-crop"]
    if (prior["clock"] != {"sampleRateHz": 48000, "startFrame": 0, "frames": 4}
            or receipts["prior-crop"]["live"].get("requestedBlockFrames", AU_BLOCK) != AU_BLOCK
            or struct.unpack("<4f", files["prior-crop/output.f32le"]) != struct.unpack("<4f", files["au-prior/capture.f32le"])):
        raise ValueError("The native AU crop does not replay the prior witness.")
    if any(row["environment"] != prior["environment"] or row["binaries"] != prior["binaries"] for row in rows.values()):
        raise ValueError("Keep all AU partition measurements from the same recorded macOS host binary and environment.")
    pairs = {}
    for rate in RATES:
        original = files[f"original-{rate}/project.ostfp"]
        edited = files[f"edited-{rate}/project.ostfp"]
        package = inspect_edition_ostfp(original, LIMITS)
        expected = replace_ostfp_sidechain_gain(original, package.original.identify(), LIMITS, "au-key", "au-effect",
                                               -6.020599913279624)
        if edited != expected.copy_bytes():
            raise ValueError("The edited AU archive differs from the scoped detector-gain edit.")
        start = str(Fraction(7 * rate * 60, 128 * 960))
        for phase in ("original", "edited"):
            name = f"{phase}-{rate}"
            alternate = f"{name}-257"
            first, second = (receipts[key] for key in (name, alternate))
            if any(case["clock"] != {"sampleRateHz": rate, "startFrame": 0, "frames": 720}
                   or len(case["program"]["crops"]) != 1 or case["program"]["crops"][0]["exactStartFrame"] != start
                   for case in (first, second)):
                raise ValueError("The AU partition changed the fixture rate, frame count or score position.")
            if (first["live"].get("requestedBlockFrames", AU_BLOCK) != AU_BLOCK
                    or second["live"].get("requestedBlockFrames") != 257
                    or files[f"{name}/project.ostfp"] != files[f"{alternate}/project.ostfp"]
                    or files[f"{name}/output.f32le"] != files[f"{alternate}/output.f32le"]):
                raise ValueError("The two AU block partitions do not replay the same archive and PCM bytes.")
            pairs[name] = {"sampleRateHz": rate, "projectStartFrameExact": start, "frames": 720,
                           "blockPartitions": [first["blockFrames"], second["blockFrames"]],
                           "pcm": rows[name]["pcm"]}
    return {"scope": "macos-au-reference-host-two-rate", "partitions": pairs}


def replay(directory, *, require_au_two_rate_native=False, require_vst3_route_readback=False,
           require_vst3_reopen=False, source_commit=None, preset_files=None):
    files = {}

    def take(name, limit):
        files[name] = read_member(directory, name, limit)
        return files[name]

    inventory = read_json(take("cases.json", 16384))
    if not isinstance(inventory, dict):
        raise ValueError("Expected an audition case inventory.")
    if source_commit is not None and inventory.get("sourceCommit") != source_commit:
        raise ValueError("The retained native AU suite identifies a different source commit.")
    cases = inventory.get("cases")
    if (inventory.get("format") != FORMAT or not isinstance(cases, list) or not 1 <= len(cases) <= 24
            or not all(isinstance(name, str) and re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", name) for name in cases)
            or len(set(cases)) != len(cases) or "au-prior" in cases):
        raise ValueError("Expected a bounded list of unique audition case names.")
    preset_files = {} if preset_files is None else preset_files
    if preset_files.keys() - set(cases):
        raise ValueError("External preset authorization names a case outside this audition inventory.")
    prior = None
    if (directory / "au-prior").is_dir():
        prior = verify_capture(take("au-prior/project.ostfp", LIMITS.max_archive_bytes), take("au-prior/capture.f32le", 16),
                               read_json(take("au-prior/observation.json", 65536)))
    rows, receipts, vst3_reopened = {}, {}, {}
    for name in cases:
        receipt = read_json(take(f"{name}/receipt.json", 65536))
        archive = take(f"{name}/project.ostfp", LIMITS.max_archive_bytes)
        pcm_name = "output.f32le" if receipt["status"] == "auditioned" else "reference.f32le"
        other = "reference.f32le" if pcm_name == "output.f32le" else "output.f32le"
        if (directory / name / other).exists():
            raise ValueError(f"Case {name} must supply exactly one PCM evidence class.")
        state_name = f"{name}/restored-state.plist"
        restored = take(state_name, AU_MAX_STATE) if (directory / state_name).exists() else None
        output = take(f"{name}/{pcm_name}", 48000 * 8)
        preset = read_reviewed_preset(archive, receipt["archive"]["sha256"], preset_files.get(name))
        rows[name] = verify_case(receipt, archive, output, prior, restored, external_preset=preset)
        receipts[name] = receipt
        reopened_name, reopened_pcm = f"{name}/reopened.json", f"{name}/reopened.f32le"
        if (directory / reopened_name).exists() or (directory / reopened_pcm).exists():
            if rows[name]["format"] != "vst3" or rows[name]["scope"] != "native-capture-replay":
                raise ValueError("Reopened VST3 evidence requires a native VST3 audition.")
            reopened = read_json(take(reopened_name, 65536))
            pcm = take(reopened_pcm, 48000 * 8)
            checked = verify_case(reopened, archive, pcm, prior, external_preset=preset)
            live, fresh = receipt["live"], reopened["live"]
            if (checked != rows[name] or pcm != output or "activeBusLayout" not in live
                    or fresh.get("processId") == live["processId"]
                    or {key: value for key, value in fresh.items() if key != "processId"}
                    != {key: value for key, value in live.items() if key != "processId"}):
                raise ValueError("VST3 reopen changed the active route, state or Float32 PCM.")
            vst3_reopened[name] = {"pcm": checked["pcm"], "processes": [live["processId"], fresh["processId"]]}
    report = {"scope": "direct-sidechain-audition-evidence", "sdkVersion": SDK_VERSION, "cases": rows,
              "inputs": {name: identity(data) for name, data in files.items()}}
    if require_au_two_rate_native:
        report["nativeAuTwoRate"] = check_au_partitions(rows, receipts, files)
    if require_vst3_route_readback or require_vst3_reopen:
        active = {name: receipt["live"] for name, receipt in receipts.items()
                  if receipt["port"]["format"] == "vst3" and receipt["status"] == "auditioned"}
        if not active or any("activeBusLayout" not in live or "postProcessStateHex" not in live for live in active.values()):
            raise ValueError("Expected active VST3 route and post-render state evidence for every native VST3 capture.")
        report["nativeVst3Routes"] = {name: live["activeBusLayout"] for name, live in active.items()}
        if require_vst3_reopen and vst3_reopened.keys() != active.keys():
            raise ValueError("Expected a verified reopen for every native VST3 capture.")
    if vst3_reopened:
        report["nativeVst3ReopenedPcm"] = vst3_reopened
    if source_commit is not None:
        report["sourceCommit"] = source_commit
    return report, files


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path, help="Copy the checked files to a new directory")
    parser.add_argument("--require-au-two-rate-native", action="store_true", help="Require the nine native macOS AU cases")
    parser.add_argument("--require-vst3-route-readback", action="store_true",
                        help="Require active VST3 bus observations and post-render state for native VST3 cases.")
    parser.add_argument("--require-vst3-reopen", action="store_true",
                        help="Require matching active bus, post-render state and PCM files from VST3 reopen.")
    parser.add_argument("--source-commit", help="Require this recorded source checkout")
    parser.add_argument("--external-preset", nargs=3, action="append", default=[], metavar=("CASE", "ASSET_ID", "FILE"),
                        help="Reauthorize one external preset file for an audition case")
    args = parser.parse_args()
    if args.source_commit is not None and not re.fullmatch(r"[a-f0-9]{40}", args.source_commit):
        parser.error("--source-commit expects a full lowercase Git commit ID.")
    preset_files = {case: (asset, file) for case, asset, file in args.external_preset}
    if len(preset_files) != len(args.external_preset):
        parser.error("Pass at most one external preset per audition case.")
    try:
        report, files = replay(args.directory, require_au_two_rate_native=args.require_au_two_rate_native,
                               require_vst3_route_readback=args.require_vst3_route_readback,
                               require_vst3_reopen=args.require_vst3_reopen,
                               source_commit=args.source_commit, preset_files=preset_files)
        if args.retain is not None:
            args.retain.mkdir()
            for name, data in files.items():
                path = args.retain / name
                path.parent.mkdir(exist_ok=True)
                path.write_bytes(data)
    except (AssertionError, KeyError, OSError, TypeError, ValueError, plistlib.InvalidFileException, SdkError) as error:
        parser.exit(1, f"Could not replay direct sidechain auditions: {error}\n")
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
