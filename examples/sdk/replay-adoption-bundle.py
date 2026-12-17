# SPDX-License-Identifier: MIT
"""Replay the portable SDK adoption evidence from an extracted bundle."""

from argparse import ArgumentParser
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import BadZipFile

from adoption_bundle_inventory import check_archive, check_inventory, file_identity

ROOT = Path(__file__).resolve().parents[2]
TOOLS = Path("examples/sdk/tools-editing")
TOOL_CASES = ("--stdio-tool", "python", "--require-preview", "--require-preview-apply",
              "--require-preview-stale", "--require-undo-conflict", "--require-capability-refusal")
HOST_SEEK = {
    "vst3-native-id-host-seek": "check-vst3-host-seek-device.py",
    "vst3-native-id-host-seek-master": "check-vst3-host-seek-master.py",
}
STEREO_PAIR = {"clap-stereo-processor-host-pair": "replay-clap-stereo-host-pair.py"}
INSTRUMENT_PRESSURE = {"instrument-pressure-device-playback": "replay-instrument-pressure-device-playback.py"}
VST3_NATIVE_IDS = {"vst3-native-id-device-playback": "check-vst3-native-id-device.py"}
DAWPROJECT_NOTES = {"dawproject-note-acceptance": "replay-dawproject-note-acceptance.py"}


def replay_matrix_capture(root, names, run, base, inventory_format, checkers):
    manifest_name = base + "inventory.json"
    actual = {name for name in names if name.startswith(base)}
    if not actual:
        return None
    if manifest_name not in actual:
        raise ValueError(f"Capture evidence has no inventory: {base}")
    manifest = json.loads((root / manifest_name).read_bytes())
    checks = manifest["checks"]
    if manifest["format"] != inventory_format or checks.keys() != checkers.keys():
        raise ValueError(f"Unknown capture evidence inventory: {base}")
    expected_names = {manifest_name}
    for key, check in checks.items():
        report = f"{key}-1.stdout"
        files = check["files"]
        if (check["report"] != report or not isinstance(files, list) or report not in files
                or len(files) < 2 or any(not isinstance(name, str) for name in files) or len(set(files)) != len(files)
                or any(name != report and not name.startswith(key + "/") for name in files)):
            raise ValueError(f"Invalid file selection in capture evidence inventory: {base}")
        expected_names.update(base + name for name in files)
    if actual != expected_names:
        raise ValueError(f"Capture evidence is incomplete: {base}")
    for key, script in checkers.items():
        expected = json.loads((root / base / checks[key]["report"]).read_bytes())
        actual_report = json.loads(run(sys.executable, "-B", Path("examples/sdk") / script, base + key))
        if actual_report != expected:
            raise ValueError(f"The retained capture report differs: {key}")
    return list(checkers)


def distribution_binding(root, archive, distribution, names, wheel, npm_archive):
    report = json.loads(distribution.read_bytes())
    packages = {"pythonWheel": file_identity(wheel), "npmArchive": file_identity(npm_archive)}
    version = json.loads((root / "expected-adoption.json").read_bytes())["sdkVersion"]
    if report["sdkVersion"] != version or any(report[key] != value for key, value in packages.items()):
        raise ValueError("The acceptance ZIP SDK archives differ from the verified candidate distribution.")
    started, finished = (report["sourceCheckout"][phase] for phase in ("started", "finished"))
    if started != finished:
        raise ValueError("The candidate distribution checkout changed during verification.")
    return {"acceptanceArchive": check_archive(archive, root, names),
            "distributionReport": file_identity(distribution), "candidatePackages": packages,
            "candidateSourceCommit": started["commit"], "replayPlatform": platform.system()}


