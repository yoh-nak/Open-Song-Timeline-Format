#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Stage the SDK adoption evidence and the verified local SDK archives for offline replay."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import re
import sys

from package_source import ROOT, write_verified_source_zip


STEM = "OSTF-Adoption-Acceptance"
EXAMPLE_FILES = (
    "adoption-vectors.json", "adoption-offer-workflows.json", "serial-delay.ostfp", "serial-biquad.ostfp", "serial-compressor.ostfp",
    "dsp-parameter-contract.json", "check-dsp-parameter-contract.py", "check-dsp-parameter-contract.mjs",
    "check-adoption.py", "check-adoption.mjs", "replay-adoption-bundle.py", "adoption_bundle_inventory.py",
    "check-midi-expression-preflight.py", "stacked-notes.ostf", "check-clap-note-adoption.py",
    "check-instrument-preset-transfer.py", "check-mpe-adoption.py", "check-midi2-note-rotation.py",
    "check-sdk-adoption.py", "check-ostfp-handoff.mjs", "check_host_external_asset.mjs",
    "atomic-reference-output.mjs", "commit-retained-delivery.mjs",
    "read-ostfp-preflight.mjs", "read-ostfp-preflight.py",
    "check-two-region-native.py", "check-basic-graph-callback.py", "check-basic-graph-host-playback.py",
    "check-held-note-loop-capture.py", "check-held-note-seek-capture.py", "check-instrument-preset-map-audio.py",
    "check-instrument-preset-map-fallback.py", "check-midi-patch-map.py", "check-mpe-clap-delivery.py",
    "check-native-linear-gain-playback.py", "check-retained-dawproject-capture.py",
    "check-retained-dawproject-web-audio.py", "retained-dawproject-web-audio.js", "two-region-dawproject-web-audio.js",
    "check-saved-gain-callback.py", "check-saved-gain-device.py", "check-saved-gain-series.py",
    "check-wasapi-packet-clock.py", "export-retained-dawproject.py", "mixer_output_measurement.py",
    "ostfp_handoff_preview.py", "place-external-ostfp-audio.py", "plan-portable-gain.py",
    "preset_map_inputs.py", "receive-retained-effect.py", "receive-two-region-dawproject.py",
    "tools-editing/check.py", "tools-editing/host.py", "tools-editing/host.mjs",
    "tools-editing/tool.py", "tools-editing/tool.mjs", "tools-editing/draft-stdio.mjs",
    "tools-editing/reference-sdk.mjs", "tools-editing/preflight_editing_profile.py",
    "tools-editing/project_sync.py", "tools-editing/project-sync.mjs",
    "tools-editing/tool-without-shared-revision.mjs", "tools-editing/tool-without-matching-target.mjs",
    "tools-editing/adapter_evidence.py", "tools-editing/check_clap_sidechain_evidence.py",
    "tools-editing/clap_sidechain_reference_host.py",
    "tools-editing/check_sidechain_daw_wave.py", "tools-editing/check_stacked_note_daw.py",
    "tools-editing/native_plugin_state_package.py",
)
NATIVE_HELPERS = ("check_adoption_native.py", "pcm16_wav.py", "portable_dsp_biquad.py", "portable_dsp_compressor.py",
                  "portable_dsp_delay.py", "portable_dsp_gain.py", "portable_dsp_gain_smoother.py",
                  "portable_dsp_native.py", "portable_dsp_wav_identity.py")
HOST_SEEK_CHECKS = ("vst3-native-id-host-seek", "vst3-native-id-host-seek-master")
HOST_SEEK_EXAMPLES = (
    "check-vst3-host-seek-device.py", "check-vst3-host-seek-master.py", "check-vst3-live-handoff-device.py",
    "check-vst3-native-id-device.py", "check-vst3-native-id-restart.py", "device_playback_evidence.py",
    "vst3_device_activity.py", "check-vst3-sidechain-marked-wasapi.py", "check-vst3-sidechain-wasapi.py",
    "check-vst3-sidechain-callback-trace.py", "check-vst3-sidechain-host-exports.py", "check-sidechain-process-evidence.py",
    "tools-editing/check_vst3_native_identity.py", "tools-editing/check_vst3_address_fallback.py",
    "tools-editing/check_vst3_note_trace.py", "tools-editing/ostf_host_seek_master.jsfx",
    "tools-editing/export_host_seek_master.lua",
)
STEREO_PAIR_CHECKS = ("clap-stereo-processor-host-pair",)
STEREO_PAIR_EXAMPLES = ("replay-clap-stereo-host-pair.py", "check-clap-stereo-sidechain.py",
                        "check-clap-sidechain-device-callback.py")
