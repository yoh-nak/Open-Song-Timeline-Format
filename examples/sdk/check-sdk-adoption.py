# SPDX-License-Identifier: MIT
"""Run reference adoption checks with a machine-readable record of measured scope."""

import argparse
from dataclasses import dataclass
from hashlib import file_digest, sha256
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASELINE = ROOT / "reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp"
NATIVE = ROOT / "sdk/portable-dsp/examples/c-api"
TOOLS = HERE / "tools-editing"
TOOL_CASES = ("--stdio-tool", "python", "--require-preview", "--require-preview-apply", "--require-preview-stale",
              "--require-undo-conflict", "--require-capability-refusal")
DISCOVERY_CASES = ("--require-discovery", "--require-discovery-refusals", "--require-initialize-trace")
REQUIRED_PRESET_RENDER = "retained-render-linear-required-preset"
OPTIONAL_AUDIO_RENDER = "retained-render-optional-audio"
RETAINED_RENDER_CASES = {
    "retained-render": ("portable-replay", 0),
    "retained-render-delay": ("portable-delay-replay", 0),
    "retained-render-tempo": ("portable-tempo-replay", 0),
    "retained-render-offset": ("portable-offset-replay", 240),
    "retained-render-filter-delay": ("portable-filter-delay-replay", 240),
    "retained-render-automated": ("portable-automated-replay", 240),
    "retained-render-linear": ("portable-linear-replay", 240),
    REQUIRED_PRESET_RENDER: ("portable-linear-required-preset", 240),
    OPTIONAL_AUDIO_RENDER: ("portable-optional-audio", 240),
}


def preset_render_arguments(output, handoff, name, *, withdrawn=False):
    if name != REQUIRED_PRESET_RENDER:
        return ()
    return ("--supplied-preset", handoff / "external-preset.bin",
            "--missing-preset-report", output / f"{name}-3.stdout",
            "--wrong-preset-report", output / f"{name}-4.stdout",
            *(("--withdrawn-preset-report", output / f"{name}-5.stdout") if withdrawn else ()))


def optional_audio_files(handoff):
    return {"optional-audio": handoff / "external-audio.wav", "optional-preset": handoff / "external-preset.bin"}


def optional_audio_verification(output, handoff):
    return (*[value for key, path in optional_audio_files(handoff).items()
              for value in ("--supplied-asset", f"{key}={path}")],
            "--wrong-asset", f"optional-audio={handoff / 'external-preset.bin'}",
            "--asset-refusal", output / f"{OPTIONAL_AUDIO_RENDER}-3.stdout")
PORTABLE_RESULTS = {
    "offline-graphs": ("offline-graphs-1.stdout", ("offer", "offerRefusals", "offlineDsp")),
    "midi-entry": ("midi-entry/report.json", ("cases",)),
    "mpe-routing": ("mpe/report.json", ("cases",)),
    "midi2-note-rotation": ("midi2-note-rotation/report.json", ("cases",)),
    "ostfp-handoff": ("ostfp-handoff/report.json", ("baselineSha256", "subjects", "preview",
                                                   "suppliedPreset", "wrongPreset", "refusals")),
    "native-processors": ("native-processors-1.stdout", ("abiVersion", "capabilities", "cases", "sidechainCases")),
    "native-transport": ("transport-seek/report.json", ("abiVersion", "rates")),
}
VST3_SCORE_TUNING_PAIR_EVIDENCE = "vst3-score-tuning-pair-evidence"
CLAP_SCORE_TUNING_EVIDENCE = "clap-score-tuning-evidence"
CLAP_SCORE_TUNING_CHECKER = "check-clap-score-tuning.py"
CLAP_CHANNEL_BEND_EVIDENCE = "clap-channel-bend-evidence"
CLAP_CHANNEL_BEND_CHECKER = "tools-editing/check_clap_channel_bend.py"
CLAP_BEND_CONTRAST_EVIDENCE = "clap-bend-delivery-contrast-evidence"
CLAP_BEND_CONTRAST_CHECKER = "check-clap-bend-delivery-contrast.py"
VST3_EVIDENCE = {
    "vst3-address-fallback-evidence": ("tools-editing/check_vst3_address_fallback.py", "vst3-address-input", ()),
    "vst3-native-id-evidence": ("tools-editing/check_vst3_native_identity.py", "vst3-native-id-input", ()),
    "vst3-tuning-evidence": ("tools-editing/check_vst3_native_identity.py", "vst3-tuning-input", ("--tuning",)),
    "vst3-tuning-pair-evidence": ("tools-editing/check_vst3_native_identity.py", "vst3-tuning-pair-input", ("--tuning-pair",)),
    VST3_SCORE_TUNING_PAIR_EVIDENCE: ("replay-vst3-score-tuning.py", "vst3-score-tuning-pair-input", ("--pair",)),
}
CLAP_GRAPH_EVIDENCE = ("timeline", "seek", "loop", "bypass")
CLAP_GRAPH_PAIRS = {
    "clap-graph-host-pair": "--host-peer",
    "clap-graph-rate-pair": "--rate-peer",
}
ADDRESSED_ROUTE_EVIDENCE = "addressed-note-route-evidence"
DUAL_MPE_ISOLATION_EVIDENCE = "dual-mpe-isolation-evidence"
UMP_CONTRAST_EVIDENCE = "clap-ump-contrast-evidence"
MIDI1_CALLBACK_CONTROL = "midi1-callback-control-evidence"
UMP_CALLBACK_REOPEN_EVIDENCE = "ump-callback-reopen-evidence"
UMP_FILE_REOPEN_EVIDENCE = "ump-file-reopen-evidence"
PRESET_MAP_EVIDENCE = "instrument-preset-map-evidence"
PRESET_FALLBACK_EVIDENCE = "instrument-preset-map-fallback"
PRESET_LIVE_EVIDENCE = "instrument-preset-map-live"
NOTATION_REPEAT_EVIDENCE = "notation-repeat-evidence"
NOTATION_REPEAT_CHECKER = "musicxml-playback/check_notation_daw_playback.py"
FROZEN_TRACK_EVIDENCE = "frozen-track-receive-evidence"
FROZEN_TRACK_CHECKER = "check-frozen-track-replay.py"
FROZEN_RESTORE_EVIDENCE = "frozen-restore-routes-evidence"
FROZEN_RESTORE_CHECKER = "check-frozen-restore-routes.py"
RETAINED_EFFECT_EVIDENCE = "retained-effect-reopen-evidence"
RETAINED_EFFECT_CHECKER = "check-retained-effect-reopen.py"
RETAINED_EFFECT_RENDER = "retained-render-filter-delay"
AUTOMATED_EFFECT_EVIDENCE = "automated-retained-effect-reopen-evidence"
AUTOMATED_EFFECT_RENDER = "retained-render-automated"
LINEAR_EFFECT_EVIDENCE = "linear-retained-effect-reopen-evidence"
LINEAR_EFFECT_RENDER = "retained-render-linear"
SAVED_GAIN_SERIES = "native-saved-gain-series"
SAVED_GAIN_SERIES_CHECKER = "check-saved-gain-series.py"
SAVED_GAIN_CALLBACKS = "saved-gain-callback-evidence"
SAVED_GAIN_CALLBACKS_CHECKER = "replay-saved-gain-captures.py"
SAVED_GAIN_RATE_CONTROLS = "saved-gain-rate-control-evidence"
SAVED_GAIN_RATE_CONTROLS_CHECKER = "replay-saved-gain-rate-controls.py"
SIDECHAIN_DAW_EVIDENCE = "sidechain-daw-callback-evidence"
SUSTAINED_SIDECHAIN_DAW_EVIDENCE = "sidechain-sustained-daw-evidence"
SIDECHAIN_DAW_CHECKER = "replay-sidechain-daw-captures.py"
SIDECHAIN_FORMAT_EVIDENCE = "sidechain-format-evidence"
SIDECHAIN_FORMAT_CHECKER = "replay-sidechain-format-evidence.py"
COMBINED_SIDECHAIN_EVIDENCE = "combined-sidechain-evidence"
COMBINED_SIDECHAIN_DAW = "combined-sidechain-daw-evidence"
DIRECT_SIDECHAIN_AUDITIONS = "direct-sidechain-audition-evidence"
RETAINED_NATIVE_RECALL = "retained-native-recall-evidence"
RETAINED_NATIVE_RECALL_CHECKER = "check-retained-native-recall.py"
NATIVE_AUTOMATION_RECALL = "native-automation-recall-evidence"
NATIVE_AUTOMATION_RECALL_CHECKER = "check-retained-native-automation-recall.py"
NATIVE_LINEAR_PLAYBACK = "native-linear-playback-evidence"
NATIVE_LINEAR_PLAYBACK_CHECKER = "check-native-linear-playback-evidence.py"
INSTRUMENT_RECALL_EVIDENCE = "instrument-native-recall-evidence"
INSTRUMENT_RECALL_CHECKER = "check-instrument-recall-capture.py"
DIRECT_SIDECHAIN_CHECKER = "replay-direct-sidechain-auditions.py"
NATIVE_AU_TWO_RATE = "native-au-two-rate-evidence"
DAWPROJECT_REOPEN_EVIDENCE = "dawproject-reopen-evidence"
DAWPROJECT_REOPEN_CHECKER = "check-dawproject-reopen.py"
RETAINED_DAWPROJECT_EVIDENCE = "retained-dawproject-evidence"
RETAINED_DAWPROJECT_CHECKER = "check-retained-dawproject-evidence.py"
TWO_REGION_NATIVE_EVIDENCE = "two-region-native-evidence"
TWO_REGION_NATIVE_CHECKER = "check-two-region-native.py"
SIDECHAIN_DAWPROJECT_EVIDENCE = "sidechain-dawproject-receiver-evidence"
SIDECHAIN_DAWPROJECT_CHECKER = "replay-sidechain-dawproject-receiver.py"
NATIVE_SIDECHAIN_HOST_EVIDENCE = "native-sidechain-host-import-evidence"
NATIVE_SIDECHAIN_HOST_CHECKER = "replay-native-sidechain-host.py"
NATIVE_SIDECHAIN_LIVE_EVIDENCE = "native-sidechain-live-import-evidence"
NATIVE_SIDECHAIN_LIVE_CHECKER = "replay-native-sidechain-live-import.py"
NATIVE_SIDECHAIN_BLOCK_EVIDENCE = "native-sidechain-live-block-evidence"
NATIVE_SIDECHAIN_BLOCK_CHECKER = "compare-native-sidechain-live-blocks.py"
VST3_HOST_EXPORT_PAIR = "vst3-sidechain-host-export-pair"
VST3_HOST_EXPORT_CHECKER = "replay-vst3-sidechain-host-pair.py"
VST3_PLAYBACK = "vst3-sidechain-software-playback"
VST3_PLAYBACK_CHECKER = "replay-vst3-sidechain-playback.py"
VST3_MARKED_WASAPI = "vst3-sidechain-marked-wasapi"
VST3_MARKED_WASAPI_CHECKER = "replay-vst3-sidechain-marked-wasapi.py"
VST3_MARKED_WASAPI_HOSTS = "vst3-sidechain-marked-wasapi-hosts"
CLAP_MARKED_WASAPI_HOSTS = "clap-sidechain-marked-wasapi-hosts"
CLAP_MARKED_WASAPI_CHECKER = "replay-clap-sidechain-marked-wasapi.py"
CLAP_DEVICE_CALLBACK_HOSTS = "clap-sidechain-device-callback-hosts"
CLAP_STEREO_PROCESSOR_PAIR = "clap-stereo-processor-host-pair"
CLAP_STEREO_PROCESSOR_CHECKER = "replay-clap-stereo-host-pair.py"
INSTRUMENT_DEVICE_PRESSURE = "instrument-pressure-device-playback"
INSTRUMENT_DEVICE_PRESSURE_CHECKER = "replay-instrument-pressure-device-playback.py"
VST3_DEVICE_IDS = "vst3-native-id-device-playback"
VST3_DEVICE_IDS_CHECKER = "check-vst3-native-id-device.py"
VST3_DEVICE_RESTART = "vst3-native-id-device-restart"
VST3_DEVICE_RESTART_CHECKER = "check-vst3-native-id-restart.py"
VST3_CALLBACK_RESTART = "vst3-native-id-callback-restart"
VST3_PREPARED_SEEK = "vst3-native-id-prepared-seek"
VST3_PREPARED_SEEK_CHECKER = "check-vst3-prepared-seek.py"
VST3_LIVE_HANDOFF = "vst3-native-id-live-handoff"
VST3_LIVE_HANDOFF_CHECKER = "check-vst3-live-handoff-device.py"
VST3_HOST_SEEK = "vst3-native-id-host-seek"
VST3_HOST_SEEK_CHECKER = "check-vst3-host-seek-device.py"
VST3_HOST_SEEK_MASTER = "vst3-native-id-host-seek-master"
VST3_HOST_SEEK_MASTER_CHECKER = "check-vst3-host-seek-master.py"
SIDECHAIN_PROCESS_EVIDENCE = "windows-sidechain-process-evidence"
SIDECHAIN_PROCESS_CHECKER = "check-sidechain-process-evidence.py"
ADDRESSED_CAPTURE_CHECKERS = {
    ADDRESSED_ROUTE_EVIDENCE: ("check-addressed-note-mpe-route.py", "--evidence"),
    DUAL_MPE_ISOLATION_EVIDENCE: ("check-addressed-note-mpe-route.py", "--isolation-evidence"),
    UMP_CONTRAST_EVIDENCE: ("check-addressed-note-ump-capture.py", "--contrast"),
    MIDI1_CALLBACK_CONTROL: ("check-addressed-note-ump-capture.py", "--midi1-control"),
    UMP_CALLBACK_REOPEN_EVIDENCE: ("check-addressed-note-ump-capture.py", "--reopen-evidence"),
    UMP_FILE_REOPEN_EVIDENCE: ("check-addressed-ump-file-reopen.py", "--evidence"),
    PRESET_MAP_EVIDENCE: ("check-instrument-preset-map-evidence.py", "--evidence"),
}
NATIVE_SAVE_EVIDENCE = "tools-native-save-export-evidence"
NATIVE_SAVE_PEER = "tools-native-save-export-peer-evidence"
NATIVE_SAVE_COMPARISON = "tools-native-save-export-peer-comparison"
EMBEDDED_HISTORY_EVIDENCE = "tools-embedded-archive-history-evidence"
EMBEDDED_HISTORY_PEER = "tools-embedded-archive-history-peer-evidence"
EMBEDDED_HISTORY_COMPARISON = "tools-embedded-archive-history-peer-comparison"
PROJECT_SYNC_EVIDENCE = "tools-project-sync-evidence"
PROJECT_SYNC_CHECKER = "replay_project_sync_capture.py"
TWO_EDITORS_EVIDENCE = "tools-native-two-editors-evidence"
TWO_EDITORS_CHECKER = "replay_native_two_editors.py"
GUARDED_APPLY_EVIDENCE = "tools-guarded-archive-apply-evidence"
GUARDED_APPLY_CHECKER = "replay_guarded_archive_apply.py"
NATIVE_KEY_BRIDGE_EVIDENCE = "tools-native-key-bridge-evidence"
NATIVE_KEY_BRIDGE_CHECKER = "compare_bounded_native_keys.py"
HANDOFF_REPORT_FIELDS = (
    "requiredPresetPreflight", "requiredPresetPreview", "missingMemberPreflight",
    "requiredAssetsPreflight", "externalAudioPlacement", "externalEffectPlayback",
)
RELEASED_HANDOFF_FIELDS = ("requiredPresetReader",)


def identity(path):
    with path.open("rb") as source:
        return {"name": path.name, "sha256": file_digest(source, "sha256").hexdigest(),
                "byteLength": os.fstat(source.fileno()).st_size}


def check_distribution(directory, npm, python_site, source_commit):
    report_path = directory / "verification.json"
    report_bytes = report_path.read_bytes()
    report = json.loads(report_bytes)
    checkout = report["sourceCheckout"]
    if any(checkout[phase]["commit"] != source_commit for phase in ("started", "finished")):
        raise ValueError("Distribution report and adoption run have different source commits.")
    archives = []
    for extension in (".tgz", ".whl"):
        paths = list(directory.glob("*" + extension))
        if len(paths) != 1:
            raise ValueError(f"Expected exactly one {extension} in the SDK distribution.")
        archives.append(paths[0])
    inspector = ROOT / "tools/inspect_sdk_package_metadata.py"
    installed = json.loads(subprocess.check_output(
        [sys.executable, "-I", str(inspector), "--verify-installed",
         *map(str, [*archives, npm, python_site])], timeout=60,
    ))
    if installed != {key: report[key] for key in ("npmArchive", "pythonWheel")}:
        raise ValueError("Installed SDK archive identities differ from the distribution report.")
    return {"distributionReport": {"name": report_path.name, "byteLength": len(report_bytes),
                                   "sha256": sha256(report_bytes).hexdigest()}, **installed}


def check_edition_source(archive, receipt, source_commit):
    subprocess.run([sys.executable, "-B", str(ROOT / "tools/verify_edition_source.py"),
                    str(archive), str(receipt), source_commit, "--require-adoption", "--extracted", str(ROOT)],
                   timeout=90, check=True, stdout=subprocess.DEVNULL)
    return {"archive": identity(archive), "receipt": identity(receipt)}


def artifacts(output):
    paths = sorted(output.rglob("*"), key=lambda path: path.relative_to(output).as_posix())
    if any(path.is_symlink() for path in paths):
        raise ValueError("Evidence must be stored as ordinary files.")
    return [dict(path=path.relative_to(output).as_posix(), **identity(path))
            for path in paths if path.is_file() and path != output / "matrix.json"]


def load_verified_matrix(output):
    inventory = artifacts(output)
    matrix = json.loads((output / "matrix.json").read_bytes())
    if not isinstance(matrix, dict) or matrix.get("version") != 1:
        raise ValueError("Unsupported matrix version.")
    saved = sorted(matrix["artifacts"], key=lambda entry: entry["path"])
    if not inventory or saved != inventory:
        raise ValueError("Evidence inventory differs from the saved matrix.")
    return matrix


