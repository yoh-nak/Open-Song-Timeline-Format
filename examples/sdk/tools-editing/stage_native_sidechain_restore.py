# SPDX-License-Identifier: MIT
"""Stage one reviewed OSTFP sidechain as an editable native-host routing plan."""

from argparse import ArgumentParser
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from ostf_sdk import OstfpNativeSidechainPort, SdkError
from prepare_native_sidechain_host_inputs import LIMITS, bounded_file, prepare_host_inputs

FORMAT = "OSTF-NativeSidechainRestore-1"


def stage_native_restore(archive, route, port, channels, rate, frames, *, expected_sha256):
    """Build an isolated two-input edit plan from the exact package and observed port.

    The media carries the selected regions and detector gain. A host imports it
    at unity into a project at the declared rate. It applies the plan with its
    own transaction and undo history.
    """
    receipt, media = prepare_host_inputs(
        archive, route, port, channels, rate, frames, expected_sha256=expected_sha256,
    )
    connection = receipt["connection"]
    program, detector = connection["target_channel_id"], connection["source_channel_id"]
    if program == detector:
        raise SdkError("RECEIVER.UNSUPPORTED_CHAIN", "The isolated edit needs distinct input channels.",
                       pointer="/sidechainConnections")
    plan = {
        "format": FORMAT,
        "sdkVersion": receipt["sdkVersion"],
        "archive": receipt["archive"],
        "clock": receipt["clock"],
        "connection": connection,
        "inputs": [
            {"id": program, "role": "program", "media": "program.wav", "channels": channels, "mainOutput": True},
            {"id": detector, "role": "detector", "media": "detector.wav", "channels": 1, "mainOutput": False},
        ],
        "device": {"trackId": program, "id": port.device_id, "format": port.format, "pluginId": port.plugin_id,
                   "state": "device-state.bin"},
        "detectorMode": receipt["detector"]["mode"],
        "auxiliaryRoute": None,
        "files": receipt["files"],
    }
    if receipt["detector"]["mode"] == "routed":
        plan["auxiliaryRoute"] = {"sourceId": detector, "deviceId": port.device_id, "portId": port.port_id,
                                  "channels": port.channels, "gainDb": 0}
    return plan, media


def write_new_stage(output, receipt_name, receipt, media):
    if output.exists():
        raise FileExistsError(output)
    with TemporaryDirectory(dir=output.parent) as directory:
        stage = Path(directory) / "native-sidechain"
        stage.mkdir()
        for name, payload in media.items():
            (stage / name).write_bytes(payload)
        (stage / receipt_name).write_bytes(receipt)
        stage.rename(output)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("route")
    parser.add_argument("port_observation", type=Path, help="JSON observation of the loaded device and input port")
    parser.add_argument("output", type=Path, help="new directory for the reviewed plan and media")
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--frames", type=int, required=True)
    parser.add_argument("--rate", type=int, default=48000)
    parser.add_argument("--channels", type=int, choices=(1, 2), default=2)
    parser.add_argument("--verify", action="store_true",
                        help="rebuild the reviewed plan in memory and check the staged files without writing")
    args = parser.parse_args()
    try:
        port = OstfpNativeSidechainPort(**json.loads(bounded_file(args.port_observation, 65536)))
        plan, media = stage_native_restore(
            bounded_file(args.archive, LIMITS.max_archive_bytes), args.route, port, args.channels,
            args.rate, args.frames, expected_sha256=args.sha256,
        )
        text = json.dumps(plan, indent=2, allow_nan=False) + "\n"
        if args.verify:
            if json.loads(bounded_file(args.output / "plan.json", 65536)) != plan:
                raise ValueError("The native routing plan differs from the reviewed archive and port.")
            for name, payload in media.items():
                if bounded_file(args.output / name, len(payload)) != payload:
                    raise ValueError(f"{name} differs from the reviewed archive.")
        else:
            write_new_stage(args.output, "plan.json", text.encode("utf-8"), media)
        print(text, end="")
    except SdkError as error:
        diagnostic = error.diagnostic
        parser.exit(2, json.dumps({"code": diagnostic.code, "pointer": error.pointer,
                                   "message": diagnostic.message}) + "\n")
    except (OSError, TypeError, ValueError) as error:
        parser.exit(2, f"Could not stage the native sidechain restore: {error}\n")


if __name__ == "__main__":
    main()