INSTRUMENT_PRESSURE_CHECKS = ("instrument-pressure-device-playback",)
INSTRUMENT_PRESSURE_EXAMPLES = (
    "replay-instrument-pressure-device-playback.py", "check-instrument-pressure-device-playback.py",
    "instrument_pressure_delivery.py", "instrument_overlap_delivery.py", "check-instrument-pressure-capture.py",
    "check-clap-note-adoption.py", "check-instrument-preset-transfer.py", "device_playback_evidence.py",
    "check-vst3-sidechain-marked-wasapi.py", "check-vst3-sidechain-wasapi.py",
    "check-vst3-sidechain-callback-trace.py", "check-vst3-sidechain-host-exports.py", "check-sidechain-process-evidence.py",
)
VST3_NATIVE_ID_CHECKS = ("vst3-native-id-device-playback",)
DAWPROJECT_NOTE_CHECKS = ("dawproject-note-acceptance",)
DAWPROJECT_NOTE_EXAMPLES = (
    "replay-dawproject-note-acceptance.py", "check-instrument-adoption.py",
    "check-dawproject-reopen.py", "check-dawproject-note-delivery.py",
    "export-visit-dawproject.py", "instrument_pressure_delivery.py", "instrument_overlap_delivery.py",
    "check-instrument-pressure-capture.py", "check-clap-note-adoption.py", "check-instrument-preset-transfer.py",
)
VST3_NATIVE_ID_EXAMPLES = (
    "check-vst3-native-id-device.py", "vst3_device_activity.py", "device_playback_evidence.py",
    "check-vst3-sidechain-marked-wasapi.py", "check-vst3-sidechain-wasapi.py",
    "check-vst3-sidechain-callback-trace.py", "check-vst3-sidechain-host-exports.py", "check-sidechain-process-evidence.py",
    "tools-editing/check_vst3_native_identity.py", "tools-editing/check_vst3_address_fallback.py",
    "tools-editing/check_vst3_note_trace.py",
)
PROJECT_SYNC_NATIVE_EXAMPLES = (
    "compare_project_sync_grants.py", "check_project_sync.py", "native_project_sync.py",
)
PROJECT_SYNC_REFERENCE_EXPORTS = (
    "saved.ostfp", "undone.ostfp", "stale.ostfp", "denied.ostfp", "redone.ostfp", "reopened.ostfp", "retired.ostfp",
    "project-sync.json", "project-sync-grant-replacement.json",
    "vst3-descriptor.json", "vst3-request.json", "vst3-proposal.json",
)
PROJECT_SYNC_PEER_FILES = (
    "report.json", "applied.ostfp", "undone.ostfp", "redone.ostfp", "reopened.ostfp", "undone.bin", "redone.bin",
)
PROJECT_SYNC_LIVE_FILES = (
    "live-tool.py", "live-tool-descriptor.json", "live-tool-reference.json", "live-withdrawn/initialize.json",
    *(f"live-{phase}/{name}" for phase in ("apply", "queued")
      for name in ("initialize.json", "request.json", "proposal.json", "shutdown.json")),
)
NATIVE_EDIT_SAFETY_EXAMPLES = (
    "check_native_apply_interleave.py", "check_native_velocity_edit.py", "check_ostfp_reference.py",
    "check_reference_binding.py", "scan_discovery_layout.py", "select_discovered_tool.py",
    "check_discovered_tool_approval.py", "verify_archive_edit_apply.py", "replay_native_two_editors.py",
    "native_project_conflict.py", "native_project_two_editors.py", "project_sync_pitch_observer.py",
    "check_project_sync.py", "native_project_sync.py",
)
NATIVE_INTERLEAVE_REPORT_FILES = ("report.json", "source.ostfp", "candidate.ostfp", "proposal.json",
                                  "unchecked.bin", "selection-changed.bin", "selection-restored.bin")
NATIVE_GUARDED_EDIT_FILES = (
    "conflict.json", "two-editors.json", "editor-client.json", "native-observations.json",
    "competing.ostfp", "undone.ostfp", "redone.ostfp", "reopened.ostfp",
    *(f"{stage}/vst3-{part}.json" for stage in ("preview", "refresh") for part in ("descriptor", "request", "proposal")),
)
PACKAGE_C_FILES = (
    "bin/ostf_package_c.dll", "bin/check_ostfp_package_c.exe", "lib/ostf_package_c.lib",
    "include/ostf/package_c.h", "fixtures/report.json", "fixtures/handoff.ostfp",
    "fixtures/required-assets.ostfp", "fixtures/external-preset.bin", "fixtures/external-audio.wav",
    "licenses/jsoncons.txt", "licenses/zlib.txt", "licenses/unicode.txt",
)
NATIVE_LAUNCH_FILES = (
    "handoff.ostfp", "receipt.json", "scan.json", "external-audio.wav", "reviewed.json", "repacked.ostfp",
    "verification.json", "saved.wav", "reopened.wav", "native/initial.transit", "native/reopened.transit",
    "native/Audio Files/Retained render.wav", "native/Audio Files/Authorized external audio.wav",
)