def replay_handoff(output, matrix, npm):
    checks = matrix.get("checks", {})
    handoff = output / "ostfp-handoff"
    variants = [name for name in RETAINED_RENDER_CASES if checks.get(name, {}).get("status") == "pass"]
    preview = checks.get("retained-preview", {}).get("status") == "pass"
    check = checks.get("ostfp-handoff", {})
    if check.get("status") != "pass":
        if preview or variants:
            raise ValueError("Retained-audio replay requires a passing OSTFP handoff.")
        return []
    if variants and not preview:
        raise ValueError("Retained-render replay requires a passing retained preview.")
    report = json.loads((handoff / "report.json").read_bytes())
    if report != json.loads((output / "ostfp-handoff-1.stdout").read_bytes()):
        raise ValueError("The OSTFP report differs from the captured Python result.")
    recorded_version = matrix.get("sdk", {}).get("comparedVersion")
    if recorded_version is not None and report.get("sdkVersion") != recorded_version:
        raise ValueError("The OSTFP report SDK version differs from the recorded version.")
    required_fields = RELEASED_HANDOFF_FIELDS if check.get("readerContract") == "sdk-1.0" else HANDOFF_REPORT_FIELDS
    if ((check.get("requiredReportFields") is not None or check.get("readerContract") == "sdk-1.0")
            and (check.get("requiredReportFields") != list(required_fields)
                 or not all(report.get(field) for field in required_fields))):
        raise ValueError("The OSTFP report is missing required replay cases.")
    node = shutil.which("node")
    if not node:
        raise ValueError("OSTFP evidence replay requires Node.js on PATH.")
    env = os.environ.copy()
    if npm is not None:
        package = npm.resolve(strict=True)
        if not (package / "dist/index.js").is_file():
            raise ValueError("--npm must contain the built SDK entry point.")
        env["OSTF_TEST_INSTALLED_NPM"] = str(package)
    invocations = [("ostfp-handoff", ())]
    if preview:
        invocations.append(("retained-preview", (output / "retained.wav", "--preview-report",
                            output / "retained-preview-1.stdout", "--supplied-preset", handoff / "external-preset.bin")))
    for name in variants:
        fixture, _ = RETAINED_RENDER_CASES[name]
        assets = (optional_audio_verification(output, handoff) if name == OPTIONAL_AUDIO_RENDER
                  and checks[name].get("externalAssetRefusal") is True else ())
        invocations.append((name, (output / f"{name}.wav", output / f"{name}-1.stdout", handoff / f"{fixture}.ostfp",
                                   "--coverage-refusal", output / f"{name}-2.stdout", "--refused-wave",
                                   output / f"{name}-refused.wav", *preset_render_arguments(
                                       output, handoff, name, withdrawn=checks[name].get("postRecoveryRefusal") is True),
                                   *assets)))
    recorded_peer = check.get("requiredPreviewPeer")
    peer_name = "required-preset-peer.wav"
    if recorded_peer is not None:
        if (recorded_peer != identity(output / peer_name)
                or recorded_peer["sha256"] != report["requiredPresetPreview"]["wavSha256"]):
            raise ValueError("The independent required-preset preview differs from the recorded WAV.")
    with TemporaryDirectory(prefix="ostf-preview-replay-") as temporary:
        peer = Path(temporary) / peer_name
        for name, arguments in invocations:
            if name == "ostfp-handoff" and recorded_peer is not None:
                arguments += ("--export-required-preview", peer)
            # Replay the repository checker with fixed arguments. Captured command text is never executed.
            result = subprocess.run([node, str(HERE / "check-ostfp-handoff.mjs"), str(handoff), *map(str, arguments)],
                                    cwd=ROOT, env=env, capture_output=True, timeout=90, check=False)
            if result.returncode:
                detail = result.stderr.decode(errors="replace").strip()
                raise ValueError(f"{name} differs from replay of the retained inputs. {detail[:1200]}")
        if recorded_peer is not None and recorded_peer != identity(peer):
            raise ValueError("The independently reproduced required-preset WAV differs.")
    return [name for name, _ in invocations]


def project_sync_inputs(directory):
    return directory / "report.json", directory / "exports", directory / "host-transactions.json"


def replay_tools(output, matrix, python_site, npm):
    checks = matrix.get("checks", {})
    names = [name for name in ("tools-editing", "tools-companion", "tools-split-audio", "tools-discovery", "tools-archive-edit")
             if checks.get(name, {}).get("status") == "pass"]
    for name in (NATIVE_SAVE_EVIDENCE, NATIVE_SAVE_PEER, EMBEDDED_HISTORY_EVIDENCE, EMBEDDED_HISTORY_PEER):
        passed = checks.get(name, {}).get("status") == "pass"
        if (output / name).is_dir() != passed:
            label = "embedded archive history" if name in (EMBEDDED_HISTORY_EVIDENCE, EMBEDDED_HISTORY_PEER) else "native save evidence"
            raise ValueError(f"Retained {label} disagrees with the matrix result.")
        if passed:
            names.append(name)
    if checks.get(NATIVE_SAVE_COMPARISON, {}).get("status") == "pass":
        if NATIVE_SAVE_EVIDENCE not in names or NATIVE_SAVE_PEER not in names:
            raise ValueError("Native save comparison requires two passing retained captures.")
        names.append(NATIVE_SAVE_COMPARISON)
    if checks.get(EMBEDDED_HISTORY_COMPARISON, {}).get("status") == "pass":
        if EMBEDDED_HISTORY_EVIDENCE not in names or EMBEDDED_HISTORY_PEER not in names:
            raise ValueError("Embedded archive history comparison requires two passing retained captures.")
        names.append(EMBEDDED_HISTORY_COMPARISON)
    for name, label in ((PROJECT_SYNC_EVIDENCE, "Project Sync capture"), (TWO_EDITORS_EVIDENCE, "two-editor capture"),
                        (GUARDED_APPLY_EVIDENCE, "guarded Apply capture"),
                        (NATIVE_KEY_BRIDGE_EVIDENCE, "native key bridge capture")):
        passed = checks.get(name, {}).get("status") == "pass"
        if (output / name).exists() != passed:
            raise ValueError(f"Retained {label} disagrees with the matrix result.")
        if passed:
            names.append(name)
    if not names:
        return []
    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)
    env["PYTHONIOENCODING"] = "utf-8"
    if python_site is not None:
        site = python_site.resolve(strict=True)
        if not (site / "ostf_sdk/__init__.py").is_file():
            raise ValueError("--python-site must contain the installed ostf_sdk package.")
        env.update(PYTHONPATH=str(site), OSTF_TEST_INSTALLED_PYTHON=str(site))
    if npm is not None:
        package = npm.resolve(strict=True)
        if not (package / "dist/index.js").is_file():
            raise ValueError("--npm must contain the built SDK entry point.")
        env["OSTF_TEST_INSTALLED_NPM"] = str(package)
    commit = matrix.get("sourceCommit")
    bound = ("--source-commit", commit) if commit else ()
    adapter = TOOLS / "host-framed-adapter.py"
    scripts = {
        "tools-editing": ("check.py", ("--verify-evidence", output / "tools.json", "--artifacts", output / "tools")),
        "tools-companion": ("check_companion_edits.py", ("--verify", output / "tools-companion", "--summary", *bound,
                                                          "--capture-platform", matrix["environment"]["os"])),
        "tools-split-audio": ("check_split_package_audio.py", (output / "tools-split-audio", "--verify", "--javascript")),
        "tools-archive-edit": ("check_archive_edit_acceptance.py", (output / "tools-archive-edit", "--verify")),
        NATIVE_SAVE_EVIDENCE: ("replay_native_save_export.py", (output / NATIVE_SAVE_EVIDENCE,)),
        NATIVE_SAVE_PEER: ("replay_native_save_export.py", (output / NATIVE_SAVE_PEER,)),
        EMBEDDED_HISTORY_EVIDENCE: ("replay_embedded_archive_history.py", (output / EMBEDDED_HISTORY_EVIDENCE,)),
        EMBEDDED_HISTORY_PEER: ("replay_embedded_archive_history.py", (output / EMBEDDED_HISTORY_PEER,)),
        EMBEDDED_HISTORY_COMPARISON: ("replay_embedded_archive_history.py", (
            output / EMBEDDED_HISTORY_EVIDENCE, "--peer", output / EMBEDDED_HISTORY_PEER)),
        PROJECT_SYNC_EVIDENCE: (PROJECT_SYNC_CHECKER, project_sync_inputs(output / PROJECT_SYNC_EVIDENCE)),
        TWO_EDITORS_EVIDENCE: (TWO_EDITORS_CHECKER, (output / TWO_EDITORS_EVIDENCE,)),
        GUARDED_APPLY_EVIDENCE: (GUARDED_APPLY_CHECKER, (
            output / GUARDED_APPLY_EVIDENCE, "--manifest-sha256",
            checks.get(GUARDED_APPLY_EVIDENCE, {}).get("manifestSha256", ""),
        )),
        NATIVE_KEY_BRIDGE_EVIDENCE: (NATIVE_KEY_BRIDGE_CHECKER, (
            output / NATIVE_KEY_BRIDGE_EVIDENCE / "transit", output / NATIVE_KEY_BRIDGE_EVIDENCE / "reaper",
            "--require-bridge",
        )),
        NATIVE_SAVE_COMPARISON: ("replay_native_save_export.py", (output / NATIVE_SAVE_EVIDENCE, "--peer",
                                                               output / NATIVE_SAVE_PEER)),
        "tools-discovery": ("check_draft_startup_adapter.py", (
            "--require-capture-platform", matrix["environment"]["os"], "--adapter-script", adapter,
            "--verify-reference-packages", "--verify-evidence", output / "tools-startup.json",
            "--artifacts", output / "tools-startup")),
    }
    for name in names:
        script, arguments = scripts[name]
        if checks[name].get("replayRevision") == 1:
            arguments += {"tools-editing": TOOL_CASES, "tools-discovery": DISCOVERY_CASES}.get(name, ())
        if name != "tools-companion" and checks[name].get("sourceBound"):
            if not bound:
                raise ValueError(f"{name} requires a recorded source commit.")
            arguments += bound
        # Run only the built-in evidence verifiers with fixed arguments.
        result = subprocess.run([sys.executable, "-B", str(TOOLS / script), *map(str, arguments)],
                                cwd=ROOT, env=env, capture_output=True, timeout=120, check=False)
        if result.returncode:
            lines = result.stderr.decode(errors="replace").strip().splitlines()
            detail = lines[-1] if lines else f"Verifier exited with status {result.returncode}."
            raise ValueError(f"{name} differs from replay of the retained inputs. {detail[:1200]}")
        if name == "tools-companion":
            saved = json.loads((output / "tools-companion-2.stdout").read_bytes())
            replayed = json.loads(result.stdout)
            # Replaying on another platform does not alter the original capture.
            saved.pop("replayPlatform")
            replayed.pop("replayPlatform")
            identical = replayed == saved
        elif name in (NATIVE_SAVE_COMPARISON, EMBEDDED_HISTORY_COMPARISON):
            identical = json.loads(result.stdout) == json.loads((output / f"{name}-1.stdout").read_bytes())
        elif name == NATIVE_KEY_BRIDGE_EVIDENCE:
            replayed = json.loads(result.stdout)
            identical = (replayed == json.loads((output / f"{name}-2.stdout").read_bytes())
                         and replayed["sdkVersion"] == matrix["sdk"]["comparedVersion"])
        else:
            identical = result.stdout.split() == (output / f"{name}-2.stdout").read_bytes().split()
        if not identical:
            raise ValueError(f"{name} replay summary differs from the recorded verification.")
    return names


def replay_clap_graph(output, matrix, python_site):
    checks = matrix.get("checks", {})
    inputs = {f"clap-graph-{case}": (case, output / f"clap-graph-{case}") for case in CLAP_GRAPH_EVIDENCE}
    for name, option in CLAP_GRAPH_PAIRS.items():
        directory = output / name
        inputs[name] = ("timeline", directory / "first", option, directory / "second")
    names = [name for name in inputs if checks.get(name, {}).get("status") == "pass"]
    retained = [name for name in inputs if (output / name).is_dir()]
    if names != retained:
        raise ValueError("Retained CLAP capture folders disagree with the passing matrix cases.")
    if not names:
        return []
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    if python_site is not None:
        env["PYTHONPATH"] = str(python_site.resolve(strict=True))
    for name in names:
        replay = subprocess.run(
            [sys.executable, "-B", str(HERE / "replay-basic-graph-callback.py"), *map(str, inputs[name])],
            cwd=ROOT, env=env, capture_output=True, timeout=30, check=False,
        )
        if replay.returncode or json.loads(replay.stdout) != json.loads((output / f"{name}-1.stdout").read_bytes()):
            details = replay.stderr.decode(errors="replace").strip()
            raise ValueError(f"{name} differs from replay of the retained inputs. {details[:1200]}")
    return names


def replay_addressed_routes(output, matrix, python_site):
    checks = matrix.get("checks", {})
    env = os.environ.copy()
    if python_site is not None:
        env["PYTHONPATH"] = str(python_site.resolve(strict=True))
    replayed = []
    for name, (checker, option) in ADDRESSED_CAPTURE_CHECKERS.items():
        directory = output / name
        passed = checks.get(name, {}).get("status") == "pass"
        if directory.is_dir() != passed:
            raise ValueError(f"Retained {name} disagrees with the matrix result.")
        if not passed:
            continue
        saved = json.loads((output / f"{name}-1.stdout").read_bytes())
        packet_losses = ("--packet-losses",) if (
            name == UMP_FILE_REOPEN_EVIDENCE and any("packetDiagnostics" in saved[phase] for phase in ("before", "reopened"))
        ) else ()
        replay = subprocess.run(
            [sys.executable, "-B", str(HERE / checker), option, str(directory), *packet_losses],
            cwd=ROOT, env=env, capture_output=True, timeout=30, check=False,
        )
        if replay.returncode:
            detail = replay.stderr.decode(errors="replace").strip()
            raise ValueError(f"The result for {name} differs from replay of the retained inputs. {detail[:1200]}")
        if json.loads(replay.stdout) != saved:
            raise ValueError(f"The result for {name} differs from replay of the retained inputs.")
        replayed.append(name)
    return replayed


def replay_preset_fallback(output, matrix, npm):
    checks = matrix.get("checks", {})
    handoff = output / PRESET_FALLBACK_EVIDENCE
    passed = checks.get(PRESET_FALLBACK_EVIDENCE, {}).get("status") == "pass"
    if handoff.is_dir() != passed:
        raise ValueError("Retained preset fallback disagrees with the matrix result.")
    if not passed:
        return []
    if checks.get(PRESET_MAP_EVIDENCE, {}).get("status") != "pass":
        raise ValueError("Preset fallback replay requires verified preset-map evidence.")
    saved = json.loads((output / f"{PRESET_FALLBACK_EVIDENCE}-1.stdout").read_bytes())
    discovery = handoff / "discovery"
    if discovery.is_dir() != ("discovery" in saved):
        raise ValueError("Retained renderer discovery disagrees with the saved fallback result.")
    discovery_args = ("--discovery", str(discovery)) if discovery.is_dir() else ()
    env = os.environ.copy()
    if npm is not None:
        env["OSTF_TEST_INSTALLED_NPM"] = str(npm.resolve(strict=True))
    replay = subprocess.run(
        ["node", str(HERE / "check-instrument-preset-map-fallback.mjs"),
         "--evidence", str(output / PRESET_MAP_EVIDENCE), "--handoff", str(handoff),
         "--receipt-sha256", saved["receiptSha256"], *discovery_args],
        cwd=ROOT, env=env, capture_output=True, timeout=30, check=False,
    )
    if replay.returncode:
        detail = replay.stderr.decode(errors="replace").strip()
        raise ValueError(f"Retained preset fallback failed verification. {detail[:1200]}")
    if json.loads(replay.stdout) != saved:
        raise ValueError("The preset fallback differs from replay of the retained inputs.")
    return [PRESET_FALLBACK_EVIDENCE]


def replay_preset_live(output, matrix, python_site):
    checks = matrix.get("checks", {})
    retained = output / PRESET_LIVE_EVIDENCE
    passed = checks.get(PRESET_LIVE_EVIDENCE, {}).get("status") == "pass"
    if retained.is_dir() != passed:
        raise ValueError("Retained live preset captures disagree with the matrix result.")
    if not passed:
        return []
    if checks.get(PRESET_FALLBACK_EVIDENCE, {}).get("status") != "pass":
        raise ValueError("Live preset replay requires verified fallback evidence.")
    fallback = json.loads((output / f"{PRESET_FALLBACK_EVIDENCE}-1.stdout").read_bytes())
    saved = json.loads((output / f"{PRESET_LIVE_EVIDENCE}-1.stdout").read_bytes())
    env = os.environ.copy()
    if python_site is not None:
        env["PYTHONPATH"] = str(python_site.resolve(strict=True))
    replay = subprocess.run(
        [sys.executable, "-B", str(HERE / "check-instrument-preset-map-live.py"),
         str(output / PRESET_MAP_EVIDENCE), str(output / PRESET_FALLBACK_EVIDENCE),
         "--receipt-sha256", fallback["receiptSha256"], "--suite", str(retained / "primary"), str(retained / "peer")],
        cwd=ROOT, env=env, capture_output=True, timeout=30, check=False,
    )
    if replay.returncode:
        detail = replay.stderr.decode(errors="replace").strip()
        raise ValueError(f"Retained live preset captures failed verification. {detail[:1200]}")
    if json.loads(replay.stdout) != saved:
        raise ValueError("The live preset result differs from replay of the retained captures.")
    return [PRESET_LIVE_EVIDENCE]


def replay_notation_repeat(output, matrix, python_site):
    retained = output / NOTATION_REPEAT_EVIDENCE
    passed = matrix.get("checks", {}).get(NOTATION_REPEAT_EVIDENCE, {}).get("status") == "pass"
    if retained.is_dir() != passed:
        raise ValueError("Retained notation repeat captures disagree with the matrix result.")
    if not passed:
        return []
    saved = json.loads((output / f"{NOTATION_REPEAT_EVIDENCE}-1.stdout").read_bytes())
    env = os.environ.copy()
    if python_site is not None:
        env["PYTHONPATH"] = str(python_site.resolve(strict=True))
    replay = subprocess.run([sys.executable, "-B", str(HERE / NOTATION_REPEAT_CHECKER), "--suite", str(retained)],
                            cwd=ROOT, env=env, capture_output=True, timeout=30, check=False)
    if replay.returncode:
        detail = replay.stderr.decode(errors="replace").strip()
        raise ValueError(f"Retained notation repeat capture failed verification. {detail[-1000:]}")
    if json.loads(replay.stdout) != saved:
        raise ValueError("The notation repeat result differs from replay of the retained captures.")
    return [NOTATION_REPEAT_EVIDENCE]


def retained_dawproject_review_args(review):
    if review is None:
        return ()
    if (not isinstance(review, dict) or set(review) != {"archiveSha256", "receiptSha256"}
            or any(not isinstance(pin, str) or re.fullmatch(r"[0-9a-f]{64}", pin) is None
                   for pin in review.values())):
        raise ValueError("Expected both reviewed DAWproject source SHA-256 values.")
    return ("--expected-archive-sha256", review["archiveSha256"], "--receipt-sha256", review["receiptSha256"])


def replay_dawproject_reopen(output, matrix, python_site, name=DAWPROJECT_REOPEN_EVIDENCE,
                             checker=DAWPROJECT_REOPEN_CHECKER):
    retained = output / name
    passed = matrix.get("checks", {}).get(name, {}).get("status") == "pass"
    if retained.is_dir() != passed:
        raise ValueError("Retained DAWproject reopen evidence disagrees with the matrix result.")
    if not passed:
        return []
    saved = json.loads((output / f"{name}-1.stdout").read_bytes())
    env = os.environ.copy()
    if python_site is not None:
        env["PYTHONPATH"] = str(python_site.resolve(strict=True))
    inputs = [str(retained)]
    if name == RETAINED_DAWPROJECT_EVIDENCE:
        if saved.get("scope") == "same-retained-dawproject-arrangement-two-hosts":
            inputs = [str(retained / "primary"), "--peer", str(retained / "peer")]
        inputs.extend(retained_dawproject_review_args(saved.get("reviewedSource")))
    replay = subprocess.run([sys.executable, "-B", str(HERE / checker), *inputs],
                            cwd=ROOT, env=env, capture_output=True, timeout=30, check=False)
    if replay.returncode:
        detail = replay.stderr.decode(errors="replace").strip()
        raise ValueError(f"Retained DAWproject reopen failed verification. {detail[-1000:]}")
    if json.loads(replay.stdout) != saved:
        raise ValueError("The DAWproject reopen result differs from replay of the retained captures.")
    return [name]


