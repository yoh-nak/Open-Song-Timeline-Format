# SPDX-License-Identifier: MIT
"""Check that reference acceptance never counts skipped or modified evidence as a pass."""

from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from importlib import import_module
from io import StringIO
import json
from pathlib import Path
from runpy import run_path
import subprocess
import struct
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZipFile, ZipInfo


RUNNER = Path(__file__).with_name("check-sdk-adoption.py")
SOURCE = run_path(str(RUNNER))


def write_capture(parent, os_name, *, sample=0.5, report_library=None, status="pass"):
    directory = parent / os_name
    directory.mkdir()
    library = os_name + "-binary"
    checks = {}
    for name, (relative, fields) in SOURCE["PORTABLE_RESULTS"].items():
        path = directory / relative
        path.parent.mkdir(exist_ok=True)
        result = dict.fromkeys(fields, [sample] if name == "offline-graphs" else [1])
        if name.startswith("native-"):
            result.update(abiVersion=1, librarySha256=report_library or library)
        path.write_text(json.dumps(result), encoding="utf-8")
        checks[name] = {"status": status if name == "offline-graphs" else "pass"}
    matrix = {
        "version": 1, "sourceCommit": "a" * 40, "environment": {"os": os_name, "architecture": "x86_64"},
        "sdk": {"comparedVersion": "1.0.0"},
        "native": {"abiVersion": 1, "sidechainRequested": True, "binaries": {"portableDsp": {"sha256": library}}},
        "checks": checks, "artifacts": SOURCE["artifacts"](directory),
    }
    (directory / "matrix.json").write_text(json.dumps(matrix), encoding="utf-8")
    return directory