README = """# OSTF SDK adoption acceptance bundle

The bundle contains the local SDK packages used by the acceptance run, their offline
dependencies, capability and DSP fixtures, the two independent Tool host samples and
their saved evidence, and retained native DAW comparisons. The package hashes identify
this working-tree build. The evidence includes project files and traces from the tested hosts.

Extract the ZIP into an empty directory. With Python 3.11 or newer, pip, and Node.js 22
or newer with npm, open a terminal in the extracted OSTF-Adoption-Acceptance directory:

```sh
python -B examples/sdk/replay-adoption-bundle.py
```

The command verifies the file hashes, installs the bundled packages into temporary
directories, and replays the capability queries, offline audio graphs, retained Tools
transactions, project saves and Windows process-mix and endpoint observations. Network
access is unnecessary. Replay reads saved host evidence and does not launch a DAW.

To run both independent Tool host samples and the Tool again:

```sh
python -B examples/sdk/replay-adoption-bundle.py --live-tools
```

The Tools comparison exercises preview, Apply, reload, Undo and stale or incompatible
requests for Core and OSTFP. The retained native evidence describes the recorded
host configurations. Consult the reports for the measured scopes and unresolved
endpoint timestamp differences. See the included OSTF licenses and npm notices.

When the bundle includes host-seek evidence, replay also checks the recorded DAW
transport moves, standby preparation, note traces, waveforms and WASAPI packet
anchors. The recorded test modules are compared by hash during replay.

When the bundle includes the 44.1 kHz stereo processor pair, replay also checks the
retained callback outputs against the same saved Portable DSP graph through both
bundled SDKs. The host record gives the audio-device or software-output scope.
Pass `--stereo-sidechain-library ABI_LIBRARY` to compare the same measured
callback windows directly with a locally built Portable DSP C ABI library.

When the Windows x64 Package C ABI preview is included, its inventory is verified
with the rest of the bundle. On Windows x64, pass `--live-package-c` to run the
bundled C consumer and compare the five external asset cases and two controls.
The C source, header, import library and dependency notices accompany the binaries.

When native launch evidence is included, replay checks the original OSTFP against
its pinned native review and expects a stale diagnostic for the repacked input.
The checker compares both retained renders with the expected timeline and PCM.
This replay requires no DAW executable or audio device.

When independent receiver evidence is included, replay checks the native
project and media identities, three retained stereo exports, and the recorded
sample-placement refusal. The native project and its media can also be opened
in the recorded receiver independently.

When instrument pressure evidence is included, replay compares retained
note gates, addressed expression, the untreated voice and digital output
for the native pressure, isolated gain and missing-delivery routes.

When VST3 native note-ID evidence is included, replay checks the two notes
in one instance, the note-scoped Volume event, fresh reopen and the recorded
callback and digital output observations for both hosts.

When paired native Project Sync evidence is included, replay checks the same
recorded proposal across two hosts, both grant refusals, the native history and
the OSTFP bytes after Apply, Undo, Redo and reopening. If the peer captured live
framed Tool negotiation, replay also checks the approved operation at startup,
the request and proposal bytes, shutdown and refusal of withdrawn capability.
The replay reads retained evidence using the bundled SDK and does not launch either DAW.

When native edit safety evidence is included, replay checks the interleaved edit
controls and the separately captured host-owned revision guard. Each capture
retains its own fixture and host identity.

When Windows C ABI wait-chain evidence is included, replay checks the five
retained runs and the injected-wait control from their observed output lines.
The bundle records the tested DLL's identity and can replay without that DLL.
The reported scope is sampled Windows wait chains, distinct from device deadlines.

When Windows WASAPI marker evidence is included, recompute DSP time, queue
time and PCM continuity from each retained run. Use the packaged probe and
DLL to check identity. Verification reads their bytes without executing them.
For a bundled rate-conversion mismatch, use the marker replayer on its
evidence/wasapi-marker/mismatch directory with --verify-mismatch.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_deadlines.py evidence/wasapi-marker/portable_dsp_c_wasapi.exe evidence/wasapi-marker/portable_dsp_c.dll evidence/wasapi-marker/baseline/report.json --marker-pcm evidence/wasapi-marker/baseline/capture.f32le
python sdk/portable-dsp/examples/c-api/check_wasapi_deadlines.py evidence/wasapi-marker/portable_dsp_c_wasapi.exe evidence/wasapi-marker/portable_dsp_c.dll evidence/wasapi-marker/control/report.json --marker-pcm evidence/wasapi-marker/control/capture.f32le
```
"""