def replay(root, live_tools=False, *, archive=None, distribution=None, clap_sidechain=None,
           live_package_c=False, require_package_c_local_recovery=False, stereo_sidechain_library=None):
    names = check_inventory(root)
    if clap_sidechain and "examples/sdk/tools-editing/clap_sidechain_reference_host.py" not in names:
        raise ValueError("This acceptance bundle predates the CLAP sidechain waveform comparison.")
    if stereo_sidechain_library is not None and "evidence/stereo-processor-pair/inventory.json" not in names:
        raise ValueError("The C ABI comparison requires the bundled stereo processor pair.")
    packages = root / "packages"
    wheel, = sorted(packages.glob("ostf_sdk_development-*.whl"))
    archives = sorted(packages.glob("*.tgz"))
    npm = shutil.which("npm.cmd") if os.name == "nt" else shutil.which("npm")
    node = shutil.which("node")
    if not npm or not node or len(archives) != 3:
        raise ValueError("Replay requires Node.js, npm and the three bundled npm archives.")
    binding = None
    if archive is not None:
        npm_archive, = (entry for entry in archives if entry.name.startswith("ostf-sdk-development-"))
        binding = distribution_binding(root, archive, distribution, names, wheel, npm_archive)

    with TemporaryDirectory(prefix="ostf-adoption-") as temporary:
        work = Path(temporary)
        python_site = work / "python-site"
        node_site = work / "node"
        node_site.mkdir()
        npm_sdk = node_site / "node_modules/ostf-sdk-development"
        env = {**os.environ, "PYTHONPATH": str(python_site), "PYTHONNOUSERSITE": "1", "PYTHONDONTWRITEBYTECODE": "1",
               "OSTF_TEST_INSTALLED_PYTHON": str(python_site), "OSTF_TEST_INSTALLED_NPM": str(npm_sdk),
               "npm_config_cache": str(work / "npm-cache")}

        def run(*args, timeout=180):
            result = subprocess.run(list(map(str, args)), cwd=root, env=env, capture_output=True, timeout=timeout)
            if result.returncode:
                details = (result.stderr or result.stdout).decode("utf-8", errors="replace").strip()
                raise ValueError(f"{Path(args[0]).name} failed: {details[-3000:]}")
            return result.stdout

        run(sys.executable, "-B", "-m", "pip", "--isolated", "--disable-pip-version-check", "install",
            "--no-index", "--no-deps", "--no-compile", "--target", python_site, wheel)
        run(npm, "install", *archives, "--prefix", node_site, "--offline", "--ignore-scripts",
            "--no-audit", "--no-fund", "--no-save", "--no-package-lock")
        python_adoption = json.loads(run(sys.executable, "-B", "examples/sdk/check-adoption.py"))
        javascript_adoption = json.loads(run(node, "examples/sdk/check-adoption.mjs"))
        expected = json.loads((root / "expected-adoption.json").read_bytes())
        if python_adoption != expected or javascript_adoption != expected:
            raise ValueError("The installed SDKs did not reproduce the capability and DSP report.")
        matrix = run(sys.executable, "-B", "examples/sdk/check-sdk-adoption.py", "evidence/native", "--verify",
                     "--npm", npm_sdk, "--python-site", python_site)
        tools = run(sys.executable, "-B", TOOLS / "check.py", *TOOL_CASES,
                    "--verify-evidence", "evidence/tools-report.json", "--artifacts", "evidence/tools")
        if live_tools:
            run(sys.executable, "-B", TOOLS / "check.py", *TOOL_CASES, "--jobs", "2", timeout=360)
        result = {"filesVerified": len(names), "sdkVersion": expected["sdkVersion"],
                "capabilityAndDsp": "matched", "nativeReplay": matrix.decode("utf-8").splitlines(),
                "toolReplay": tools.decode("utf-8").strip(), "liveTools": "matched" if live_tools else "not-run"}
        midi_example = "examples/sdk/check-midi-expression-preflight.py"
        if midi_example in names:
            midi = json.loads(run(sys.executable, "-B", midi_example))
            if midi["sdkVersion"] != expected["sdkVersion"]:
                raise ValueError("The MIDI reference example used an unexpected SDK version.")
            result["midiExpressionPreflight"] = midi
        project_sync = {(TOOLS / filename).as_posix() for filename in ("project_sync.py", "project-sync.mjs")}
        if project_sync & names:
            if not project_sync <= names:
                raise ValueError("The bundle has an incomplete Project Sync example pair.")
            python_sync = json.loads(run(sys.executable, "-B", TOOLS / "project_sync.py"))
            javascript_sync = json.loads(run(node, TOOLS / "project-sync.mjs"))
            if python_sync != javascript_sync:
                raise ValueError("The installed Project Sync hosts returned different outcomes.")
            result["projectSyncGrantReplacement"] = python_sync["grantReplacement"]
        native_sync = "evidence/project-sync-native-pair/"
        if any(name.startswith(native_sync) for name in names):
            checker = TOOLS / "compare_project_sync_grants.py"
            if checker.as_posix() not in names:
                raise ValueError("This acceptance bundle has no paired native Project Sync checker.")
            result["projectSyncNativePairReplay"] = json.loads(
                run(sys.executable, "-B", checker, native_sync + "reference", native_sync + "peer")
            )
        edit_safety = "evidence/native-edit-safety/"
        if any(name.startswith(edit_safety) for name in names):
            interleaved = TOOLS / "check_native_apply_interleave.py"
            guarded = TOOLS / "replay_native_two_editors.py"
            if not {interleaved.as_posix(), guarded.as_posix()} <= names:
                raise ValueError("This acceptance bundle has no complete native edit safety checker pair.")
            controls = json.loads(run(sys.executable, "-B", interleaved, edit_safety + "interleaved"))
            native_guard = json.loads(run(sys.executable, "-B", guarded, edit_safety + "guarded"))
            if (controls["hostExecutableSha256"] == native_guard["recordedHostExecutableSha256"] or
                    native_guard["capturedSdkVersion"] != expected["sdkVersion"]):
                raise ValueError("The guarded native edit capture has an unexpected host or SDK identity.")
            result["nativeEditSafetyReplay"] = {"interleavingControls": controls, "hostOwnedGuard": native_guard}
        wait_chain = "evidence/dsp-wait-chain/"
        if any(name.startswith(wait_chain) for name in names):
            checker = "examples/sdk/check_portable_dsp_wait_chain.py"
            if checker not in names:
                raise ValueError("This acceptance bundle has no wait-chain evidence checker.")
            result["dspWaitChainReplay"] = json.loads(run(sys.executable, "-B", checker, "verify", wait_chain))
        if "examples/sdk/dsp-parameter-contract.json" in names:
            command = [sys.executable, "-B", "examples/sdk/check-dsp-parameter-contract.py"]
            if clap_sidechain:
                library, probe, module = (path.resolve(strict=True) for path in clap_sidechain)
                command.extend(("--native", library, "--clap", probe, module))
            controls = json.loads(run(*command))
            if controls["sdkVersion"] != expected["sdkVersion"] or not controls["languageAgreement"] or not controls["cases"]:
                raise ValueError("The installed SDKs did not reproduce the DSP parameter cases.")
            result["dspParameterCases"] = len(controls["cases"])
            if "sidechainCases" in controls:
                result["dspSidechainCases"] = len(controls["sidechainCases"])
            if clap_sidechain:
                result["clapSidechain"] = controls["clapSidechain"]
        host_seek = replay_matrix_capture(root, names, run, "evidence/host-seek/",
                                          "OSTF-HostSeekReplayInventory-1", HOST_SEEK)
        if host_seek is not None:
            result["hostSeekReplay"] = host_seek
        stereo_pair = replay_matrix_capture(root, names, run, "evidence/stereo-processor-pair/",
                                            "OSTF-StereoProcessorPairInventory-1", STEREO_PAIR)
        if stereo_pair is not None:
            result["stereoProcessorPairReplay"] = stereo_pair
        if stereo_sidechain_library is not None:
            check, script = next(iter(STEREO_PAIR.items()))
            native = json.loads(run(sys.executable, "-B", Path("examples/sdk") / script,
                                    "evidence/stereo-processor-pair/" + check, "--native",
                                    stereo_sidechain_library.resolve(strict=True)))
            result["stereoProcessorNativeComparison"] = native["nativeCallbackComparison"]
        instrument_pressure = replay_matrix_capture(
            root, names, run, "evidence/instrument-pressure/", "OSTF-InstrumentPressureReplayInventory-1",
            INSTRUMENT_PRESSURE)
        if instrument_pressure is not None:
            result["instrumentPressureReplay"] = instrument_pressure
        native_ids = replay_matrix_capture(root, names, run, "evidence/vst3-native-ids/",
                                           "OSTF-Vst3NativeIdReplayInventory-1", VST3_NATIVE_IDS)
        if native_ids is not None:
            result["vst3NativeIdsReplay"] = native_ids
        dawproject_notes = replay_matrix_capture(root, names, run, "evidence/dawproject-notes/",
                                                 "OSTF-DawprojectNoteReplayInventory-1", DAWPROJECT_NOTES)
        if dawproject_notes is not None:
            result["dawprojectNoteReplay"] = dawproject_notes
        package_c = "evidence/package-c/"
        if live_package_c or any(name.startswith(package_c) for name in names):
            checker = "examples/sdk/replay-package-c-adoption.py"
            if checker not in names or package_c + "inventory.json" not in names:
                raise ValueError("This acceptance bundle has no complete package C capture.")
            command = [sys.executable, "-B", checker, package_c]
            if live_package_c:
                command.append("--execute")
            if require_package_c_local_recovery:
                command.append("--require-local-recovery")
            result["packageCReplay"] = json.loads(run(*command))
        native_launch = "evidence/native-launch/"
        if any(name.startswith(native_launch) for name in names):
            checker = "examples/sdk/replay-native-launch-assessment.py"
            if checker not in names:
                raise ValueError("This acceptance bundle has no native launch evidence checker.")
            native_command = [sys.executable, "-B", checker, native_launch]
            if live_package_c:
                native_command.extend(("--package-consumer", package_c + "bin/check_ostfp_package_c.exe"))
            result["nativeLaunchReplay"] = json.loads(run(*native_command))
        receiver = "evidence/independent-receiver/"
        if any(name.startswith(receiver) for name in names):
            checker = "examples/sdk/replay-independent-receiver.py"
            if checker not in names or "nativeLaunchReplay" not in result:
                raise ValueError("The independent receiver evidence requires its checker and native launch inputs.")
            result["independentReceiverReplay"] = json.loads(run(sys.executable, "-B", checker, receiver,
                                                                  native_launch))
        if binding is not None:
            result["candidateBinding"] = binding
        return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--live-tools", action="store_true", help="Also run both independent host samples.")
    parser.add_argument("--live-package-c", action="store_true", help="Run the bundled Windows x64 Package C consumer.")
    parser.add_argument("--clap-sidechain", nargs=3, type=Path, metavar=("ABI_LIBRARY", "CLAP_HOST", "CLAP_MODULE"),
                        help="Also compare the installed SDKs with locally built native CLAP and C ABI components.")
    parser.add_argument("--stereo-sidechain-library", type=Path, metavar="ABI_LIBRARY",
                        help="Compare the retained stereo CLAP callbacks with a local Portable DSP shared library.")
    parser.add_argument("--bind-distribution", nargs=2, type=Path, metavar=("ACCEPTANCE_ZIP", "VERIFICATION_JSON"),
                        help="Bind extracted files and replay to the exact ZIP and verified candidate package bytes.")
    parser.add_argument("--require-package-c-local-recovery", action="store_true",
                        help="With --live-package-c, verify local asset relocation and recovery.")
    args = parser.parse_args()
    if args.require_package_c_local_recovery and not args.live_package_c:
        parser.error("--require-package-c-local-recovery requires --live-package-c")
    try:
        archive, distribution = args.bind_distribution or (None, None)
        print(json.dumps(replay(ROOT, args.live_tools, archive=archive, distribution=distribution,
                                clap_sidechain=args.clap_sidechain, live_package_c=args.live_package_c,
                                stereo_sidechain_library=args.stereo_sidechain_library,
                                require_package_c_local_recovery=args.require_package_c_local_recovery), indent=2))
    except (BadZipFile, KeyError, OSError, TypeError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Bundle replay failed: {error}\n")


if __name__ == "__main__":
    main()
