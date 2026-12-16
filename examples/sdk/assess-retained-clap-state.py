# SPDX-License-Identifier: MIT
"""Observe a saved gain effect's actual CLAP restore result before selecting its handoff route."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from ostf_sdk import SdkError
from ostfp_handoff_preview import LIMITS, PRESET_LIMIT, digest, write_new_handoff_file
from preset_map_inputs import read_bounded

receiver = import_module("receive-retained-effect")


def observe(source, receipt, inventory, *, archive_pin, receipt_pin, host, module, preset=None, mapping=None):
    options = {"expected_archive_sha256": archive_pin, "external_preset": preset}
    report, state = receiver.prepare(source, receipt, receipt_pin, inventory, select_native=True,
                                     automation_mapping=mapping, **options)
    if state is None:
        return report, None
    if (report["nativeDiscovery"]["renderer"] != receiver.REFERENCE_GAIN_MAPPING["renderer"]
            or not 0 < len(state) <= 4096):
        return {"status": "refused", "code": "HANDOFF_NATIVE_PROBE_UNSUPPORTED", "targetId": report["targetId"],
                "pointer": report["pointer"], "cause": "The reference probe requires a bounded CLAP gain state."}, None
    try:
        with TemporaryDirectory(prefix="ostf-clap-state-") as folder:
            staged = Path(folder) / "state.bin"
            staged.write_bytes(state)
            result = subprocess.run([str(host.resolve()), str(module.resolve()), "--gain-state-check", str(staged)],
                                    capture_output=True, timeout=20, check=True)
        observation = json.loads(result.stdout)
        if observation not in ({"status": "state-restored"}, {"status": "state-refused"}):
            raise ValueError("Unexpected restore response.")
    except (OSError, ValueError, subprocess.SubprocessError):
        return {"status": "refused", "code": "HANDOFF_NATIVE_PROBE_UNAVAILABLE", "targetId": report["targetId"],
                "pointer": report["pointer"], "cause": "The reference host did not report a restore result."}, None
    if observation["status"] == "state-restored":
        return {**report, "restoreObservation": observation}, None

    updated = receiver.inventory_contract.load_json(inventory)
    updated["nativeEffectFailure"] = {"archiveSha256": archive_pin, "deviceId": report["targetId"],
                                      "reason": "state-restore-failed"}
    reviewed_inventory = json.dumps(updated, separators=(",", ":")).encode("utf-8")
    fallback, audio = receiver.prepare(source, receipt, receipt_pin, reviewed_inventory, **options)
    if audio is None:
        return {**fallback, "restoreObservation": observation}, None
    assessment = receiver.delivery_assessment(source, receipt, reviewed_inventory, preset, {}, None,
                                               native=False, payload=audio)
    return {**fallback, "restoreObservation": observation, "assessment": assessment}, reviewed_inventory


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("--expected-archive-sha256", required=True)
    parser.add_argument("--receipt-sha256", required=True)
    parser.add_argument("--external-preset", type=Path)
    parser.add_argument("--native-automation-map", type=Path)
    parser.add_argument("--host", required=True, type=Path, help="Locally authorized CLAP reference executable")
    parser.add_argument("--module", required=True, type=Path, help="Locally authorized reference gain module")
    parser.add_argument("--observed-inventory", required=True, type=Path, help="New inventory if restore fails")
    args = parser.parse_args()
    try:
        source = read_bounded(args.archive, LIMITS.max_archive_bytes)
        if digest(source) != args.expected_archive_sha256:
            raise SdkError("SDK.STALE_ARTIFACT", "The archive changed since the previous assessment.",
                           pointer="/originalIdentity/sha256")
        receipt = read_bounded(args.receipt, 65536)
        inventory = read_bounded(args.inventory, receiver.inventory_contract.INVENTORY_LIMIT)
        preset = read_bounded(args.external_preset, PRESET_LIMIT) if args.external_preset else None
        mapping = receiver.inventory_contract.load_json(read_bounded(args.native_automation_map, 4096)) if (
            args.native_automation_map) else None
        report, updated = observe(source, receipt, inventory, archive_pin=args.expected_archive_sha256,
                                  receipt_pin=args.receipt_sha256, host=args.host, module=args.module,
                                  preset=preset, mapping=mapping)
        if updated is not None:
            write_new_handoff_file(args.observed_inventory, updated)
    except SdkError as error:
        report = {"status": "refused", "code": error.diagnostic.code,
                  "pointer": error.pointer, "cause": error.diagnostic.message}
    except FileExistsError:
        report = {"status": "refused", "code": "HANDOFF_OUTPUT_EXISTS", "targetId": "inventory",
                  "pointer": "/observedInventory", "cause": "The inventory destination already exists."}
    except (OSError, TypeError, ValueError, KeyError) as error:
        report = {"status": "refused", "code": "HANDOFF_NATIVE_PROBE_UNAVAILABLE", "cause": str(error)}
    print(json.dumps(report, indent=2))
    return int(report["status"] == "refused")


if __name__ == "__main__":
    raise SystemExit(main())