def read_relative(root, name):
    relative = PurePosixPath(name)
    if (not relative.parts or relative.as_posix() != name or relative.is_absolute()
            or ".." in relative.parts or "\\" in name or ":" in name):
        raise ValueError(f"Expected a relative evidence filename: {name}")
    path = root.joinpath(*relative.parts)
    if not path.resolve(strict=True).is_relative_to(root) or path.is_symlink():
        raise ValueError(f"Evidence points outside its source directory: {name}")
    return path.read_bytes()


def digest(data):
    return sha256(data).hexdigest()


def add_matrix_capture(members, source, scope, inventory_format, checks, examples, *, sdk_version=None):
    source = source.resolve(strict=True)
    matrix = json.loads(read_relative(source, "matrix.json"))
    manifest = {}
    for check in checks:
        if matrix["checks"].get(check, {}).get("status") != "pass":
            raise ValueError(f"Capture evidence requires a passing recorded check: {check}")
        result = f"{check}-1.stdout"
        copied = []
        for row in matrix["artifacts"]:
            name = row["path"]
            if name != result and not name.startswith(check + "/"):
                continue
            data = read_relative(source, name)
            if row["sha256"] != digest(data) or row["byteLength"] != len(data) or name in copied:
                raise ValueError(f"Unexpected capture artifact identity: {name}")
            members[scope + name] = data
            copied.append(name)
        if result not in copied or len(copied) < 2:
            raise ValueError(f"Capture artifacts are incomplete: {check}")
        if sdk_version is not None and json.loads(members[scope + result]).get("sdkVersion") != sdk_version:
            raise ValueError(f"The capture report uses a different SDK version: {check}")
        manifest[check] = {"report": result, "files": sorted(copied)}
    for name in examples:
        relative = f"examples/sdk/{name}"
        members[relative] = read_relative(ROOT, relative)
    members[scope + "inventory.json"] = json_bytes({"format": inventory_format, "checks": manifest})


def add_package_c_capture(members, source, sdk_version):
    source = source.resolve(strict=True)
    scope = "evidence/package-c/"
    identities = {}
    for name in PACKAGE_C_FILES:
        data = read_relative(source, name)
        if not data:
            raise ValueError(f"Empty package C evidence file: {name}")
        members[scope + name] = data
        identities[name] = {"sha256": digest(data), "byteLength": len(data)}
    expected = json.loads(members[scope + "fixtures/report.json"])
    cases = expected["requiredAssetsPreflight"]
    if (expected["sdkVersion"] != sdk_version or
            cases.keys() != {"authorized", "missingAudio", "wrongAudio", "missingBoth", "wrongBatch"} or
            any(case["originalIdentity"] != identities["fixtures/required-assets.ostfp"]
                for case in cases.values())):
        raise ValueError("Package C reference report differs from the staged external assets fixture.")
    for name in ("examples/sdk/check_ostfp_package_c.c", "examples/sdk/replay-package-c-adoption.py"):
        members[name] = read_relative(ROOT, name)
    members[scope + "inventory.json"] = json_bytes({
        "format": "OSTF-PackageCReplayInventory-1", "platform": "Windows-x64", "abiVersion": 1,
        "files": identities,
    })


def add_native_launch_capture(members, source, sdk_version):
    source = source.resolve(strict=True)
    prefix = "evidence/native-launch/"
    files = {name: read_relative(source, name) for name in NATIVE_LAUNCH_FILES}
    report = json.loads(files["verification.json"])
    if report["sdkVersion"] != sdk_version or report["reviewedReportSha256"] != digest(files["reviewed.json"]):
        raise ValueError("The native launch evidence uses a different SDK or reviewed report.")
    if any(report[phase]["wavSha256"] != digest(files[f"{phase}.wav"]) for phase in ("saved", "reopened")):
        raise ValueError("The native launch WAV differs from its capture report.")
    members.update({prefix + name: data for name, data in files.items()})
    name = "examples/sdk/replay-native-launch-assessment.py"
    members[name] = read_relative(ROOT, name)


def add_independent_receiver(members, source, sdk_version):
    source = source.resolve(strict=True)
    prefix = "evidence/independent-receiver/"
    name_bytes = read_relative(source, "project-name.txt")
    project = name_bytes.decode("utf-8").strip()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", project):
        raise ValueError("Expected a local independent receiver project filename.")
    report_bytes = read_relative(source, "report.json")
    report = json.loads(report_bytes)
    launch = "evidence/native-launch/"
    if (report["sdkVersion"] != sdk_version
            or report["nativeReviewSha256"] != digest(members[launch + "reviewed.json"])
            or report["receiptSha256"] != digest(members[launch + "receipt.json"])):
        raise ValueError("The independent receiver capture belongs to a different reviewed handoff.")
    names = ["strict.json", "initial-render.wav", "reopened-render.wav", "relocated-render.wav"]
    for phase in ("saved", "relocated"):
        names.extend((f"{phase}/{project}", f"{phase}/resources/retained.wav", f"{phase}/resources/external.wav"))
    members.update({prefix + name: read_relative(source, name) for name in names})
    members[prefix + "project-name.txt"] = name_bytes
    members[prefix + "report.json"] = report_bytes
    checker = "examples/sdk/replay-independent-receiver.py"
    members[checker] = read_relative(ROOT, checker)


