# SPDX-License-Identifier: MIT
"""Replay a native instrument state transfer through OSTFP and a fresh host."""

import argparse
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo

from ostf_sdk import (
    SDK_VERSION, ByteSequence, OstfpLimits, SdkError, inspect_edition_ostfp, inspect_ostfp_host_inventory,
    inspect_supplied_ostfp_external_asset,
    preflight_edition_ostfp,
)


PLUGIN_ID = "org.ostf.portable-dsp.sine-poly-preview"
NATIVE_NOTE_PLUGIN_ID = "org.ostf.portable-dsp.sine-clap-notes-preview"
STATE_PATH = "assets/instrument.bin"
EXTERNAL_ID = "optional-preset"
REQUIRED_ID = "required-preset"
PRESET = b"Independent OSTF preset transfer fixture\n"
LIMITS = OstfpLimits(max_archive_bytes=16384, max_expanded_bytes=16384, max_members=5)


def digest(data):
    return sha256(data).hexdigest()


def encode(value):
    return json.dumps(value, separators=(",", ":")).encode()


def same_channel_midi1_refusal(source):
    notes, pressure = import_module("check-clap-note-adoption").stacked_note_inputs(source)
    active = [note.id for note in notes if note.start_tick <= pressure.start_tick < note.end_tick]
    if len(active) != 2:
        raise AssertionError("The pressure event must address an overlapping voice.")
    return {"status": "refused", "code": "REFERENCE.MIDI1_NOTE_ID_UNREPRESENTABLE",
            "sourceTick": pressure.start_tick, "channel": pressure.channel, "pitch": pressure.pitch,
            "eventId": pressure.id, "targetNoteId": pressure.target_note_id, "activeNoteIds": active}


def package(score, state, plugin_id=PLUGIN_ID, *, member_bytes=None, required_preset=None):
    media = "application/octet-stream"
    defaults = {"audioChannels": 2, "gainDb": 0, "pan": 0, "mute": False, "solo": False, "soloSafe": False}
    production = encode({
        "profile": "OSTF-Production-Session", "profileVersion": "0.8.0",
        "score": {"formatVersion": "6.0.0", "sha256": digest(score)},
        "channels": [
            {**defaults, "id": "lead-channel", "kind": "track", "trackId": "lead",
             "outputChannelId": "master", "deviceIds": ["instrument"]},
            {**defaults, "id": "master", "kind": "master", "deviceIds": []},
        ],
        "devices": [{
            "id": "instrument", "role": "instrument", "enabled": True, "bypass": False,
            "rendererSelection": "native", "onUnavailable": "reportAndPreserve",
            "plugin": {"format": "clap", "pluginId": plugin_id},
            "stateAssetId": "instrument-state",
        }],
        "assets": [{"id": "instrument-state", "purpose": "pluginState", "uri": STATE_PATH,
                    "sha256": digest(state), "byteLength": len(state), "mediaType": media}],
    })
    manifest = {
        "packageFormat": "OSTFP", "packageVersion": "2.0.0", "projectId": "instrument-transfer",
        "title": "Instrument state transfer", "score": {
            "path": "score.ostf", "format": "OSTF", "version": "6.0.0", "sha256": digest(score),
        },
        "documents": [{"id": "production", "role": "productionSession", "path": "production.json",
                       "family": "OSTF-Production-Session", "version": "0.8.0", "required": True,
                       "sha256": digest(production)}],
        "assets": [{"id": "state-member", "path": STATE_PATH, "purpose": "pluginState",
                    "sha256": digest(state), "sizeBytes": len(state), "mediaType": media}],
        "bindings": [{"assetId": "state-member", "documentPath": "production.json",
                      "resourceKind": "productionAsset", "resourceId": "instrument-state"}],
        "externalAssets": [{"id": EXTERNAL_ID if required_preset is None else REQUIRED_ID,
                            "purpose": "pluginPreset", "sha256": digest(PRESET if required_preset is None else required_preset),
                            "uri": "https://example.invalid/instrument-preset",
                            "authorizationRequired": True, "onMissing": "warn" if required_preset is None else "fail"}],
    }
    output = BytesIO()
    with ZipFile(output, "w") as archive:
        for path, data in [
            ("mimetype", b"application/vnd.ostf-project+zip"), ("manifest.json", encode(manifest)),
            ("score.ostf", score), ("production.json", production),
            (STATE_PATH, state if member_bytes is None else member_bytes),
        ]:
            entry = ZipInfo(path)
            entry.create_system = 0
            archive.writestr(entry, data)
    return output.getvalue()


