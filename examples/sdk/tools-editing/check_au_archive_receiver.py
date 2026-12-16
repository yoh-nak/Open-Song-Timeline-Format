# SPDX-License-Identifier: MIT
"""Prepare AU audition examples from verified capture inputs and optionally run the macOS probe."""

from argparse import ArgumentParser
from fractions import Fraction
import json
from pathlib import Path
import re
from shutil import copyfile
import struct
import subprocess
import sys

from check_au_sidechain_evidence import float32, read_capture_inputs, verify_capture_files
from native_plugin_state_package import DeviceBinding, LIMITS, build_package, read_bound_states
from ostf_sdk import OstfpNativeSidechainPort, SdkError, inspect_edition_ostfp, replace_ostfp_sidechain_gain
from receive_ostfp_sidechain import AU_BLOCK, RATES, identity, prepare, reviewed_preset_options
from test_receive_ostfp_sidechain import with_external_preset


PRESET_ID = "reviewed-preset"


def check_required_preset(archive, pin, port, rate, frames, data):
    """Check recovery on the same archive before running the native adapter."""
    refused = {}
    wrong_bytes = bytes([data[0] ^ 1]) + data[1:]
    controls = (
        ("missing", None, "SDK.UNRESOLVED_RESOURCE", "/externalAssets/0"),
        ("wrongBytes", {PRESET_ID: wrong_bytes}, "SDK.STALE_ARTIFACT", "/externalAssets/0/sha256"),
    )
    for name, supplied, code, pointer in controls:
        try:
            prepare(archive, "au-key", port, 1, rate, frames, expected_sha256=pin,
                    external_assets=supplied, preset_asset_id=PRESET_ID)
        except SdkError as error:
            if (error.diagnostic.code, error.pointer, getattr(error, "asset_id", None)) != (code, pointer, PRESET_ID):
                raise ValueError(f"The AU preset {name} refusal differs from its expected diagnostic.") from error
            refused[name] = {"code": code, "pointer": pointer, "assetId": PRESET_ID}
        else:
            raise ValueError(f"The AU receiver accepted the {name} required preset.")
    return refused


def pcm16(samples):
    return struct.pack(f"<{len(samples)}h", *(round(sample * 32768) for sample in samples))


def author(state, program, key, *, start=0, rate=48_000):
    binding = DeviceBinding("vocal", "au-effect")
    route = {"id": "au-key", "sourceChannelId": "detector", "targetDeviceId": binding.device_id,
             "targetPortId": "au-input.1", "tapPoint": "preFader", "followMute": False, "gainDb": 0, "enabled": True}
    region = {"playbackMode": "native", "durationTicks": 32, "sourceStartFrame": 0, "sourceFrameCount": len(program)}
    return build_package((state,), bindings=(binding,), channel_widths={"vocal": 1}, sidechain=route,
                         sidechain_region=region, source_pcm16=pcm16(key), program_pcm16=pcm16(program),
                         program_channels=1, program_region={**region, "channelId": "vocal", "startTick": start},
                         sample_rate=rate)