def add_project_sync_pair(members, reference, peer):
    prefix = "evidence/project-sync-native-pair/"
    reference = reference.resolve(strict=True)
    peer = peer.resolve(strict=True)
    report_bytes = read_relative(reference, "report.json")
    report = json.loads(report_bytes)
    exports = {name: read_relative(reference, "exports/" + name) for name in PROJECT_SYNC_REFERENCE_EXPORTS}
    if report["outputs"] != {name: digest(data) for name, data in exports.items()}:
        raise ValueError("The native Project Sync exports differ from the reference report.")
    transactions = read_relative(reference, "transactions.json")
    if digest(transactions) != report["hostTransactionLogSha256"]:
        raise ValueError("The native Project Sync transaction log differs from the reference report.")
    peer_report_bytes = read_relative(peer, "report.json")
    peer_report = json.loads(peer_report_bytes)
    peer_names = PROJECT_SYNC_PEER_FILES
    if "liveNegotiation" in peer_report or any((peer / name).exists() for name in PROJECT_SYNC_LIVE_FILES):
        peer_names += PROJECT_SYNC_LIVE_FILES
    peer_files = {name: read_relative(peer, name) for name in peer_names if name != "report.json"}
    peer_files["report.json"] = peer_report_bytes
    if (peer_report["proposalSha256"] != digest(exports["vst3-proposal.json"])
            or peer_report["hostExecutableSha256"] == report["hostExecutableSha256"]):
        raise ValueError("Expected two distinct hosts using the same Project Sync proposal.")
    for phase, reference_name in (("applied", "saved"), ("undone", "undone"), ("redone", "redone"),
                                  ("reopened", "reopened")):
        archived = peer_files[f"{phase}.ostfp"]
        if archived != exports[f"{reference_name}.ostfp"] or digest(archived) != peer_report["projectArchiveSha256"][phase]:
            raise ValueError(f"The peer's {phase} Project Sync archive differs from the reference checkpoint.")
    members[prefix + "reference/report.json"] = report_bytes
    members[prefix + "reference/transactions.json"] = transactions
    members.update({prefix + "reference/exports/" + name: data for name, data in exports.items()})
    members.update({prefix + "peer/" + name: data for name, data in peer_files.items()})
    for name in PROJECT_SYNC_NATIVE_EXAMPLES:
        path = "examples/sdk/tools-editing/" + name
        members[path] = read_relative(ROOT, path)
    fixture = "examples/sdk/mixer-sends/two-sends.ostfp"
    members[fixture] = read_relative(ROOT, fixture)


def add_native_edit_safety(members, interleaved, guarded):
    prefix = "evidence/native-edit-safety/"
    interleaved = interleaved.resolve(strict=True)
    guarded = guarded.resolve(strict=True)
    controls = {name: read_relative(interleaved, name) for name in NATIVE_INTERLEAVE_REPORT_FILES}
    control_report = json.loads(controls["report.json"])
    if control_report["inputSha256"] != {
        "source": digest(controls["source.ostfp"]), "candidate": digest(controls["candidate.ostfp"]),
        "proposal": digest(controls["proposal.json"]),
    }:
        raise ValueError("The native interleaving inputs differ from the recorded hashes.")
    origin = read_relative(guarded, "native-origin.json")
    guarded_report = json.loads(origin)
    observations = {name: read_relative(guarded, name) for name in NATIVE_GUARDED_EDIT_FILES}
    if guarded_report["inputs"] != {name: digest(data) for name, data in observations.items()}:
        raise ValueError("The host-owned guard artifacts differ from their recorded origin.")
    if guarded_report["hostExecutableSha256"] == control_report["hostExecutableSha256"]:
        raise ValueError("Expected two distinct native hosts for the revision guard comparison.")
    members.update({prefix + "interleaved/" + name: data for name, data in controls.items()})
    members.update({prefix + "guarded/" + name: data for name, data in observations.items()})
    members[prefix + "guarded/native-origin.json"] = origin
    for name in NATIVE_EDIT_SAFETY_EXAMPLES:
        path = "examples/sdk/tools-editing/" + name
        members[path] = read_relative(ROOT, path)
    fixture = "examples/sdk/mixer-sends/two-sends.ostfp"
    members[fixture] = read_relative(ROOT, fixture)