def run_host(command, action, state=None, *, note_score=None):
    data = None if state is None else (state.hex() + "\n").encode("ascii")
    with TemporaryDirectory() as directory:
        if note_score is None:
            arguments = [f"--sine-state-{action}"]
        else:
            plan, _, _ = import_module("check-clap-note-adoption").audition_plan(note_score)
            path = Path(directory) / "stacked.txt"
            path.write_text(plan, encoding="ascii")
            arguments = [f"--sine-native-adoption-{action}", str(path)]
        completed = subprocess.run([*command, *arguments], input=data, capture_output=True, check=True, timeout=30)
    report = json.loads(completed.stdout)
    pcm = None
    if note_score is not None and report["status"] == "render-matched":
        frames = report["frames"]
        pcm = bytes.fromhex(report.pop("perChannelNativeFloat32Hex"))
        if not 0 < frames <= 16544 or report["sampleRateHz"] != 48000 or len(pcm) != frames * 4 or not any(pcm):
            raise AssertionError("Invalid stacked-note PCM evidence.")
        report["perChannelNativeFloat32Sha256"] = digest(pcm)
        report["scoreSha256"] = digest(note_score)
    return report, pcm


def inspect_case(archive, command, installed, preset, *, plugin_id=PLUGIN_ID):
    project = inspect_edition_ostfp(archive, LIMITS)
    slot, = project.inspect_production_device_chain("lead-channel")
    if slot.role != "instrument" or slot.state.status != "bound":
        raise AssertionError(slot)
    stored = slot.state_bytes.copy_bytes()
    descriptor = slot.plugin["format"], slot.plugin["pluginId"]
    target = {"deviceId": slot.device_id, "memberPath": STATE_PATH,
              "pointer": "/devices/0/stateAssetId"}
    observation = None
    pcm = None
    if not installed or descriptor != ("clap", plugin_id):
        diagnostic = {"code": "REFERENCE.INSTRUMENT_UNAVAILABLE", **target,
                      "cause": "No locally allowed instrument matches the saved format and ID."}
    else:
        score = project.score.original.copy_bytes() if plugin_id == NATIVE_NOTE_PLUGIN_ID else None
        observation, pcm = run_host(command, "recall", stored, note_score=score)
        if observation["status"] == "state-refused":
            diagnostic = {"code": "REFERENCE.INSTRUMENT_STATE_REFUSED", **target,
                          "cause": "The installed instrument refused the bound state bytes."}
        else:
            if (observation["status"], observation["gain"], observation["stateHex"]) != ("render-matched", 0.5, stored.hex()):
                raise AssertionError(observation)
            diagnostic = None
    verified_preset = inspect_supplied_ostfp_external_asset(project, EXTERNAL_ID, preset, 4096)
    try:
        inspect_supplied_ostfp_external_asset(project, EXTERNAL_ID, preset + b"changed", 4096)
    except SdkError as error:
        if error.diagnostic.code != "SDK.STALE_ARTIFACT":
            raise
    else:
        raise AssertionError("Accepted different preset bytes.")
    if project.original.copy_bytes() != archive or EXTERNAL_ID not in project.unresolved_external_asset_ids:
        raise AssertionError("Inspection changed the package or implicitly installed a preset.")
    return {
        "archiveSha256": digest(archive), "nativeStateSha256": digest(stored), "instrument": list(descriptor),
        "onUnavailable": slot.on_unavailable, "diagnostic": diagnostic, "host": observation,
        "suppliedPreset": verified_preset["identity"], "wrongPreset": "SDK.STALE_ARTIFACT",
        "bankProgramMapping": {"status": "not-mapped", "code": "REFERENCE.NO_BANK_PROGRAM_MAPPING"},
    }, pcm


