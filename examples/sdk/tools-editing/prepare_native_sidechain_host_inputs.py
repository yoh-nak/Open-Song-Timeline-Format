# SPDX-License-Identifier: MIT
"""Prepare a selected OSTFP sidechain for an external host's native import API."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
import struct
import sys

from check_clap_sidechain_evidence import identity
from check_sidechain_daw_wave import float_wave
from ostf_sdk import OstfpNativeSidechainPort, SdkError
from receive_ostfp_sidechain import (
    LIMITS, VST3_REFERENCE_PLUGIN, bounded_file, prepare, read_reviewed_preset, reviewed_preset_options,
)


REFERENCE_VST3_PRESET = "device-state.vstpreset"


def reference_vst3_preset(state):
    """Wrap the reference fixture's identical component and controller chunks."""
    if (state.format != "vst3" or state.plugin_id != VST3_REFERENCE_PLUGIN
            or len(state.data) != 16 or state.data[:8] != b"V3GP\x01\0\0\0"):
        raise ValueError("Preset export requires the reference VST3 sidechain state.")
    gain, = struct.unpack_from("<d", state.data, 8)
    if not 0 <= gain <= 1:
        raise ValueError("The VST3 reference preset has an invalid gain.")
    header = struct.pack("<4sI32sQ", b"VST3", 1, state.plugin_id.encode("ascii"), 80)
    directory = struct.pack("<4sI4sQQ4sQQ", b"List", 2, b"Comp", 48, 16, b"Cont", 64, 16)
    return header + state.data + state.data + directory


def prepare_host_inputs(archive, route, port, channels, rate, frames, *, expected_sha256,
                        export_reference_preset=False, graph_id=None, external_preset=None):
    """Return the route receipt and exact bytes for a host to stage before committing."""
    preset_options = reviewed_preset_options(external_preset)
    report, state, program, detector = prepare(
        archive, route, port, channels, rate, frames, expected_sha256=expected_sha256, **preset_options,
    )
    media = {}
    for name, samples, width in (("program", program, channels), ("detector", detector, 1)):
        raw = struct.pack(f"<{len(samples)}f", *samples)
        media[f"{name}.wav"] = float_wave(raw, width, rate)
    media["device-state.bin"] = state.data
    if export_reference_preset:
        media[REFERENCE_VST3_PRESET] = reference_vst3_preset(state)
    if graph_id is not None:
        exporter = import_module("export-sidechain-dawproject")
        report["portableGraph"], _ = exporter.verify_portable_graph(
            archive, graph_id, state, port, report["clock"], program, detector,
            external_assets=preset_options.get("external_assets"),
        )
    return {
        **report,
        "format": "OSTF-NativeSidechainHostInput-1",
        "files": {name: identity(data) for name, data in media.items()},
    }, media


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("route")
    parser.add_argument("device")
    parser.add_argument("format", choices=("clap", "vst3", "au"))
    parser.add_argument("plugin")
    parser.add_argument("port")
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--frames", type=int, required=True)
    parser.add_argument("--rate", type=int, default=48000)
    parser.add_argument("--channels", type=int, choices=(1, 2), default=2)
    parser.add_argument("--reference-vst3-preset", action="store_true",
                        help="Also write a .vstpreset for the VST3 reference fixture")
    parser.add_argument("--dsp-graph", help="Require this saved graph to match the selected CLAP reference device")
    parser.add_argument("--external-preset", nargs=2, metavar=("ASSET_ID", "FILE"),
                        help="Verify a locally authorized external preset against the saved device state")
    parser.add_argument("--output", type=Path, required=True, help="New output directory")
    args = parser.parse_args()
    if args.dsp_graph is not None:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    port = OstfpNativeSidechainPort(args.device, args.format, args.plugin, args.port, 1)
    try:
        archive = bounded_file(args.archive, LIMITS.max_archive_bytes)
        preset = read_reviewed_preset(archive, args.sha256, args.external_preset)
        receipt, files = prepare_host_inputs(
            archive, args.route, port, args.channels, args.rate, args.frames,
            expected_sha256=args.sha256, export_reference_preset=args.reference_vst3_preset,
            graph_id=args.dsp_graph, external_preset=preset,
        )
        args.output.mkdir()
        for name, data in files.items():
            with (args.output / name).open("xb") as target:
                target.write(data)
        # Write last. A consumer must validate every identity against this receipt.
        with (args.output / "receipt.json").open("x", encoding="utf-8", newline="\n") as target:
            json.dump(receipt, target, indent=2, allow_nan=False)
            target.write("\n")
    except SdkError as error:
        parser.exit(2, json.dumps({"code": error.diagnostic.code, "pointer": error.pointer,
                                 "message": error.diagnostic.message}) + "\n")
    except (OSError, ValueError) as error:
        parser.exit(2, f"Could not prepare host inputs: {error}\n")
    print(json.dumps(receipt, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