def replay_frozen_tracks(output, matrix, python_site, name=FROZEN_TRACK_EVIDENCE, checker=FROZEN_TRACK_CHECKER,
                         *, pin_flag="--review-sha256", pin_field="reviewSha256"):
    retained = output / name
    passed = matrix.get("checks", {}).get(name, {}).get("status") == "pass"
    if retained.is_dir() != passed:
        raise ValueError("Retained frozen-track evidence disagrees with the matrix result.")
    if not passed:
        return []
    saved = json.loads((output / f"{name}-1.stdout").read_bytes())
    env = os.environ.copy()
    if python_site is not None:
        env["PYTHONPATH"] = str(python_site.resolve(strict=True))
    replay = subprocess.run([sys.executable, "-B", str(HERE / checker), str(retained),
                             pin_flag, saved[pin_field]],
                            cwd=ROOT, env=env, capture_output=True, timeout=30, check=False)
    if replay.returncode or json.loads(replay.stdout) != saved:
        detail = replay.stderr.decode(errors="replace").strip()
        raise ValueError(f"The frozen-track result differs from replay of the retained inputs. {detail[-1000:]}")
    return [name]


def retained_effect_inputs(output, render_name):
    fixture, _ = RETAINED_RENDER_CASES[render_name]
    handoff = output / "ostfp-handoff"
    archive = handoff / f"{fixture}.ostfp"
    receipt = handoff / f"{fixture}-report.json"
    measured = json.loads((output / f"{render_name}-1.stdout").read_bytes())
    return archive, receipt, measured["receiptSha256"]


def replay_retained_effect(output, matrix, python_site, name=RETAINED_EFFECT_EVIDENCE,
                           render_name=RETAINED_EFFECT_RENDER):
    retained = output / name
    checks = matrix.get("checks", {})
    passed = checks.get(name, {}).get("status") == "pass"
    if retained.is_dir() != passed:
        raise ValueError("Retained effect reopen evidence disagrees with the matrix result.")
    if not passed:
        return []
    if checks.get(render_name, {}).get("status") != "pass":
        raise ValueError("Retained effect reopen requires a passing filter/delay render for its fixture.")
    archive, receipt, pin = retained_effect_inputs(output, render_name)
    saved = json.loads((output / f"{name}-1.stdout").read_bytes())
    env = os.environ.copy()
    if python_site is not None:
        env["PYTHONPATH"] = str(python_site.resolve(strict=True))
    replay = subprocess.run([sys.executable, "-B", str(HERE / RETAINED_EFFECT_CHECKER), str(archive), str(receipt),
                             str(retained / "reaper"), str(retained / "transit"), "--receipt-sha256", pin],
                            cwd=ROOT, env=env, capture_output=True, timeout=30, check=False)
    if replay.returncode:
        detail = replay.stderr.decode(errors="replace").strip()
        raise ValueError(f"The effect reopen result differs from replay of the retained inputs. {detail[-1000:]}")
    observed = json.loads(replay.stdout)
    for previous, current in zip(saved.get("receivers", ()), observed.get("receivers", ())):
        saved_selection = previous["selection"]
        current_selection = current["selection"]
        for field in ("externalAssetFindings", "retainedRenderSubjects"):
            if field not in saved_selection:
                current_selection.pop(field, None)
        saved_render = saved_selection.get("portableRender")
        current_render = current_selection.get("portableRender")
        if isinstance(saved_render, dict) and isinstance(current_render, dict) and "preflight" not in saved_render:
            current_render.pop("preflight", None)
    if observed != saved:
        raise ValueError("The effect reopen result differs from replay of the retained inputs.")
    return [name]


def replay_saved_gain_series(output, matrix, python_site):
    name = SAVED_GAIN_SERIES
    retained = output / name
    passed = matrix.get("checks", {}).get(name, {}).get("status") == "pass"
    if retained.is_dir() != passed:
        raise ValueError("Retained saved gain series disagrees with the matrix result.")
    if not passed:
        return []
    saved = json.loads((output / f"{name}-1.stdout").read_bytes())
    native = matrix["native"]
    if (saved["abiVersion"] != native["abiVersion"] or saved["sdkVersion"] != matrix["sdk"]["comparedVersion"]
            or saved["librarySha256"] != native["binaries"]["portableDsp"]["sha256"]):
        raise ValueError("Saved gain series does not bind to the recorded SDK, ABI and native binary.")
    env = os.environ.copy()
    if python_site is not None:
        env["PYTHONPATH"] = str(python_site.resolve(strict=True))
    replay = subprocess.run([sys.executable, "-B", str(HERE / SAVED_GAIN_SERIES_CHECKER), "--verify", str(retained)],
                            cwd=ROOT, env=env, capture_output=True, timeout=30, check=False)
    if replay.returncode or json.loads(replay.stdout) != saved:
        detail = replay.stderr.decode(errors="replace").strip()
        raise ValueError(f"The saved gain series differs from replay of the retained evidence. {detail[-1000:]}")
    return [name]


def replay_saved_gain_report(output, matrix, python_site, name, checker):
    retained = output / name
    checks = matrix.get("checks", {})
    passed = checks.get(name, {}).get("status") == "pass"
    if retained.is_dir() != passed:
        raise ValueError(f"Retained {name} files disagree with the matrix result.")
    if not passed:
        return None
    if checks.get(SAVED_GAIN_SERIES, {}).get("status") != "pass":
        raise ValueError(f"Check {name} requires the passing native series oracle.")
    saved = json.loads((output / f"{name}-1.stdout").read_bytes())
    native = matrix["native"]
    if (saved["sdkVersion"] != matrix["sdk"]["comparedVersion"] or saved["abiVersion"] != native["abiVersion"]
            or saved["oracleLibrarySha256"] != native["binaries"]["portableDsp"]["sha256"]):
        raise ValueError(f"Check {name} does not bind to the recorded SDK, ABI and oracle library.")
    env = os.environ.copy()
    if python_site is not None:
        env["PYTHONPATH"] = str(python_site.resolve(strict=True))
    replay = subprocess.run([sys.executable, "-B", str(HERE / checker),
                             str(output / SAVED_GAIN_SERIES), str(retained)],
                            cwd=ROOT, env=env, capture_output=True, timeout=30, check=False)
    if replay.returncode or json.loads(replay.stdout) != saved:
        detail = replay.stderr.decode(errors="replace").strip()
        raise ValueError(f"Check {name} differs from replay of the retained evidence. {detail[-1000:]}")
    return saved


def replay_saved_gain_callbacks(output, matrix, python_site, name=SAVED_GAIN_CALLBACKS,
                                checker=SAVED_GAIN_CALLBACKS_CHECKER):
    report = replay_saved_gain_report(output, matrix, python_site, name, checker)
    return [] if report is None else [name]


def replay_sidechain_daw(output, matrix, python_site, *, projection=False, sustained=False):
    name = COMBINED_SIDECHAIN_DAW if projection else (
        SUSTAINED_SIDECHAIN_DAW_EVIDENCE if sustained else SIDECHAIN_DAW_EVIDENCE
    )
    retained = output / name
    checks = matrix.get("checks", {})
    passed = checks.get(name, {}).get("status") == "pass"
    if retained.is_dir() != passed:
        raise ValueError("Retained DAW sidechain callbacks disagree with the matrix result.")
    if not passed:
        return []
    transcript = output / f"{name}-1.stdout"
    if projection:
        if checks.get(COMBINED_SIDECHAIN_EVIDENCE, {}).get("status") != "pass":
            raise ValueError("Projected DAW sidechain callbacks require passing combined OSTFP evidence.")
        format_report = output / f"{COMBINED_SIDECHAIN_EVIDENCE}-1.stdout"
        format_receipt = json.loads(format_report.read_bytes())
        saved = json.loads(transcript.read_bytes())
        if (saved["sdkVersion"] != matrix["sdk"]["comparedVersion"]
                or saved["sourceArchive"] != format_receipt["cases"]["original"]["archive"]):
            raise ValueError("Projected DAW sidechain callbacks do not bind to the recorded SDK and original archive.")
        options = ("--format-report", str(format_report))
    else:
        native = matrix["native"]
        if not native.get("sidechainRequested") or checks.get("native-processors", {}).get("status") != "pass":
            raise ValueError("DAW sidechain callbacks require the passing native sidechain capability check.")
        saved = json.loads(transcript.read_bytes())
        if (saved["sdkVersion"] != matrix["sdk"]["comparedVersion"] or saved["abiVersion"] != native["abiVersion"]
                or saved["oracleLibrarySha256"] != native["binaries"]["portableDsp"]["sha256"]):
            raise ValueError("DAW sidechain callbacks do not bind to the recorded SDK, ABI and oracle library.")
        options = (str(output / "native-processors-1.stdout"),)
        if sustained:
            options += ("--sustained",)
    env = os.environ.copy()
    if python_site is not None:
        env["PYTHONPATH"] = str(python_site.resolve(strict=True))
    replay = subprocess.run([sys.executable, "-B", str(HERE / SIDECHAIN_DAW_CHECKER), str(retained), *options],
                            cwd=ROOT, env=env, capture_output=True, timeout=30, check=False)
    if replay.returncode or json.loads(replay.stdout) != saved:
        detail = replay.stderr.decode(errors="replace").strip()
        raise ValueError(f"DAW sidechain callbacks differ from replay of the retained evidence. {detail[-1000:]}")
    return [name]


def replay_sidechain_formats(output, matrix, python_site, npm, *, combined=False):
    name = COMBINED_SIDECHAIN_EVIDENCE if combined else SIDECHAIN_FORMAT_EVIDENCE
    retained = output / name
    passed = matrix.get("checks", {}).get(name, {}).get("status") == "pass"
    if retained.is_dir() != passed:
        raise ValueError("Retained sidechain format evidence disagrees with the matrix result.")
    if not passed:
        return []
    saved = json.loads((output / f"{name}-1.stdout").read_bytes())
    if saved["sdkVersion"] != matrix["sdk"]["comparedVersion"]:
        raise ValueError("The sidechain format evidence does not bind to the recorded SDK version.")
    env = os.environ.copy()
    if python_site is not None:
        env["PYTHONPATH"] = str(python_site.resolve(strict=True))
    if npm is not None:
        env["OSTF_TEST_INSTALLED_NPM"] = str(npm.resolve(strict=True))
    options = ["--combined"] if combined else []
    replay = subprocess.run([sys.executable, "-B", str(HERE / SIDECHAIN_FORMAT_CHECKER), str(retained), *options],
                            cwd=ROOT, env=env, capture_output=True, timeout=30, check=False)
    if replay.returncode or json.loads(replay.stdout) != saved:
        detail = replay.stderr.decode(errors="replace").strip()
        raise ValueError(f"Sidechain format evidence differs from replay of the retained inputs. {detail[-1000:]}")
    return [name]


def replay_direct_sidechain(output, matrix, python_site, name=DIRECT_SIDECHAIN_AUDITIONS,
                            checker=DIRECT_SIDECHAIN_CHECKER, *, input_flag=(), replay_flags=(), sdk_bound=True,
                            record_capabilities=False, npm=None):
    retained = output / name
    check = matrix.get("checks", {}).get(name, {})
    passed = check.get("status") == "pass"
    if retained.is_dir() != passed:
        raise ValueError(f"Retained {name} files disagree with the matrix result.")
    if not passed:
        return []
    saved = json.loads((output / f"{name}-1.stdout").read_bytes())
    if sdk_bound and saved["sdkVersion"] != matrix["sdk"]["comparedVersion"]:
        raise ValueError(f"{name} does not bind to the recorded SDK version.")
    if record_capabilities and check.get("capabilities") != saved["capabilities"]:
        raise ValueError(f"{name} matrix capabilities differ from the recorded result.")
    env = os.environ.copy()
    if python_site is not None:
        env["PYTHONPATH"] = str(python_site.resolve(strict=True))
    if npm is not None:
        env["OSTF_TEST_INSTALLED_NPM"] = str(npm.resolve(strict=True))
    replay = subprocess.run([sys.executable, "-B", str(HERE / checker), *input_flag, str(retained), *replay_flags],
                            cwd=ROOT, env=env, capture_output=True, timeout=30, check=False)
    if replay.returncode or json.loads(replay.stdout) != saved:
        detail = replay.stderr.decode(errors="replace").strip()
        raise ValueError(f"The {name} results differ from replay of the retained inputs. {detail[-1000:]}")
    return [name]


def two_region_native_args(handoff, capture):
    receipt = handoff / "portable-optional-audio-report.json"
    gain = capture / "restored-gain"
    extra = ("--restored-gain", gain) if gain.is_dir() else ()
    peer = capture / "restored-gain-peer"
    if peer.is_dir():
        extra += ("--restored-gain-peer", peer)
    return (handoff / "portable-optional-audio.ostfp", receipt, capture / "scan.json", handoff / "external-audio.wav",
            capture / "transit", "--receipt-sha256", identity(receipt)["sha256"], "--reaper", capture / "reaper", *extra)


def replay_two_region_native(output, matrix, python_site):
    name = TWO_REGION_NATIVE_EVIDENCE
    capture = output / name
    passed = matrix.get("checks", {}).get(name, {}).get("status") == "pass"
    if capture.is_dir() != passed:
        raise ValueError("The retained two-region files disagree with the matrix result.")
    if not passed:
        return []
    receipt = output / f"{name}-1.stdout"
    reviewed = receipt.read_bytes()
    saved = json.loads(reviewed)
    if saved["sdkVersion"] != matrix["sdk"]["comparedVersion"]:
        raise ValueError("The two-region replay does not bind to the recorded SDK version.")
    env = os.environ.copy()
    if python_site is not None:
        env["PYTHONPATH"] = str(python_site.resolve(strict=True))
    replay = subprocess.run(
        [sys.executable, "-B", str(HERE / TWO_REGION_NATIVE_CHECKER),
         *map(str, two_region_native_args(output / "ostfp-handoff", capture)),
         "--reviewed-native-report", str(receipt), "--reviewed-native-report-sha256", sha256(reviewed).hexdigest()],
        cwd=ROOT, env=env, capture_output=True, timeout=30, check=False,
    )
    if replay.returncode or json.loads(replay.stdout) != saved:
        detail = (replay.stderr or replay.stdout).decode(errors="replace").strip()
        raise ValueError(f"The two-region results differ from replay of the retained inputs. {detail[-1000:]}")
    return [name]


def native_au_verification_args(source_commit):
    return ("--require-au-two-rate-native", *(("--source-commit", source_commit) if source_commit else ()))


def replay_clap_bend_evidence(output, matrix, python_site):
    return (replay_direct_sidechain(output, matrix, python_site, CLAP_CHANNEL_BEND_EVIDENCE,
                                   CLAP_CHANNEL_BEND_CHECKER, sdk_bound=False)
            + replay_direct_sidechain(output, matrix, python_site, CLAP_BEND_CONTRAST_EVIDENCE,
                                      CLAP_BEND_CONTRAST_CHECKER, sdk_bound=False, record_capabilities=True))


def sidechain_process_args(directory, source_commit):
    checkout = ("--expect-checkout", source_commit) if source_commit else ()
    return (directory, "--verify", "--json", *checkout)


def verify_sidechain_process(directory, source_commit):
    replay = subprocess.run(
        [sys.executable, "-B", str(HERE / SIDECHAIN_PROCESS_CHECKER),
         *map(str, sidechain_process_args(directory, source_commit))],
        capture_output=True, timeout=30, check=False,
    )
    if replay.returncode:
        detail = replay.stderr.decode(errors="replace").strip()
        raise ValueError(f"The Windows sidechain process evidence failed verification. {detail[-1000:]}")
    return json.loads(replay.stdout)


def replay_sidechain_process(output, matrix):
    name = SIDECHAIN_PROCESS_EVIDENCE
    retained = output / name
    passed = matrix.get("checks", {}).get(name, {}).get("status") == "pass"
    if retained.is_dir() != passed:
        raise ValueError(f"Retained {name} files disagree with the matrix result.")
    if not passed:
        return None
    report = verify_sidechain_process(retained, matrix.get("sourceCommit"))
    if report != json.loads((output / f"{name}-1.stdout").read_bytes()):
        raise ValueError(f"The {name} results differ from replay of the retained inputs.")
    return report