def authorize_required_preset(archive, supplied, plugin_id, *, expected_archive=None):
    """Check the package and the receiver's exact-state policy without starting a host."""
    if expected_archive is not None:
        identity = ByteSequence.capture(archive, LIMITS.max_archive_bytes).identify()
        if identity != expected_archive:
            return {
                "archiveIdentity": identity.as_dict(), "host": None, "status": "refused",
                "diagnostic": {"code": "SDK.STALE_ARTIFACT", "pointer": "/originalIdentity/sha256",
                               "cause": "The archive changed since the previous assessment."},
            }, None, None
    options = {} if supplied is None else {"external_assets": {REQUIRED_ID: supplied}}
    opening = preflight_edition_ostfp(archive, LIMITS, **options)
    result = {"archiveIdentity": opening["originalIdentity"], "host": None}
    if opening["operations"]["read"]["status"] != "ready":
        return {**result, "status": "refused", "diagnostic": opening["findings"][0]}, None, None
    project = inspect_edition_ostfp(archive, LIMITS, **options)
    declaration = next((row for row in inspect_ostfp_host_inventory(project)["externalAssets"]
                        if row["id"] == REQUIRED_ID), None)
    if supplied is None or declaration is None or (declaration["purpose"], declaration["onMissing"]) != ("pluginPreset", "fail"):
        raise ValueError("The recall example requires a declared mandatory external preset and its authorized bytes.")
    slot, = project.inspect_production_device_chain("lead-channel")
    preset = inspect_supplied_ostfp_external_asset(project, REQUIRED_ID, supplied, 4096)
    result["suppliedPreset"] = preset["identity"]
    if (slot.role, slot.plugin["format"], slot.plugin["pluginId"], slot.state.status) != (
        "instrument", "clap", plugin_id, "bound",
    ):
        return {**result, "status": "refused", "diagnostic": {"code": "REFERENCE.INSTRUMENT_UNAVAILABLE",
                "targetId": slot.device_id, "cause": "No allowed instrument and bound state match the saved device."}}, None, None
    if preset["identity"] != slot.state_bytes.identify().as_dict():
        return {**result, "status": "refused", "diagnostic": {"code": "REFERENCE.EXTERNAL_PRESET_STATE_DIFFERS",
                "targetId": REQUIRED_ID, "cause": "The authorized preset differs from the instrument's saved state."}}, None, None
    if project.original.copy_bytes() != archive or project.unresolved_external_asset_ids:
        raise AssertionError("The resolved preset must leave the original archive intact.")
    return {**result, "status": "authorized", "deviceId": slot.device_id}, project.score.original.copy_bytes(), preset["bytes"].copy_bytes()


