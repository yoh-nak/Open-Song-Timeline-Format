# SPDX-License-Identifier: MIT
"""Compare saved sidechain handoff captures with the selected OSTFP inputs."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
import struct

from ostf_sdk import OstfpNativeSidechainPort, SdkError
from preset_map_inputs import unique_object

exporter = import_module("export-sidechain-dawproject")
direct = import_module("replay-direct-sidechain-auditions")
from check_sidechain_daw_wave import TOLERANCE, compare_samples, host_artifact_identity
from receive_ostfp_sidechain import REFERENCE_PLUGIN, VST3_REFERENCE_PLUGIN, prepare, reviewed_preset_options


def check(source, report, dawproject, *, bounces, projects, host_build):
    clock = report["clock"]
    route_id = report["connection"]["id"]
    port = OstfpNativeSidechainPort(**report["port"])
    width = report["program"]["channels"]
    if port.format != "clap" or port.plugin_id != REFERENCE_PLUGIN:
        raise ValueError("The DAWproject capture comparison uses the CLAP reference compressor.")
    portable = report.get("portableGraph")
    review, media = exporter.describe(source, route_id, port, width, clock["sampleRateHz"], clock["frames"],
                                      graph_id=portable["graphId"] if portable is not None else None)
    expected = exporter.write_bundle(review, media)
    if dawproject != expected or report != {**review, "status": "exported", "dawproject": exporter.identity(expected)}:
        raise ValueError("The DAWproject or its export receipt differs from the original OSTFP handoff.")
    result = compare_captures(source, report, bounces=bounces, projects=projects)
    return {"format": "OSTF-SidechainDawprojectReceiver-1", "hostBuild": host_build, "archive": review["archive"],
            "dawproject": report["dawproject"], "clock": clock,
            **({"portableGraph": review["portableGraph"]} if portable is not None else {}), **result}


def reference_pcm(source, report, *, output_layout="stereo", external_preset=None):
    clock = report["clock"]
    route_id = report["connection"]["id"]
    port = OstfpNativeSidechainPort(**report["port"])
    width = report["program"]["channels"]
    observed_layout = (port.format, port.plugin_id, width, output_layout)
    if observed_layout not in (
        ("clap", REFERENCE_PLUGIN, 2, "stereo"),
        ("vst3", VST3_REFERENCE_PLUGIN, 2, "stereo"),
        ("vst3", VST3_REFERENCE_PLUGIN, 1, "mono-to-left"),
    ):
        raise ValueError("The observed output layout is outside the supported CLAP or VST3 reference fixtures.")
    preset_options = reviewed_preset_options(external_preset)
    prepared, state, program, detector = prepare(
        source, route_id, port, width, clock["sampleRateHz"], clock["frames"],
        expected_sha256=report["archive"]["sha256"], **preset_options,
    )
    if prepared.get("verifiedPreset") != report.get("verifiedPreset"):
        raise ValueError("The locally authorized preset differs from the recorded preparation.")
    portable = report.get("portableGraph")
    if portable is not None:
        if output_layout != "stereo":
            raise ValueError("The saved graph reference requires the stereo output layout.")
        receipt, pcm = exporter.verify_portable_graph(
            source, portable["graphId"], state, port, clock, program, detector,
            external_assets=preset_options.get("external_assets"),
        )
        if receipt != portable:
            raise ValueError("The saved graph reference differs from its export receipt.")
        return pcm
    if port.format == "clap":
        detached = program
        active = direct.clap_reference(state.data, program, detector, clock)
    else:
        # Disconnecting the auxiliary route keeps the VST3 device and its saved gain.
        detached = direct.vst3_reference(state.data, program, (0.0,) * len(detector), width)
        active = direct.vst3_reference(state.data, program, detector, width)
    if output_layout == "mono-to-left":
        detached = (sample for left in detached for sample in (left, 0))
        active = (sample for left in active for sample in (left, 0))
    pcm = f"<{clock['frames'] * 2}f"
    return struct.pack(pcm, *detached), struct.pack(pcm, *active)


def compare_captures(source, report, *, bounces, projects, reference=None):
    clock = report["clock"]
    detached_pcm, active_pcm = reference if reference is not None else reference_pcm(source, report)
    results = {
        name: compare_samples(clock, path, detached_pcm if name in ("mutedImport", "detached") else active_pcm)
        for name, path in bounces.items()
    }
    peak = max(abs(before - after) for (before,), (after,) in
               zip(struct.iter_unpack("<f", detached_pcm), struct.iter_unpack("<f", active_pcm), strict=True))
    if peak <= 2 * TOLERANCE:
        raise ValueError("The selected fixture's detector cannot distinguish the active and detached controls.")
    return {"captures": results,
            "savedProjects": {name: host_artifact_identity(path) for name, path in projects.items()},
            "matches": all(result["matches"] for result in results.values()), "detectorPeakEffect": peak,
            "activeUndoReopenSameBytes": results["active"]["output"] == results["undo"]["output"] == results["reopened"]["output"]}


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("source", "report", "dawproject"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--host-build", required=True)
    for option in ("muted-import", "active", "detached", "undo", "reopened", "saved-project", "undo-project", "reopened-project"):
        parser.add_argument(f"--{option}", required=True, type=Path)
    args = parser.parse_args()
    try:
        result = check(
            exporter.bounded_file(args.source, exporter.LIMITS.max_archive_bytes),
            json.loads(exporter.bounded_file(args.report, 65536), object_pairs_hook=unique_object),
            exporter.bounded_file(args.dawproject, exporter.LIMITS.max_archive_bytes),
            bounces={"mutedImport": args.muted_import, "active": args.active, "detached": args.detached,
                     "undo": args.undo, "reopened": args.reopened},
            projects={"saved": args.saved_project, "undo": args.undo_project, "reopened": args.reopened_project},
            host_build=args.host_build,
        )
    except (SdkError, OSError, TypeError, ValueError, KeyError) as error:
        parser.exit(2, f"Could not verify receiving DAW captures: {error}\n")
    print(json.dumps(result, indent=2, allow_nan=False))
    return 0 if result["matches"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