def add_wait_chain_capture(members, source):
    source = source.resolve(strict=True)
    prefix = "evidence/dsp-wait-chain/"
    manifest = read_relative(source, "capture.json")
    report = json.loads(manifest)
    logs = {name: read_relative(source, name) for name in ("runs.log", "injected-wait.log")}
    if report["format"] != "OSTF-PortableDSP-WaitChain-Evidence-1" or report["files"] != {
        name: digest(data) for name, data in logs.items()
    }:
        raise ValueError("The wait-chain observation logs differ from the staged capture")
    members[prefix + "capture.json"] = manifest
    members.update({prefix + name: data for name, data in logs.items()})
    checker = "examples/sdk/check_portable_dsp_wait_chain.py"
    members[checker] = read_relative(ROOT, checker)


def add_wasapi_marker_capture(members, binaries, baseline, control, mismatch=None):
    helpers = "sdk/portable-dsp/examples/c-api"
    sys.path.insert(0, str(ROOT / helpers))
    try:
        from check_wasapi_marker import RATE, SERIAL, verify_marker, verify_mismatch
        from check_wasapi_deadlines import budgets
    finally:
        sys.path.pop(0)

    prefix = "evidence/wasapi-marker/"
    binaries = binaries.resolve(strict=True)
    probe_name, library_name = "portable_dsp_c_wasapi.exe", "portable_dsp_c.dll"
    probe, library = binaries / probe_name, binaries / library_name
    files = {name: read_relative(binaries, name) for name in (probe_name, library_name)}
    identities = {role: {"sha256": digest(files[name]), "byteLength": len(files[name])}
                  for role, name in (("probe", probe_name), ("library", library_name))}
    baseline_fixture = None
    for name, path, is_control in (("baseline", baseline, False), ("control", control, True)):
        root = path.resolve(strict=True)
        report_bytes = read_relative(root, "report.json")
        pcm = read_relative(root, "capture.f32le")
        report = json.loads(report_bytes)
        fixture = report.get("requestedFixture", SERIAL)
        if is_control and fixture != baseline_fixture:
            raise ValueError("The WASAPI baseline and control must use the same marker fixture.")
        baseline_fixture = fixture
        if (report["requestedStallControl"] is not is_control or report["requestedDeviceClock"] is not True
                or report["requestedSampleRateHz"] != RATE or report["observation"]["endpointMixRateHz"] != RATE
                or report["binaries"] != identities or report["captureIdentity"] != {
                    "sha256": digest(pcm), "byteLength": len(pcm),
                }):
            raise ValueError(f"The WASAPI {name} evidence differs from the required 48 kHz capture.")
        assessed = verify_marker(report, probe, library, root / "capture.f32le")
        timing = budgets(report["observation"])
        if (assessed["deviceClock"]["status"] != "advanced" or "clockCorrelation" not in assessed
                or timing["dsp"]["overBudgetBlocks"] or timing["submission"]["estimatedQueueBudgetExceededBlocks"]
                or bool(timing["submission"]["emptyQueueBlocks"]) != is_control
                or (is_control and assessed["clockCorrelation"].get("estimatedSampleDuringStall") is not True)):
            raise ValueError(f"The WASAPI {name} timing differs from the expected outcome.")
        files[f"{name}/report.json"] = report_bytes
        files[f"{name}/capture.f32le"] = pcm
    if mismatch is not None:
        root = mismatch.resolve(strict=True)
        names = ("mismatch.json", "unmatched-observation.json", "capture.f32le")
        rejected = {name: read_relative(root, name) for name in names}
        report = json.loads(rejected["mismatch.json"])
        if (report.get("requestedFixture", SERIAL) != baseline_fixture or report["binaries"] != identities
                or not verify_mismatch(root, probe, library)["sharedModeRateConversion"]):
            raise ValueError("The WASAPI mismatch must use the packaged fixture and binaries with rate conversion.")
        members.update({prefix + "mismatch/" + name: data for name, data in rejected.items()})
    members.update({prefix + name: data for name, data in files.items()})
    for name in ("check_wasapi_deadlines.py", "check_wasapi_marker.py", "check_wasapi_observation.py"):
        relative = f"{helpers}/{name}"
        members[relative] = read_relative(ROOT, relative)