def check(prior, output, probe=None, *, source_commit=None, required_external_preset=False):
    observation = verify_capture_files(prior)
    source = (prior / "project.ostfp").read_bytes()
    device = observation["device"]
    binding = DeviceBinding(device["channelId"], device["deviceId"])
    state = read_bound_states(source, {binding.device_id: binding})[binding.device_id]
    saved_port = OstfpNativeSidechainPort(binding.device_id, "au", state.plugin_id, observation["detectorPort"]["id"], 1)
    _, _, _, program, detector = read_capture_inputs(inspect_edition_ostfp(source, LIMITS),
                                                    observation["routeId"], binding.channel_id, saved_port)
    port = OstfpNativeSidechainPort("au-effect", "au", state.plugin_id, "au-input.1", 1)
    cases = {"prior-crop": (author(state, program, detector), 4, 48_000, AU_BLOCK)}
    for rate in RATES:
        original = author(state, program * 180, detector * 180, start=7, rate=rate)
        pinned = inspect_edition_ostfp(original, LIMITS).original.identify()
        edited = replace_ostfp_sidechain_gain(original, pinned, LIMITS, "au-key", port.device_id, -6.020599913279624)
        for phase, archive in (("original", original), ("edited", edited.copy_bytes())):
            cases[f"{phase}-{rate}"] = (archive, 720, rate, AU_BLOCK)
            if probe is not None:
                cases[f"{phase}-{rate}-257"] = (archive, 720, rate, 257)
    output.mkdir()
    reports = {}
    preset_file = output / "authorized-preset.plist"
    if required_external_preset:
        preset_file.write_bytes(state.data)
    receiver = Path(__file__).with_name("receive_ostfp_sidechain.py")
    for phase, (archive, frames, rate, block_frames) in cases.items():
        folder = output / phase
        folder.mkdir()
        archive_path = folder / "project.ostfp"
        options = {}
        preset_arguments = []
        refused = None
        if required_external_preset:
            archive = with_external_preset(archive, state.data)
            pin = identity(archive)["sha256"]
            refused = check_required_preset(archive, pin, port, rate, frames, state.data)
            options = {"expected_sha256": pin, **reviewed_preset_options((PRESET_ID, state.data))}
            preset_arguments = ["--expected-sha256", pin, "--external-preset", PRESET_ID, str(preset_file)]
        archive_path.write_bytes(archive)
        receipt, recovered, dry, key = prepare(archive, "au-key", port, 1, rate, frames, **options)
        start = 0 if phase == "prior-crop" else Fraction(7 * rate * 60, 128 * 960)
        crop = receipt["program"]["crops"][0]
        reported_start = crop["timelineStartFrame"] if phase == "prior-crop" else crop["exactStartFrame"]
        if recovered != state or str(reported_start) != str(start):
            raise ValueError("The prepared AU input differs in state or time.")
        expected = tuple(float32(float32(float32(sample) * 0.5) * float32(1 - min(abs(float32(value)), 1)))
                         for sample, value in zip(dry, key, strict=True))
        reference = struct.pack(f"<{frames}f", *expected)
        if phase == "prior-crop" and struct.unpack("<4f", (prior / "capture.f32le").read_bytes()) != expected:
            raise ValueError("The projected AU crop does not match the original measured samples.")
        report = {"source": receipt, "reference": identity(reference)}
        if refused is not None:
            report["refusals"] = refused
        if probe is None:
            (folder / "reference.f32le").write_bytes(reference)
            retained = receipt
        else:
            capture = folder / "output.f32le"
            readback = folder / "restored-state.plist"
            run = subprocess.run([sys.executable, "-B", str(receiver), str(archive_path), "au-key", port.device_id,
                                  "au", port.plugin_id, port.port_id, "--frames", str(frames), "--program-channels", "1",
                                  "--rate", str(rate), "--block-frames", str(block_frames),
                                  "--au", str(probe), "--output-pcm", str(capture), "--output-au-state", str(readback),
                                  *preset_arguments],
                                 capture_output=True, check=True, timeout=30)
            live = json.loads(run.stdout)
            actual = capture.read_bytes()
            if (archive_path.read_bytes() != archive or live["program"] != receipt["program"] or live["detector"] != receipt["detector"]
                    or live["nativeState"] != receipt["nativeState"] or live["output"] != identity(actual)
                    or live.get("verifiedPreset") != receipt.get("verifiedPreset")
                    or not live["live"]["stateRestoredSemantically"] or live["live"]["leadGainPercent"] != 50
                    or live["live"]["restoredState"] != identity(readback.read_bytes())
                    or live["blockFrames"] != [min(block_frames, frames - offset)
                                               for offset in range(0, frames, block_frames)]
                    or struct.unpack(f"<{frames}f", actual) != expected):
                raise ValueError("The AU audition differs from the prepared archive, restored state or sample reference.")
            report["native"] = live
            retained = live
        (folder / "receipt.json").write_text(json.dumps(retained, indent=2) + "\n", encoding="utf-8")
        reports[phase] = report
    for rate in RATES:
        before, after = (reports[f"{phase}-{rate}"] for phase in ("original", "edited"))
        if (before["source"]["program"] != after["source"]["program"]
                or before["source"]["nativeState"] != after["source"]["nativeState"]
                or before["source"]["detector"]["float32le"] == after["source"]["detector"]["float32le"]
                or before["reference"] == after["reference"]):
            raise ValueError("The detector gain edit did not stay scoped to the detector and its output.")
        if probe is not None:
            for phase in ("original", "edited"):
                fixed, alternate = (reports[f"{phase}-{rate}{suffix}"]["native"] for suffix in ("", "-257"))
                if fixed["output"] != alternate["output"]:
                    raise ValueError("Changing the AU block partition changed the captured PCM bytes.")
    witness = output / "au-prior"
    witness.mkdir()
    for name in ("project.ostfp", "capture.f32le", "observation.json"):
        copyfile(prior / name, witness / name)
    inventory = {"format": "OSTF-Direct-Sidechain-Auditions-1", "cases": list(cases)}
    if source_commit is not None:
        inventory["sourceCommit"] = source_commit
    (output / "cases.json").write_text(json.dumps(inventory, indent=2) + "\n", encoding="utf-8")
    (output / "report.json").write_text(json.dumps(reports, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("prior", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--probe", type=Path)
    parser.add_argument("--source-commit", help="Record the Git checkout supplying the reference host.")
    parser.add_argument("--required-external-preset", action="store_true",
                        help="Exercise local authorization of the bound AU state as a required external preset.")
    args = parser.parse_args()
    if args.source_commit is not None and not re.fullmatch(r"[a-f0-9]{40}", args.source_commit):
        parser.error("--source-commit expects a full lowercase Git commit ID.")
    check(args.prior, args.output, args.probe, source_commit=args.source_commit,
          required_external_preset=args.required_external_preset)