class MatrixTest(unittest.TestCase):
    def test_detached_candidate_binding_rejects_same_version_package_or_zip_replacement(self):
        replay = run_path(str(RUNNER.with_name("replay-adoption-bundle.py")))
        bind = replay["distribution_binding"]
        with TemporaryDirectory() as folder:
            base = Path(folder).resolve()
            root = base / "expanded"
            root.mkdir()
            wheel, npm = root / "sdk.whl", root / "sdk.tgz"
            wheel.write_bytes(b"wheel")
            npm.write_bytes(b"npm")
            (root / "expected-adoption.json").write_text('{"sdkVersion":"1.0.0"}', encoding="utf-8")
            files = {path.name: path.read_bytes() for path in root.iterdir()}
            (root / "SHA256SUMS.txt").write_text(
                "".join(f"{sha256(data).hexdigest()}  {name}\n" for name, data in files.items()), encoding="utf-8")
            index = replay["check_inventory"](root)
            archive = base / "acceptance.zip"

            def write_zip(overrides):
                with ZipFile(archive, "w") as target:
                    for path in root.iterdir():
                        member = ZipInfo("OSTF-Adoption-Acceptance/" + path.name)
                        member.external_attr = 0o100644 << 16
                        target.writestr(member, overrides.get(path.name, path.read_bytes()))

            write_zip({})
            distribution = base / "verification.json"
            checkout = {"commit": "a" * 40, "clean": True}
            report = {"sdkVersion": "1.0.0", "sourceCheckout": {"started": checkout, "finished": checkout},
                      "pythonWheel": replay["file_identity"](wheel), "npmArchive": replay["file_identity"](npm)}
            distribution.write_text(json.dumps(report), encoding="utf-8")
            self.assertEqual(bind(root, archive, distribution, index, wheel, npm)["candidatePackages"]["pythonWheel"],
                             report["pythonWheel"])
            write_zip({"sdk.whl": b"false"})
            with self.assertRaisesRegex(ValueError, "ZIP member differs"):
                bind(root, archive, distribution, index, wheel, npm)
            report["pythonWheel"] = replay["file_identity"](npm)
            distribution.write_text(json.dumps(report), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "differ from the verified candidate"):
                bind(root, archive, distribution, index, wheel, npm)

    def test_detached_capture_inventory_requires_complete_replayed_reports(self):
        replay = run_path(str(RUNNER.with_name("replay-adoption-bundle.py")))
        verify = replay["replay_matrix_capture"]
        editions = (
            ("evidence/host-seek/", "OSTF-HostSeekReplayInventory-1", replay["HOST_SEEK"]),
            ("evidence/stereo-processor-pair/", "OSTF-StereoProcessorPairInventory-1", replay["STEREO_PAIR"]),
        )
        for scope, inventory_format, checks in editions:
            with self.subTest(scope=scope), TemporaryDirectory() as folder:
                root = Path(folder).resolve()
                evidence = root / scope
                evidence.mkdir(parents=True)
                manifest = {"format": inventory_format, "checks": {}}
                names = {scope + "inventory.json"}
                for check in checks:
                    report = f"{check}-1.stdout"
                    capture = f"{check}/trace.json"
                    manifest["checks"][check] = {"report": report, "files": [report, capture]}
                    (evidence / check).mkdir()
                    (evidence / capture).write_bytes(b"{}")
                    (evidence / report).write_bytes(b'{"matched":true}')
                    names.update(scope + name for name in (report, capture))
                (evidence / "inventory.json").write_text(json.dumps(manifest), encoding="utf-8")
                self.assertIsNone(verify(root, set(), lambda *_: b"", scope, inventory_format, checks))
                self.assertEqual(verify(root, names, lambda *_: b'{"matched":true}', scope, inventory_format, checks),
                                 list(checks))
                with self.assertRaisesRegex(ValueError, "report differs"):
                    verify(root, names, lambda *_: b'{"matched":false}', scope, inventory_format, checks)
                with self.assertRaisesRegex(ValueError, "incomplete"):
                    available = {name for name in names if not name.endswith("trace.json")}
                    verify(root, available, lambda *_: b"", scope, inventory_format, checks)

    def test_detached_bundle_inventory_refuses_modified_or_unlisted_files(self):
        inspect = run_path(str(RUNNER.with_name("replay-adoption-bundle.py")))["check_inventory"]
        with TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            fixture = root / "fixture.json"
            manifest = root / "SHA256SUMS.txt"
            fixture.write_bytes(b"{}")
            digest = sha256(fixture.read_bytes()).hexdigest()
            manifest.write_text(f"{digest}  fixture.json\n", encoding="utf-8")
            self.assertEqual(inspect(root), {"fixture.json"})
            fixture.write_bytes(b"[]")
            with self.assertRaisesRegex(ValueError, "differs from its SHA-256"):
                inspect(root)
            fixture.write_bytes(b"{}")
            (root / "unexpected.txt").write_text("extra", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "differs from the declared files"):
                inspect(root)
            manifest.write_text(f"{digest}  nested/../fixture.json\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Invalid or duplicate"):
                inspect(root)

    def test_retained_dawproject_replay_keeps_source_review_and_accepts_old_reports(self):
        name = SOURCE["RETAINED_DAWPROJECT_EVIDENCE"]
        checker = SOURCE["RETAINED_DAWPROJECT_CHECKER"]
        replay = SOURCE["replay_dawproject_reopen"]
        matrix = {"checks": {name: {"status": "pass"}}}
        review = {"archiveSha256": "a" * 64, "receiptSha256": "b" * 64}
        with TemporaryDirectory() as folder:
            root = Path(folder)
            retained = root / name
            retained.mkdir()
            report = root / f"{name}-1.stdout"
            for pair in (False, True):
                for pins in (None, review):
                    saved = {"scope": ("same-retained-dawproject-arrangement-two-hosts" if pair
                                       else "direct-dawproject-retained-pcm-evidence-replay")}
                    if pins is not None:
                        saved["reviewedSource"] = pins
                    report.write_text(json.dumps(saved), encoding="utf-8")
                    expected = [str(retained / "primary"), "--peer", str(retained / "peer")] if pair else [str(retained)]
                    if pins is not None:
                        expected += ["--expected-archive-sha256", pins["archiveSha256"],
                                     "--receipt-sha256", pins["receiptSha256"]]
                    with self.subTest(pair=pair, reviewed=pins is not None):
                        with patch("subprocess.run", return_value=subprocess.CompletedProcess(
                                [], 0, stdout=report.read_bytes(), stderr=b"")) as run:
                            self.assertEqual(replay(root, matrix, None, name, checker), [name])
                        self.assertEqual(run.call_args.args[0][3:], expected)

            report.write_text(json.dumps({"reviewedSource": {"archiveSha256": "a" * 64}}), encoding="utf-8")
            with patch("subprocess.run") as run:
                with self.assertRaisesRegex(ValueError, "both reviewed"):
                    replay(root, matrix, None, name, checker)
                run.assert_not_called()

    def test_two_region_matrix_replays_optional_gain_peer(self):
        with TemporaryDirectory() as folder:
            capture = Path(folder)
            (capture / "portable-optional-audio-report.json").write_bytes(b"{}")
            args = SOURCE["two_region_native_args"]
            self.assertNotIn("--restored-gain-peer", args(capture, capture))
            (capture / "restored-gain").mkdir()
            (capture / "restored-gain-peer").mkdir()
            self.assertEqual(args(capture, capture)[-4:], (
                "--restored-gain", capture / "restored-gain", "--restored-gain-peer", capture / "restored-gain-peer"))

    def test_callback_qpc_spans_bind_playback_frames_and_thread_identity(self):
        inspect = import_module("check-native-linear-gain-playback").callback_qpc_spans
        trace = {"callbackTiming": {"blocks": [[256, 1000, 1], [256, 2000, 1], [256, 2000, 1]]}}
        playing = [(0, 256, 256, 2000, 1), (256, 512, 256, 2000, 1)]
        self.assertIsNone(inspect(trace, playing))
        qpc = {"clock": "windows-qpc", "complete": True, "frequencyHz": 10_000_000,
               "processId": 1, "readControl": [2, 10, 20], "waitControl": [2, 21, 200_021],
               "blocks": [[3, 200_030, 200_090], [4, 300_000, 300_030], [5, 400_000, 400_040]]}
        trace["callbackQpcSpans"] = qpc
        result = inspect(trace, playing)
        self.assertEqual(result["windows"], [[0, 256, 4, 300_000, 300_030], [256, 256, 5, 400_000, 400_040]])
        self.assertEqual(result["waitControl"], qpc["waitControl"])
        for bad in ({"complete": False}, {"waitControl": [0, 21, 200_021]},
                    {"blocks": qpc["blocks"][:-1]}, {"blocks": list(reversed(qpc["blocks"]))},
                    {"blocks": [[3, 200_030, 200_090], [4, 300_000, 300_003], qpc["blocks"][2]]}):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, "QPC"):
                inspect({**trace, "callbackQpcSpans": {**qpc, **bad}}, playing)

    def test_callback_resources_require_calibration_and_complete_rows(self):
        inspect = import_module("check-native-linear-gain-playback").callback_resources
        trace = {"callbackTiming": {"blocks": [[256, 40, 1], [256, 80, 1]]}}
        playing = [(0, 256, 256, 80, 1)]
        self.assertEqual(inspect(trace, playing), {"status": "not-measured"})
        activity = {"complete": True, "heapScope": "callback-thread-debug-crt",
                    "ioScope": "host-process-during-callback", "control": [1, 1, 1, 0, 0],
                    "blocks": [[8, 7, 6, 5, 4], [0, 0, 0, 0, 0]]}
        trace["callbackResourceActivity"] = activity
        self.assertEqual(inspect(trace, playing)["status"], "none-observed")
        activity["blocks"][1][4] = 2
        report = inspect(trace, playing)
        self.assertEqual(report["status"], "activity-observed")
        self.assertEqual(report["totals"], dict(allocations=0, frees=0, reads=0, writes=0, otherIo=2))
        self.assertEqual(report["blockingIo"], "not-measured")
        for bad in ({"control": [1, 1, 0, 0, 0]}, {"blocks": [[0] * 5]}, {"complete": False},
                    {"blocks": [[0] * 5, [False, 0, 0, 0, 0]]}):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, "uncalibrated"):
                inspect({**trace, "callbackResourceActivity": {**activity, **bad}}, playing)

    def test_saved_bend_contrast_cannot_claim_native_delivery(self):
        name = SOURCE["CLAP_BEND_CONTRAST_EVIDENCE"]
        capabilities = {"savedMidiReadback": "preserved", "addressedPlayback": "observed-loss",
                        "nativeTuningDelivery": "not-observed"}
        report = {"status": "verified-delivery-loss", "capabilities": capabilities}
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / name).mkdir()
            receipt = root / f"{name}-1.stdout"
            receipt.write_text(json.dumps(report), encoding="utf-8")
            matrix = {"checks": {name: {"status": "pass", "capabilities": dict(capabilities)}}}
            replay = SOURCE["replay_direct_sidechain"]
            result = subprocess.CompletedProcess([], 0, json.dumps(report).encode(), b"")
            with patch("subprocess.run", return_value=result) as run:
                self.assertEqual(replay(root, matrix, None, name, SOURCE["CLAP_BEND_CONTRAST_CHECKER"],
                                        sdk_bound=False, record_capabilities=True), [name])
                matrix["checks"][name]["capabilities"]["nativeTuningDelivery"] = "supported"
                with self.assertRaisesRegex(ValueError, "capabilities differ"):
                    replay(root, matrix, None, name, SOURCE["CLAP_BEND_CONTRAST_CHECKER"],
                           sdk_bound=False, record_capabilities=True)
                run.assert_called_once()

    def test_windows_sidechain_process_is_kept_separate_from_portable_matching(self):
        name = SOURCE["SIDECHAIN_PROCESS_EVIDENCE"]
        compare = SOURCE["compare_captures"]
        report = {"sourceCommit": "a" * 40, "sourceState": "checkout", "system": "Windows", "architecture": "AMD64"}
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            windows = write_capture(root, "Windows")
            linux = write_capture(root, "Linux")
            downloaded = root / "downloaded"
            checked = subprocess.CompletedProcess([], 0, json.dumps(report).encode(), b"")
            with patch("subprocess.run", return_value=checked) as run:
                result = compare([("Windows", windows), ("Linux", linux)], "a" * 40,
                                 windows_sidechain_process=downloaded)
                self.assertEqual(result["captures"]["Windows"]["sidechainProcess"], report)
                self.assertNotIn("sidechainProcess", result["captures"]["Linux"])
                self.assertNotIn(name, result["matchingChecks"])
                self.assertEqual(run.call_args.args[0][-4:], ["--verify", "--json", "--expect-checkout", "a" * 40])
                run.return_value = subprocess.CompletedProcess([], 0, json.dumps({**report, "architecture": "ARM64"}).encode(), b"")
                with self.assertRaisesRegex(ValueError, "architecture differ"):
                    compare([("Windows", windows), ("Linux", linux)], "a" * 40,
                            windows_sidechain_process=downloaded)
            rejected = subprocess.CompletedProcess([], 1, b"", b"expected source checkout")
            with patch("subprocess.run", return_value=rejected):
                with self.assertRaisesRegex(ValueError, "expected source checkout"):
                    compare([("Windows", windows), ("Linux", linux)], "a" * 40,
                            windows_sidechain_process=downloaded)

    def test_compare_keeps_endpoint_routes_with_their_retaining_matrix(self):
        compare = SOURCE["compare_captures"]
        name = SOURCE["SAVED_GAIN_RATE_CONTROLS"]
        series = SOURCE["SAVED_GAIN_SERIES"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            windows = write_capture(root, "Windows")
            linux = write_capture(root, "Linux")
            for directory in (windows, linux):
                matrix_path = directory / "matrix.json"
                matrix = json.loads(matrix_path.read_bytes())
                oracle = {"sdkVersion": "1.0.0", "abiVersion": 1, "librarySha256": directory.name + "-binary",
                          "rates": [{"sampleRateHz": 44100}]}
                saved_series = directory / series
                saved_series.mkdir()
                (saved_series / "report.json").write_text(json.dumps(oracle), encoding="utf-8")
                matrix["checks"][series] = {"status": "pass"}
                if directory == windows:
                    (directory / name).mkdir()
                    receipt = {"sdkVersion": "1.0.0", "abiVersion": 1, "oracleLibrarySha256": oracle["librarySha256"],
                               "routes": [{"id": "shared-output", "os": "Windows"}]}
                    (directory / f"{name}-1.stdout").write_text(json.dumps(receipt), encoding="utf-8")
                    matrix["checks"][name] = {"status": "pass"}
                matrix["artifacts"] = SOURCE["artifacts"](directory)
                matrix_path.write_text(json.dumps(matrix), encoding="utf-8")
            inputs = [("Windows", windows), ("Linux", linux)]
            accepted = subprocess.CompletedProcess([], 0, json.dumps(receipt).encode(), b"")
            with patch("subprocess.run", return_value=accepted) as run:
                result = compare(inputs, "a" * 40)
                self.assertEqual(result["captures"]["Windows"]["savedGainRateControls"], receipt)
                self.assertNotIn("savedGainRateControls", result["captures"]["Linux"])
                self.assertNotIn(name, result["matchingChecks"])
                self.assertEqual(run.call_count, 1)
            with patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0, b"{}", b"")):
                with self.assertRaisesRegex(ValueError, "differs from replay"):
                    compare(inputs, "a" * 40)

    def test_windows_sidechain_process_checks_retained_inputs_and_transcript(self):
        replay = SOURCE["replay_sidechain_process"]
        name = SOURCE["SIDECHAIN_PROCESS_EVIDENCE"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            matrix = {"checks": {name: {"status": "pass"}}}
            with self.assertRaisesRegex(ValueError, "disagree with the matrix"):
                replay(root, matrix)
            (root / name).mkdir()
            transcript = root / f"{name}-1.stdout"
            transcript.write_text('{"sourceState":"local-changes"}', encoding="utf-8")
            checked = subprocess.CompletedProcess([], 0, b'{"sourceState":"local-changes"}', b"")
            with patch("subprocess.run", return_value=checked) as run:
                self.assertEqual(replay(root, matrix), {"sourceState": "local-changes"})
                self.assertEqual(run.call_args.args[0][-3:], [str(root / name), "--verify", "--json"])
                transcript.write_text('{"sourceState":"checkout"}', encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "differ from replay"):
                    replay(root, matrix)

    def test_direct_sidechain_requires_the_recorded_sdk_and_replayed_receipt(self):
        replay = SOURCE["replay_direct_sidechain"]
        name = SOURCE["DIRECT_SIDECHAIN_AUDITIONS"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            matrix = {"checks": {name: {"status": "pass"}}, "sdk": {"comparedVersion": "1.0.0"}}
            with self.assertRaisesRegex(ValueError, "disagree with the matrix"):
                replay(root, matrix, None)
            (root / name).mkdir()
            transcript = root / f"{name}-1.stdout"
            transcript.write_text(json.dumps({"sdkVersion": "1.1.0"}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "recorded SDK version"):
                replay(root, matrix, None)
            receipt = {"sdkVersion": "1.0.0", "cases": {"au": {"scope": "reference-pcm"}}}
            transcript.write_text(json.dumps(receipt), encoding="utf-8")
            altered = {"sdkVersion": "1.0.0", "cases": {"au": {"scope": "native-capture-replay"}}}
            completed = subprocess.CompletedProcess([], 0, json.dumps(altered).encode(), b"")
            with patch("subprocess.run", return_value=completed):
                with self.assertRaisesRegex(ValueError, "differ from replay"):
                    replay(root, matrix, None)
            completed = subprocess.CompletedProcess([], 0, json.dumps(receipt).encode(), b"")
            with patch("subprocess.run", return_value=completed):
                self.assertEqual(replay(root, matrix, None), [name])

    def test_native_au_replay_requires_the_strict_profile_and_recorded_checkout(self):
        replay = SOURCE["replay_direct_sidechain"]
        name = SOURCE["NATIVE_AU_TWO_RATE"]
        commit = "a" * 40
        flags = SOURCE["native_au_verification_args"](commit)
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / name).mkdir()
            matrix = {"checks": {name: {"status": "pass"}}, "sdk": {"comparedVersion": "1.0.0"}, "sourceCommit": commit}
            receipt = {"sdkVersion": "1.0.0", "sourceCommit": commit, "nativeAuTwoRate": {"partitions": {}}}
            (root / f"{name}-1.stdout").write_text(json.dumps(receipt), encoding="utf-8")
            result = subprocess.CompletedProcess([], 0, json.dumps(receipt).encode(), b"")
            with patch("subprocess.run", return_value=result) as execute:
                self.assertEqual(replay(root, matrix, None, name, replay_flags=flags), [name])
            self.assertEqual(execute.call_args.args[0][-3:], ["--require-au-two-rate-native", "--source-commit", commit])

    def test_saved_gain_series_replay_requires_the_recorded_library_identity(self):
        replay = SOURCE["replay_saved_gain_series"]
        name = SOURCE["SAVED_GAIN_SERIES"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            matrix = {"checks": {name: {"status": "pass"}}, "sdk": {"comparedVersion": "1.0.0"},
                      "native": {"abiVersion": 1, "binaries": {"portableDsp": {"sha256": "a" * 64}}}}
            with self.assertRaisesRegex(ValueError, "disagrees with the matrix"):
                replay(root, matrix, None)
            (root / name).mkdir()
            transcript = root / f"{name}-1.stdout"
            result = {"sdkVersion": "1.0.0", "abiVersion": 1, "librarySha256": "b" * 64}
            transcript.write_text(json.dumps(result), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "does not bind"):
                replay(root, matrix, None)
            result["librarySha256"] = "a" * 64
            transcript.write_text(json.dumps(result), encoding="utf-8")
            with patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0, json.dumps(result).encode(), b"")):
                self.assertEqual(replay(root, matrix, None), [name])

    def test_saved_gain_callback_replay_requires_the_passing_oracle_and_its_versions(self):
        replay = SOURCE["replay_saved_gain_callbacks"]
        name = SOURCE["SAVED_GAIN_CALLBACKS"]
        series = SOURCE["SAVED_GAIN_SERIES"]
        library = "a" * 64
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            matrix = {"checks": {name: {"status": "pass"}}, "sdk": {"comparedVersion": "1.0.0"},
                      "native": {"abiVersion": 1, "binaries": {"portableDsp": {"sha256": library}}}}
            with self.assertRaisesRegex(ValueError, "disagree with the matrix"):
                replay(root, matrix, None)
            (root / name).mkdir()
            with self.assertRaisesRegex(ValueError, "passing native series oracle"):
                replay(root, matrix, None)
            matrix["checks"][series] = {"status": "pass"}
            receipt = {"sdkVersion": "1.0.0", "abiVersion": 1, "oracleLibrarySha256": library}
            transcript = root / f"{name}-1.stdout"
            for field, foreign in (("sdkVersion", "1.1.0"), ("abiVersion", 2), ("oracleLibrarySha256", "b" * 64)):
                transcript.write_text(json.dumps(receipt | {field: foreign}), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "does not bind"):
                    replay(root, matrix, None)
            transcript.write_text(json.dumps(receipt), encoding="utf-8")
            with patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0, b"{}", b"")):
                with self.assertRaisesRegex(ValueError, "differs from replay"):
                    replay(root, matrix, None)
            completed = subprocess.CompletedProcess([], 0, json.dumps(receipt).encode(), b"")
            with patch("subprocess.run", return_value=completed):
                self.assertEqual(replay(root, matrix, None), [name])

    def test_saved_gain_rate_control_replay_selects_route_verifier_and_requires_binding(self):
        replay = SOURCE["replay_saved_gain_callbacks"]
        name = SOURCE["SAVED_GAIN_RATE_CONTROLS"]
        checker = SOURCE["SAVED_GAIN_RATE_CONTROLS_CHECKER"]
        series = SOURCE["SAVED_GAIN_SERIES"]
        library = "a" * 64
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            matrix = {"checks": {name: {"status": "pass"}, series: {"status": "pass"}},
                      "sdk": {"comparedVersion": "1.0.0"},
                      "native": {"abiVersion": 1, "binaries": {"portableDsp": {"sha256": library}}}}
            (root / name).mkdir()
            transcript = root / f"{name}-1.stdout"
            receipt = {"sdkVersion": "1.0.0", "abiVersion": 1, "oracleLibrarySha256": library}
            transcript.write_text(json.dumps(receipt | {"abiVersion": 2}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "does not bind"):
                replay(root, matrix, None, name, checker)
            transcript.write_text(json.dumps(receipt), encoding="utf-8")
            completed = subprocess.CompletedProcess([], 0, json.dumps(receipt).encode(), b"")
            with patch("subprocess.run", return_value=completed) as run:
                self.assertEqual(replay(root, matrix, None, name, checker), [name])
                invocation = run.call_args.args[0]
                self.assertEqual(Path(invocation[2]).name, checker)
                self.assertEqual(invocation[-2:], [str(root / series), str(root / name)])

    def test_daw_sidechain_replay_requires_a_native_sidechain_result(self):
        replay = SOURCE["replay_sidechain_daw"]
        name = SOURCE["SIDECHAIN_DAW_EVIDENCE"]
        library = "a" * 64
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / name).mkdir()
            matrix = {"checks": {name: {"status": "pass"}, "native-processors": {"status": "pass"}},
                      "sdk": {"comparedVersion": "1.0.0"},
                      "native": {"abiVersion": 1, "binaries": {"portableDsp": {"sha256": library}}}}
            with self.assertRaisesRegex(ValueError, "passing native sidechain capability"):
                replay(root, matrix, None)
            matrix["native"]["sidechainRequested"] = True
            receipt = {"sdkVersion": "1.0.0", "abiVersion": 1, "oracleLibrarySha256": library}
            transcript = root / f"{name}-1.stdout"
            transcript.write_text(json.dumps(receipt | {"abiVersion": 2}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "do not bind"):
                replay(root, matrix, None)
            transcript.write_text(json.dumps(receipt), encoding="utf-8")
            completed = subprocess.CompletedProcess([], 0, json.dumps(receipt).encode(), b"")
            with patch("subprocess.run", return_value=completed):
                self.assertEqual(replay(root, matrix, None), [name])

    def test_sustained_sidechain_replay_keeps_the_separate_resource_refusal(self):
        replay = SOURCE["replay_sidechain_daw"]
        name = SOURCE["SUSTAINED_SIDECHAIN_DAW_EVIDENCE"]
        library = "a" * 64
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / name).mkdir()
            matrix = {"checks": {name: {"status": "pass"}, "native-processors": {"status": "pass"}},
                      "sdk": {"comparedVersion": "1.0.0"},
                      "native": {"sidechainRequested": True, "abiVersion": 1,
                                 "binaries": {"portableDsp": {"sha256": library}}}}
            receipt = {"sdkVersion": "1.0.0", "abiVersion": 1, "oracleLibrarySha256": library,
                       "strictCallbackActivity": {"status": "refused", "hosts": {"primary": "met", "peer": "unmet"}}}
            transcript = root / f"{name}-1.stdout"
            transcript.write_text(json.dumps(receipt), encoding="utf-8")
            completed = subprocess.CompletedProcess([], 0, json.dumps(receipt).encode(), b"")
            with patch("subprocess.run", return_value=completed) as run:
                self.assertEqual(replay(root, matrix, None, sustained=True), [name])
                self.assertEqual(run.call_args.args[0][-3:],
                                 [str(root / name), str(root / "native-processors-1.stdout"), "--sustained"])
                transcript.write_text(json.dumps(receipt | {"strictCallbackActivity": {"status": "passed"}}),
                                      encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "differ from replay"):
                    replay(root, matrix, None, sustained=True)

    def test_sidechain_format_replay_checks_sdk_version_and_recomputed_receipt(self):
        replay = SOURCE["replay_sidechain_formats"]
        name = SOURCE["SIDECHAIN_FORMAT_EVIDENCE"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            matrix = {"checks": {name: {"status": "pass"}}, "sdk": {"comparedVersion": "1.0.0"}}
            with self.assertRaisesRegex(ValueError, "disagrees with the matrix"):
                replay(root, matrix, None, None)
            (root / name).mkdir()
            transcript = root / f"{name}-1.stdout"
            transcript.write_text('{"sdkVersion":"1.1.0"}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "recorded SDK version"):
                replay(root, matrix, None, None)
            receipt = {"sdkVersion": "1.0.0", "sharedProjectFormats": ["clap", "vst3"]}
            transcript.write_text(json.dumps(receipt), encoding="utf-8")
            altered = subprocess.CompletedProcess([], 0, b'{"sdkVersion":"1.0.0"}', b"")
            with patch("subprocess.run", return_value=altered):
                with self.assertRaisesRegex(ValueError, "differs from replay"):
                    replay(root, matrix, None, None)
            completed = subprocess.CompletedProcess([], 0, json.dumps(receipt).encode(), b"")
            with patch("subprocess.run", return_value=completed):
                self.assertEqual(replay(root, matrix, None, None), [name])

    def test_combined_daw_replay_requires_the_matching_original_ostfp(self):
        replay = SOURCE["replay_sidechain_daw"]
        name = SOURCE["COMBINED_SIDECHAIN_DAW"]
        formats = SOURCE["COMBINED_SIDECHAIN_EVIDENCE"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / name).mkdir()
            checks = {name: {"status": "pass"}}
            matrix = {"checks": checks, "sdk": {"comparedVersion": "1.0.0"}}
            with self.assertRaisesRegex(ValueError, "passing combined OSTFP evidence"):
                replay(root, matrix, None, projection=True)
            checks[formats] = {"status": "pass"}
            original = {"byteLength": 1, "sha256": "a" * 64}
            wrong = {"byteLength": 1, "sha256": "b" * 64}
            format_report = root / f"{formats}-1.stdout"
            format_report.write_text(json.dumps({"cases": {"original": {"archive": original}}}), encoding="utf-8")
            transcript = root / f"{name}-1.stdout"
            result = {"sdkVersion": "1.0.0", "sourceArchive": wrong}
            transcript.write_text(json.dumps(result), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "SDK and original archive"):
                replay(root, matrix, None, projection=True)
            result["sourceArchive"] = original
            transcript.write_text(json.dumps(result), encoding="utf-8")
            completed = subprocess.CompletedProcess([], 0, json.dumps(result).encode(), b"")
            with patch("subprocess.run", return_value=completed) as run:
                self.assertEqual(replay(root, matrix, None, projection=True), [name])
                self.assertEqual(run.call_args.args[0][-2:], ["--format-report", str(format_report)])

    def test_combined_sidechain_replay_is_independent_of_the_separate_format_check(self):
        replay = SOURCE["replay_sidechain_formats"]
        name = SOURCE["COMBINED_SIDECHAIN_EVIDENCE"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            retained = root / name
            retained.mkdir()
            receipt = {"sdkVersion": "1.0.0", "sharedProjectFormats": ["clap", "vst3", "au"],
                       "native": {}, "referenceOutputFormats": ["au"]}
            transcript = root / f"{name}-1.stdout"
            transcript.write_text(json.dumps(receipt), encoding="utf-8")
            matrix = {"checks": {name: {"status": "pass"}}, "sdk": {"comparedVersion": "1.0.0"}}
            completed = subprocess.CompletedProcess([], 0, json.dumps(receipt).encode(), b"")
            with patch("subprocess.run", return_value=completed) as run:
                self.assertEqual(replay(root, matrix, None, None), [])
                self.assertEqual(replay(root, matrix, None, None, combined=True), [name])
                self.assertEqual(run.call_args.args[0][-2:], [str(retained), "--combined"])
            matrix["checks"][name]["status"] = "not-run"
            with self.assertRaisesRegex(ValueError, "disagrees with the matrix"):
                replay(root, matrix, None, None, combined=True)

    def test_cross_platform_series_compares_events_and_pcm_without_equating_native_binaries(self):
        name = SOURCE["SAVED_GAIN_SERIES"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            captures = [(system, write_capture(root, system)) for system in ("Linux", "Windows")]

            def add_series(directory, pcm):
                path = directory / "matrix.json"
                matrix = json.loads(path.read_bytes())
                matrix["checks"][name] = {"status": "pass"}
                series = directory / name
                series.mkdir(exist_ok=True)
                (series / "report.json").write_text(json.dumps({
                    "abiVersion": 1, "sdkVersion": "1.0.0",
                    "librarySha256": matrix["native"]["binaries"]["portableDsp"]["sha256"],
                    "rates": [{"sampleRateHz": 48000, "pcmSha256": pcm}],
                }), encoding="utf-8")
                matrix["artifacts"] = SOURCE["artifacts"](directory)
                path.write_text(json.dumps(matrix), encoding="utf-8")

            for _, directory in captures:
                add_series(directory, "same-pcm")
            compare = SOURCE["compare_captures"]
            self.assertIn(name, compare(captures, None)["matchingChecks"])
            add_series(captures[1][1], "changed-pcm")
            with self.assertRaisesRegex(ValueError, f"{name} differs"):
                compare(captures, None)

    def test_retained_notation_repeats_require_matching_replay(self):
        replay = SOURCE["replay_notation_repeat"]
        name = SOURCE["NOTATION_REPEAT_EVIDENCE"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            passed = {"checks": {name: {"status": "pass"}}}
            self.assertEqual(replay(root, {"checks": {}}, None), [])
            with self.assertRaisesRegex(ValueError, "disagree with the matrix"):
                replay(root, passed, None)
            (root / name).mkdir()
            with self.assertRaisesRegex(ValueError, "disagree with the matrix"):
                replay(root, {"checks": {}}, None)
            saved = {"44100": {"sharedPcm": {"byteLength": 1176000}}, "48000": {"sharedPcm": {"byteLength": 1279998}}}
            (root / f"{name}-1.stdout").write_text(json.dumps(saved), encoding="utf-8")
            with patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0, json.dumps(saved).encode(), b"")):
                self.assertEqual(replay(root, passed, None), [name])
            with patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0, b"{}", b"")):
                with self.assertRaisesRegex(ValueError, "differs from replay"):
                    replay(root, passed, None)

    def test_instrument_query_keeps_file_evidence_separate_from_live_delivery(self):
        query = import_module("check-instrument-adoption")
        group = query.runner.UMP_FILE_REOPEN_EVIDENCE
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            loss = {"code": "UMP_GESTURE_WORDS_CHANGED"}
            pressure_control = {"status": "unavailable", "code": "UMP_PRESSURE_CONTROL_UNAVAILABLE"}
            (root / f"{group}-1.stdout").write_text(json.dumps({
                "scope": "file-export-only", "status": "stable", "losslessAudition": False,
                "reopened": {"diagnostics": [loss]}, "exportBytesEqual": False,
                "pressureControl": pressure_control,
            }), encoding="utf-8")
            matrix = {"version": 1, "checks": {group: {"status": "pass"}}, "sdk": {"comparedVersion": "1.0.0"},
                      "environment": {"os": "Windows"}, "artifacts": query.runner.artifacts(root)}
            (root / "matrix.json").write_text(json.dumps(matrix), encoding="utf-8")
            with patch.object(query.runner, "replay_addressed_routes", return_value=[group]):
                observed = query.query(root)["operations"]
            self.assertEqual(observed["midi2-file-reopen"]["status"], "verified-with-loss")
            self.assertEqual(observed["midi2-file-reopen"]["diagnostics"], [loss])
            self.assertEqual(observed["midi2-file-reopen"]["pressureControl"], pressure_control)
            self.assertEqual(observed["midi2-independent-ump-delivery"]["status"], "unverified")
            self.assertEqual(observed["preset-live-fallback"]["status"], "unverified")
            self.assertIsNone(observed["physical-output"]["evidence"])

    def test_instrument_query_reports_recall_and_cross_host_pcm_separately(self):
        query = import_module("check-instrument-adoption")
        group = query.runner.INSTRUMENT_RECALL_EVIDENCE
        operation = "preset-native-state-recall"
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / group / "source.ostfp"
            source.parent.mkdir()
            source.write_bytes(b"reviewed OSTFP fixture")
            archive_identity = {key: value for key, value in query.runner.identity(source).items() if key != "name"}
            result = {"frameCount": 24000, "sampleRateHz": 48000, "archiveIdentity": archive_identity,
                      "recalledPcmSha256": "a" * 64, "savedInstrumentStateSha256": "b" * 64}
            receipt = {"scope": query.OPERATIONS[operation], "eventScope": "same-channel-midi1-overlap",
                       "hosts": {key: {"host": {"name": key}, "result": result} for key in ("primary", "peer")},
                       "betweenHosts": {"pcmEqual": False, "firstDifferentFrame": 2400, "maxAbsoluteError": .031}}
            delivery = "preset-note-overlap-delivery"
            receipt["delivery"] = {"scope": query.OPERATIONS[delivery], "cases": {"same-channel": {"hosts": {
                "primary": {"status": "delivery-differs", "firstDifferentFrame": 2400},
                "peer": {"status": "timing-matches-without-note-ids"},
            }}}}
            (root / f"{group}-1.stdout").write_text(json.dumps(receipt), encoding="utf-8")
            matrix = {"version": 1, "checks": {group: {"status": "pass"}}, "sdk": {"comparedVersion": "1.0.0"},
                      "environment": {"os": "Windows"}, "artifacts": query.runner.artifacts(root)}
            (root / "matrix.json").write_text(json.dumps(matrix), encoding="utf-8")
            with patch.object(query.runner, "replay_direct_sidechain", return_value=[group]):
                observed = query.query(root)["operations"]
                pinned = query.query(root, reviewed_recall_sha256=archive_identity["sha256"])["operations"][operation]
            self.assertEqual(pinned["archiveIdentity"], archive_identity)
            self.assertEqual(pinned["status"], "verified")
            self.assertEqual(observed[operation]["status"], "verified")
            with patch.object(query.runner, "replay_direct_sidechain") as replay:
                stale = query.query(root, reviewed_recall_sha256="f" * 64)["operations"][operation]
            replay.assert_not_called()
            self.assertIsNone(stale["evidence"])
            self.assertEqual(stale["status"], "unverified")
            self.assertEqual(stale["diagnostics"][0]["code"], "SDK.STALE_ARTIFACT")
            self.assertEqual(stale["diagnostics"][0]["observedSha256"], archive_identity["sha256"])
            self.assertEqual(observed[operation]["diagnostics"][0]["code"], "REFERENCE.HOST_PCM_DIFFERS")
            self.assertEqual(observed[operation]["diagnostics"][0]["frame"], 2400)
            self.assertEqual(observed[delivery]["status"], "verified-with-loss")
            self.assertEqual(observed[delivery]["diagnostics"][0]["frame"], 2400)
            self.assertEqual(observed[delivery]["diagnostics"][0]["host"], "primary")
            self.assertEqual(observed["preset-note-split-instances"]["status"], "unverified")
            self.assertEqual(observed["ostfp-native-fallback"]["status"], "unverified")
            self.assertEqual(observed["preset-live-fallback"]["status"], "unverified")

    def test_instrument_query_reports_split_instances_without_inference_to_live_playback(self):
        query = import_module("check-instrument-adoption")
        group = query.runner.INSTRUMENT_RECALL_EVIDENCE
        operation = "preset-note-split-instances"
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            capture = {"frameCount": 24000, "sampleRateHz": 48000,
                       "recalledPcmSha256": "a" * 64, "savedInstrumentStateSha256": "b" * 64}
            receipt = {"scope": query.OPERATIONS["preset-native-state-recall"], "eventScope": "same-channel-midi1-overlap",
                       "hosts": {role: {"host": {"name": role}, "result": capture} for role in ("primary", "peer")},
                       "betweenHosts": {"pcmEqual": True},
                       "splitInstances": {"scope": query.OPERATIONS[operation], "sampleRateHz": 48000,
                                          "frameCount": 24000, "hosts": {"primary": {}, "peer": {}},
                                          "betweenHostsPcmEqual": True, "betweenHostsMaxAbsoluteError": 0}}
            (root / f"{group}-1.stdout").write_text(json.dumps(receipt), encoding="utf-8")
            matrix = {"version": 1, "checks": {group: {"status": "pass"}}, "sdk": {"comparedVersion": "1.0.0"},
                      "environment": {"os": "Windows"}, "artifacts": query.runner.artifacts(root)}
            (root / "matrix.json").write_text(json.dumps(matrix), encoding="utf-8")
            with patch.object(query.runner, "replay_direct_sidechain", return_value=[group]):
                observed = query.query(root)["operations"]
            self.assertEqual(observed[operation]["status"], "verified")
            self.assertTrue(observed[operation]["betweenHostsPcmEqual"])
            self.assertEqual(observed["preset-note-overlap-delivery"]["status"], "unverified")
            self.assertEqual(observed["preset-note-split-pressure"]["status"], "unverified")
            self.assertEqual(observed["preset-note-isolated-gain"]["status"], "unverified")
            self.assertEqual(observed["preset-note-isolated-gain-playback"]["status"], "unverified")
            self.assertEqual(observed["preset-note-isolated-gain-master"]["status"], "unverified")
            self.assertEqual(observed["preset-live-fallback"]["status"], "unverified")

    def test_instrument_query_reports_the_observed_pressure_loss_for_one_host(self):
        query = import_module("check-instrument-adoption")
        group = query.runner.INSTRUMENT_RECALL_EVIDENCE
        operation = "preset-note-split-pressure"
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            state = {"frameCount": 24000, "sampleRateHz": 48000, "recalledPcmSha256": "a" * 64,
                     "savedInstrumentStateSha256": "b" * 64}
            receipt = {"scope": query.OPERATIONS["preset-native-state-recall"], "eventScope": "same-channel-midi1-overlap",
                       "hosts": {role: {"host": {"name": role}, "result": state} for role in ("primary", "peer")},
                       "betweenHosts": {"pcmEqual": True},
                       "splitPressure": {"scope": query.OPERATIONS[operation], "targetNoteId": "first-a",
                                         "projectFrame": 3600, "hosts": {"primary": {"status": "verified"},
                                                                         "peer": {"status": "observed-unavailable"}}}}
            (root / f"{group}-1.stdout").write_text(json.dumps(receipt), encoding="utf-8")
            matrix = {"version": 1, "checks": {group: {"status": "pass"}}, "sdk": {"comparedVersion": "1.0.0"},
                      "environment": {"os": "Windows"}, "artifacts": query.runner.artifacts(root)}
            (root / "matrix.json").write_text(json.dumps(matrix), encoding="utf-8")
            with patch.object(query.runner, "replay_direct_sidechain", return_value=[group]):
                observed = query.query(root)["operations"]
            pressure = observed[operation]
            self.assertEqual(pressure["status"], "verified-with-loss")
            self.assertEqual([(row["host"], row["projectFrame"]) for row in pressure["diagnostics"]], [("peer", 3600)])
            self.assertEqual(observed["preset-note-isolated-gain"]["status"], "unverified")
            self.assertEqual(observed["preset-live-fallback"]["status"], "unverified")

    def test_isolated_gain_trace_requires_the_planned_frame_and_instance_address(self):
        from instrument_pressure_delivery import read_gain

        def event(offset, kind, value, port, channel, key):
            return {"transportFlags": 20, "transportSecondsQ31": 0, "transportOffset": 0,
                    "offset": offset, "type": kind, "value": value, "noteId": -1,
                    "port": port, "channel": channel, "key": key}

        step = {"frame": 3600, "value": 0.5 * 32 / 127}
        plan = {"steps": [{"frame": 0, "value": 0.5}, step], "parameterId": 0}
        parameter = {**event(step["frame"], 5, step["value"], -1, -1, -1), "paramId": 0}
        start = event(0, 0, 64 / 127, 0, 0, 69)
        end = event(4800, 1, 0, 0, 0, 69)
        gate = [{"frame": 0, "type": "on", "noteId": -1, "channel": 0, "velocity": 64 / 127},
                {"frame": 4800, "type": "off", "noteId": -1, "channel": 0, "velocity": 0}]
        trace = {"sampleRate": 48000, "omitted": 0, "events": [start, parameter, end]}
        self.assertEqual(read_gain(trace, gate, plan), {**step, "parameterId": 0})
        for control, message in (({"offset": 3601}, "planned frame"), ({"key": 69}, "instance-wide")):
            with self.subTest(control=control), self.assertRaisesRegex(ValueError, message):
                read_gain({**trace, "events": [start, {**parameter, **control}, end]}, gate, plan)

    def test_isolated_gain_os_comparison_distinguishes_pcm_identity_and_tolerance(self):
        compare = import_module("check-instrument-adoption")
        fixture = {"channels": 2, "route": {"targetNoteId": "first-a"}}
        first = {"environment": {"os": "Windows"}, "hostExecutableSha256": "a", "instrumentExecutableSha256": "a"}
        second = {"environment": {"os": "Linux"}, "hostExecutableSha256": "b", "instrumentExecutableSha256": "b"}
        reference = struct.pack("<4f", 0, 0, 0, 0)
        for magnitude, status in ((2**-23, "matched"), (2**-21, "pcm-differs")):
            with self.subTest(status=status), patch.object(compare, "load_isolated_gain", side_effect=[
                (fixture, first, reference), (fixture, second, struct.pack("<4f", 0, 0, 0, magnitude)),
            ]):
                result = compare.compare_isolated_gain("first", "second")
                self.assertEqual(result["status"], status)
                self.assertFalse(result["pcm"]["byteEqual"])
                self.assertEqual(result["pcm"]["maxAbsoluteError"], magnitude)
                if status == "pcm-differs":
                    diagnostic, = result["diagnostics"]
                    self.assertEqual((diagnostic["frame"], diagnostic["channel"], diagnostic["targetId"]),
                                     (1, 1, "first-a"))
                else:
                    self.assertEqual(result["diagnostics"], [])
        with patch.object(compare, "load_isolated_gain", side_effect=[(fixture, first, reference)] * 2):
            with self.assertRaisesRegex(ValueError, "different operating systems"):
                compare.compare_isolated_gain("first", "copy")

    def test_isolated_gain_playback_slice_anchors_pcm_to_a_playing_event(self):
        from instrument_pressure_delivery import PLAYBACK_FRAMES, playback_slice

        frames = PLAYBACK_FRAMES + 64
        complete_blocks, remainder = divmod(frames, 64)
        event = {"frame": 64, "offset": 0, "transportFlags": 20, "transportSecondsQ31": 0, "transportOffset": 0}
        timing = [[64, 100, 1]] * complete_blocks + ([[remainder, 80, 1]] if remainder else [])
        trace = {"events": [event], "callbackTiming": {"omitted": 0, "blocks": timing},
                 "callbackPcm": {"channels": 2, "byteOrder": "little", "encoding": "float32-interleaved",
                                 "written": True, "activationFrames": frames, "frames": frames}}
        pcm = struct.pack("<2f", 0, 0) * 64 + struct.pack("<2f", 0.125, -0.125) * PLAYBACK_FRAMES
        raw, _, summary = playback_slice(trace, pcm)
        self.assertEqual(raw, pcm[64 * 8:])
        self.assertEqual(summary["blocksOverAudioDuration"], 0)
        with self.assertRaisesRegex(ValueError, "offset differs"):
            playback_slice({**trace, "events": [{**event, "offset": 1}]}, pcm)
        with self.assertRaisesRegex(ValueError, "PCM extent"):
            playback_slice(trace, pcm[:-8])

    def test_isolated_gain_master_refuses_ambiguous_pcm_alignment(self):
        from instrument_gain_master import AUDITION_FRAMES, compare_process

        frame = struct.pack("<2f", 0.125, 0.25)
        master = frame * AUDITION_FRAMES
        with self.assertRaisesRegex(ValueError, "marker is ambiguous"):
            compare_process(master, {}, master, 0, 144)

    def test_portable_isolated_gain_fixture_detects_a_missing_gain_step(self):
        fixture = import_module("check-isolated-gain-audition")
        plan, files = fixture.fixture()
        self.assertEqual(plan["route"]["steps"][1]["frame"], 3600)
        self.assertEqual(plan["sharedInstanceControl"]["code"], "REFERENCE.GAIN_TARGET_NOT_ISOLATED")
        self.assertEqual(fixture.TRANSFER.digest(files["source.ostfp"]), plan["archiveIdentity"]["sha256"])
        _, same = fixture.compare_wave(files["mix-gain.wav"], files["mix-gain.wav"], "mix")
        self.assertFalse(same["diagnostics"])
        _, clean = fixture.compare_wave(files["mix-clean.wav"], files["mix-gain.wav"], "mix")
        difference, = clean["diagnostics"]
        # The gain step coincides with a zero crossing of the targeted sine.
        self.assertEqual((difference["code"], difference["frame"]), ("REFERENCE.AUDITION_PCM_DIFFERS", 3601))

    def test_isolated_gain_host_pair_does_not_claim_two_operating_systems(self):
        fixture = import_module("check-isolated-gain-audition")
        plan = {"format": "OSTF-IsolatedGainAudition-1", "route": {"targetNoteId": "first-a"}}
        receivers = [{"status": "verified", "capture": {"host": name, "os": "Windows", "hostExecutableSha256": digest,
                                                        "instrumentExecutableSha256": "shared"}}
                     for name, digest in (("first host", "a"), ("second host", "b"))]
        pcm = struct.pack("<ff", 0, 0.125)
        observations = [(report, pcm) for report in receivers]
        with patch.object(fixture, "verify", side_effect=observations):
            comparison = fixture.compare_captures("first", "second", plan, {}, across_os=False)
            self.assertTrue(comparison["pcmByteEqual"])
            self.assertEqual((comparison["comparison"], comparison["status"]), ("different-hosts", "matched"))
        with patch.object(fixture, "verify", side_effect=observations):
            with self.assertRaisesRegex(ValueError, "different operating systems"):
                fixture.compare_captures("first", "second", plan, {})
        with patch.object(fixture, "verify", side_effect=observations[:1] * 2):
            with self.assertRaisesRegex(ValueError, "different hosts"):
                fixture.compare_captures("first", "copy", plan, {}, across_os=False)

    def test_isolated_gain_empty_playback_keeps_the_offline_result_separate(self):
        fixture = import_module("check-isolated-gain-audition")
        plan, files = fixture.fixture()
        capture = {"hostExecutableSha256": "a" * 64, "instrumentExecutableSha256": "b" * 64}
        phase = {"device": "test device", "projectSha256": "c" * 64, "observedPositionFrames": 24000}
        offline = {"status": "verified", "capture": capture, "archiveIdentity": plan["archiveIdentity"],
                   "phases": dict.fromkeys(("saved", "reopened"), {"projectSha256": phase["projectSha256"]})}
        _, pcm = fixture.WAVE.float32_wave(files["mix-gain.wav"], 2)
        trace = {"sampleRate": 48000, "omitted": 0, "events": [], "callbackTiming": {"omitted": 0, "blocks": []},
                 "callbackPcm": {"frames": 0, "activationFrames": 0, "written": True}}
        with TemporaryDirectory() as temporary, patch.object(fixture, "verify", return_value=(offline, pcm)):
            directory = Path(temporary)
            (directory / "solo-second.wav").write_bytes(files["second.wav"])
            playback = directory / "playback"
            playback.mkdir()
            (playback / "capture.json").write_text(json.dumps({**capture, "saved": phase, "reopened": phase}))
            for stage in ("saved", "reopened"):
                for label in ("first", "second"):
                    (playback / f"{stage}-{label}.json").write_text(json.dumps(trace))
                    (playback / f"{stage}-{label}.f32").touch()
            result = fixture.verify_playback(directory, plan, files)
            self.assertEqual(result["status"], "observed-unavailable")
            self.assertFalse(result["matchedAfterReopen"])
            self.assertEqual({row["code"] for row in result["diagnostics"]},
                             {"REFERENCE.PLAYBACK_CALLBACKS_UNOBSERVED"})
            (playback / "saved-first.f32").write_bytes(b"invalid nonempty PCM")
            with self.assertRaisesRegex(ValueError, "does not match its PCM sidecar"):
                fixture.verify_playback(directory, plan, files)

    def test_playback_pair_requires_observations_from_both_hosts(self):
        fixture = import_module("check-isolated-gain-audition")
        instance = {"first": {"pcmSha256": "a"}, "second": {"pcmSha256": "b"}}
        first = {"status": "verified", "capture": {"host": "first", "hostExecutableSha256": "c"},
                 "phases": {"saved": {"instances": instance}}}
        second = {**first, "capture": {"host": "second", "hostExecutableSha256": "d"}}
        with patch.object(fixture, "verify_playback", side_effect=[first, second]):
            self.assertTrue(fixture.compare_playback("a", "b", {}, {})["instancePcmByteEqual"])
        with patch.object(fixture, "verify_playback", side_effect=[first, {**second, "status": "observed-unavailable"}]):
            result = fixture.compare_playback("a", "b", {}, {})
            self.assertEqual(result["status"], "observed-unavailable")
            self.assertIsNone(result["instancePcmByteEqual"])

    def test_retained_live_preset_requires_the_verified_fallback_group(self):
        replay = SOURCE["replay_preset_live"]
        name = SOURCE["PRESET_LIVE_EVIDENCE"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.assertEqual(replay(root, {"checks": {}}, None), [])
            with self.assertRaisesRegex(ValueError, "captures disagree"):
                replay(root, {"checks": {name: {"status": "pass"}}}, None)
            (root / name).mkdir()
            with self.assertRaisesRegex(ValueError, "requires verified fallback evidence"):
                replay(root, {"checks": {name: {"status": "pass"}}}, None)

    def test_retained_preset_fallback_requires_the_preset_binding_group(self):
        replay = SOURCE["replay_preset_fallback"]
        name = SOURCE["PRESET_FALLBACK_EVIDENCE"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.assertEqual(replay(root, {"checks": {}}, None), [])
            with self.assertRaisesRegex(ValueError, "fallback disagrees"):
                replay(root, {"checks": {name: {"status": "pass"}}}, None)
            (root / name).mkdir()
            with self.assertRaisesRegex(ValueError, "requires verified preset-map evidence"):
                replay(root, {"checks": {name: {"status": "pass"}}}, None)

    def test_retained_preset_discovery_requires_matching_report_and_directory(self):
        replay = SOURCE["replay_preset_fallback"]
        name = SOURCE["PRESET_FALLBACK_EVIDENCE"]
        binding = SOURCE["PRESET_MAP_EVIDENCE"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            directory = root / name
            directory.mkdir()
            saved_path = root / f"{name}-1.stdout"
            checks = {"checks": {key: {"status": "pass"} for key in (name, binding)}}
            saved = {"receiptSha256": "0" * 64, "discovery": {"scope": "receiving-host-inventory-adapter-replay"}}
            saved_path.write_text(json.dumps(saved), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "discovery disagrees"):
                replay(root, checks, None)
            discovery = directory / "discovery"
            discovery.mkdir()
            result = subprocess.CompletedProcess([], 0, json.dumps(saved).encode(), b"")
            with patch("subprocess.run", return_value=result) as invoke:
                self.assertEqual(replay(root, checks, None), [name])
                self.assertEqual(invoke.call_args.args[0][-2:], ["--discovery", str(discovery)])
            saved.pop("discovery")
            saved_path.write_text(json.dumps(saved), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "discovery disagrees"):
                replay(root, checks, None)

    def test_independent_save_evidence_requires_matching_matrix_status(self):
        replay = SOURCE["replay_tools"]
        name = SOURCE["NATIVE_SAVE_EVIDENCE"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.assertEqual(replay(root, {"checks": {}}, None, None), [])
            with self.assertRaisesRegex(ValueError, "native save evidence disagrees"):
                replay(root, {"checks": {name: {"status": "pass"}}}, None, None)
            (root / name).mkdir()
            with self.assertRaisesRegex(ValueError, "native save evidence disagrees"):
                replay(root, {"checks": {name: {"status": "not-run"}}}, None, None)

    def test_embedded_history_requires_replay_and_matching_matrix_status(self):
        replay = SOURCE["replay_tools"]
        name = SOURCE["EMBEDDED_HISTORY_EVIDENCE"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            matrix = {"checks": {name: {"status": "pass"}}, "environment": {"os": "Windows"}}
            with self.assertRaisesRegex(ValueError, "embedded archive history disagrees"):
                replay(root, matrix, None, None)
            (root / name).mkdir()
            transcript = root / f"{name}-2.stdout"
            transcript.write_bytes(b'{"status":"evidence-matched"}')
            result = subprocess.CompletedProcess([], 0, transcript.read_bytes(), b"")
            with patch("subprocess.run", return_value=result) as invoke:
                self.assertEqual(replay(root, matrix, None, None), [name])
                self.assertEqual(Path(invoke.call_args.args[0][-2]).name, "replay_embedded_archive_history.py")
                transcript.write_bytes(b'{"status":"changed"}')
                with self.assertRaisesRegex(ValueError, "summary differs"):
                    replay(root, matrix, None, None)

    def test_project_sync_requires_retained_inputs_and_replays_fixed_checker(self):
        replay = SOURCE["replay_tools"]
        name = SOURCE["PROJECT_SYNC_EVIDENCE"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            matrix = {"checks": {name: {"status": "pass"}}, "environment": {"os": "Windows"}}
            with self.assertRaisesRegex(ValueError, "Project Sync capture disagrees"):
                replay(root, matrix, None, None)
            capture = root / name
            capture.mkdir()
            transcript = root / f"{name}-2.stdout"
            transcript.write_bytes(b'{"stages":11}')
            result = subprocess.CompletedProcess([], 0, transcript.read_bytes(), b"")
            with patch("subprocess.run", return_value=result) as invoke:
                self.assertEqual(replay(root, matrix, None, None), [name])
                self.assertEqual([Path(arg).name for arg in invoke.call_args.args[0][-4:]],
                                 ["replay_project_sync_capture.py", "report.json", "exports", "host-transactions.json"])
                transcript.write_bytes(b'{"stages":9}')
                with self.assertRaisesRegex(ValueError, "summary differs"):
                    replay(root, matrix, None, None)
            with self.assertRaisesRegex(ValueError, "Project Sync capture disagrees"):
                replay(root, {"checks": {}}, None, None)

    def test_clap_timeline_pair_replays_retained_members_with_the_recorded_comparison_kind(self):
        replay = SOURCE["replay_clap_graph"]
        for name, option in SOURCE["CLAP_GRAPH_PAIRS"].items():
            with self.subTest(name=name), TemporaryDirectory() as temporary:
                root = Path(temporary)
                matrix = {"checks": {name: {"status": "pass"}}}
                with self.assertRaisesRegex(ValueError, "folders disagree"):
                    replay(root, matrix, None)
                pair = root / name
                pair.mkdir()
                transcript = root / f"{name}-1.stdout"
                transcript.write_bytes(b'{"status":"evidence-matched"}')
                result = subprocess.CompletedProcess([], 0, transcript.read_bytes(), b"")
                with patch("subprocess.run", return_value=result) as invoke:
                    self.assertEqual(replay(root, matrix, None), [name])
                    self.assertEqual(invoke.call_args.args[0][-4:],
                                     ["timeline", str(pair / "first"), option, str(pair / "second")])
                    transcript.write_bytes(b'{"status":"other"}')
                    with self.assertRaisesRegex(ValueError, "differs from replay"):
                        replay(root, matrix, None)

    def test_two_editors_requires_retained_inputs_and_replays_fixed_checker(self):
        replay = SOURCE["replay_tools"]
        name = SOURCE["TWO_EDITORS_EVIDENCE"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            matrix = {"checks": {name: {"status": "pass"}}, "environment": {"os": "Windows"}}
            with self.assertRaisesRegex(ValueError, "two-editor capture disagrees"):
                replay(root, matrix, None, None)
            capture = root / name
            capture.mkdir()
            transcript = root / f"{name}-2.stdout"
            transcript.write_bytes(b'{"events":11}')
            result = subprocess.CompletedProcess([], 0, transcript.read_bytes(), b"")
            with patch("subprocess.run", return_value=result) as invoke:
                self.assertEqual(replay(root, matrix, None, None), [name])
                self.assertEqual(invoke.call_args.args[0][-2:], [
                    str(SOURCE["TOOLS"] / "replay_native_two_editors.py"), str(capture)])
                transcript.write_bytes(b'{"events":10}')
                with self.assertRaisesRegex(ValueError, "summary differs"):
                    replay(root, matrix, None, None)
            with self.assertRaisesRegex(ValueError, "two-editor capture disagrees"):
                replay(root, {"checks": {}}, None, None)

    def test_embedded_peer_comparison_replays_both_histories(self):
        replay = SOURCE["replay_tools"]
        primary, peer, comparison = (SOURCE[key] for key in (
            "EMBEDDED_HISTORY_EVIDENCE", "EMBEDDED_HISTORY_PEER", "EMBEDDED_HISTORY_COMPARISON",
        ))
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / primary).mkdir()
            matrix = {"checks": {name: {"status": "pass"} for name in (primary, comparison)},
                      "environment": {"os": "Windows"}}
            with self.assertRaisesRegex(ValueError, "requires two passing retained captures"):
                replay(root, matrix, None, None)
            matrix["checks"][peer] = {"status": "pass"}
            (root / peer).mkdir()
            payload = b'{"status":"evidence-matched"}'
            for name, index in ((primary, 2), (peer, 2), (comparison, 1)):
                (root / f"{name}-{index}.stdout").write_bytes(payload)
            result = subprocess.CompletedProcess([], 0, payload, b"")
            with patch("subprocess.run", return_value=result) as invoke:
                self.assertEqual(replay(root, matrix, None, None), [primary, peer, comparison])
                self.assertEqual(invoke.call_args.args[0][-3:], [str(root / primary), "--peer", str(root / peer)])

    def test_linear_playback_requires_replaying_the_capture_refusal(self):
        name = SOURCE["NATIVE_LINEAR_PLAYBACK"]
        checker = SOURCE["NATIVE_LINEAR_PLAYBACK_CHECKER"]
        replay = SOURCE["replay_direct_sidechain"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            matrix = {"checks": {name: {"status": "pass"}}, "sdk": {"comparedVersion": "1.0.0"}}
            (root / name).mkdir()
            saved = {"sdkVersion": "1.0.0", "capture": {"status": "refused",
                     "issueCodes": ["master-window-differing-pcm"]}}
            transcript = root / f"{name}-1.stdout"
            transcript.write_text(json.dumps(saved), encoding="utf-8")
            observed = subprocess.CompletedProcess([], 0, json.dumps(saved).encode(), b"")
            with patch("subprocess.run", return_value=observed) as run:
                self.assertEqual(replay(root, matrix, None, name, checker), [name])
                self.assertEqual(run.call_args.args[0][-1], str(root / name))
                transcript.write_text(json.dumps({**saved, "capture": {"status": "pass"}}), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "differ from replay"):
                    replay(root, matrix, None, name, checker)

    def test_retained_clap_evidence_requires_matching_matrix_status(self):
        replay = SOURCE["replay_clap_graph"]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.assertEqual(replay(root, {"checks": {}}, None), [])
            with self.assertRaisesRegex(ValueError, "capture folders disagree"):
                replay(root, {"checks": {"clap-graph-loop": {"status": "pass"}}}, None)
            (root / "clap-graph-loop").mkdir()
            with self.assertRaisesRegex(ValueError, "capture folders disagree"):
                replay(root, {"checks": {"clap-graph-loop": {"status": "not-run"}}}, None)

    def test_compare_requires_matching_retained_render_and_refusal(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            captures = [(name, write_capture(root, name)) for name in ("Linux", "Windows")]
            compare = SOURCE["compare_captures"]

            def attach(directory, duration, name="retained-render", frames=48000):
                (directory / f"{name}-1.stdout").write_text(json.dumps({"frames": frames}), encoding="utf-8")
                (directory / f"{name}-2.stdout").write_text(
                    json.dumps({"status": "refused", "requestedCoverage": {"durationTicks": duration}}), encoding="utf-8")
                matrix_path = directory / "matrix.json"
                matrix = json.loads(matrix_path.read_bytes())
                matrix["checks"][name] = {"status": "pass"}
                matrix["artifacts"] = SOURCE["artifacts"](directory)
                matrix_path.write_text(json.dumps(matrix), encoding="utf-8")

            attach(captures[0][1], 961)
            with self.assertRaisesRegex(ValueError, "retained-render differs"):
                compare(captures, None)
            attach(captures[1][1], 962)
            with self.assertRaisesRegex(ValueError, "retained-render differs"):
                compare(captures, None)
            attach(captures[1][1], 961)
            self.assertIn("retained-render", compare(captures, None)["matchingChecks"])
            with self.assertRaisesRegex(ValueError, "retained-render-delay is missing"):
                compare(captures, None, require_retained_variants=True)
            for _, directory in captures:
                attach(directory, 961, "retained-render-delay")
                attach(directory, 961, "retained-render-tempo", frames=36000)
                attach(directory, 961, "retained-render-offset", frames=30000)
                attach(directory, 961, "retained-render-filter-delay", frames=30000)
            matching = compare(captures, None, require_retained_variants=True)["matchingChecks"]
            self.assertNotIn(SOURCE["AUTOMATED_EFFECT_RENDER"], matching)
            for _, directory in captures:
                attach(directory, 961, SOURCE["AUTOMATED_EFFECT_RENDER"], frames=30000)
                attach(directory, 961, SOURCE["LINEAR_EFFECT_RENDER"], frames=30000)
            required = SOURCE["REQUIRED_PRESET_RENDER"]
            self.assertNotIn(required, compare(captures, None, require_retained_variants=True)["matchingChecks"])
            for _, directory in captures:
                for step, code in ((3, "SDK.UNRESOLVED_RESOURCE"), (4, "SDK.STALE_ARTIFACT")):
                    (directory / f"{required}-{step}.stdout").write_text(json.dumps({"code": code}), encoding="utf-8")
                attach(directory, 961, required, frames=30000)
            optional_audio = SOURCE["OPTIONAL_AUDIO_RENDER"]
            matching = compare(captures, None, require_retained_variants=True)["matchingChecks"]
            self.assertNotIn(optional_audio, matching)
            for _, directory in captures:
                attach(directory, 961, optional_audio, frames=30000)
            matching = compare(captures, None, require_retained_variants=True)["matchingChecks"]
            self.assertTrue(set(SOURCE["RETAINED_RENDER_CASES"]) <= set(matching))
            def attach_withdrawal(directory, report):
                (directory / f"{required}-5.stdout").write_text(json.dumps(report), encoding="utf-8")
                matrix_file = directory / "matrix.json"
                matrix = json.loads(matrix_file.read_bytes())
                matrix["checks"][required]["postRecoveryRefusal"] = True
                matrix["artifacts"] = SOURCE["artifacts"](directory)
                matrix_file.write_text(json.dumps(matrix), encoding="utf-8")

            refused = {"code": "HANDOFF_PREVIEW_BLOCKED"}
            for _, directory in captures:
                attach_withdrawal(directory, refused)
            self.assertIn(required, compare(captures, None)["matchingChecks"])
            attach_withdrawal(captures[1][1], {"status": "ready"})
            with self.assertRaisesRegex(ValueError, f"{required} differs"):
                compare(captures, None)
            attach_withdrawal(captures[1][1], refused)
            attach(captures[1][1], 961, "retained-render-offset", frames=30001)
            with self.assertRaisesRegex(ValueError, "retained-render-offset differs"):
                compare(captures, None, require_retained_variants=True)

    def test_expected_refusal_exit_must_match_exactly(self):
        with TemporaryDirectory() as directory:
            runner = SOURCE["Acceptance"](Path(directory), "node", {})
            step = SOURCE["Step"]("python", RUNNER.resolve(), expected_exit=2)
            results = [subprocess.CompletedProcess([], 2), subprocess.CompletedProcess([], 0)]
            with patch("subprocess.run", side_effect=results):
                runner.check("refused", "expected refusal", (step,))
                runner.check("accepted", "unexpected success", (step,))
            self.assertEqual(runner.checks["refused"]["status"], "pass")
            self.assertEqual(runner.checks["refused"]["steps"][0]["expectedExitCode"], 2)
            self.assertEqual(runner.checks["accepted"]["status"], "fail")

    def test_custom_step_timeout_is_enforced_and_recorded(self):
        with TemporaryDirectory() as directory:
            runner = SOURCE["Acceptance"](Path(directory), "node", {})
            long_step = SOURCE["Step"]("python", RUNNER.resolve(), timeout_seconds=600)
            with patch("subprocess.run", side_effect=subprocess.TimeoutExpired([], 600)) as run:
                runner.check("long-fixture", "timed out", (long_step,))
            self.assertEqual(run.call_args.kwargs["timeout"], 600)
            record = runner.checks["long-fixture"]
            self.assertEqual(record["status"], "fail")
            self.assertEqual(record["steps"][0]["error"], "timeout")
            self.assertEqual(record["steps"][0]["timeoutSeconds"], 600)

    def test_compare_requires_matching_external_preset_evidence_when_present(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            linux = write_capture(root, "Linux")
            windows = write_capture(root, "Windows")
            captures = [("Linux", linux), ("Windows", windows)]
            compare = SOURCE["compare_captures"]
            self.assertNotIn("ostfp-required-external-preset", compare(captures, None)["matchingChecks"])

            def attach(directory, status, field="requiredPresetPreflight"):
                report_path = directory / "ostfp-handoff/report.json"
                report = json.loads(report_path.read_bytes())
                report[field] = {"authorized": {"operations": {"read": {"status": status}}}}
                report_path.write_text(json.dumps(report), encoding="utf-8")
                matrix_path = directory / "matrix.json"
                matrix = json.loads(matrix_path.read_bytes())
                matrix["artifacts"] = SOURCE["artifacts"](directory)
                matrix_path.write_text(json.dumps(matrix), encoding="utf-8")

            attach(linux, "ready")
            with self.assertRaisesRegex(ValueError, "ostfp-handoff differs"):
                compare(captures, None)
            attach(windows, "blocked")
            with self.assertRaisesRegex(ValueError, "ostfp-handoff differs"):
                compare(captures, None)
            attach(windows, "ready")
            self.assertIn("ostfp-required-external-preset", compare(captures, None)["matchingChecks"])
            self.assertNotIn("ostfp-required-external-asset-batch", compare(captures, None)["matchingChecks"])
            attach(linux, "ready", "requiredAssetsPreflight")
            attach(windows, "blocked", "requiredAssetsPreflight")
            with self.assertRaisesRegex(ValueError, "ostfp-handoff differs"):
                compare(captures, None)
            attach(windows, "ready", "requiredAssetsPreflight")
            self.assertIn("ostfp-required-external-asset-batch", compare(captures, None)["matchingChecks"])

    def test_replay_detects_modified_missing_and_extra_files(self):
        with TemporaryDirectory() as directory, redirect_stdout(StringIO()), redirect_stderr(StringIO()):
            output = Path(directory)
            trace = output / "trace.txt"
            trace.write_bytes(b"reference observation\n")
            matrix = {"version": 1, "artifacts": SOURCE["artifacts"](output)}
            (output / "matrix.json").write_text(json.dumps(matrix), encoding="utf-8")
            self.assertEqual(SOURCE["verify_matrix"](output), 0)
            trace.write_bytes(b"changed observation\n")
            self.assertEqual(SOURCE["verify_matrix"](output), 1)
            trace.unlink()
            self.assertEqual(SOURCE["verify_matrix"](output), 1)
            trace.write_bytes(b"reference observation\n")
            (output / "extra.txt").touch()
            self.assertEqual(SOURCE["verify_matrix"](output), 1)

    def test_handoff_replay_requires_captured_report_and_runs_fixed_checker(self):
        with TemporaryDirectory() as temporary:
            output = Path(temporary).resolve()
            handoff = output / "ostfp-handoff"
            handoff.mkdir()
            report_path = handoff / "report.json"
            transcript = output / "ostfp-handoff-1.stdout"
            fields = SOURCE["HANDOFF_REPORT_FIELDS"]
            report = {"sdkVersion": "1.0.0", **dict.fromkeys(fields, {"case": 1})}
            matrix = {"sdk": {"comparedVersion": "1.0.0"}, "checks": {
                "ostfp-handoff": {"status": "pass", "requiredReportFields": list(fields),
                                  "steps": [{"script": "unexpected-script.mjs"}]},
                "retained-preview": {"status": "pass"}, "retained-render-offset": {"status": "pass"},
            }}
            replay = SOURCE["replay_handoff"]
            report_path.write_text(json.dumps(report), encoding="utf-8")
            transcript.write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "captured Python result"):
                replay(output, matrix, None)
            stripped = {key: value for key, value in report.items() if key != "externalEffectPlayback"}
            for path in (report_path, transcript):
                path.write_text(json.dumps(stripped), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "missing required replay cases"):
                replay(output, matrix, None)
            for path in (report_path, transcript):
                path.write_text(json.dumps(report), encoding="utf-8")
            with (patch("shutil.which", return_value="node"),
                  patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0)) as execute):
                self.assertEqual(replay(output, matrix, None),
                                 ["ostfp-handoff", "retained-preview", "retained-render-offset"])
                self.assertEqual(execute.call_count, 3)
                script, *arguments = execute.call_args.args[0][1:]
                self.assertTrue(script.endswith("check-ostfp-handoff.mjs"))
                self.assertEqual(arguments[-1], str(output / "retained-render-offset-refused.wav"))
                self.assertNotIn("unexpected-script.mjs", arguments)
                required = SOURCE["REQUIRED_PRESET_RENDER"]
                matrix["checks"][required] = {"status": "pass"}
                self.assertIn(required, replay(output, matrix, None))
                arguments = execute.call_args.args[0]
                self.assertEqual(arguments[-6:], [
                    "--supplied-preset", str(handoff / "external-preset.bin"),
                    "--missing-preset-report", str(output / f"{required}-3.stdout"),
                    "--wrong-preset-report", str(output / f"{required}-4.stdout"),
                ])
                matrix["checks"][required]["postRecoveryRefusal"] = True
                self.assertIn(required, replay(output, matrix, None))
                self.assertEqual(execute.call_args.args[0][-2:], [
                    "--withdrawn-preset-report", str(output / f"{required}-5.stdout"),
                ])

    def test_required_preview_peer_replays_without_overwriting_recorded_audio(self):
        with TemporaryDirectory() as temporary:
            output = Path(temporary)
            handoff = output / "ostfp-handoff"
            handoff.mkdir()
            peer = output / "required-preset-peer.wav"
            expected_bytes = b"verified preview"
            peer.write_bytes(expected_bytes)
            report = {"requiredPresetPreview": {"wavSha256": SOURCE["identity"](peer)["sha256"]}}
            for path in (handoff / "report.json", output / "ostfp-handoff-1.stdout"):
                path.write_text(json.dumps(report), encoding="utf-8")
            matrix = {"checks": {"ostfp-handoff": {
                "status": "pass", "requiredPreviewPeer": SOURCE["identity"](peer),
            }}}

            def replay_peer(command, **options):
                self.assertEqual(command[-2], "--export-required-preview")
                destination = Path(command[-1])
                self.assertNotEqual(destination, peer)
                destination.write_bytes(expected_bytes)
                return subprocess.CompletedProcess(command, 0)

            replay = SOURCE["replay_handoff"]
            with (patch("shutil.which", return_value="node"),
                  patch("subprocess.run", side_effect=replay_peer)):
                self.assertEqual(replay(output, matrix, None), ["ostfp-handoff"])
                self.assertEqual(peer.read_bytes(), expected_bytes)
                peer.write_bytes(b"substituted")
                with self.assertRaisesRegex(ValueError, "differs from the recorded WAV"):
                    replay(output, matrix, None)

    def test_retained_effect_reopen_requires_its_own_capture_and_a_passing_dsp_render(self):
        replay = SOURCE["replay_retained_effect"]
        name = SOURCE["RETAINED_EFFECT_EVIDENCE"]
        render = SOURCE["RETAINED_EFFECT_RENDER"]
        with TemporaryDirectory() as temporary:
            output = Path(temporary)
            checks = {name: {"status": "pass"}}
            matrix = {"checks": checks}
            with self.assertRaisesRegex(ValueError, "disagrees with the matrix result"):
                replay(output, matrix, None)
            (output / name).mkdir()
            with self.assertRaisesRegex(ValueError, "requires a passing filter/delay render"):
                replay(output, matrix, None)
            checks[render] = {"status": "pass"}
            (output / f"{render}-1.stdout").write_text(json.dumps({"receiptSha256": "a" * 64}), encoding="utf-8")
            (output / f"{name}-1.stdout").write_text('{"verified": true}', encoding="utf-8")
            with patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0, b"{}", b"")) as run:
                with self.assertRaisesRegex(ValueError, "differs from replay"):
                    replay(output, matrix, None)
                command = run.call_args.args[0]
                self.assertEqual(command[-4:-2], [str(output / name / "reaper"), str(output / name / "transit")])
                self.assertEqual(command[-2:], ["--receipt-sha256", "a" * 64])

    def test_legacy_effect_reopen_accepts_only_absent_preflight(self):
        replay = SOURCE["replay_retained_effect"]
        name = SOURCE["LINEAR_EFFECT_EVIDENCE"]
        render = SOURCE["LINEAR_EFFECT_RENDER"]
        with TemporaryDirectory() as temporary:
            output = Path(temporary)
            (output / name).mkdir()
            checks = {name: {"status": "pass"}, render: {"status": "pass"}}
            (output / f"{render}-1.stdout").write_text(json.dumps({"receiptSha256": "b" * 64}), encoding="utf-8")
            transcript = output / f"{name}-1.stdout"
            selection = {"wavSha256": "a" * 64, "portableRender": {"matches": True}}
            transcript.write_text(json.dumps({"receivers": [{"selection": selection}]}), encoding="utf-8")
            current = {"receivers": [{"selection": {
                **selection, "portableRender": {"matches": True, "preflight": {"status": "ready"}},
            }}]}
            with patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0, json.dumps(current).encode(), b"")):
                self.assertEqual(replay(output, {"checks": checks}, None, name, render), [name])
                selection["portableRender"]["preflight"] = {"status": "blocked"}
                transcript.write_text(json.dumps({"receivers": [{"selection": selection}]}), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "differs from replay"):
                    replay(output, {"checks": checks}, None, name, render)

    def test_automated_effect_receipt_cannot_use_the_static_render(self):
        replay = SOURCE["replay_retained_effect"]
        name = SOURCE["AUTOMATED_EFFECT_EVIDENCE"]
        render = SOURCE["AUTOMATED_EFFECT_RENDER"]
        with TemporaryDirectory() as temporary:
            output = Path(temporary)
            (output / name).mkdir()
            checks = {name: {"status": "pass"}, SOURCE["RETAINED_EFFECT_RENDER"]: {"status": "pass"}}
            matrix = {"checks": checks}
            with self.assertRaisesRegex(ValueError, "requires a passing filter/delay render"):
                replay(output, matrix, None, name, render)
            checks[render] = {"status": "pass"}
            (output / f"{render}-1.stdout").write_text(json.dumps({"receiptSha256": "b" * 64}), encoding="utf-8")
            (output / f"{name}-1.stdout").write_text('{"verified": true}', encoding="utf-8")
            with patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0, b'{"verified": true}', b"")) as run:
                self.assertEqual(replay(output, matrix, None, name, render), [name])
                self.assertIn(str(output / "ostfp-handoff/portable-automated-replay.ostfp"), run.call_args.args[0])
                self.assertEqual(run.call_args.args[0][-2:], ["--receipt-sha256", "b" * 64])

    def test_released_handoff_requires_its_explicit_reader_evidence(self):
        replay = SOURCE["replay_handoff"]
        case = {"status": "pass", "readerContract": "sdk-1.0", "requiredReportFields": ["requiredPresetReader"]}
        matrix = {"sdk": {"comparedVersion": "1.0.0"}, "checks": {"ostfp-handoff": case}}
        with TemporaryDirectory() as temporary:
            output = Path(temporary)
            handoff = output / "ostfp-handoff"
            handoff.mkdir()
            paths = (handoff / "report.json", output / "ostfp-handoff-1.stdout")
            released = {"sdkVersion": "1.0.0", "requiredPresetReader": {"missingCode": "SDK.UNRESOLVED_RESOURCE"}}
            for path in paths:
                path.write_text(json.dumps(released), encoding="utf-8")
            with (patch("shutil.which", return_value="node"),
                  patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0))):
                self.assertEqual(replay(output, matrix, None), ["ostfp-handoff"])
            for path in paths:
                path.write_text(json.dumps({"sdkVersion": "1.0.0"}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "missing required replay cases"):
                replay(output, matrix, None)

    def test_tools_replay_checks_receipts_without_starting_hosts(self):
        with TemporaryDirectory() as temporary:
            output = Path(temporary)
            replay = SOURCE["replay_tools"]
            names = ("tools-editing", "tools-companion", "tools-split-audio", "tools-discovery")
            commit = "a" * 40
            matrix = {"sourceCommit": commit, "environment": {"os": "Linux"},
                      "checks": {name: {"status": "pass", "sourceBound": name != "tools-split-audio",
                                        "replayRevision": 1} for name in names}}
            summary = {"cases": 8, "hostOutcomes": 12, "replayPlatform": "Linux"}
            (output / "tools-editing-2.stdout").write_bytes(b"Verified retained artifacts for 46 paired cases\n")
            (output / "tools-companion-2.stdout").write_text(json.dumps(summary), encoding="utf-8")
            (output / "tools-split-audio-2.stdout").write_bytes(b'{"operation": "split-notes"}\n')
            (output / "tools-discovery-2.stdout").write_bytes(b"Verified retained artifacts for 24 startup and editing cases\n")
            outcomes = (
                b"Verified retained artifacts for 46 paired cases\r\n",
                json.dumps({**summary, "replayPlatform": "Windows"}).encode(),
                b'{"operation": "split-notes"}\r\n',
                b"Verified retained artifacts for 24 startup and editing cases\r\n",
            )
            with patch("subprocess.run", side_effect=[subprocess.CompletedProcess([], 0, value) for value in outcomes]) as execute:
                self.assertEqual(replay(output, matrix, None, None), list(names))
                flags = ("--verify-evidence", "--verify", "--verify", "--verify-evidence")
                for name, call, flag in zip(names, execute.call_args_list, flags, strict=True):
                    arguments = call.args[0]
                    self.assertIn(flag, arguments)
                    self.assertEqual(commit in arguments, name != "tools-split-audio")
                    self.assertNotIn("--host-adapter", arguments)
                self.assertIn("--require-preview-stale", execute.call_args_list[0].args[0])
                self.assertIn("--javascript", execute.call_args_list[2].args[0])
                self.assertIn("--require-initialize-trace", execute.call_args_list[3].args[0])
            with patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0, b"unexpected\n")):
                with self.assertRaisesRegex(ValueError, "summary differs"):
                    replay(output, matrix, None, None)

    def test_failed_check_does_not_pass_dependents_or_prevent_independent_checks(self):
        with TemporaryDirectory() as directory:
            runner = SOURCE["Acceptance"](Path(directory), "node", {})
            step = SOURCE["Step"]("python", RUNNER.resolve())
            results = [subprocess.CompletedProcess([], 1), subprocess.CompletedProcess([], 0)]
            with patch("subprocess.run", side_effect=results) as execute:
                runner.check("refused", "failed process", (step,))
                runner.check("dependent", "dependent process", (step,), depends=("refused",))
                runner.check("optional", "missing option", (step,), unavailable="Missing native binary.")
                runner.check("independent", "independent process", (step,))
            self.assertEqual(execute.call_count, 2)
            self.assertEqual([record["status"] for record in runner.checks.values()],
                             ["fail", "not-run", "not-run", "pass"])
            self.assertEqual(runner.checks["dependent"]["prerequisites"], ["refused"])

    def test_compare_matches_portable_results_and_rejects_wrong_platform_or_commit(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            linux = write_capture(root, "Linux")
            windows = write_capture(root, "Windows")
            captures = [("Linux", linux), ("Windows", windows)]
            compare = SOURCE["compare_captures"]
            merged = compare(captures, "a" * 40)
            self.assertEqual(merged["matchingChecks"], list(SOURCE["PORTABLE_RESULTS"]))
            self.assertEqual(list(merged["captures"]), ["Linux", "Windows"])
            self.assertNotEqual(merged["captures"]["Linux"]["library"], merged["captures"]["Windows"]["library"])
            with self.assertRaisesRegex(ValueError, "Capture OS"):
                compare([("Darwin", linux), ("Windows", windows)], None)
            with self.assertRaisesRegex(ValueError, "source commit"):
                compare(captures, "b" * 40)
            with self.assertRaisesRegex(ValueError, "Duplicate capture"):
                compare([("Linux", linux), ("Linux", linux)], None)

    def test_compare_detects_pcm_changes_skipped_checks_and_native_identity_mismatch(self):
        for options, diagnostic in [
            ({"sample": 0.25}, "offline-graphs differs"),
            ({"status": "not-run"}, "offline-graphs did not pass"),
            ({"report_library": "other-binary"}, "does not bind"),
        ]:
            with self.subTest(options=options), TemporaryDirectory() as temporary:
                root = Path(temporary)
                captures = [("Linux", write_capture(root, "Linux")),
                            ("Windows", write_capture(root, "Windows", **options))]
                with self.assertRaisesRegex(ValueError, diagnostic):
                    SOURCE["compare_captures"](captures, "a" * 40)

    def test_required_ump_receiver_binds_native_observations(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            captures = [(name, write_capture(root, name)) for name in ("Linux", "Windows")]
            compare = SOURCE["compare_captures"]
            with self.assertRaisesRegex(ValueError, "UMP receiver did not pass"):
                compare(captures, None, require_ump_receiver=True)
            for name, directory in captures:
                matrix_path = directory / "matrix.json"
                matrix = json.loads(matrix_path.read_bytes())
                binary_id = name + "-receiver"
                matrix["environment"]["architecture"] = "AMD64" if name == "Windows" else "x86_64"
                matrix["native"]["binaries"]["umpReceiver"] = {"sha256": binary_id}
                matrix["checks"]["midi2-native-receiver"] = {"status": "pass"}
                report = {"receiverSha256": binary_id, "sdkVersion": "1.0.0",
                          "platform": "win32" if name == "Windows" else "linux", "architecture": "x64",
                          "rate": 48000, "frames": 2112, "stretch": 256, "tolerance": 2e-7, "peakError": 5e-8,
                          "resetSilent": True, "partitionsEqual": True, "missingResetRefused": True,
                          "wrongChannelRefused": True}
                report_path = directory / "midi2-native-receiver-1.stdout"
                report_path.write_text(json.dumps(report), encoding="utf-8")
                matrix["artifacts"] = SOURCE["artifacts"](directory)
                matrix_path.write_text(json.dumps(matrix), encoding="utf-8")
            accepted = compare(captures, None, require_ump_receiver=True)
            self.assertIn("midi2-native-receiver", accepted["matchingChecks"])
            self.assertEqual(accepted["captures"]["Windows"]["umpReceiver"]["maxAbsoluteError"], 5e-8)
            for key, invalid, reason in (("receiverSha256", "other", "does not bind"),
                                         ("peakError", 1e-6, "acceptance conditions"),
                                         ("resetSilent", False, "acceptance conditions")):
                report_path.write_text(json.dumps({**report, key: invalid}), encoding="utf-8")
                matrix["artifacts"] = SOURCE["artifacts"](directory)
                matrix_path.write_text(json.dumps(matrix), encoding="utf-8")
                with self.subTest(key=key), self.assertRaisesRegex(ValueError, reason):
                    compare(captures, None, require_ump_receiver=True)

    def test_addressed_ump_compares_packets_and_allows_platform_pcm_hashes(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            captures = [(name, write_capture(root, name)) for name in ("Linux", "Windows")]
            compare = SOURCE["compare_captures"]
            with self.assertRaisesRegex(ValueError, "addressed UMP audition did not pass"):
                compare(captures, None, require_addressed_ump=True)

            def attach(name, directory, packet):
                matrix_path = directory / "matrix.json"
                matrix = json.loads(matrix_path.read_bytes())
                binary = {"byteLength": 30, "sha256": name + "-receiver"}
                arch = "AMD64" if name == "Windows" else "x86_64"
                matrix["environment"]["architecture"] = arch
                matrix["native"]["binaries"]["umpReceiver"] = {"name": "receiver", **binary}
                matrix["checks"]["midi2-addressed-audition"] = {"status": "pass"}
                report = {"platform": name, "architecture": arch, "receiver": binary, "sdkVersion": "1.0.0",
                          "status": "matched", "scope": "standalone-offline-ump-receiver", "score": {"sha256": "common"},
                          "packets": [[frame, packet, 0] for frame in (0, 0, 2400, 2400, 3600, 4800, 7200)],
                          "losses": [], "peakAbsoluteError": 1e-7, "tolerance": 2e-7,
                          "rateHz": 48000, "frames": 8000, "frameScale": 1200,
                          "pcm": {"sha256": name + "-pcm", "byteLength": 32000},
                          "reopen": dict.fromkeys(("scoreBytes", "packetWords", "pcmBytes"), True),
                          "missingResetRefused": True,
                          "wrongNoteIndexFirstDifference": {"frame": 3601, "channel": 0, "absoluteError": .01}}
                (directory / "midi2-addressed-audition-1.stdout").write_text(json.dumps(report), encoding="utf-8")
                matrix["artifacts"] = SOURCE["artifacts"](directory)
                matrix_path.write_text(json.dumps(matrix), encoding="utf-8")

            for name, directory in captures:
                attach(name, directory, 1)
            result = compare(captures, None, require_addressed_ump=True)
            self.assertIn("midi2-addressed-audition", result["matchingChecks"])
            attach(*captures[1], packet=2)
            with self.assertRaisesRegex(ValueError, "midi2-addressed-audition differs"):
                compare(captures, None, require_addressed_ump=True)


if __name__ == "__main__":
    unittest.main()