def verify_matrix(output, npm=None, python_site=None):
    try:
        matrix = load_verified_matrix(output)
        vst3_replays = []
        vst3_environment = os.environ.copy()
        if python_site is not None:
            vst3_environment["PYTHONPATH"] = str(python_site.resolve(strict=True))
        for name, (script, retained, options) in VST3_EVIDENCE.items():
            check = matrix.get("checks", {}).get(name, {})
            passed = check.get("status") == "pass"
            if options and (output / retained).exists() != passed:
                raise ValueError(f"Retained {name} disagrees with the matrix result.")
            if not passed:
                continue
            saved = json.loads((output / f"{name}-1.stdout").read_bytes())
            if check["capabilities"] != saved["capabilities"]:
                raise ValueError(f"Matrix capabilities differ from the recorded result for {name}.")
            replay = subprocess.run(
                [sys.executable, "-B", str(HERE / script), str(output / retained), *options],
                cwd=ROOT, env=vst3_environment, capture_output=True, timeout=30, check=False,
            )
            if replay.returncode:
                detail = replay.stderr.decode(errors="replace").strip()
                raise ValueError(f"The result for {name} differs from replay of the retained inputs. {detail[:1200]}")
            if json.loads(replay.stdout) != saved:
                raise ValueError(f"The result for {name} differs from replay of the retained inputs.")
            vst3_replays.append(name)
        clap_score_replays = []
        name = CLAP_SCORE_TUNING_EVIDENCE
        clap_score = output / name
        passed = matrix.get("checks", {}).get(name, {}).get("status") == "pass"
        if clap_score.exists() != passed:
            raise ValueError("Retained CLAP Score Tuning capture disagrees with the matrix result.")
        if passed:
            if VST3_SCORE_TUNING_PAIR_EVIDENCE not in vst3_replays:
                raise ValueError("CLAP Score Tuning replay requires the verified VST3 Score Tuning pair.")
            _, directory, _ = VST3_EVIDENCE[VST3_SCORE_TUNING_PAIR_EVIDENCE]
            replay = subprocess.run(
                [sys.executable, "-B", str(HERE / CLAP_SCORE_TUNING_CHECKER),
                 str(output / directory), "--verify", str(clap_score)],
                cwd=ROOT, env=vst3_environment, capture_output=True, timeout=30, check=False,
            )
            if replay.returncode:
                detail = replay.stderr.decode(errors="replace").strip()
                raise ValueError(f"{name} differs from replay of the retained inputs. {detail[:1200]}")
            if json.loads(replay.stdout) != json.loads((output / f"{name}-1.stdout").read_bytes()):
                raise ValueError(f"{name} replay summary differs from the recorded verification.")
            clap_score_replays.append(name)
        handoff_replays = replay_handoff(output, matrix, npm)
        tools_replays = replay_tools(output, matrix, python_site, npm)
        clap_replays = replay_clap_graph(output, matrix, python_site)
        clap_replays += replay_clap_bend_evidence(output, matrix, python_site)
        addressed_replays = replay_addressed_routes(output, matrix, python_site)
        fallback_replays = replay_preset_fallback(output, matrix, npm)
        preset_live_replays = replay_preset_live(output, matrix, python_site)
        preset_live_replays += replay_direct_sidechain(output, matrix, python_site,
                                                      INSTRUMENT_RECALL_EVIDENCE, INSTRUMENT_RECALL_CHECKER,
                                                      input_flag=("--evidence",))
        notation_replays = replay_notation_repeat(output, matrix, python_site)
        dawproject_replays = replay_dawproject_reopen(output, matrix, python_site)
        dawproject_replays += replay_dawproject_reopen(output, matrix, python_site,
                                                       RETAINED_DAWPROJECT_EVIDENCE, RETAINED_DAWPROJECT_CHECKER)
        frozen_replays = replay_frozen_tracks(output, matrix, python_site)
        frozen_replays += replay_frozen_tracks(output, matrix, python_site, FROZEN_RESTORE_EVIDENCE,
                                               FROZEN_RESTORE_CHECKER, pin_flag="--suite-sha256", pin_field="suiteSha256")
        effect_replays = replay_retained_effect(output, matrix, python_site)
        effect_replays += replay_two_region_native(output, matrix, python_site)
        effect_replays += replay_retained_effect(output, matrix, python_site,
                                                 AUTOMATED_EFFECT_EVIDENCE, AUTOMATED_EFFECT_RENDER)
        effect_replays += replay_retained_effect(output, matrix, python_site,
                                                 LINEAR_EFFECT_EVIDENCE, LINEAR_EFFECT_RENDER)
        gain_replays = replay_saved_gain_series(output, matrix, python_site)
        gain_callback_replays = replay_saved_gain_callbacks(output, matrix, python_site)
        gain_callback_replays += replay_saved_gain_callbacks(output, matrix, python_site, SAVED_GAIN_RATE_CONTROLS,
                                                              SAVED_GAIN_RATE_CONTROLS_CHECKER)
        gain_callback_replays += replay_direct_sidechain(output, matrix, python_site,
                                                        NATIVE_LINEAR_PLAYBACK, NATIVE_LINEAR_PLAYBACK_CHECKER)
        sidechain_daw_replays = replay_sidechain_daw(output, matrix, python_site)
        sidechain_daw_replays += replay_sidechain_daw(output, matrix, python_site, sustained=True)
        sidechain_format_replays = replay_sidechain_formats(output, matrix, python_site, npm)
        sidechain_format_replays += replay_sidechain_formats(output, matrix, python_site, npm, combined=True)
        sidechain_format_replays += replay_sidechain_daw(output, matrix, python_site, projection=True)
        for name, checker in (
            (DIRECT_SIDECHAIN_AUDITIONS, DIRECT_SIDECHAIN_CHECKER),
            (RETAINED_NATIVE_RECALL, RETAINED_NATIVE_RECALL_CHECKER),
            (NATIVE_AUTOMATION_RECALL, NATIVE_AUTOMATION_RECALL_CHECKER),
            (SIDECHAIN_DAWPROJECT_EVIDENCE, SIDECHAIN_DAWPROJECT_CHECKER),
            (NATIVE_SIDECHAIN_HOST_EVIDENCE, NATIVE_SIDECHAIN_HOST_CHECKER),
            (NATIVE_SIDECHAIN_LIVE_EVIDENCE, NATIVE_SIDECHAIN_LIVE_CHECKER),
            (NATIVE_SIDECHAIN_BLOCK_EVIDENCE, NATIVE_SIDECHAIN_BLOCK_CHECKER),
            (VST3_HOST_EXPORT_PAIR, VST3_HOST_EXPORT_CHECKER),
        ):
            sidechain_format_replays += replay_direct_sidechain(output, matrix, python_site, name, checker)
        sidechain_format_replays += replay_direct_sidechain(
            output, matrix, python_site, VST3_PLAYBACK, VST3_PLAYBACK_CHECKER, sdk_bound=False)
        sidechain_format_replays += replay_direct_sidechain(
            output, matrix, python_site, VST3_MARKED_WASAPI, VST3_MARKED_WASAPI_CHECKER, sdk_bound=False)
        sidechain_format_replays += replay_direct_sidechain(
            output, matrix, python_site, VST3_MARKED_WASAPI_HOSTS, VST3_MARKED_WASAPI_CHECKER,
            replay_flags=("--two-hosts",), sdk_bound=False)
        sidechain_format_replays += replay_direct_sidechain(
            output, matrix, python_site, CLAP_MARKED_WASAPI_HOSTS, CLAP_MARKED_WASAPI_CHECKER, sdk_bound=False)
        sidechain_format_replays += replay_direct_sidechain(
            output, matrix, python_site, CLAP_DEVICE_CALLBACK_HOSTS, CLAP_MARKED_WASAPI_CHECKER,
            replay_flags=("--callbacks",), sdk_bound=False)
        sidechain_format_replays += replay_direct_sidechain(
            output, matrix, python_site, CLAP_STEREO_PROCESSOR_PAIR, CLAP_STEREO_PROCESSOR_CHECKER, npm=npm)
        sidechain_format_replays += replay_direct_sidechain(
            output, matrix, python_site, INSTRUMENT_DEVICE_PRESSURE, INSTRUMENT_DEVICE_PRESSURE_CHECKER, sdk_bound=False)
        sidechain_format_replays += replay_direct_sidechain(
            output, matrix, python_site, VST3_DEVICE_IDS, VST3_DEVICE_IDS_CHECKER, sdk_bound=False)
        sidechain_format_replays += replay_direct_sidechain(
            output, matrix, python_site, VST3_DEVICE_RESTART, VST3_DEVICE_RESTART_CHECKER, sdk_bound=False)
        sidechain_format_replays += replay_direct_sidechain(
            output, matrix, python_site, VST3_CALLBACK_RESTART, VST3_DEVICE_RESTART_CHECKER,
            replay_flags=("--callback-only",), sdk_bound=False)
        sidechain_format_replays += replay_direct_sidechain(
            output, matrix, python_site, VST3_PREPARED_SEEK, VST3_PREPARED_SEEK_CHECKER, sdk_bound=False)
        sidechain_format_replays += replay_direct_sidechain(
            output, matrix, python_site, VST3_LIVE_HANDOFF, VST3_LIVE_HANDOFF_CHECKER, sdk_bound=False)
        sidechain_format_replays += replay_direct_sidechain(
            output, matrix, python_site, VST3_HOST_SEEK, VST3_HOST_SEEK_CHECKER, sdk_bound=False)
        sidechain_format_replays += replay_direct_sidechain(
            output, matrix, python_site, VST3_HOST_SEEK_MASTER, VST3_HOST_SEEK_MASTER_CHECKER, sdk_bound=False)
        sidechain_format_replays += replay_direct_sidechain(
            output, matrix, python_site, NATIVE_AU_TWO_RATE,
            replay_flags=native_au_verification_args(matrix.get("sourceCommit")))
        if replay_sidechain_process(output, matrix) is not None:
            sidechain_format_replays.append(SIDECHAIN_PROCESS_EVIDENCE)
    except (KeyError, OSError, TypeError, ValueError, subprocess.TimeoutExpired) as error:
        print(f"Could not verify evidence: {error}", file=sys.stderr)
        return 1
    print(f"Verified {len(matrix['artifacts'])} evidence files against the saved matrix.")
    replayed = (handoff_replays + tools_replays + vst3_replays + clap_replays + clap_score_replays + addressed_replays
                + fallback_replays + preset_live_replays + notation_replays + dawproject_replays + frozen_replays
                + effect_replays + gain_replays + gain_callback_replays + sidechain_daw_replays
                + sidechain_format_replays)
    if replayed:
        print(f"Replayed {', '.join(replayed)} from retained inputs.")
    return 0


def verify_ump_capture(directory, matrix):
    if matrix["checks"].get("midi2-native-receiver", {}).get("status") != "pass":
        raise ValueError("The native UMP receiver did not pass.")
    report = json.loads((directory / "midi2-native-receiver-1.stdout").read_bytes())
    binary = matrix["native"]["binaries"]["umpReceiver"]
    environment = matrix["environment"]
    platform_id = {"Linux": "linux", "Darwin": "darwin", "Windows": "win32"}[environment["os"]]
    architecture = {"amd64": "x64", "x86_64": "x64", "aarch64": "arm64"}.get(
        environment["architecture"].lower(), environment["architecture"].lower())
    if (report["receiverSha256"], report["sdkVersion"], report["platform"], report["architecture"]) != (
            binary["sha256"], matrix["sdk"]["comparedVersion"], platform_id, architecture):
        raise ValueError("The UMP report does not bind to the recorded executable, SDK and environment.")
    if ((report["rate"], report["frames"], report["stretch"], report["tolerance"]) != (48000, 2112, 256, 2e-7)
            or not 0 <= report["peakError"] <= report["tolerance"]
            or not all(report.get(key) is True for key in
                       ("resetSilent", "partitionsEqual", "missingResetRefused", "wrongChannelRefused"))):
        raise ValueError("The UMP timing, PCM, reset or refusal evidence differs from the acceptance conditions.")
    return {"binary": binary, "maxAbsoluteError": report["peakError"]}


def verify_addressed_ump_capture(directory, matrix):
    name = "midi2-addressed-audition"
    if matrix["checks"].get(name, {}).get("status") != "pass":
        raise ValueError("The addressed UMP audition did not pass.")
    report = json.loads((directory / f"{name}-1.stdout").read_bytes())
    environment = matrix["environment"]
    binary = matrix["native"]["binaries"]["umpReceiver"]
    if (report["receiver"] != {key: binary[key] for key in ("byteLength", "sha256")} or
            report["sdkVersion"] != matrix["sdk"]["comparedVersion"] or
            report["platform"] != environment["os"] or
            report["architecture"].casefold() != environment["architecture"].casefold()):
        raise ValueError("The addressed UMP report does not bind to the recorded executable, SDK and environment.")
    frames, rate, scale, tolerance = (report[key] for key in ("frames", "rateHz", "frameScale", "tolerance"))
    packets = report["packets"]
    mismatch = report["wrongNoteIndexFirstDifference"]
    if ((frames, rate, scale, tolerance) != (8000, 48000, 1200, 2e-7)
            or (report["status"], report["scope"]) != ("matched", "standalone-offline-ump-receiver")
            or not 0 <= report["peakAbsoluteError"] <= tolerance
            or report["pcm"]["byteLength"] != frames * 4
            or [row[0] for row in packets] != [0, 0, 2400, 2400, 3600, 4800, 7200]
            or report["reopen"] != dict.fromkeys(("scoreBytes", "packetWords", "pcmBytes"), True)
            or report["missingResetRefused"] is not True
            or (mismatch["frame"], mismatch["channel"]) != (3601, 0)
            or not tolerance < mismatch["absoluteError"] <= 4):
        raise ValueError("The addressed UMP timing, PCM or refusal evidence differs from the acceptance conditions.")
    return report


def compare_captures(captures, source_commit, *, require_ump_receiver=False, require_retained_variants=False,
                     require_addressed_ump=False, windows_sidechain_process=None):
    observed = {}
    expected = None
    for operating_system, directory in captures:
        if operating_system in observed:
            raise ValueError(f"Duplicate capture for {operating_system}.")
        matrix = load_verified_matrix(directory)
        if matrix["environment"]["os"] != operating_system:
            raise ValueError(f"Capture OS does not match {operating_system}.")
        commit = matrix.get("sourceCommit")
        if source_commit is not None and source_commit != commit:
            raise ValueError(f"Capture source commit differs for {operating_system}.")
        if matrix["sdk"]["comparedVersion"] is None or not matrix["native"]["sidechainRequested"]:
            raise ValueError(f"Capture lacks the SDK version or native sidechain check for {operating_system}.")
        binary = matrix["native"]["binaries"]["portableDsp"]
        stable = {}
        for name, (path, fields) in PORTABLE_RESULTS.items():
            if matrix["checks"][name]["status"] != "pass":
                raise ValueError(f"{name} did not pass on {operating_system}.")
            result = json.loads((directory / path).read_bytes())
            if name.startswith("native-") and (result["abiVersion"] != matrix["native"]["abiVersion"] or
                                               result["librarySha256"] != binary["sha256"]):
                raise ValueError(f"{name} does not bind to the recorded ABI and binary on {operating_system}.")
            stable[name] = {field: result[field] for field in fields}
            if name == "ostfp-handoff":
                # Older captures can be replayed, but cannot match captures with newly measured cases.
                stable[name]["requiredPresetReader"] = result.get("requiredPresetReader")
                stable[name]["requiredPresetPreflight"] = result.get("requiredPresetPreflight")
                stable[name]["requiredPresetPreview"] = result.get("requiredPresetPreview")
                stable[name]["requiredAssetsPreflight"] = result.get("requiredAssetsPreflight")
                stable[name]["externalAudioPlacement"] = result.get("externalAudioPlacement")
                stable[name]["externalEffectPlayback"] = result.get("externalEffectPlayback")
                stable[name]["missingMemberPreflight"] = result.get("missingMemberPreflight")
        if not stable["native-processors"]["sidechainCases"]:
            raise ValueError(f"Missing native sidechain cases for {operating_system}.")
        stable[SAVED_GAIN_SERIES] = None
        if SAVED_GAIN_SERIES in matrix["checks"]:
            if matrix["checks"][SAVED_GAIN_SERIES]["status"] != "pass":
                raise ValueError(f"{SAVED_GAIN_SERIES} did not pass on {operating_system}.")
            series = json.loads((directory / SAVED_GAIN_SERIES / "report.json").read_bytes())
            if (series["abiVersion"] != matrix["native"]["abiVersion"] or series["librarySha256"] != binary["sha256"]
                    or series["sdkVersion"] != matrix["sdk"]["comparedVersion"]):
                raise ValueError(f"{SAVED_GAIN_SERIES} does not bind to the recorded SDK, ABI and binary on {operating_system}.")
            stable[SAVED_GAIN_SERIES] = series["rates"]
        for name in RETAINED_RENDER_CASES:
            stable[name] = None
            if name in matrix["checks"]:
                if matrix["checks"][name]["status"] != "pass":
                    raise ValueError(f"{name} did not pass on {operating_system}.")
                steps = (1, 2, 3, 4) if name == REQUIRED_PRESET_RENDER else (1, 2)
                if name == REQUIRED_PRESET_RENDER and matrix["checks"][name].get("postRecoveryRefusal") is True:
                    steps += (5,)
                if name == OPTIONAL_AUDIO_RENDER and matrix["checks"][name].get("externalAssetRefusal") is True:
                    steps = (1, 2, 3)
                stable[name] = [json.loads((directory / f"{name}-{step}.stdout").read_bytes()) for step in steps]
            elif require_retained_variants and name not in (AUTOMATED_EFFECT_RENDER, LINEAR_EFFECT_RENDER,
                                                            REQUIRED_PRESET_RENDER, OPTIONAL_AUDIO_RENDER):
                raise ValueError(f"{name} is missing on {operating_system}.")
        stable["metadata"] = {"sourceCommit": commit, "sdkVersion": matrix["sdk"]["comparedVersion"],
                              "abiVersion": matrix["native"]["abiVersion"]}
        if require_addressed_ump:
            addressed = verify_addressed_ump_capture(directory, matrix)
            stable["midi2-addressed-audition"] = {key: addressed[key] for key in ("score", "packets", "losses")}
        if expected is None:
            expected = stable
        else:
            for name, value in stable.items():
                if value != expected[name]:
                    raise ValueError(f"{name} differs on {operating_system}.")
        observed[operating_system] = {"environment": matrix["environment"], "library": binary,
                                      "matrixSha256": identity(directory / "matrix.json")["sha256"]}
        rate_controls = replay_saved_gain_report(directory, matrix, None, SAVED_GAIN_RATE_CONTROLS,
                                                 SAVED_GAIN_RATE_CONTROLS_CHECKER)
        if rate_controls is not None:
            observed[operating_system]["savedGainRateControls"] = rate_controls
        sidechain_process = replay_sidechain_process(directory, matrix)
        if operating_system == "Windows" and windows_sidechain_process is not None:
            if not commit:
                raise ValueError("A Windows capture source commit is required for the callback artifact.")
            attached = verify_sidechain_process(windows_sidechain_process, commit)
            if sidechain_process is not None and sidechain_process != attached:
                raise ValueError("The external and retained Windows callback receipts differ.")
            sidechain_process = attached
        if sidechain_process is not None:
            if operating_system != "Windows":
                raise ValueError("Windows callback evidence belongs with the Windows capture.")
            aliases = {"amd64": "x86_64", "x64": "x86_64", "arm64": "aarch64"}
            recorded = sidechain_process["architecture"].lower()
            captured = matrix["environment"]["architecture"].lower()
            if aliases.get(recorded, recorded) != aliases.get(captured, captured):
                raise ValueError("The Windows callback receipt and matrix architecture differ.")
            observed[operating_system]["sidechainProcess"] = sidechain_process
        if require_ump_receiver:
            observed[operating_system]["umpReceiver"] = verify_ump_capture(directory, matrix)
        if require_addressed_ump:
            observed[operating_system]["addressedUmp"] = {
                key: addressed[key] for key in ("receiver", "pcm", "peakAbsoluteError", "wrongNoteIndexFirstDifference")
            }
    if len(observed) < 2:
        raise ValueError("Comparison requires at least two distinct operating systems.")
    if windows_sidechain_process is not None and "Windows" not in observed:
        raise ValueError("The Windows callback artifact requires a Windows capture.")
    checks = list(PORTABLE_RESULTS)
    if expected[SAVED_GAIN_SERIES] is not None:
        checks.append(SAVED_GAIN_SERIES)
    if expected["ostfp-handoff"]["requiredPresetReader"] is not None:
        checks.append("ostfp-1.0-required-preset-refusal")
    if expected["ostfp-handoff"]["requiredPresetPreflight"] is not None:
        checks.append("ostfp-required-external-preset")
    if expected["ostfp-handoff"]["requiredPresetPreview"] is not None:
        checks.append("ostfp-required-preset-retained-preview")
    if expected["ostfp-handoff"]["requiredAssetsPreflight"] is not None:
        checks.append("ostfp-required-external-asset-batch")
    if expected["ostfp-handoff"]["externalAudioPlacement"] is not None:
        checks.append("ostfp-external-audio-native-placement")
    if expected["ostfp-handoff"]["externalEffectPlayback"] is not None:
        checks.append("ostfp-external-effect-preset-check")
    if expected["ostfp-handoff"]["missingMemberPreflight"] is not None:
        checks.append("ostfp-missing-stored-members")
    checks.extend(name for name in RETAINED_RENDER_CASES if expected[name] is not None)
    if require_ump_receiver:
        checks.append("midi2-native-receiver")
    if require_addressed_ump:
        checks.append("midi2-addressed-audition")
    return {"version": 1, **expected["metadata"], "matchingChecks": checks, "captures": observed}


@dataclass(frozen=True)
class Step:
    binding: str
    script: Path
    args: tuple = ()
    expected_exit: int = 0
    timeout_seconds: int = 360