def recall_required_preset(archive, command, supplied, plugin_id, *, expected_archive=None):
    result, score, state = authorize_required_preset(archive, supplied, plugin_id, expected_archive=expected_archive)
    if state is None:
        return result, None
    device_id = result.pop("deviceId")
    observation, pcm = run_host(command, "recall", state, note_score=score if plugin_id == NATIVE_NOTE_PLUGIN_ID else None)
    if observation["status"] != "render-matched":
        return {**result, "status": "refused", "host": observation, "diagnostic": {
            "code": "REFERENCE.INSTRUMENT_STATE_REFUSED", "targetId": device_id,
            "cause": "The installed instrument refused the resolved state bytes."}}, None
    return {**result, "status": "recalled", "host": observation}, pcm


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", type=Path)
    parser.add_argument("instrument", type=Path)
    parser.add_argument("output", type=Path, help="New directory for packages and observed results")
    parser.add_argument("--native-notes", action="store_true", help="Use the separate native-note sine module")
    args = parser.parse_args()
    command = [str(path.resolve(strict=True)) for path in (args.host, args.instrument)]
    source = Path(__file__).with_name("stacked-notes.ostf").read_bytes()
    plugin_id = NATIVE_NOTE_PLUGIN_ID if args.native_notes else PLUGIN_ID
    exported, saved_pcm = run_host(command, "save", note_score=source if args.native_notes else None)
    state = bytes.fromhex(exported["stateHex"])
    if exported["status"] != "render-matched" or len(state) != 12:
        raise AssertionError(exported)
    unsupported = bytearray(state)
    unsupported[4] ^= 0x80  # State version in this reference instrument only.
    cases = {
        "matching": (package(source, state, plugin_id), True, None),
        "missing": (package(source, state, plugin_id), False, "REFERENCE.INSTRUMENT_UNAVAILABLE"),
        "different-id": (package(source, state, PLUGIN_ID if args.native_notes else "example.other-instrument"),
                         True, "REFERENCE.INSTRUMENT_UNAVAILABLE"),
        "unsupported-state": (package(source, bytes(unsupported), plugin_id), True, "REFERENCE.INSTRUMENT_STATE_REFUSED"),
    }
    observed = {}
    recalled_pcm = None
    for name, (archive, installed, expected) in cases.items():
        result, pcm = inspect_case(archive, command, installed, PRESET, plugin_id=plugin_id)
        code = result["diagnostic"]["code"] if result["diagnostic"] else None
        if code != expected or (name == "matching" and result["host"] != exported):
            raise AssertionError(result)
        observed[name] = result
        if name == "matching":
            recalled_pcm = pcm
    if args.native_notes and (saved_pcm is None or recalled_pcm != saved_pcm):
        raise AssertionError("Recalled native instrument PCM differs from the original.")
    required_archive = package(source, state, plugin_id, required_preset=state)
    # An independently hash-pinned asset still cannot replace the committed native state.
    alternate = bytes(unsupported)
    conflicting_archive = package(source, state, plugin_id, required_preset=alternate)
    required_cases = {}
    for name, specimen, provided, code in (
        ("missing", required_archive, None, "SDK.UNRESOLVED_RESOURCE"),
        ("wrong-bytes", required_archive, alternate, "SDK.STALE_ARTIFACT"),
        ("different-state", conflicting_archive, alternate, "REFERENCE.EXTERNAL_PRESET_STATE_DIFFERS"),
        ("authorized", required_archive, state, None),
    ):
        reviewed = ByteSequence.capture(specimen, LIMITS.max_archive_bytes).identify()
        result, pcm = recall_required_preset(specimen, command, provided, plugin_id, expected_archive=reviewed)
        if ((result.get("diagnostic") or {}).get("code") != code
                or (code is not None and (result["host"] is not None or pcm is not None))
                or (code is None and (result["host"] != exported or pcm != saved_pcm))):
            raise AssertionError(result)
        required_cases[name] = result
        if code is None:
            required_pcm = pcm
    reviewed = ByteSequence.capture(required_archive, LIMITS.max_archive_bytes).identify()
    changed = BytesIO(required_archive)
    with ZipFile(changed, "a") as archive:
        archive.comment = b"External change after preset review"
    changed_archive = changed.getvalue()
    fresh, _, _ = authorize_required_preset(changed_archive, state, plugin_id)
    if fresh["status"] != "authorized":
        raise AssertionError("The changed fixture must still contain a valid, matching preset.")
    # An empty command makes any attempt to start the host fail this refusal check.
    stale, pcm = recall_required_preset(changed_archive, [], state, plugin_id, expected_archive=reviewed)
    if (stale["diagnostic"]["code"] != "SDK.STALE_ARTIFACT" or stale["host"] is not None or pcm is not None):
        raise AssertionError(stale)
    tampered = package(source, state, plugin_id, member_bytes=bytes(unsupported))
    try:
        inspect_edition_ostfp(tampered, LIMITS)
    except SdkError as error:
        if error.diagnostic.code != "SDK.INVALID_MANIFEST":
            raise
        tamper_code = error.diagnostic.code
    else:
        raise AssertionError("Accepted a state member whose digest differs from the manifest.")
    args.output.mkdir()
    for name, (archive, _, _) in cases.items():
        (args.output / f"{name}.ostfp").write_bytes(archive)
    (args.output / "tampered-member.ostfp").write_bytes(tampered)
    (args.output / "external-preset.bin").write_bytes(PRESET)
    (args.output / "required-preset.ostfp").write_bytes(required_archive)
    (args.output / "conflicting-preset.ostfp").write_bytes(conflicting_archive)
    (args.output / "changed-reviewed-preset.ostfp").write_bytes(changed_archive)
    (args.output / "required-state.bin").write_bytes(state)
    (args.output / "conflicting-state.bin").write_bytes(alternate)
    if args.native_notes:
        plan, _, _ = import_module("check-clap-note-adoption").audition_plan(source)
        (args.output / "stacked.txt").write_bytes(plan.encode("ascii"))
        (args.output / "saved.f32le").write_bytes(saved_pcm)
        (args.output / "recalled.f32le").write_bytes(recalled_pcm)
        (args.output / "external-recalled.f32le").write_bytes(required_pcm)
    report = {
        "format": "OSTF-InstrumentPresetTransfer-2",
        "sdkVersion": SDK_VERSION, "hostSha256": digest(args.host.read_bytes()),
        "instrumentSha256": digest(args.instrument.read_bytes()), "cases": observed,
        "requiredPresetRecall": required_cases,
        "archiveFreshness": {"reviewed": reviewed.as_dict(), "result": stale},
        "tamperedMember": {"sha256": digest(tampered), "code": tamper_code},
    }
    if args.native_notes:
        report["sameChannelMidi1"] = same_channel_midi1_refusal(source)
    (args.output / "report.json").write_bytes(encode(report) + b"\n")
    print("Verified stored and required external state recall, host refusals and early member digest rejection.")


if __name__ == "__main__":
    main()