def package(source, output, *, host_seek=None, stereo_pair=None, package_c=None, native_launch=None,
            independent_receiver=None, instrument_pressure=None, vst3_native_ids=None, project_sync_pair=None,
            native_edit_safety=None, wait_chain=None, wasapi_marker=None, wasapi_mismatch=None, dawproject_notes=None):
    source = source.resolve(strict=True)
    members = {f"examples/sdk/{name}": read_relative(ROOT, f"examples/sdk/{name}") for name in EXAMPLE_FILES}
    for name in NATIVE_HELPERS:
        relative = f"sdk/portable-dsp/examples/c-api/{name}"
        members[relative] = read_relative(ROOT, relative)
    for name in ("LICENSE", "LICENSE-CODE", "examples/6.0/a-path-into-the-chorus.ostf",
                 "examples/6.0/a-path-into-the-chorus.ostfp"):
        members[name] = read_relative(ROOT, name)

    build = json.loads(read_relative(source, "build-identities.json"))
    installed = json.loads(read_relative(source, "installed-identity.json"))
    archives = build["packages"]
    wheels = [name for name in archives if name.endswith(".whl")]
    npm_sdks = [name for name in archives if name.startswith("ostf-sdk-development-") and name.endswith(".tgz")]
    if (len(wheels) != 1 or len(npm_sdks) != 1
            or set(archives) != {*wheels, *npm_sdks, "saxes-6.0.0.tgz", "xmlchars-2.2.0.tgz"}
            or archives[wheels[0]] != installed["pythonWheel"] or archives[npm_sdks[0]] != installed["npmArchive"]):
        raise ValueError("Expected the package identities verified in the isolated run.")
    for name, identity in archives.items():
        if PurePosixPath(name).name != name:
            raise ValueError("Expected a local package filename.")
        data = read_relative(source, "packages/" + name)
        if identity != {"sha256": digest(data), "byteLength": len(data)}:
            raise ValueError(f"Package differs from its built identity: {name}")
        members["packages/" + name] = data

    expected = json.loads(read_relative(source, "python-adoption.stdout"))
    if expected != json.loads(read_relative(source, "typescript-adoption.stdout")):
        raise ValueError("The recorded capability and DSP reports differ.")
    members["expected-adoption.json"] = json_bytes(expected)
    members["package-identities.json"] = json_bytes({"source": build["source"], "versions": build["versions"],
                                                     "packages": archives})

    native = (source / "consumer/evidence").resolve(strict=True)
    matrix = read_relative(native, "matrix.json")
    members["evidence/native/matrix.json"] = matrix
    for row in json.loads(matrix)["artifacts"]:
        name = row["path"]
        data = read_relative(native, name)
        if row["sha256"] != digest(data) or row["byteLength"] != len(data):
            raise ValueError(f"Native capture differs from its recorded identity: {name}")
        members[f"evidence/native/{name}"] = data
    if host_seek is not None:
        add_matrix_capture(members, host_seek, "evidence/host-seek/", "OSTF-HostSeekReplayInventory-1",
                           HOST_SEEK_CHECKS, HOST_SEEK_EXAMPLES)
    if stereo_pair is not None:
        add_matrix_capture(members, stereo_pair, "evidence/stereo-processor-pair/", "OSTF-StereoProcessorPairInventory-1",
                           STEREO_PAIR_CHECKS, STEREO_PAIR_EXAMPLES, sdk_version=expected["sdkVersion"])
    if instrument_pressure is not None:
        pressure_source = instrument_pressure.resolve(strict=True)
        pressure_matrix = json.loads(read_relative(pressure_source, "matrix.json"))
        if pressure_matrix["sdk"]["comparedVersion"] != expected["sdkVersion"]:
            raise ValueError("Instrument pressure evidence uses a different SDK version.")
        add_matrix_capture(members, pressure_source, "evidence/instrument-pressure/",
                           "OSTF-InstrumentPressureReplayInventory-1", INSTRUMENT_PRESSURE_CHECKS,
                           INSTRUMENT_PRESSURE_EXAMPLES)
    if vst3_native_ids is not None:
        native_id_source = vst3_native_ids.resolve(strict=True)
        native_id_matrix = json.loads(read_relative(native_id_source, "matrix.json"))
        if native_id_matrix["sdk"]["comparedVersion"] != expected["sdkVersion"]:
            raise ValueError("VST3 native note-ID evidence uses a different SDK version.")
        add_matrix_capture(members, native_id_source, "evidence/vst3-native-ids/",
                           "OSTF-Vst3NativeIdReplayInventory-1", VST3_NATIVE_ID_CHECKS, VST3_NATIVE_ID_EXAMPLES)
    if dawproject_notes is not None:
        add_matrix_capture(members, dawproject_notes, "evidence/dawproject-notes/",
                           "OSTF-DawprojectNoteReplayInventory-1", DAWPROJECT_NOTE_CHECKS, DAWPROJECT_NOTE_EXAMPLES,
                           sdk_version=expected["sdkVersion"])
    if package_c is not None:
        add_package_c_capture(members, package_c, expected["sdkVersion"])
    if native_launch is not None:
        add_native_launch_capture(members, native_launch, expected["sdkVersion"])
    if independent_receiver is not None:
        if native_launch is None:
            raise ValueError("Independent receiver evidence requires the native launch inputs.")
        add_independent_receiver(members, independent_receiver, expected["sdkVersion"])
    if project_sync_pair is not None:
        add_project_sync_pair(members, *project_sync_pair)
    if native_edit_safety is not None:
        add_native_edit_safety(members, *native_edit_safety)
    if wait_chain is not None:
        add_wait_chain_capture(members, wait_chain)
    if wasapi_marker is not None:
        add_wasapi_marker_capture(members, *wasapi_marker, mismatch=wasapi_mismatch)
    elif wasapi_mismatch is not None:
        raise ValueError("WASAPI mismatch evidence requires the matching baseline and control.")

    report_bytes = read_relative(source, "tools-report.json")
    members["evidence/tools-report.json"] = report_bytes
    report = json.loads(report_bytes)
    tools = (source / "tools-artifacts").resolve(strict=True)
    for extension, identities in report["inputs"].items():
        for kind in ("original", "competitor"):
            name = kind + extension
            data = read_relative(tools, name)
            if digest(data) != identities[kind + "Sha256"]:
                raise ValueError(f"Tool fixture differs from its recorded identity: {name}")
            members["evidence/tools/" + name] = data
    for case in report["cases"]:
        for outcome in case["outcomes"]:
            folder = f"{outcome['host']}{case['format']}-{case['operation']}-{case['case']}"
            for name in {"work" + case["format"], *outcome["files"]}:
                relative = f"{folder}/{name}"
                members["evidence/tools/" + relative] = read_relative(tools, relative)

    members["README.md"] = README.encode("utf-8")
    members["SHA256SUMS.txt"] = "".join(f"{digest(data)}  {name}\n" for name, data in sorted(members.items())).encode("utf-8")
    write_verified_source_zip(output, STEM, members, dict.fromkeys(members, 0o100644), sorted(members))
    return {"files": len(members), "filename": output.name, "sha256": digest(output.read_bytes()),
            "sdkVersion": expected["sdkVersion"]}


