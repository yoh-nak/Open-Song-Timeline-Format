# SPDX-License-Identifier: MIT
"""Observe a saved gain effect's actual CLAP restore result before selecting its handoff route."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
import struct
import subprocess
from tempfile import TemporaryDirectory

from ostf_sdk import SdkError, inspect_edition_ostfp
from ostfp_handoff_preview import LIMITS, PRESET_LIMIT, digest, mono_pcm16, write_new_handoff_file
from preset_map_inputs import read_bounded

receiver = import_module("receive-retained-effect")


def offline_input(source, report, preset):
    supplied = report.get("suppliedPreset")
    assets = {supplied["id"]: preset} if supplied is not None else {}
    project = inspect_edition_ostfp(source, LIMITS, external_assets=assets)
    production = receiver.inventory_contract.load_json(project.read_member("production.json").copy_bytes())
    region, = (row for row in production["audioRegions"] if row["id"] == "source-region")
    binding = project.resolve_resource("production.json", "productionAsset", region["sourceAssetId"])
    if binding.identify().as_dict() != report["inputIdentity"]:
        raise ValueError("The reviewed input does not match the bound source asset.")
    _, pcm = mono_pcm16(binding.copy_bytes(), report["sampleRateHz"])
    start, end = report["inputAssetFrameRange"]
    cropped = pcm[start * 2:end * 2]
    if not cropped or len(cropped) != (end - start) * 2:
        raise ValueError("The reviewed input crop is outside the bound source asset.")
    return b"".join(struct.pack("<f", sample / 32768) for sample, in struct.iter_unpack("<h", cropped))


def verify_offline(observation, rendered_path, dry, state, rate):
    if observation.get("offline") != "rendered":
        return {"status": "refused", "code": "HANDOFF_NATIVE_OFFLINE_REFUSED"}
    try:
        rendered = read_bounded(rendered_path, len(dry) * 2)
        gain, = struct.unpack("<f", state[8:])
        expected = b"".join(struct.pack("<ff", sample * gain, sample * gain)
                            for sample, in struct.iter_unpack("<f", dry))
        # Signed zeros are numerically equal; all other fixtures must be byte exact.
        if len(rendered) == len(expected) and all(
            actual == reference for actual, reference in zip(
                struct.iter_unpack("<f", rendered), struct.iter_unpack("<f", expected), strict=True)
        ):
            return {"status": "verified", "sampleRateHz": rate, "frames": len(dry) // 4, "channels": 2,
                    "blockSizes": [127, 256], "inputFloat32Sha256": digest(dry),
                    "outputFloat32Sha256": digest(rendered), "comparison": "exact-sample-values"}
    except (OSError, TypeError, ValueError, struct.error):
        pass
    return {"status": "refused", "code": "HANDOFF_NATIVE_OFFLINE_MISMATCH"}


def observe(source, receipt, inventory, *, archive_pin, receipt_pin, host, module, preset=None, mapping=None,
            check_offline=False):
    options = {"expected_archive_sha256": archive_pin, "external_preset": preset}
    report, state = receiver.prepare(source, receipt, receipt_pin, inventory, select_native=True,
                                     automation_mapping=mapping, **options)
    if state is None:
        return report, None
    if (report["nativeDiscovery"]["renderer"] != receiver.REFERENCE_GAIN_MAPPING["renderer"]
            or not 0 < len(state) <= 4096):
        return {"status": "refused", "code": "HANDOFF_NATIVE_PROBE_UNSUPPORTED", "targetId": report["targetId"],
                "pointer": report["pointer"], "cause": "The reference probe requires a bounded CLAP gain state."}, None
    offline = None
    dry = None
    rate = report["sampleRateHz"]
    if check_offline:
        if "automationPlan" in report or rate not in (48000, 96000):
            offline = {"status": "unsupported", "code": "HANDOFF_NATIVE_OFFLINE_UNSUPPORTED"}
        else:
            try:
                dry = offline_input(source, report, preset)
            except (ValueError, TypeError, KeyError):
                offline = {"status": "refused", "code": "HANDOFF_NATIVE_OFFLINE_INPUT_UNAVAILABLE"}
    try:
        with TemporaryDirectory(prefix="ostf-clap-state-") as folder:
            staged = Path(folder) / "state.bin"
            staged.write_bytes(state)
            command = [str(host.resolve()), str(module.resolve())]
            if dry is None:
                command += ["--gain-state-check", str(staged)]
            else:
                dry_path, rendered_path = Path(folder) / "dry.f32", Path(folder) / "rendered.f32"
                dry_path.write_bytes(dry)
                command += ["--gain-offline-check", str(staged), str(dry_path), str(rendered_path), str(rate)]
            result = subprocess.run(command, capture_output=True, timeout=20, check=True)
            observation = json.loads(result.stdout)
            restored = {"status": "state-restored"}
            expected = (restored,) if dry is None else (
                {**restored, "offline": "rendered"}, {**restored, "offline": "refused"})
            if observation not in (*expected, {"status": "state-refused"}):
                raise ValueError("Unexpected restore response.")
            if dry is not None and observation["status"] == "state-restored":
                offline = verify_offline(observation, rendered_path, dry, state, rate)
    except (OSError, ValueError, subprocess.SubprocessError):
        return {"status": "refused", "code": "HANDOFF_NATIVE_PROBE_UNAVAILABLE", "targetId": report["targetId"],
                "pointer": report["pointer"], "cause": "The reference host did not report a restore result."}, None
    if observation["status"] == "state-restored":
        results = {"restoreObservation": {"status": "state-restored"}}
        if offline is not None:
            results["offlineObservation"] = offline
        return {**report, **results}, None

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
    parser.add_argument("--check-offline", action="store_true", help="Verify the native static gain on the reviewed crop")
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
                                  preset=preset, mapping=mapping, check_offline=args.check_offline)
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