class Acceptance:
    def __init__(self, output, node, env):
        self.output = output
        self.node = node
        self.env = env
        self.checks = {}

    def check(self, name, scope, steps, *, unavailable=None, depends=(), compare=False):
        record = {"scope": scope, "status": "not-run", "steps": []}
        self.checks[name] = record
        blockers = [check for check in depends if self.checks[check]["status"] != "pass"]
        if unavailable or blockers:
            record["reason"] = unavailable or "Prerequisite check did not pass."
            if blockers:
                record["prerequisites"] = blockers
            return
        record["status"] = "fail"
        stdout_paths = []
        for number, step in enumerate(steps, 1):
            executable = self.node if step.binding == "javascript" else sys.executable
            flags = () if step.binding == "javascript" else ("-B",)
            stdout_path = self.output / f"{name}-{number}.stdout"
            stderr_path = self.output / f"{name}-{number}.stderr"
            outcome = {"binding": step.binding, "script": step.script.relative_to(ROOT).as_posix(),
                       "scriptSha256": identity(step.script)["sha256"]}
            if step.timeout_seconds != 360:
                outcome["timeoutSeconds"] = step.timeout_seconds
            record["steps"].append(outcome)
            with stdout_path.open("xb") as stdout, stderr_path.open("xb") as stderr:
                try:
                    completed = subprocess.run([executable, *flags, str(step.script), *map(str, step.args)],
                                               cwd=ROOT, env=self.env, stdout=stdout, stderr=stderr,
                                               timeout=step.timeout_seconds)
                    outcome["exitCode"] = completed.returncode
                except subprocess.TimeoutExpired:
                    outcome["error"] = "timeout"
                except OSError as error:
                    outcome["error"] = type(error).__name__
            outcome.update(stdout=identity(stdout_path), stderr=identity(stderr_path))
            if step.expected_exit != 0:
                outcome["expectedExitCode"] = step.expected_exit
            if outcome.get("exitCode") != step.expected_exit:
                record["reason"] = "A reference check failed. See its transcript."
                return
            stdout_paths.append(stdout_path)
        if compare:
            try:
                first, second = (json.loads(path.read_bytes()) for path in stdout_paths)
            except ValueError:
                record["reason"] = "Expected one JSON result from each binding."
                return
            if first != second:
                record["reason"] = "Python and JavaScript results differ."
                return
            record["sdkVersion"] = first["sdkVersion"]
        record["status"] = "pass"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for the matrix, transcripts and test outputs")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--verify", action="store_true", help="Verify a saved matrix's evidence files without running hosts")
    modes.add_argument("--capture", action="append", nargs=2, metavar=("OS", "DIRECTORY"),
                       help="Compare the portable results of two or more previously captured matrices")
    parser.add_argument("--source-commit", help="Record a Git SHA on capture or require it during comparison")
    parser.add_argument("--omit-tools", action="store_true",
                        help="Leave the full Editing Profile suite to its separate job")
    parser.add_argument("--retained-preview", action="store_true",
                        help="Verify retained WAV export, Portable DSP replay and off-range refusal across both SDKs")
    parser.add_argument("--released-handoff-contract", action="store_true",
                        help="Exercise the SDK 1.0 OSTFP reader contract without newer preflight cases")
    parser.add_argument("--python-site", type=Path, help="Directory containing the installed Python SDK")
    parser.add_argument("--npm", type=Path, help="Extracted or installed npm package directory")
    parser.add_argument("--distribution", type=Path, help="Verify installed SDK bytes against this CI distribution")
    parser.add_argument("--edition-source", type=Path, nargs=2, metavar=("ZIP", "RECEIPT"),
                        help="Verify and record the source ZIP containing this extracted runner")
    parser.add_argument("--baseline", type=Path, default=BASELINE, help="Pinned 5.4 fallback example")
    parser.add_argument("--native", type=Path, help="Trusted local Portable DSP C ABI library")
    parser.add_argument("--mpe-receiver", type=Path, help="Trusted standalone Portable DSP MPE receiver")
    parser.add_argument("--mpe-player", type=Path, help="Trusted FluidSynth executable for file-based MPE acceptance")
    parser.add_argument("--soundfont-library", type=Path, help="Trusted FluidSynth library for saved patch-map replay")
    parser.add_argument("--ump-receiver", type=Path, help="Trusted standalone Portable DSP UMP receiver")
    parser.add_argument("--require-ump-receiver", action="store_true", help="Require native evidence for each compared OS")
    parser.add_argument("--require-addressed-ump", action="store_true",
                        help="Require the addressed UMP audition evidence on each compared OS")
    parser.add_argument("--require-retained-variants", action="store_true",
                        help="Require the baseline retained-render fixtures for each compared OS")
    parser.add_argument("--sidechain", action="store_true", help="Require and replay the native sidechain capability")
    parser.add_argument("--clap", nargs=2, type=Path, metavar=("HOST", "POLYPHONIC_MODULE"))
    parser.add_argument("--clap-notes", type=Path, help="Trusted local native-note CLAP module, used with the same host")
    parser.add_argument("--clap-ump", nargs=2, type=Path, metavar=("HOST", "MODULE"),
                        help="Trusted CLAP host and MIDI 2.0 module, compared with --ump-receiver")
    parser.add_argument("--vst3-address-evidence", type=Path,
                        help="Replay and retain split-channel and ambiguity-control host captures")
    parser.add_argument("--vst3-native-evidence", type=Path,
                        help="Replay and retain the host-clock adapter's native-ID and reopen captures")
    parser.add_argument("--vst3-tuning-evidence", type=Path,
                        help="Replay and retain host-clock adapter Tuning events and exact reopening PCM")
    parser.add_argument("--vst3-tuning-pair", type=Path,
                        help="Replay distinct primary and peer Tuning captures and compare their PCM")
    parser.add_argument("--vst3-score-tuning-pair", type=Path,
                        help="Replay two saved Score-derived Tuning captures against one source clip")
    parser.add_argument("--clap-score-tuning-evidence", type=Path,
                        help="Replay a direct CLAP Score Tuning capture against a retained VST3 pair")
    parser.add_argument("--clap-channel-bend-evidence", type=Path,
                        help="Verify and retain host-authored MIDI channel bend through CLAP after project reload")
    parser.add_argument("--clap-bend-delivery-contrast", type=Path,
                        help="Verify a captured case of saved MIDI preservation and reduced CLAP expression delivery")
    parser.add_argument("--clap-graph-evidence", type=Path,
                        help="Replay and retain timeline, seek, loop and bypass capture folders")
    parser.add_argument("--clap-graph-host-pair", nargs=2, type=Path, metavar=("FIRST", "SECOND"),
                        help="Replay two Basic Graph timeline captures from independent hosts")
    parser.add_argument("--clap-graph-rate-pair", nargs=2, type=Path, metavar=("FIRST", "SECOND"),
                        help="Replay two Basic Graph timeline captures at different rates")
    parser.add_argument("--addressed-note-route-evidence", type=Path,
                        help="Replay and retain the captured MPE route and native CLAP control")
    parser.add_argument("--dual-mpe-isolation-evidence", type=Path,
                        help="Replay and retain MPE admission with unrelated MIDI and a retargeted pressure control")
    parser.add_argument("--clap-ump-contrast-evidence", type=Path,
                        help="Replay reference UMP delivery and an independent native-project refusal")
    parser.add_argument("--midi1-callback-control", type=Path,
                        help="Verify and retain a native MIDI 1.0 callback control")
    parser.add_argument("--ump-callback-reopen-evidence", type=Path,
                        help="Replay and retain a saved Clip File and its two bound MIDI 2.0 callback captures")
    parser.add_argument("--ump-file-reopen-evidence", type=Path,
                        help="Replay and retain a native project, paired MIDI 2.0 exports and a pressure-address control")
    parser.add_argument("--instrument-preset-map-evidence", type=Path,
                        help="Retain a reference preset-map audition and its refusal controls")
    parser.add_argument("--instrument-preset-map-fallback", nargs=2, metavar=("DIRECTORY", "SHA256"),
                        help="Retain a checked preset fallback handoff and its two DAW audio captures")
    parser.add_argument("--instrument-preset-map-discovery", type=Path,
                        help="Also replay the fallback and native selections driven by receiving-host scans")
    parser.add_argument("--instrument-preset-map-live", nargs=2, type=Path, metavar=("PRIMARY", "PEER"),
                        help="Retain both live preset fallback capture suites")
    parser.add_argument("--notation-repeat-evidence", type=Path,
                        help="Replay and retain two DAW repeat captures at 44.1 and 48 kHz")
    parser.add_argument("--dawproject-reopen-evidence", type=Path,
                        help="Replay and retain two native saves of the same direct DAWproject import")
    parser.add_argument("--retained-dawproject-evidence", type=Path,
                        help="Replay and retain a direct import of a DAWproject with verified retained audio")
    parser.add_argument("--two-region-native-evidence", type=Path,
                        help="Retain verified two-region native saves and renders from two hosts")
    parser.add_argument("--retained-dawproject-peer", type=Path,
                        help="Compare a second verified import of the same retained arrangement")
    parser.add_argument("--retained-dawproject-review", nargs=2, metavar=("ARCHIVE_SHA256", "RECEIPT_SHA256"),
                        help="Replay against the previously reviewed OSTFP and receipt instead of a native reader observation")
    parser.add_argument("--frozen-track-receive-evidence", nargs=2, metavar=("DIRECTORY", "REVIEW_SHA256"),
                        help="Replay and retain the mixed native and retained-audio receiver fixture")
    parser.add_argument("--frozen-restore-routes-evidence", nargs=2, metavar=("DIRECTORY", "SUITE_SHA256"),
                        help="Replay and retain reviewed frozen-track restoration and fallback cases")
    parser.add_argument("--retained-effect-reopen-evidence", type=Path, nargs=2, metavar=("REAPER", "TRANSIT"),
                        help="Replay and retain the gain/filter/delay receiver captures alongside the numerical render")
    parser.add_argument("--automated-effect-reopen-evidence", type=Path, nargs=2, metavar=("REAPER", "TRANSIT"),
                        help="Replay and retain the saved gain-step receiver captures alongside the numerical render")
    parser.add_argument("--linear-effect-reopen-evidence", type=Path, nargs=2, metavar=("REAPER", "TRANSIT"),
                        help="Replay and retain the linear-gain receiver captures alongside the numerical render")
    parser.add_argument("--saved-gain-callback-evidence", type=Path,
                        help="Replay and retain two independent DAW captures against the native saved-gain series")
    parser.add_argument("--saved-gain-rate-control-evidence", type=Path,
                        help="Replay and retain shared-endpoint observations against route-specific controls")
    parser.add_argument("--sidechain-daw-evidence", type=Path,
                        help="Replay and retain two independent live sidechain captures")
    parser.add_argument("--sidechain-sustained-evidence", type=Path,
                        help="Replay sustained DAW captures and their separate strict resource result")
    parser.add_argument("--sidechain-format-evidence", type=Path,
                        help="Replay and retain the shared CLAP/VST3 and separate AU reference captures")
    parser.add_argument("--combined-sidechain-evidence", type=Path,
                        help="Replay and retain one OSTFP with CLAP, VST3 and AU detector routes")
    parser.add_argument("--combined-sidechain-daw-evidence", type=Path,
                        help="Replay and retain two DAW captures of the original combined OSTFP's CLAP WAV projection")
    parser.add_argument("--direct-sidechain-audition-evidence", type=Path,
                        help="Replay and retain direct OSTFP reference or native audition PCM")
    parser.add_argument("--native-au-two-rate-evidence", type=Path,
                        help="Require and retain all nine native AU cases with state and partition verification")
    parser.add_argument("--retained-native-recall-evidence", type=Path,
                        help="Replay two native effect states and their offline renders")
    parser.add_argument("--native-automation-recall-evidence", type=Path,
                        help="Replay native automation and optional callback block-partition captures")
    parser.add_argument("--native-linear-playback-evidence", type=Path,
                        help="Replay 96 kHz native gain, saved exports and the converted capture refusal")
    parser.add_argument("--instrument-native-recall-evidence", type=Path,
                        help="Retain authorized preset recall and offline save/reopen in two independent hosts")
    parser.add_argument("--sidechain-dawproject-evidence", type=Path,
                        help="Replay and retain DAWproject sidechain routing and recorded bounces")
    parser.add_argument("--native-sidechain-host-evidence", type=Path,
                        help="Replay and retain a native host sidechain import and saved roundtrip")
    parser.add_argument("--native-sidechain-live-evidence", type=Path,
                        help="Replay and retain timeline-aligned master and process capture evidence")
    parser.add_argument("--native-sidechain-block-evidence", type=Path,
                        help="Replay and retain equivalent audio at two observed native host block partitions")
    parser.add_argument("--windows-sidechain-process-evidence", type=Path,
                        help="Verify and include the Windows Debug CLAP and VST3 callback artifact")
    parser.add_argument("--vst3-sidechain-host-pair", type=Path,
                        help="Replay and retain independent offline VST3 exports and Undo evidence")
    parser.add_argument("--vst3-sidechain-playback", type=Path,
                        help="Replay and retain two rates of VST3 software playback processor traces")
    parser.add_argument("--vst3-sidechain-marked-wasapi", type=Path,
                        help="Replay and retain intact and shifted VST3 WASAPI captures")
    parser.add_argument("--vst3-sidechain-marked-wasapi-hosts", type=Path,
                        help="Replay and retain two VST3 WASAPI hosts and a separate start-fade capture")
    parser.add_argument("--clap-sidechain-marked-wasapi-hosts", type=Path,
                        help="Replay and retain matching marked CLAP device captures from two DAWs")
    parser.add_argument("--clap-sidechain-device-callback-hosts", type=Path,
                        help="Replay and retain calibrated CLAP processor captures from two DAWs")
    parser.add_argument("--clap-stereo-processor-host-pair", type=Path,
                        help="Replay two 44.1 kHz stereo CLAP processor windows using the SDK and retain the witnesses")
    parser.add_argument("--instrument-pressure-device-playback", type=Path,
                        help="Replay native pressure, isolated instrument gain and a device delivery loss control")
    parser.add_argument("--vst3-native-id-device-playback", type=Path,
                        help="Replay one or two device-backed VST3 note ID and fresh-reopen captures")
    parser.add_argument("--vst3-native-id-device-restart", type=Path,
                        help="Replay two DAWs stopping and restarting one loaded VST3 instrument")
    parser.add_argument("--vst3-native-id-callback-restart", type=Path,
                        help="Replay two DAWs restarting a loaded VST3 instrument with direct callback PCM")
    parser.add_argument("--vst3-native-id-prepared-seek", type=Path,
                        help="Replay fixed prepared VST3 seeks and continuous playback at 44.1 and 48 kHz")
    parser.add_argument("--vst3-native-id-live-handoff", type=Path,
                        help="Replay forward and backward prepared VST3 handoffs during DAW playback")
    parser.add_argument("--vst3-native-id-host-seek", type=Path,
                        help="Replay two DAW-authored transport moves and refuse the superseded preparation")
    parser.add_argument("--vst3-native-id-host-seek-master", type=Path,
                        help="Compare DAW master and edge captures at 256, 512 and 1024 frames")
    parser.add_argument("--tools-native-save-evidence", type=Path,
                        help="Replay and retain an independent native save and separate OSTFP export")
    parser.add_argument("--tools-native-save-peer-evidence", type=Path,
                        help="Retain a second native save and compare the standalone OSTFPs")
    parser.add_argument("--tools-native-key-bridge-evidence", type=Path, nargs=2,
                        metavar=("TRANSIT_CAPTURE", "REAPER_CAPTURE"),
                        help="Retain and replay a guarded native key edit, Undo and fresh reopen")
    parser.add_argument("--tools-embedded-history-evidence", type=Path,
                        help="Replay and retain embedded OSTFP Undo, Redo, reopen and branch observations")
    parser.add_argument("--tools-embedded-history-peer", type=Path,
                        help="Retain and compare a second host's embedded OSTFP history")
    parser.add_argument("--tools-project-sync-evidence", nargs=3, type=Path,
                        metavar=("REPORT", "EXPORTS", "HOST_LOG"),
                        help="Replay and retain the native wire, storage revisions and audited host transactions")
    parser.add_argument("--tools-native-two-editors-evidence", type=Path, metavar="CAPTURE",
                        help="Replay and retain an origin-bound two-editor race and native history")
    parser.add_argument("--tools-guarded-archive-apply-evidence", nargs=2, metavar=("CAPTURE", "REVIEWED_SHA256"),
                        help="Replay and retain guarded archive preview and Apply preflight evidence")
    args = parser.parse_args()
    if args.clap_score_tuning_evidence and not args.vst3_score_tuning_pair:
        parser.error("--clap-score-tuning-evidence requires --vst3-score-tuning-pair.")
    if (args.retained_effect_reopen_evidence or args.automated_effect_reopen_evidence
            or args.linear_effect_reopen_evidence or args.two_region_native_evidence):
        args.retained_preview = True
    if args.require_ump_receiver and not args.capture:
        parser.error("--require-ump-receiver applies to --capture comparisons.")
    if args.require_addressed_ump and not args.capture:
        parser.error("--require-addressed-ump applies to --capture comparisons.")
    if args.require_retained_variants and not args.capture:
        parser.error("--require-retained-variants applies to --capture comparisons.")
    if args.source_commit and not re.fullmatch(r"[0-9a-f]{40}", args.source_commit):
        parser.error("--source-commit requires a 40-digit lowercase Git SHA.")
    if args.released_handoff_contract and args.retained_preview:
        parser.error("Run --retained-preview with the development reader contract.")
    if args.frozen_track_receive_evidence and not re.fullmatch(r"[0-9a-f]{64}", args.frozen_track_receive_evidence[1]):
        parser.error("--frozen-track-receive-evidence requires the reviewed SHA-256.")
    if args.frozen_restore_routes_evidence and not re.fullmatch(r"[0-9a-f]{64}", args.frozen_restore_routes_evidence[1]):
        parser.error("--frozen-restore-routes-evidence requires the reviewed suite SHA-256.")
    if args.retained_dawproject_peer and not args.retained_dawproject_evidence:
        parser.error("--retained-dawproject-peer requires --retained-dawproject-evidence.")
    retained_review = ()
    if args.retained_dawproject_review:
        if not args.retained_dawproject_evidence:
            parser.error("--retained-dawproject-review requires --retained-dawproject-evidence.")
        archive_digest, receipt_digest = args.retained_dawproject_review
        try:
            retained_review = retained_dawproject_review_args(
                {"archiveSha256": archive_digest, "receiptSha256": receipt_digest}
            )
        except ValueError as error:
            parser.error(str(error))
    if args.tools_embedded_history_peer and not args.tools_embedded_history_evidence:
        parser.error("--tools-embedded-history-peer requires --tools-embedded-history-evidence.")
    if args.tools_guarded_archive_apply_evidence and not re.fullmatch(
        r"[0-9a-f]{64}", args.tools_guarded_archive_apply_evidence[1],
    ):
        parser.error("--tools-guarded-archive-apply-evidence requires the reviewed SHA-256.")
    distribution = None
    source_edition = None
    if args.edition_source and not args.distribution:
        parser.error("--edition-source requires --distribution.")
    if args.distribution:
        if args.capture or not (args.npm and args.python_site and args.source_commit):
            parser.error("--distribution requires both installed packages and --source-commit, with no --capture.")
        try:
            distribution = check_distribution(args.distribution, args.npm, args.python_site, args.source_commit)
            if args.edition_source:
                source_edition = check_edition_source(*args.edition_source, args.source_commit)
            if args.verify:
                saved = load_verified_matrix(args.output)
                if saved["sourceCommit"] != args.source_commit or saved["sdk"].get("distribution") != distribution:
                    raise ValueError("Adoption matrix was captured against a different distribution.")
                if saved.get("editionSource") != source_edition:
                    raise ValueError("Adoption matrix was captured against a different source archive.")
        except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
            parser.error(str(error))
    if args.verify or args.capture:
        if any((args.native, args.mpe_receiver, args.mpe_player, args.soundfont_library, args.ump_receiver,
                args.sidechain, args.clap, args.clap_notes, args.clap_ump,
                args.vst3_address_evidence, args.vst3_native_evidence, args.vst3_tuning_evidence, args.vst3_tuning_pair,
                args.vst3_score_tuning_pair, args.clap_score_tuning_evidence, args.clap_channel_bend_evidence,
                args.clap_bend_delivery_contrast,
                args.clap_graph_evidence, args.clap_graph_host_pair, args.clap_graph_rate_pair,
                args.addressed_note_route_evidence, args.dual_mpe_isolation_evidence,
                args.clap_ump_contrast_evidence, args.midi1_callback_control, args.ump_callback_reopen_evidence, args.ump_file_reopen_evidence,
                args.instrument_preset_map_evidence,
                args.instrument_preset_map_fallback, args.instrument_preset_map_discovery,
                args.instrument_preset_map_live, args.notation_repeat_evidence, args.dawproject_reopen_evidence,
                args.retained_dawproject_evidence, args.retained_dawproject_peer, args.two_region_native_evidence,
                args.frozen_track_receive_evidence, args.frozen_restore_routes_evidence, args.retained_effect_reopen_evidence,
                args.automated_effect_reopen_evidence, args.linear_effect_reopen_evidence, args.saved_gain_callback_evidence,
                args.saved_gain_rate_control_evidence,
                args.sidechain_daw_evidence, args.sidechain_sustained_evidence,
                args.sidechain_format_evidence, args.combined_sidechain_evidence,
                args.combined_sidechain_daw_evidence, args.direct_sidechain_audition_evidence, args.native_au_two_rate_evidence,
                args.sidechain_dawproject_evidence,
                args.retained_native_recall_evidence, args.native_automation_recall_evidence,
                args.native_linear_playback_evidence, args.instrument_native_recall_evidence,
                args.native_sidechain_host_evidence, args.native_sidechain_live_evidence, args.native_sidechain_block_evidence,
                args.vst3_sidechain_host_pair, args.vst3_sidechain_playback, args.vst3_sidechain_marked_wasapi,
                args.vst3_sidechain_marked_wasapi_hosts,
                args.clap_sidechain_marked_wasapi_hosts,
                args.clap_sidechain_device_callback_hosts,
                args.clap_stereo_processor_host_pair,
                args.instrument_pressure_device_playback,
                args.vst3_native_id_device_playback,
                args.vst3_native_id_device_restart,
                args.vst3_native_id_callback_restart,
                args.vst3_native_id_prepared_seek,
                args.vst3_native_id_live_handoff,
                args.windows_sidechain_process_evidence if args.verify else None,
                args.tools_native_save_evidence, args.tools_native_save_peer_evidence, args.tools_embedded_history_evidence,
                args.tools_embedded_history_peer, args.tools_project_sync_evidence, args.tools_native_two_editors_evidence,
                args.tools_guarded_archive_apply_evidence, args.tools_native_key_bridge_evidence,
                args.python_site if args.capture else None, args.npm if args.capture else None,
                args.baseline != BASELINE, args.omit_tools, args.retained_preview, args.released_handoff_contract)):
            parser.error("Evidence replay does not accept runtime options.")
        if args.verify:
            if args.source_commit and not args.distribution:
                parser.error("--source-commit requires --distribution when replaying a saved matrix.")
            return verify_matrix(args.output.resolve(strict=True), args.npm, args.python_site)
        try:
            comparison = compare_captures([(name, Path(path).resolve(strict=True)) for name, path in args.capture],
                                          args.source_commit, require_ump_receiver=args.require_ump_receiver,
                                          require_retained_variants=args.require_retained_variants,
                                          require_addressed_ump=args.require_addressed_ump,
                                          windows_sidechain_process=args.windows_sidechain_process_evidence)
            with args.output.open("x", encoding="utf-8", newline="\n") as stream:
                json.dump(comparison, stream, indent=2)
                stream.write("\n")
        except (KeyError, OSError, TypeError, ValueError) as error:
            print(f"Could not compare captures: {error}", file=sys.stderr)
            return 1
        print(f"Matched {len(comparison['matchingChecks'])} check groups across {len(comparison['captures'])} captures.")
        return 0
    if (args.sidechain and not args.native) or (args.clap_notes and not args.clap):
        parser.error("--sidechain requires --native and --clap-notes requires --clap")
    if args.saved_gain_callback_evidence and not args.native:
        parser.error("--saved-gain-callback-evidence requires --native.")
    if args.saved_gain_rate_control_evidence and not args.native:
        parser.error("--saved-gain-rate-control-evidence requires --native.")
    if args.sidechain_daw_evidence and not (args.native and args.sidechain):
        parser.error("--sidechain-daw-evidence requires --native and --sidechain.")
    if args.sidechain_sustained_evidence and not (args.native and args.sidechain):
        parser.error("--sidechain-sustained-evidence requires --native and --sidechain.")
    if args.instrument_preset_map_fallback and (not args.instrument_preset_map_evidence
            or not re.fullmatch(r"[0-9a-f]{64}", args.instrument_preset_map_fallback[1])):
        parser.error("--instrument-preset-map-fallback requires --instrument-preset-map-evidence and a reviewed SHA-256")
    if args.instrument_preset_map_live and not args.instrument_preset_map_fallback:
        parser.error("--instrument-preset-map-live requires --instrument-preset-map-fallback.")
    if args.instrument_preset_map_discovery and not args.instrument_preset_map_fallback:
        parser.error("--instrument-preset-map-discovery requires --instrument-preset-map-fallback.")
    if args.clap_ump and not args.ump_receiver:
        parser.error("--clap-ump requires --ump-receiver")
    if args.tools_native_save_peer_evidence and not args.tools_native_save_evidence:
        parser.error("--tools-native-save-peer-evidence requires --tools-native-save-evidence.")
    if not __debug__:
        parser.error("Run without Python optimization.")
    node = shutil.which("node")
    if not node:
        parser.error("The reference checks require Node.js on PATH.")
    env = os.environ.copy()
    if args.python_site:
        site = args.python_site.resolve(strict=True)
        if not (site / "ostf_sdk/__init__.py").is_file():
            parser.error("--python-site must contain the installed ostf_sdk package.")
        env.update(PYTHONPATH=str(site), OSTF_TEST_INSTALLED_PYTHON=str(site))
    if args.npm:
        npm = args.npm.resolve(strict=True)
        if not (npm / "dist/index.js").is_file():
            parser.error("--npm must contain the built SDK entry point.")
        env["OSTF_TEST_INSTALLED_NPM"] = str(npm)
    env["PYTHONIOENCODING"] = "utf-8"
    env.pop("PYTHONOPTIMIZE", None)
    native = args.native.resolve(strict=True) if args.native else None
    mpe_receiver = args.mpe_receiver.resolve(strict=True) if args.mpe_receiver else None
    mpe_player = args.mpe_player.resolve(strict=True) if args.mpe_player else None
    soundfont_library = args.soundfont_library.resolve(strict=True) if args.soundfont_library else None
    ump_receiver = args.ump_receiver.resolve(strict=True) if args.ump_receiver else None
    clap = tuple(path.resolve(strict=True) for path in args.clap) if args.clap else None
    note_module = args.clap_notes.resolve(strict=True) if args.clap_notes else None
    clap_ump = tuple(path.resolve(strict=True) for path in args.clap_ump) if args.clap_ump else None
    baseline = args.baseline.resolve()
    output = args.output.resolve()
    output.mkdir()
    runner = Acceptance(output, node, env)

    def py(script, *arguments):
        return Step("python", HERE / script, arguments)

    def js(script, *arguments):
        return Step("javascript", HERE / script, arguments)

    def tools(script, *arguments):
        return Step("python", TOOLS / script, arguments)

    runner.check("offline-graphs", "Capability refusal and exact Float64 graph PCM",
                 (py("check-adoption.py"), js("check-adoption.mjs")), compare=True)
    tool_files = output / "tools"
    report = output / "tools.json"
    tool_omission = "The separate Editing Profile job covers Tools." if args.omit_tools else None
    companion_commit = ("--source-commit", args.source_commit) if args.source_commit else ()
    runner.check("tools-editing", "Reference JavaScript and Python hosts with a common Tool over framed standard I/O",
                 (Step("python", TOOLS / "check.py",
                       (*TOOL_CASES, *companion_commit, "--jobs", "2", "--progress", "--evidence", report, "--artifacts", tool_files),
                       timeout_seconds=600),
                  tools("check.py", *TOOL_CASES, *companion_commit, "--verify-evidence", report, "--artifacts", tool_files)),
                 unavailable=tool_omission)
    companion_files = output / "tools-companion"
    runner.check("tools-companion", "OSTFP companion dependencies, concurrent saves and read-only evidence replay",
                 (tools("check_companion_edits.py", "--artifacts", companion_files, *companion_commit),
                  tools("check_companion_edits.py", "--verify", companion_files, "--summary", *companion_commit)),
                 unavailable=tool_omission)
    split_audio_files = output / "tools-split-audio"
    runner.check("tools-split-audio", "Paired host OSTFP note split, bound PCM preservation and stale audio replacement",
                 (tools("check_split_package_audio.py", split_audio_files, "--javascript"),
                  tools("check_split_package_audio.py", split_audio_files, "--verify", "--javascript")),
                 compare=True, unavailable=tool_omission)
    archive_files = output / "tools-archive-edit"
    runner.check("tools-archive-edit", "Draft OSTFP save modes, exact retention, Undo and stale profile refusal",
                 (tools("check_archive_edit_acceptance.py", archive_files, *companion_commit),
                  tools("check_archive_edit_acceptance.py", archive_files, "--verify", *companion_commit)),
                 compare=True, unavailable=tool_omission)
    if runner.checks["tools-archive-edit"]["status"] == "pass":
        runner.checks["tools-archive-edit"]["sourceBound"] = args.source_commit is not None
    runner.check("tools-sqlite-revision-guard",
                 "Live reference Tool negotiation, concurrent SQLite Apply, history and fresh-process reopen",
                 (tools("test_sqlite_guarded_archive_host.py", "-v"),))
    discovery_files = output / "tools-startup"
    discovery_report = output / "tools-startup.json"
    adapter = TOOLS / "host-framed-adapter.py"
    runner.check("tools-discovery", "Descriptor discovery, startup refusals and retained capability negotiation",
                 (tools("check_draft_startup_adapter.py", *DISCOVERY_CASES, *companion_commit, "--host-adapter", sys.executable,
                        "--adapter-script", adapter, "--host-build", "Python reference adapter",
                        "--evidence", discovery_report, "--artifacts", discovery_files),
                  tools("check_draft_startup_adapter.py", *DISCOVERY_CASES, *companion_commit, "--verify-reference-packages",
                        "--adapter-script", adapter, "--verify-evidence", discovery_report, "--artifacts", discovery_files)),
                 unavailable=tool_omission)
    for name in ("tools-editing", "tools-discovery"):
        if runner.checks[name]["status"] == "pass":
            runner.checks[name]["replayRevision"] = 1
            runner.checks[name]["sourceBound"] = args.source_commit is not None
    midi = output / "midi-entry"
    runner.check("midi-entry", "Fixed-Visit Bank/Program and in-memory MIDI 1.0 and UMP mapping",
                 (py("check-midi-entry.py", midi), js("check-midi-entry.mjs", midi)))
    mpe = output / "mpe"
    runner.check("mpe-routing", "Stacked-note MPE planning and simulated member-channel receiver",
                 (py("check-mpe-adoption.py", mpe), js("check-mpe-adoption.mjs", mpe)))
    runner.check("mpe-native-receiver", "Offline member-channel MIDI to PCM, DSP reset and refusal",
                 (js("check-mpe-adoption.mjs", mpe, mpe_receiver),), depends=("mpe-routing",),
                 unavailable=None if mpe_receiver else "Supply the built standalone example with --mpe-receiver.")
    if mpe_player is not None:
        player_outputs = [output / f"mpe-player-{mode}" for mode in ("fast", "128", "512")]
        runner.check("mpe-file-player", "Independent MIDI file player with an authorized OSTFP SoundFont",
                     tuple(py("check-mpe-player.py", mpe, mpe_player, path, *options)
                           for path, options in zip(player_outputs, ((), ("--file-driver-block", 128),
                                                                     ("--file-driver-block", 512)), strict=True)),
                     depends=("mpe-routing",))
        record = runner.checks["mpe-file-player"]
        if record["status"] == "pass":
            reports = [json.loads((path / "report.json").read_bytes()) for path in player_outputs]
            measurement = [report["measuredChannelMajorPcmSha256"] for report in reports]
            if len(set(measurement)) != 1:
                record.update(status="fail", reason="Measured PCM differs between fast render and file driver periods.")
    note_rotation = output / "midi2-note-rotation"
    runner.check("midi2-note-rotation", "MIDI 2.0 Note Index reuse and independent release with Pitch 7.9",
                 (py("check-midi2-note-rotation.py", note_rotation), js("check-midi2-note-rotation.mjs", note_rotation)))
    runner.check("midi2-native-receiver", "Offline UMP-to-PCM, partition agreement, DSP reset and refusal",
                 (js("check-midi2-note-rotation.mjs", note_rotation, ump_receiver),),
                 depends=("midi2-note-rotation",),
                 unavailable=None if ump_receiver else "Supply the built standalone example with --ump-receiver.")
    runner.check("midi2-addressed-audition", "Two overlapping notes, addressed pressure and exact UMP replay after OSTFP reopen",
                 (py("check-addressed-note-ump-route.py", ump_receiver),),
                 depends=("midi2-native-receiver",),
                 unavailable=None if ump_receiver else "Supply the built standalone example with --ump-receiver.")
    addressed_clip = output / "addressed-audition.midi2"
    runner.check("midi2-addressed-clip", "MIDI 2.0 Clip File timing and UMP words reproduce the addressed audition",
                 (py("check-addressed-note-ump-route.py", "--write-clip", addressed_clip),
                  py("check-addressed-note-ump-route.py", ump_receiver, "--clip", addressed_clip)),
                 depends=("midi2-addressed-audition",),
                 unavailable=None if ump_receiver else "Supply the built standalone example with --ump-receiver.")
    runner.check("clap-ump-addressed-clip", "CLAP MIDI 2.0 note port, callback partitions and reopened Clip File PCM",
                 (py("check-addressed-note-ump-route.py", ump_receiver, "--clip", addressed_clip,
                     "--clap", *(clap_ump or ())),),
                 depends=("midi2-addressed-clip",),
                 unavailable=None if clap_ump else "Supply the built reference host and module with --clap-ump.")
    handoff = output / "ostfp-handoff"
    released = args.released_handoff_contract
    handoff_options = ("--released-reader",) if released else ("--with-missing-members", "--with-preset-playback")
    if args.retained_preview:
        handoff_options += ("--with-portable-replay",)
    scope = ("SDK 1.0 migration, retained sound, optional preset digest and required preset refusal"
             if released else "5.4 migration, retained sound, preset authorization and missing or changed dependencies")
    runner.check("ostfp-handoff", scope,
                 (py("check-ostfp-handoff.py", baseline, "--export", handoff, *handoff_options),
                  js("check-ostfp-handoff.mjs", handoff,
                     *(() if released else ("--python-reader", sys.executable,
                                            "--export-required-preview", output / "required-preset-peer.wav")))),
                 unavailable=None if baseline.is_file() else "Pinned 5.4 fixture is unavailable. Prepare the baseline.")
    if runner.checks["ostfp-handoff"]["status"] == "pass":
        runner.checks["ostfp-handoff"]["requiredReportFields"] = list(
            RELEASED_HANDOFF_FIELDS if released else HANDOFF_REPORT_FIELDS)
        if released:
            runner.checks["ostfp-handoff"]["readerContract"] = "sdk-1.0"
        else:
            expected = json.loads((handoff / "report.json").read_bytes())["requiredPresetPreview"]["wavSha256"]
            peer = identity(output / "required-preset-peer.wav")
            if peer["sha256"] != expected:
                runner.checks["ostfp-handoff"].update(status="fail", reason="The independently exported WAV differs.")
            else:
                runner.checks["ostfp-handoff"]["requiredPreviewPeer"] = peer
    if args.retained_preview:
        wave = output / "retained.wav"
        preset = handoff / "external-preset.bin"
        runner.check("retained-preview", "Exported WAV, PCM, optional preset, archive and exact handoff report identities",
                     (py("ostfp_handoff_preview.py", handoff / "handoff.ostfp", handoff / "report.json", wave,
                         "--channel", "source", "--start-tick", "0", "--duration-ticks", "960",
                         "--external-preset", preset),
                      js("check-ostfp-handoff.mjs", handoff, wave,
                         "--preview-report", output / "retained-preview-1.stdout", "--supplied-preset", preset)),
                     depends=("ostfp-handoff",))
        for name, (fixture, start_tick) in RETAINED_RENDER_CASES.items():
            portable = handoff / f"{fixture}.ostfp"
            receipt = handoff / f"{fixture}-report.json"
            exported = output / f"{name}.wav"
            refused = output / f"{name}-refused.wav"
            arguments = ("--channel", "source", "--start-tick", start_tick, "--check-portable-render", "--duration-ticks")
            preset_options = ()
            preset_refusals = ()
            supplied_assets = ()
            asset_verification = ()
            if name == REQUIRED_PRESET_RENDER:
                preset_options = ("--external-preset", preset)
                if runner.checks["retained-preview"]["status"] == "pass":
                    arguments = (*arguments[:-1], "--expected-archive-sha256", identity(portable)["sha256"],
                                 "--receipt-sha256", identity(receipt)["sha256"], arguments[-1])
                preset_refusals = (
                    Step("python", HERE / "ostfp_handoff_preview.py",
                         (portable, receipt, output / f"{name}-missing-preset.wav", *arguments, "960"), expected_exit=2),
                    Step("python", HERE / "ostfp_handoff_preview.py",
                         (portable, receipt, output / f"{name}-wrong-preset.wav", *arguments, "960",
                          "--external-preset", handoff / "wrong-external-preset.bin"), expected_exit=2),
                    Step("python", HERE / "ostfp_handoff_preview.py",
                         (portable, receipt, exported, *arguments, "960"), expected_exit=2),
                )
            if name == OPTIONAL_AUDIO_RENDER:
                files = optional_audio_files(handoff)
                supplied_assets = tuple(value for key, path in files.items() for value in ("--external-asset", key, path))
                asset_verification = optional_audio_verification(output, handoff)
                preset_refusals = (Step("python", HERE / "ostfp_handoff_preview.py",
                    (portable, receipt, exported, *arguments, "960", "--external-asset", "optional-audio",
                     files["optional-preset"], "--external-asset", "optional-preset", files["optional-preset"]),
                    expected_exit=2),)
            runner.check(name, f"{fixture}: reproduce saved PCM and refuse a one-tick coverage mismatch",
                         (py("ostfp_handoff_preview.py", portable, receipt, exported, *arguments, "960", *preset_options,
                             *supplied_assets),
                          Step("python", HERE / "ostfp_handoff_preview.py",
                               (portable, receipt, refused, *arguments, "961", *preset_options, *supplied_assets),
                               expected_exit=2),
                          *preset_refusals,
                          js("check-ostfp-handoff.mjs", handoff, exported, output / f"{name}-1.stdout", portable,
                             "--coverage-refusal", output / f"{name}-2.stdout", "--refused-wave", refused,
                             *preset_render_arguments(output, handoff, name, withdrawn=True), *asset_verification)),
                         depends=("retained-preview",))
            if name == REQUIRED_PRESET_RENDER and runner.checks[name]["status"] == "pass":
                runner.checks[name]["postRecoveryRefusal"] = True
            if asset_verification and runner.checks[name]["status"] == "pass":
                runner.checks[name]["externalAssetRefusal"] = True
    for evidence, render_name, captures in (
        (RETAINED_EFFECT_EVIDENCE, RETAINED_EFFECT_RENDER, args.retained_effect_reopen_evidence),
        (AUTOMATED_EFFECT_EVIDENCE, AUTOMATED_EFFECT_RENDER, args.automated_effect_reopen_evidence),
        (LINEAR_EFFECT_EVIDENCE, LINEAR_EFFECT_RENDER, args.linear_effect_reopen_evidence),
    ):
        if not captures:
            continue
        steps = ()
        if runner.checks[render_name]["status"] == "pass":
            archive, receipt, pin = retained_effect_inputs(output, render_name)
            reaper, transit = captures
            steps = (py(RETAINED_EFFECT_CHECKER, archive, receipt, reaper.resolve(), transit.resolve(),
                        "--receipt-sha256", pin, "--retain", output / evidence),)
        runner.check(evidence, "Two DAW scans, saved placements and reopened retained effect audio",
                     steps, depends=(render_name,))
    unavailable = None if native else "Supply the local C ABI library with --native."
    runner.check("native-processors", "C ABI gain, biquad, fixed delay, exact Float32 and optional sidechain",
                 (Step("python", NATIVE / "check_adoption_native.py",
                       (native, HERE / "adoption-vectors.json", *(("--sidechain",) if args.sidechain else ()))),),
                 unavailable=unavailable)
    sidechain_daw = args.sidechain_daw_evidence
    runner.check(SIDECHAIN_DAW_EVIDENCE, "Sidechain detector alignment, callback spans and PCM in two DAWs",
                 (py(SIDECHAIN_DAW_CHECKER, sidechain_daw.resolve(), output / "native-processors-1.stdout",
                     "--retain", output / SIDECHAIN_DAW_EVIDENCE),) if sidechain_daw else (),
                 depends=("native-processors",),
                 unavailable=None if sidechain_daw else "No live DAW sidechain captures supplied.")
    sustained_sidechain = args.sidechain_sustained_evidence
    runner.check(SUSTAINED_SIDECHAIN_DAW_EVIDENCE, "Sustained sidechain PCM and periods with a separate resource result",
                 (py(SIDECHAIN_DAW_CHECKER, sustained_sidechain.resolve(), output / "native-processors-1.stdout",
                     "--sustained", "--retain", output / SUSTAINED_SIDECHAIN_DAW_EVIDENCE),) if sustained_sidechain else (),
                 depends=("native-processors",),
                 unavailable=None if sustained_sidechain else "No sustained DAW sidechain captures supplied.")
    sidechain_formats = args.sidechain_format_evidence
    runner.check(SIDECHAIN_FORMAT_EVIDENCE, "Shared CLAP/VST3 routes and separate AU route and PCM capture",
                 (py(SIDECHAIN_FORMAT_CHECKER, sidechain_formats.resolve(),
                     "--retain", output / SIDECHAIN_FORMAT_EVIDENCE),) if sidechain_formats else (),
                 depends=("offline-graphs",),
                 unavailable=None if sidechain_formats else "No sidechain format captures supplied.")
    combined_sidechain = args.combined_sidechain_evidence
    runner.check(COMBINED_SIDECHAIN_EVIDENCE, "Three detector bindings, scoped edits and format-specific PCM in one OSTFP",
                 (py(SIDECHAIN_FORMAT_CHECKER, combined_sidechain.resolve(), "--combined",
                     "--retain", output / COMBINED_SIDECHAIN_EVIDENCE),) if combined_sidechain else (),
                 depends=("offline-graphs",),
                 unavailable=None if combined_sidechain else "No combined sidechain capture supplied.")
    projected_sidechain = args.combined_sidechain_daw_evidence
    runner.check(COMBINED_SIDECHAIN_DAW, "Two DAW callback and downstream captures tied to the combined OSTFP",
                 (py(SIDECHAIN_DAW_CHECKER, projected_sidechain.resolve(), "--format-report",
                     output / f"{COMBINED_SIDECHAIN_EVIDENCE}-1.stdout", "--retain", output / COMBINED_SIDECHAIN_DAW),)
                 if projected_sidechain else (),
                 depends=(COMBINED_SIDECHAIN_EVIDENCE,),
                 unavailable=None if projected_sidechain else "No combined OSTFP DAW projection captures supplied.")
    direct_sidechain = args.direct_sidechain_audition_evidence
    runner.check(DIRECT_SIDECHAIN_AUDITIONS, "Direct OSTFP routing and reference or measured PCM by format",
                 (py(DIRECT_SIDECHAIN_CHECKER, direct_sidechain.resolve(), "--retain", output / DIRECT_SIDECHAIN_AUDITIONS),)
                 if direct_sidechain else (), depends=("offline-graphs",),
                 unavailable=None if direct_sidechain else "No direct OSTFP audition captures supplied.")
    native_au = args.native_au_two_rate_evidence
    runner.check(NATIVE_AU_TWO_RATE, "macOS AU saved state and bit-exact block partitions at 44.1 and 48 kHz",
                 (py(DIRECT_SIDECHAIN_CHECKER, native_au.resolve(), *native_au_verification_args(args.source_commit),
                     "--retain", output / NATIVE_AU_TWO_RATE),) if native_au else (),
                 depends=("offline-graphs",), unavailable=None if native_au else "No two-rate native AU captures supplied.")
    recall = args.retained_native_recall_evidence
    runner.check(RETAINED_NATIVE_RECALL, "Two host scans, saved native state and exact offline gain renders",
                 (py(RETAINED_NATIVE_RECALL_CHECKER, recall.resolve(), "--retain", output / RETAINED_NATIVE_RECALL),)
                 if recall else (), unavailable=None if recall else "No native recall pair supplied.")
    automation = args.native_automation_recall_evidence
    runner.check(NATIVE_AUTOMATION_RECALL, "Native automation reopen, render PCM and observed callback partitions",
                 (py(NATIVE_AUTOMATION_RECALL_CHECKER, automation.resolve(), "--retain", output / NATIVE_AUTOMATION_RECALL),)
                 if automation else (), unavailable=None if automation else "No native automation capture supplied.")
    linear_playback = args.native_linear_playback_evidence
    runner.check(NATIVE_LINEAR_PLAYBACK, "96 kHz native gain with a separate converted capture refusal",
                 (py(NATIVE_LINEAR_PLAYBACK_CHECKER, linear_playback.resolve(), "--retain", output / NATIVE_LINEAR_PLAYBACK),)
                 if linear_playback else (), unavailable=None if linear_playback else "No 96 kHz native gain capture supplied.")
    instrument_recall = args.instrument_native_recall_evidence
    runner.check(INSTRUMENT_RECALL_EVIDENCE, "Two independent hosts recall authorized instrument state and offline audio",
                 (py(INSTRUMENT_RECALL_CHECKER, "--evidence", instrument_recall.resolve(),
                     "--retain", output / INSTRUMENT_RECALL_EVIDENCE),)
                 if instrument_recall else (), unavailable=None if instrument_recall else "No instrument state captures supplied.")
    sidechain_dawproject = args.sidechain_dawproject_evidence
    runner.check(SIDECHAIN_DAWPROJECT_EVIDENCE, "DAWproject import, sidechain route, Undo and reopen PCM",
                 (py(SIDECHAIN_DAWPROJECT_CHECKER, sidechain_dawproject.resolve(),
                     "--retain", output / SIDECHAIN_DAWPROJECT_EVIDENCE),) if sidechain_dawproject else (),
                 depends=("offline-graphs",), unavailable=None if sidechain_dawproject else "No DAWproject sidechain captures supplied.")
    native_sidechain_host = args.native_sidechain_host_evidence
    runner.check(NATIVE_SIDECHAIN_HOST_EVIDENCE, "Native host import, sidechain route, Undo and reopen PCM",
                 (py(NATIVE_SIDECHAIN_HOST_CHECKER, native_sidechain_host.resolve(),
                     "--retain", output / NATIVE_SIDECHAIN_HOST_EVIDENCE),) if native_sidechain_host else (),
                 depends=("offline-graphs",), unavailable=None if native_sidechain_host else "No native host captures supplied.")
    native_sidechain_live = args.native_sidechain_live_evidence
    runner.check(NATIVE_SIDECHAIN_LIVE_EVIDENCE, "Native host routing, timeline-aligned master and process PCM",
                 (py(NATIVE_SIDECHAIN_LIVE_CHECKER, native_sidechain_live.resolve(),
                     "--retain", output / NATIVE_SIDECHAIN_LIVE_EVIDENCE),) if native_sidechain_live else (),
                 depends=("offline-graphs",), unavailable=None if native_sidechain_live else "No live native host captures supplied.")
    native_sidechain_blocks = args.native_sidechain_block_evidence
    runner.check(NATIVE_SIDECHAIN_BLOCK_EVIDENCE, "Native host sidechain PCM across two observed block partitions",
                 (py(NATIVE_SIDECHAIN_BLOCK_CHECKER, native_sidechain_blocks.resolve(),
                     "--retain", output / NATIVE_SIDECHAIN_BLOCK_EVIDENCE),) if native_sidechain_blocks else (),
                 depends=("offline-graphs",), unavailable=None if native_sidechain_blocks else "No native host block pair supplied.")
    sidechain_process = args.windows_sidechain_process_evidence
    runner.check(SIDECHAIN_PROCESS_EVIDENCE, "Windows Debug CLAP and VST3 reference callback resources",
                 (py(SIDECHAIN_PROCESS_CHECKER, *sidechain_process_args(sidechain_process.resolve(), args.source_commit),
                     "--retain", output / SIDECHAIN_PROCESS_EVIDENCE),) if sidechain_process else (),
                 unavailable=None if sidechain_process else "No Windows callback artifact supplied.")
    vst3_host_pair = args.vst3_sidechain_host_pair
    runner.check(VST3_HOST_EXPORT_PAIR, "Two native hosts' fixed-rate offline VST3 exports and peer Undo",
                 (py(VST3_HOST_EXPORT_CHECKER, vst3_host_pair.resolve(),
                     "--retain", output / VST3_HOST_EXPORT_PAIR),) if vst3_host_pair else (),
                 depends=("offline-graphs",), unavailable=None if vst3_host_pair else "No VST3 host export pair supplied.")
    vst3_playback = args.vst3_sidechain_playback
    runner.check(VST3_PLAYBACK, "VST3 processor timing and exact PCM during software playback at two rates",
                 (py(VST3_PLAYBACK_CHECKER, vst3_playback.resolve(),
                     "--retain", output / VST3_PLAYBACK),) if vst3_playback else (),
                 unavailable=None if vst3_playback else "No VST3 software playback capture supplied.")
    marked_wasapi = args.vst3_sidechain_marked_wasapi
    runner.check(VST3_MARKED_WASAPI, "Retained intact and shifted digital loopback observations with VST3",
                 (py(VST3_MARKED_WASAPI_CHECKER, marked_wasapi.resolve(),
                     "--retain", output / VST3_MARKED_WASAPI),) if marked_wasapi else (),
                 unavailable=None if marked_wasapi else "No marked VST3 WASAPI capture pair supplied.")
    marked_hosts = args.vst3_sidechain_marked_wasapi_hosts
    runner.check(VST3_MARKED_WASAPI_HOSTS, "Two marked VST3 WASAPI hosts and a separate start fade",
                 (py(VST3_MARKED_WASAPI_CHECKER, marked_hosts.resolve(), "--two-hosts",
                     "--retain", output / VST3_MARKED_WASAPI_HOSTS),) if marked_hosts else (),
                 unavailable=None if marked_hosts else "No marked VST3 WASAPI host comparison supplied.")
    clap_marked_hosts = args.clap_sidechain_marked_wasapi_hosts
    runner.check(CLAP_MARKED_WASAPI_HOSTS, "Two marked CLAP WASAPI hosts with matching process and endpoint captures",
                 (py(CLAP_MARKED_WASAPI_CHECKER, clap_marked_hosts.resolve(),
                     "--retain", output / CLAP_MARKED_WASAPI_HOSTS),) if clap_marked_hosts else (),
                 unavailable=None if clap_marked_hosts else "No marked CLAP WASAPI host comparison supplied.")
    clap_callbacks = args.clap_sidechain_device_callback_hosts
    runner.check(CLAP_DEVICE_CALLBACK_HOSTS, "Two CLAP device hosts with matching PCM and calibrated callback windows",
                 (py(CLAP_MARKED_WASAPI_CHECKER, clap_callbacks.resolve(), "--callbacks",
                     "--retain", output / CLAP_DEVICE_CALLBACK_HOSTS),) if clap_callbacks else (),
                 unavailable=None if clap_callbacks else "No CLAP device callback pair supplied.")
    clap_stereo = args.clap_stereo_processor_host_pair
    runner.check(CLAP_STEREO_PROCESSOR_PAIR, "Saved stereo DSP graph and two calibrated 44.1 kHz CLAP processor windows",
                 (py(CLAP_STEREO_PROCESSOR_CHECKER, clap_stereo.resolve(),
                     "--retain", output / CLAP_STEREO_PROCESSOR_PAIR),) if clap_stereo else (),
                 unavailable=None if clap_stereo else "No stereo CLAP processor pair supplied.")
    pressure_device = args.instrument_pressure_device_playback
    runner.check(INSTRUMENT_DEVICE_PRESSURE, "Independent device playback with isolated expression and delivery loss",
                 (py(INSTRUMENT_DEVICE_PRESSURE_CHECKER, pressure_device.resolve(),
                     "--retain", output / INSTRUMENT_DEVICE_PRESSURE),) if pressure_device else (),
                 unavailable=None if pressure_device else "No instrument pressure device playback supplied.")
    vst3_device_ids = args.vst3_native_id_device_playback
    runner.check(VST3_DEVICE_IDS, "Overlapping native VST3 IDs, digital playback and fresh project reopen",
                 (py(VST3_DEVICE_IDS_CHECKER, vst3_device_ids.resolve(),
                     "--retain", output / VST3_DEVICE_IDS),) if vst3_device_ids else (),
                 unavailable=None if vst3_device_ids else "No VST3 native ID device playback supplied.")
    vst3_restart = args.vst3_native_id_device_restart
    runner.check(VST3_DEVICE_RESTART, "Stop and restart the same VST3 instrument in two DAWs",
                 (py(VST3_DEVICE_RESTART_CHECKER, vst3_restart.resolve(),
                     "--retain", output / VST3_DEVICE_RESTART),) if vst3_restart else (),
                 unavailable=None if vst3_restart else "No live VST3 restart evidence supplied.")
    vst3_callback_restart = args.vst3_native_id_callback_restart
    runner.check(VST3_CALLBACK_RESTART, "Restart note identity, timing and PCM at the VST3 processor output",
                 (py(VST3_DEVICE_RESTART_CHECKER, vst3_callback_restart.resolve(), "--callback-only",
                     "--retain", output / VST3_CALLBACK_RESTART),) if vst3_callback_restart else (),
                 unavailable=None if vst3_callback_restart else "No VST3 callback restart evidence supplied.")
    vst3_prepared_seek = args.vst3_native_id_prepared_seek
    runner.check(VST3_PREPARED_SEEK, "Prepared VST3 note state and continuous PCM at two sample rates",
                 (py(VST3_PREPARED_SEEK_CHECKER, vst3_prepared_seek.resolve(),
                     "--retain", output / VST3_PREPARED_SEEK),) if vst3_prepared_seek else (),
                 unavailable=None if vst3_prepared_seek else "No prepared VST3 seek evidence supplied.")
    vst3_live_handoff = args.vst3_native_id_live_handoff
    runner.check(VST3_LIVE_HANDOFF, "Prepared VST3 handoffs during DAW playback with digital loopback",
                 (py(VST3_LIVE_HANDOFF_CHECKER, vst3_live_handoff.resolve(),
                     "--retain", output / VST3_LIVE_HANDOFF),) if vst3_live_handoff else (),
                 unavailable=None if vst3_live_handoff else "No VST3 live handoff evidence supplied.")
    vst3_host_seek = args.vst3_native_id_host_seek
    runner.check(VST3_HOST_SEEK, "DAW-authored transport discontinuities and superseded VST3 preparation",
                 (py(VST3_HOST_SEEK_CHECKER, vst3_host_seek.resolve(),
                     "--retain", output / VST3_HOST_SEEK),) if vst3_host_seek else (),
                 unavailable=None if vst3_host_seek else "No DAW-authored VST3 seek evidence supplied.")
    vst3_host_seek_master = args.vst3_native_id_host_seek_master
    runner.check(VST3_HOST_SEEK_MASTER, "Simultaneous DAW master and WASAPI with three device buffer sizes",
                 (py(VST3_HOST_SEEK_MASTER_CHECKER, vst3_host_seek_master.resolve(),
                     "--retain", output / VST3_HOST_SEEK_MASTER),) if vst3_host_seek_master else (),
                 unavailable=None if vst3_host_seek_master else "No simultaneous DAW master evidence supplied.")
    seek = output / "transport-seek"
    runner.check("native-transport", "C ABI offline timing, gain automation, delay, bypass, reset and tail",
                 (Step("python", NATIVE / "check_transport_seek.py", (native, HERE, "--export", seek)),
                  js("check-transport-seek.mjs", seek)), unavailable=unavailable)
    runner.check(SAVED_GAIN_SERIES, "Saved gain steps, tempo and sample boundaries, C ABI filter and delay",
                 (py(SAVED_GAIN_SERIES_CHECKER, native, "--export", output / SAVED_GAIN_SERIES),),
                 unavailable=unavailable, depends=("native-processors",))
    callback_evidence = args.saved_gain_callback_evidence
    runner.check(SAVED_GAIN_CALLBACKS, "Saved-gain block clocks and exact PCM from independent DAW captures",
                 (py(SAVED_GAIN_CALLBACKS_CHECKER, output / SAVED_GAIN_SERIES, callback_evidence.resolve(),
                     "--retain", output / SAVED_GAIN_CALLBACKS),) if callback_evidence else (),
                 depends=(SAVED_GAIN_SERIES,),
                 unavailable=None if callback_evidence else "No saved-gain callback captures supplied.")
    rate_control_evidence = args.saved_gain_rate_control_evidence
    runner.check(SAVED_GAIN_RATE_CONTROLS, "Saved-gain callback PCM and same-route shared-endpoint rate controls",
                 (py(SAVED_GAIN_RATE_CONTROLS_CHECKER, output / SAVED_GAIN_SERIES, rate_control_evidence.resolve(),
                     "--retain", output / SAVED_GAIN_RATE_CONTROLS),) if rate_control_evidence else (),
                 depends=(SAVED_GAIN_SERIES,),
                 unavailable=None if rate_control_evidence else "No saved-gain shared-endpoint captures supplied.")
    unavailable = None if clap else "Supply the local reference host and CLAP module with --clap."
    state = output / "instrument"
    runner.check("clap-state", "CLAP reference instrument restore, state bytes and audition PCM",
                 (py("check-instrument-preset-transfer.py", *(clap or ()), state),
                  js("check-instrument-preset-transfer.mjs", state, "--require-external-recall")), unavailable=unavailable)
    patch_report = output / "patch-report.json"
    runner.check("clap-patch-map", "CLAP reference receiver and explicit Bank/Program map",
                 (py("check-midi-patch-map.py", midi, state / "matching.ostfp", *(clap or ()), patch_report),
                  js("check-midi-patch-map.mjs", midi, state / "matching.ostfp", patch_report)),
                 depends=("midi-entry", "clap-state"), unavailable=unavailable)
    if soundfont_library is not None:
        saved, reopened = output / "soundfont-patch-map", output / "soundfont-patch-reopened"
        runner.check("soundfont-patch-map", "Verified external preset selection and fresh-process PCM replay",
                     (py("check-soundfont-patch-handoff.py", midi / "explicit.ostfp", soundfont_library, saved),
                      py("check-soundfont-patch-handoff.py", saved, soundfont_library, reopened, "--replay-saved"),
                      js("check-soundfont-patch-handoff.mjs", saved, reopened)), depends=("midi-entry",))
    runner.check("clap-native-notes", "CLAP stacked-note identity, scoped cancellation and independent PCM",
                 (py("check-clap-note-adoption.py", clap[0] if clap else None, note_module,
                     "--export", output / "clap-notes"),),
                 unavailable=None if note_module else "Supply the native-note CLAP module with --clap-notes.")
    native_transfer = output / "clap-native-transfer"
    runner.check("clap-native-transfer", "Saved OSTFP instrument state and regenerated note plan with exact recall PCM",
                 (py("check-instrument-preset-transfer.py", clap[0] if clap else None, note_module, native_transfer,
                     "--native-notes"),
                  js("check-instrument-preset-transfer.mjs", native_transfer, "--native-notes", "--require-native-pcm",
                     "--require-external-recall")),
                 depends=("clap-native-notes",))
    graph_evidence = args.clap_graph_evidence
    for case in CLAP_GRAPH_EVIDENCE:
        name = f"clap-graph-{case}"
        runner.check(name, f"Recorded CLAP {case} callback and PCM observation, replayed without the host",
                     (py("replay-basic-graph-callback.py", case, graph_evidence.resolve() / case,
                         "--retain", output / name),) if graph_evidence else (),
                     unavailable=None if graph_evidence else "No Basic Graph host capture supplied.")
    for (name, option), pair in zip(CLAP_GRAPH_PAIRS.items(), (args.clap_graph_host_pair, args.clap_graph_rate_pair),
                                    strict=True):
        steps = ()
        if pair:
            first, second = (path.resolve() for path in pair)
            steps = (py("replay-basic-graph-callback.py", "timeline", first, option, second,
                        "--retain", output / name),)
        runner.check(name, "Recorded Basic Graph timeline, PCM and callback-period comparison",
                     steps, unavailable=None if pair else "No Basic Graph timeline pair supplied.")
    addressed = args.addressed_note_route_evidence
    runner.check(ADDRESSED_ROUTE_EVIDENCE, "Addressed MPE expression and native CLAP refusal after reopen",
                 (py("check-addressed-note-mpe-route.py", "--evidence", addressed.resolve(),
                     "--retain", output / ADDRESSED_ROUTE_EVIDENCE),) if addressed else (),
                 unavailable=None if addressed else "No addressed-note route comparison supplied.")
    isolation = args.dual_mpe_isolation_evidence
    runner.check(DUAL_MPE_ISOLATION_EVIDENCE, "Saved gates, unrelated MIDI and addressed pressure refusal",
                 (py("check-addressed-note-mpe-route.py", "--isolation-evidence", isolation.resolve(),
                     "--retain", output / DUAL_MPE_ISOLATION_EVIDENCE),) if isolation else (),
                 unavailable=None if isolation else "No dual MPE route isolation capture supplied.")
    contrast = args.clap_ump_contrast_evidence
    runner.check(UMP_CONTRAST_EVIDENCE, "Reference CLAP UMP delivery and independent absent-delivery control",
                 (py("check-addressed-note-ump-capture.py", "--contrast", contrast.resolve(),
                     "--retain", output / UMP_CONTRAST_EVIDENCE),) if contrast else (),
                 unavailable=None if contrast else "No CLAP UMP delivery contrast supplied.")
    midi1_control = args.midi1_callback_control
    runner.check(MIDI1_CALLBACK_CONTROL, "Native MIDI 1.0 observations before and after project reopen",
                 (py("check-addressed-note-ump-capture.py", "--midi1-control", midi1_control.resolve(),
                     "--retain", output / MIDI1_CALLBACK_CONTROL),) if midi1_control else (),
                 unavailable=None if midi1_control else "No MIDI 1.0 callback control supplied.")
    ump_callbacks = args.ump_callback_reopen_evidence
    runner.check(UMP_CALLBACK_REOPEN_EVIDENCE, "Saved Clip File and bound MIDI 2.0 callback observations",
                 (py("check-addressed-note-ump-capture.py", "--reopen-evidence", ump_callbacks.resolve(),
                     "--retain", output / UMP_CALLBACK_REOPEN_EVIDENCE),) if ump_callbacks else (),
                 unavailable=None if ump_callbacks else "No bound MIDI 2.0 native callback pair supplied.")
    ump_reopen = args.ump_file_reopen_evidence
    runner.check(UMP_FILE_REOPEN_EVIDENCE, "Independent native save with MIDI 2.0 export loss diagnostics and address control",
                 (py("check-addressed-ump-file-reopen.py", "--evidence", ump_reopen.resolve(),
                     "--retain", output / UMP_FILE_REOPEN_EVIDENCE, "--packet-losses"),) if ump_reopen else (),
                 unavailable=None if ump_reopen else "No independent MIDI 2.0 export pair supplied.")
    preset_map = args.instrument_preset_map_evidence
    runner.check(PRESET_MAP_EVIDENCE, "Saved draft bindings, offline audition and pre-load refusals",
                 (py("check-instrument-preset-map-evidence.py", "--evidence", preset_map.resolve(),
                     "--retain", output / PRESET_MAP_EVIDENCE),) if preset_map else (),
                 unavailable=None if preset_map else "No reference preset-map audition supplied.")
    preset_fallback = args.instrument_preset_map_fallback
    preset_discovery = args.instrument_preset_map_discovery
    discovery_options = ("--discovery", preset_discovery.resolve()) if preset_discovery else ()
    runner.check(PRESET_FALLBACK_EVIDENCE, "Mapped fallback freeze and exact DAW renders before and after reopen",
                 (js("check-instrument-preset-map-fallback.mjs", "--evidence", output / PRESET_MAP_EVIDENCE,
                     "--handoff", Path(preset_fallback[0]).resolve(), "--receipt-sha256", preset_fallback[1],
                     "--retain", output / PRESET_FALLBACK_EVIDENCE, *discovery_options),) if preset_fallback else (),
                 depends=(PRESET_MAP_EVIDENCE,),
                 unavailable=None if preset_fallback else "No saved preset fallback supplied.")
    preset_live = args.instrument_preset_map_live
    runner.check(PRESET_LIVE_EVIDENCE, "Live preset fallback, stale refusal and restoration in two DAWs",
                 (py("check-instrument-preset-map-live.py", output / PRESET_MAP_EVIDENCE, output / PRESET_FALLBACK_EVIDENCE,
                     "--receipt-sha256", preset_fallback[1], "--suite", *(path.resolve() for path in preset_live),
                     "--retain", output / PRESET_LIVE_EVIDENCE),) if preset_live else (),
                 depends=(PRESET_FALLBACK_EVIDENCE,),
                 unavailable=None if preset_live else "No pair of verified live preset captures supplied.")
    notation_evidence = args.notation_repeat_evidence
    frozen_evidence = args.frozen_track_receive_evidence
    runner.check(FROZEN_TRACK_EVIDENCE, "Two saved mixed native and retained-audio routes with exact PCM",
                 (py(FROZEN_TRACK_CHECKER, Path(frozen_evidence[0]).resolve(), "--review-sha256", frozen_evidence[1],
                     "--retain", output / FROZEN_TRACK_EVIDENCE),) if frozen_evidence else (),
                 unavailable=None if frozen_evidence else "No mixed frozen-track capture supplied.")
    frozen_restore = args.frozen_restore_routes_evidence
    runner.check(FROZEN_RESTORE_EVIDENCE, "Reviewed frozen-track restore outcomes and retained audio",
                 (py(FROZEN_RESTORE_CHECKER, Path(frozen_restore[0]).resolve(), "--suite-sha256", frozen_restore[1],
                     "--retain", output / FROZEN_RESTORE_EVIDENCE),) if frozen_restore else (),
                 unavailable=None if frozen_restore else "No frozen-track restore captures supplied.")
    runner.check(NOTATION_REPEAT_EVIDENCE, "Two DAW saves and reopens with repeat renders at 44.1 and 48 kHz",
                 (py(NOTATION_REPEAT_CHECKER, "--suite", notation_evidence.resolve(),
                     "--retain", output / NOTATION_REPEAT_EVIDENCE),) if notation_evidence else (),
                 unavailable=None if notation_evidence else "No two-rate notation repeat capture supplied.")
    dawproject_evidence = args.dawproject_reopen_evidence
    runner.check(DAWPROJECT_REOPEN_EVIDENCE, "Two native saves and reopens of the same direct DAWproject import",
                 (py(DAWPROJECT_REOPEN_CHECKER, dawproject_evidence.resolve(),
                     "--retain", output / DAWPROJECT_REOPEN_EVIDENCE),) if dawproject_evidence else (),
                 unavailable=None if dawproject_evidence else "No direct DAWproject reopen suite supplied.")
    if args.two_region_native_evidence:
        steps = ()
        if runner.checks[OPTIONAL_AUDIO_RENDER]["status"] == "pass":
            steps = (py(TWO_REGION_NATIVE_CHECKER,
                        *two_region_native_args(handoff, args.two_region_native_evidence.resolve()),
                        "--retain", output / TWO_REGION_NATIVE_EVIDENCE),)
        runner.check(TWO_REGION_NATIVE_EVIDENCE, "Two native saves, clip placement, Undo and complete retained renders",
                     steps, depends=(OPTIONAL_AUDIO_RENDER,))
    retained_dawproject = args.retained_dawproject_evidence
    retained_peer = ("--peer", args.retained_dawproject_peer.resolve()) if args.retained_dawproject_peer else ()
    runner.check(RETAINED_DAWPROJECT_EVIDENCE, "Direct DAWproject import, Undo, native media and reopened PCM",
                 (py(RETAINED_DAWPROJECT_CHECKER, retained_dawproject.resolve(), *retained_peer,
                     *retained_review, "--retain", output / RETAINED_DAWPROJECT_EVIDENCE),) if retained_dawproject else (),
                 unavailable=None if retained_dawproject else "No retained-audio DAWproject capture supplied.")
    for name, evidence in ((NATIVE_SAVE_EVIDENCE, args.tools_native_save_evidence),
                           (NATIVE_SAVE_PEER, args.tools_native_save_peer_evidence)):
        retained = output / name
        runner.check(name, "Recorded independent native save, stale-state refusal and separate OSTFP export",
                     (tools("replay_native_save_export.py", evidence.resolve(), "--retain", retained),
                      tools("replay_native_save_export.py", retained)) if evidence else (),
                     unavailable=None if evidence else "No independent native save capture supplied.")
    runner.check(NATIVE_SAVE_COMPARISON, "Same standalone OSTFP bytes and edit across two independent saves",
                 (tools("replay_native_save_export.py", output / NATIVE_SAVE_EVIDENCE, "--peer", output / NATIVE_SAVE_PEER),),
                 depends=(NATIVE_SAVE_EVIDENCE, NATIVE_SAVE_PEER),
                 unavailable=None if args.tools_native_save_peer_evidence else "No second native save capture supplied.")
    key_bridge = args.tools_native_key_bridge_evidence
    retained_bridge = output / NATIVE_KEY_BRIDGE_EVIDENCE
    runner.check(NATIVE_KEY_BRIDGE_EVIDENCE, "Native bounded key edit, stale bridge refusal and committed revision",
                 (tools(NATIVE_KEY_BRIDGE_CHECKER, *(path.resolve() for path in key_bridge),
                        "--retain-bridge", retained_bridge),
                  tools(NATIVE_KEY_BRIDGE_CHECKER, retained_bridge / "transit", retained_bridge / "reaper",
                        "--require-bridge")) if key_bridge else (),
                 unavailable=None if key_bridge else "No native key bridge capture pair supplied.")
    for name, embedded in ((EMBEDDED_HISTORY_EVIDENCE, args.tools_embedded_history_evidence),
                           (EMBEDDED_HISTORY_PEER, args.tools_embedded_history_peer)):
        retained = output / name
        runner.check(name, "Embedded OSTFP and native notes share an observed Undo and Redo history",
                     (tools("replay_embedded_archive_history.py", embedded.resolve(), "--retain", retained),
                      tools("replay_embedded_archive_history.py", retained)) if embedded else (),
                     unavailable=None if embedded else "No embedded archive history capture supplied.")
    runner.check(EMBEDDED_HISTORY_COMPARISON, "Same embedded OSTFP edit, Undo, Redo and branch across two recorded hosts",
                 (tools("replay_embedded_archive_history.py", output / EMBEDDED_HISTORY_EVIDENCE,
                        "--peer", output / EMBEDDED_HISTORY_PEER),),
                 depends=(EMBEDDED_HISTORY_EVIDENCE, EMBEDDED_HISTORY_PEER),
                 unavailable=None if args.tools_embedded_history_peer else "No second embedded archive history capture supplied.")
    sync = args.tools_project_sync_evidence
    retained_sync = output / PROJECT_SYNC_EVIDENCE
    runner.check(PROJECT_SYNC_EVIDENCE, "Recorded native Tool wire, Project Sync revisions and host transactions",
                 (tools(PROJECT_SYNC_CHECKER, *(path.resolve() for path in sync), "--retain", retained_sync),
                  tools(PROJECT_SYNC_CHECKER, *project_sync_inputs(retained_sync))) if sync else (),
                 unavailable=None if sync else "No audited Project Sync capture supplied.")
    editors = args.tools_native_two_editors_evidence
    retained_editors = output / TWO_EDITORS_EVIDENCE
    runner.check(TWO_EDITORS_EVIDENCE, "Recorded edit grants, revision conflicts and native Undo, Redo and reopen",
                 (tools(TWO_EDITORS_CHECKER, editors.resolve(), "--retain", retained_editors),
                  tools(TWO_EDITORS_CHECKER, retained_editors)) if editors else (),
                 unavailable=None if editors else "No audited two-editor capture supplied.")
    guarded_apply = args.tools_guarded_archive_apply_evidence
    retained_guard = output / GUARDED_APPLY_EVIDENCE
    guard_commands = ()
    if guarded_apply:
        capture, pin = guarded_apply
        guard_commands = (
            tools(GUARDED_APPLY_CHECKER, Path(capture).resolve(), "--manifest-sha256", pin, "--retain", retained_guard),
            tools(GUARDED_APPLY_CHECKER, retained_guard, "--manifest-sha256", pin),
        )
    runner.check(GUARDED_APPLY_EVIDENCE, "Recorded guarded archive preview and Apply compatibility decisions",
                 guard_commands, unavailable=None if guarded_apply else "No reviewed guarded Apply capture supplied.")
    if runner.checks[GUARDED_APPLY_EVIDENCE]["status"] == "pass":
        runner.checks[GUARDED_APPLY_EVIDENCE]["manifestSha256"] = pin
    for name, capture, scope in (
        ("vst3-address-fallback-evidence", args.vst3_address_evidence,
         "Recorded address fallback, native-ID refusal, ambiguity refusal and exact reopen"),
        ("vst3-native-id-evidence", args.vst3_native_evidence,
         "Recorded host-clock adapter native IDs, note-scoped Volume and exact reopen"),
        ("vst3-tuning-evidence", args.vst3_tuning_evidence,
         "Recorded host-clock adapter native IDs, note-scoped Tuning and exact reopen"),
        ("vst3-tuning-pair-evidence", args.vst3_tuning_pair,
         "Recorded host-clock adapter Tuning and reopened PCM in two hosts"),
        (VST3_SCORE_TUNING_PAIR_EVIDENCE, args.vst3_score_tuning_pair,
         "Score-derived Tuning, restored adapter state and PCM in two hosts"),
    ):
        script, retained, options = VST3_EVIDENCE[name]
        runner.check(name, scope, (py(script, capture.resolve(), *options, "--retain", output / retained),) if capture else (),
                     unavailable=None if capture else "No matching host capture supplied.")
        record = runner.checks[name]
        if record["status"] == "pass":
            record["capabilities"] = json.loads((output / f"{name}-1.stdout").read_bytes())["capabilities"]
    clap_score = args.clap_score_tuning_evidence
    _, score_pair_directory, _ = VST3_EVIDENCE[VST3_SCORE_TUNING_PAIR_EVIDENCE]
    runner.check(CLAP_SCORE_TUNING_EVIDENCE, "Direct CLAP Score Tuning, independent note releases and PCM against VST3",
                 (py(CLAP_SCORE_TUNING_CHECKER, output / score_pair_directory, "--verify", clap_score.resolve(),
                     "--retain", output / CLAP_SCORE_TUNING_EVIDENCE),) if clap_score else (),
                 depends=(VST3_SCORE_TUNING_PAIR_EVIDENCE,),
                 unavailable=None if clap_score else "No direct CLAP Score Tuning capture supplied.")
    channel_bend = args.clap_channel_bend_evidence
    runner.check(CLAP_CHANNEL_BEND_EVIDENCE, "Host-authored MIDI 1.0 channel bend through CLAP after project reload",
                 (py(CLAP_CHANNEL_BEND_CHECKER, channel_bend.resolve(), "--retain",
                     output / CLAP_CHANNEL_BEND_EVIDENCE),) if channel_bend else (),
                 unavailable=None if channel_bend else "No host-authored CLAP channel bend capture supplied.")
    contrast = args.clap_bend_delivery_contrast
    runner.check(CLAP_BEND_CONTRAST_EVIDENCE, "Saved MIDI preservation and observed loss of addressed CLAP playback",
                 (py(CLAP_BEND_CONTRAST_CHECKER, contrast.resolve(), "--retain", output / CLAP_BEND_CONTRAST_EVIDENCE),)
                 if contrast else (),
                 unavailable=None if contrast else "No saved MIDI and CLAP delivery contrast supplied.")
    record = runner.checks[CLAP_BEND_CONTRAST_EVIDENCE]
    if record["status"] == "pass":
        recorded = json.loads((output / f"{CLAP_BEND_CONTRAST_EVIDENCE}-1.stdout").read_bytes())
        record["capabilities"] = recorded["capabilities"]

    binary_paths = {"portableDsp": native, "mpeReceiver": mpe_receiver, "mpeFilePlayer": mpe_player,
                    "soundfontLibrary": soundfont_library, "umpReceiver": ump_receiver,
                    "clapHost": clap[0] if clap else None,
                    "clapInstrument": clap[1] if clap else None, "clapNativeNotes": note_module}
    abi = None
    if runner.checks["native-processors"]["status"] == "pass":
        native_result = json.loads((output / "native-processors-1.stdout").read_bytes())
        abi = native_result["abiVersion"]
    matrix = {
        "version": 1,
        "sourceCommit": args.source_commit,
        "environment": {"os": platform.system(), "osRelease": platform.release(), "architecture": platform.machine(),
                        "python": platform.python_version(), "node": subprocess.check_output([node, "--version"], env=env).decode().strip()},
        "sdk": {"pythonInput": "installed" if env.get("OSTF_TEST_INSTALLED_PYTHON") else "interpreter",
                "javascriptInput": "installed" if env.get("OSTF_TEST_INSTALLED_NPM") else "checkout",
                "comparedVersion": runner.checks["offline-graphs"].get("sdkVersion")},
        "native": {"abiVersion": abi, "sidechainRequested": args.sidechain,
                   "binaries": {key: identity(path) for key, path in binary_paths.items() if path is not None}},
        "artifacts": artifacts(output),
        "checks": runner.checks,
        "outsideScope": ["third-party DAW acceptance beyond explicit evidence checks",
                         "real audio-device I/O beyond explicit evidence checks",
                         "real-time safety and callback deadlines", "general VST3 and AU adapter qualification",
                         "live MIDI delivery beyond explicit evidence checks"],
    }
    if distribution is not None:
        matrix["sdk"]["distribution"] = distribution
    if source_edition is not None:
        matrix["editionSource"] = source_edition
    with (output / "matrix.json").open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(matrix, stream, indent=2)
        stream.write("\n")
    for key, record in runner.checks.items():
        print(f"{record['status']:8} {key}")
    return int(any(record["status"] == "fail" for record in runner.checks.values()))


if __name__ == "__main__":
    sys.exit(main())