def json_bytes(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Completed isolated adoption run and package archives")
    parser.add_argument("output", type=Path, help="New ZIP to write")
    parser.add_argument("--host-seek-evidence", type=Path, help="Verified matrix with both recorded VST3 host-seek checks")
    parser.add_argument("--stereo-sidechain-evidence", type=Path, help="Verified matrix with the stereo CLAP processor pair")
    parser.add_argument("--package-c-evidence", type=Path, help="Staged Windows x64 package C binaries, fixtures and notices")
    parser.add_argument("--native-launch-evidence", type=Path, help="Staged launch assessment inputs and retained renders")
    parser.add_argument("--independent-receiver-evidence", type=Path,
                        help="Staged independent two-region native project, media and renders")
    parser.add_argument("--instrument-pressure-evidence", type=Path, help="Verified instrument expression device matrix")
    parser.add_argument("--vst3-native-id-evidence", type=Path, help="Verified same-instance VST3 device matrix")
    parser.add_argument("--dawproject-note-evidence", type=Path,
                        help="Verified DAWproject CLAP comparison and expected VST3 refusal")
    parser.add_argument("--project-sync-native-pair", nargs=2, type=Path, metavar=("REFERENCE", "PEER"),
                        help="Two retained native Project Sync grant-replacement captures")
    parser.add_argument("--native-edit-safety", nargs=2, type=Path, metavar=("INTERLEAVED", "GUARDED"),
                        help="Retained native interleaving controls and independent host-owned revision guard")
    parser.add_argument("--dsp-wait-chain-evidence", type=Path,
                        help="Staged, path-free Windows C ABI wait-chain capture and injected-wait control")
    parser.add_argument("--wasapi-marker-evidence", nargs=3, type=Path, metavar=("BINARIES", "BASELINE", "CONTROL"),
                        help="Windows WASAPI probe and DLL directory, baseline capture and stall control")
    parser.add_argument("--wasapi-mismatch-evidence", type=Path,
                        help="Optional retained PCM mismatch for the same marker fixture with rate conversion")
    args = parser.parse_args()
    try:
        print(json.dumps(package(args.source, args.output, host_seek=args.host_seek_evidence,
                                 stereo_pair=args.stereo_sidechain_evidence, package_c=args.package_c_evidence,
                                 native_launch=args.native_launch_evidence,
                                 independent_receiver=args.independent_receiver_evidence,
                                 instrument_pressure=args.instrument_pressure_evidence,
                                 vst3_native_ids=args.vst3_native_id_evidence,
                                 dawproject_notes=args.dawproject_note_evidence,
                                 project_sync_pair=args.project_sync_native_pair,
                                 native_edit_safety=args.native_edit_safety,
                                 wait_chain=args.dsp_wait_chain_evidence, wasapi_marker=args.wasapi_marker_evidence,
                                 wasapi_mismatch=args.wasapi_mismatch_evidence),
                         indent=2))
    except (KeyError, OSError, ValueError) as error:
        parser.exit(1, f"Could not package adoption evidence: {error}\n")


if __name__ == "__main__":
    main()
