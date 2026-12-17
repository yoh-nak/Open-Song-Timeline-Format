# SPDX-License-Identifier: MIT
"""Acceptance checks for the host-independent retained audio export."""

from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
import os
from pathlib import Path
from struct import iter_unpack, pack
import subprocess
import sys
from threading import Barrier
from tempfile import TemporaryDirectory
import unittest
import wave
from xml.etree import ElementTree
from zipfile import ZipFile


HERE = Path(__file__).resolve().parent
BASELINE = HERE.parents[1] / "reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp"


def windows_publication_args(flag):
    publisher = os.environ.get("OSTF_TEST_WINDOWS_PUBLISHER")
    return [flag, publisher] if os.name == "nt" and publisher else []


def replace_reviewed_automation(project, receipt, changed, edit):
    witness = json.loads(receipt.read_bytes())
    with ZipFile(project) as source, ZipFile(changed, "w") as destination:
        production = json.loads(source.read("production.json"))
        edit(production)
        members = {"production.json": json.dumps(production).encode()}
        dsp = json.loads(source.read("dsp.json"))
        dsp["productionSha256"] = sha256(members["production.json"]).hexdigest()
        members["dsp.json"] = json.dumps(dsp).encode()
        manifest = json.loads(source.read("manifest.json"))
        for entry in manifest["documents"]:
            if entry["path"] in members:
                data = members[entry["path"]]
                entry["sha256"] = sha256(data).hexdigest()
                subject = Path(entry["path"]).stem
                witness["subjects"][subject] = {"sha256": entry["sha256"], "byteLength": len(data)}
        members["manifest.json"] = json.dumps(manifest).encode()
        for entry in source.infolist():
            changed_bytes = members.get(entry.filename)
            destination.writestr(entry, source.read(entry) if changed_bytes is None else changed_bytes)
    return json.dumps(witness).encode()


def chain_fixture(base, second, order, *, external_preset=False):
    with ZipFile(base) as source:
        manifest, production, dsp = (json.loads(source.read(path)) for path in (
            "manifest.json", "production.json", "dsp.json"))
        channel = next(row for row in production["channels"] if row["id"] == "source")
        original, = channel["deviceIds"]
        initial = next(row for row in production["devices"] if row["id"] == original)
        channel["deviceIds"] = [original if name == "original" else name for name in order]
        changed = {}
        for name, bypass, state in (("gain-two", False, second), ("gain-bypassed", True, b"opaque")):
            asset_id, asset_path = f"{name}-state", f"assets/{name}.bin"
            changed[asset_path] = state
            common = {"purpose": "pluginState", "sha256": sha256(state).hexdigest(),
                      "mediaType": "application/octet-stream"}
            production["devices"].append({**initial, "id": name, "bypass": bypass, "stateAssetId": asset_id})
            production["assets"].append({**common, "id": asset_id, "uri": asset_path,
                                         "byteLength": len(state)})
            manifest["assets"].append({**common, "id": asset_id, "path": asset_path, "sizeBytes": len(state)})
            manifest["bindings"].append({"documentPath": "production.json", "resourceKind": "productionAsset",
                                         "resourceId": asset_id, "assetId": asset_id})
        if external_preset:
            manifest["externalAssets"].append({"id": "gain-two-preset", "uri": "https://example.invalid/gain-two",
                                               "purpose": "pluginPreset", "onMissing": "fail",
                                               "authorizationRequired": True, "sha256": sha256(second).hexdigest()})
        changed["production.json"] = json.dumps(production).encode()
        dsp["productionSha256"] = sha256(changed["production.json"]).hexdigest()
        changed["dsp.json"] = json.dumps(dsp).encode()
        for row in manifest["documents"]:
            if row["path"] in changed:
                row["sha256"] = sha256(changed[row["path"]]).hexdigest()
        changed["manifest.json"] = json.dumps(manifest).encode()
        result = BytesIO()
        with ZipFile(result, "w") as destination:
            for member in source.infolist():
                destination.writestr(member, changed.pop(member.filename, None) or source.read(member))
            for name, payload in changed.items():
                destination.writestr(name, payload)
    return original, result.getvalue()


class RetainedPreviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not BASELINE.is_file():
            raise unittest.SkipTest("Run tools/bootstrap_baseline.py first.")
        workspace = TemporaryDirectory()
        cls.addClassCleanup(workspace.cleanup)
        cls.root = Path(workspace.name)
        cls.fixtures = cls.root / "fixtures"
        subprocess.run([sys.executable, "-B", str(HERE / "check-ostfp-handoff.py"), str(BASELINE),
                        "--export", str(cls.fixtures), "--with-portable-replay"], check=True, capture_output=True)
        cls.receipt = cls.fixtures / "report.json"
        cls.expected = json.loads(cls.receipt.read_bytes())

    def replay(self, project, destination, duration=960, receipt=None, preset=None, check_portable_render=False,
               receipt_sha256=None, start_tick=0, assets=(), archive_sha256=None):
        result = subprocess.run([
            sys.executable, "-B", str(HERE / "ostfp_handoff_preview.py"), str(project),
            str(receipt or self.receipt), str(destination), "--channel", "source",
            "--start-tick", str(start_tick), "--duration-ticks", str(duration),
            *(("--external-preset", str(preset)) if preset is not None else ()),
            *(value for identifier, path in assets for value in ("--external-asset", identifier, str(path))),
            *(("--receipt-sha256", receipt_sha256) if receipt_sha256 is not None else ()),
            *(("--expected-archive-sha256", archive_sha256) if archive_sha256 is not None else ()),
            *(("--check-portable-render",) if check_portable_render else ()),
        ], check=False, capture_output=True)
        self.assertIn(result.returncode, (0, 2), result.stderr)
        return result.returncode, json.loads(result.stdout)

    def test_standalone_export_verifies_host_selected_audio_and_preset(self):
        archive = self.fixtures / "portable-optional-audio.ostfp"
        receipt = self.fixtures / "portable-optional-audio-report.json"
        reviewed = json.loads(receipt.read_bytes())["subjects"]
        intervals = {"start_tick": reviewed["coverage"]["startTick"],
                     "duration": reviewed["coverage"]["durationTicks"]}
        audio = self.fixtures / "external-audio.wav"
        preset = self.fixtures / "external-preset.bin"
        assets = (("optional-audio", audio), ("optional-preset", preset))
        destination = self.root / "verified-standalone.wav"
        source = archive.read_bytes()
        code, report = self.replay(archive, destination, receipt=receipt, assets=assets,
                                   check_portable_render=True, **intervals)
        self.assertEqual(code, 0, report)
        self.assertEqual([row["id"] for row in report["verifiedExternalAssets"]], ["optional-audio", "optional-preset"])
        self.assertEqual(report["resourceBindingFindings"][0]["code"], "unbound-resource")
        output = destination.read_bytes()
        self.assertTrue(report["portableRender"]["matches"])
        preflight = report["portableRender"]["preflight"]
        self.assertEqual(preflight["archiveIdentity"], report["archiveIdentity"])
        self.assertEqual(preflight["dspIdentity"], reviewed["dsp"])
        self.assertEqual(preflight["productionIdentity"], reviewed["production"])
        self.assertEqual(preflight["inputIdentity"], reviewed["input"])
        self.assertEqual(preflight["verifiedExternalAssets"], {
            entry["id"]: entry["identity"] for entry in report["verifiedExternalAssets"]
        })
        self.assertEqual(sha256(output).hexdigest(), report["wavSha256"])
        reference = self.root / "without-optional-assets.wav"
        baseline_code, baseline = self.replay(archive, reference, receipt=receipt, check_portable_render=True,
                                             **intervals)
        self.assertEqual(baseline_code, 0, baseline)
        self.assertEqual(output, reference.read_bytes())

        code, refusal = self.replay(archive, destination, receipt=receipt, assets=(("optional-audio", preset),),
                                    **intervals)
        self.assertEqual(code, 2)
        self.assertEqual((refusal["findings"][0]["targetId"], refusal["findings"][0]["pointer"]),
                         ("optional-audio", "/externalAssets/1/sha256"))
        self.assertEqual(destination.read_bytes(), output)
        self.assertEqual(archive.read_bytes(), source)

        missing = self.root / "absent.wav"
        unused = self.root / "not-written.wav"
        code, refusal = self.replay(archive, unused, receipt=receipt, assets=(("optional-audio", missing),), **intervals)
        self.assertEqual(code, 2)
        self.assertEqual((refusal["code"], refusal["targetId"], refusal["pointer"]),
                         ("SDK.UNRESOLVED_RESOURCE", "optional-audio", "/externalAssets"))
        self.assertFalse(unused.exists())

    def test_export_is_exact_and_keeps_the_package(self):
        project = self.fixtures / "handoff.ostfp"
        original = project.read_bytes()
        destination = self.root / "accepted.wav"
        exit_code, result = self.replay(project, destination)
        self.assertEqual(exit_code, 0)
        self.assertEqual(result["archiveIdentity"]["sha256"], sha256(original).hexdigest())
        self.assertEqual(result["receiptSha256"], sha256(self.receipt.read_bytes()).hexdigest())
        self.assertEqual(result["wavSha256"], self.expected["subjects"]["retainedWav"]["sha256"])
        self.assertEqual(result["pcmSha256"], self.expected["preview"]["pcmSha256"])
        self.assertEqual(result["previewAssessment"]["status"], "requires-check")
        self.assertEqual(result["relationship"], "unassessed")
        self.assertEqual(result["sourceClockBoundaries"], [
            {"tick": 0, "numerator": "0", "denominator": "1", "sampleFrame": 0},
            {"tick": 960, "numerator": "48000", "denominator": "1", "sampleFrame": 48000},
        ])
        with ZipFile(project) as archive:
            self.assertEqual(destination.read_bytes(), archive.read("assets/retained.wav"))
        self.assertEqual(project.read_bytes(), original)

    def test_required_opaque_companion_refuses_retained_audio(self):
        from test_package_c_reviewed_opening import with_opaque_companion

        archive = (self.fixtures / "handoff.ostfp").read_bytes()
        destination = self.root / "opaque-companion.wav"
        project = self.root / "opaque-optional.ostfp"
        optional, _ = with_opaque_companion(archive, "supplement", False)
        project.write_bytes(optional)
        code, report = self.replay(project, destination)
        self.assertEqual(code, 0, report)
        output = destination.read_bytes()

        project = self.root / "opaque-required.ostfp"
        required, finding = with_opaque_companion(archive, "supplement", True)
        project.write_bytes(required)
        code, report = self.replay(project, destination)
        self.assertEqual(code, 2, report)
        self.assertEqual(report["code"], "HANDOFF_PREVIEW_BLOCKED")
        self.assertIn(finding, report["findings"])
        self.assertEqual(report["previewAssessment"]["reason"], "required-companion-semantics-required")
        self.assertEqual(project.read_bytes(), required)
        self.assertEqual(destination.read_bytes(), output)

    def test_reviewed_receipt_companion_is_checked_for_this_preview(self):
        from ostfp_handoff_preview import REFERENCE_RECEIPT_FAMILY
        from test_package_c_reviewed_opening import with_opaque_companion

        source = (self.fixtures / "handoff.ostfp").read_bytes()
        receipt = self.receipt.read_bytes()
        pinned_receipt = sha256(receipt).hexdigest()
        approved, finding = with_opaque_companion(source, "supplement", True,
                                                  family=REFERENCE_RECEIPT_FAMILY, data=receipt)
        project = self.root / "reviewed-companion.ostfp"
        project.write_bytes(approved)
        pinned_archive = sha256(approved).hexdigest()
        output = self.root / "reviewed-companion.wav"
        code, report = self.replay(project, output, archive_sha256=pinned_archive)
        self.assertEqual((code, report["code"]), (2, "HANDOFF_PREVIEW_BLOCKED"))
        self.assertFalse(output.exists())
        code, report = self.replay(project, output, receipt_sha256=pinned_receipt, archive_sha256=pinned_archive)
        self.assertEqual(code, 0, report)
        self.assertEqual(report["reviewedRequiredCompanions"], [{
            "id": finding["targetId"], "memberPath": finding["memberPath"],
            "identity": {"sha256": pinned_receipt, "byteLength": len(receipt)},
        }])
        self.assertEqual(sha256(output.read_bytes()).hexdigest(), self.expected["subjects"]["retainedWav"]["sha256"])
        self.assertEqual(project.read_bytes(), approved)
        outside = self.root / "outside-reviewed-companion.wav"
        code, report = self.replay(project, outside, duration=961, receipt_sha256=pinned_receipt,
                                   archive_sha256=pinned_archive)
        self.assertEqual((code, report["code"]), (2, "HANDOFF_SUBJECT_MISMATCH"))
        self.assertFalse(outside.exists())

        changed, _ = with_opaque_companion(source, "supplement", True,
                                           family=REFERENCE_RECEIPT_FAMILY, data=receipt + b"\n")
        project.write_bytes(changed)
        previous_output = output.read_bytes()
        code, report = self.replay(project, output, receipt_sha256=pinned_receipt, archive_sha256=pinned_archive)
        self.assertEqual((code, report["code"]), (2, "SDK.STALE_ARTIFACT"))
        code, report = self.replay(project, output, receipt_sha256=pinned_receipt,
                                   archive_sha256=sha256(changed).hexdigest())
        self.assertEqual((code, report["code"]), (2, "HANDOFF_PREVIEW_BLOCKED"))
        self.assertEqual(project.read_bytes(), changed)
        self.assertEqual(output.read_bytes(), previous_output)

    def test_javascript_reopens_reviewed_required_receipt(self):
        from ostfp_handoff_preview import REFERENCE_RECEIPT_FAMILY
        from test_package_c_reviewed_opening import with_opaque_companion

        source = (self.fixtures / "handoff.ostfp").read_bytes()
        receipt = self.receipt.read_bytes()
        receipt_sha = sha256(receipt).hexdigest()
        archive, _ = with_opaque_companion(source, "supplement", True, family=REFERENCE_RECEIPT_FAMILY, data=receipt)
        project = self.root / "peer-review.ostfp"
        project.write_bytes(archive)
        python_wav = self.root / "peer-python.wav"
        javascript_wav = self.root / "peer-javascript.wav"
        archive_sha = sha256(archive).hexdigest()
        code, expected = self.replay(project, python_wav, receipt_sha256=receipt_sha, archive_sha256=archive_sha)
        self.assertEqual(code, 0, expected)

        def reopen(pin, reviewed_receipt=receipt_sha, destination=javascript_wav):
            process = subprocess.run([
                "node", str(HERE / "check-ostfp-handoff.mjs"), str(self.fixtures),
                "--reviewed-companion-archive", str(project), "--expected-archive-sha256", pin,
                "--receipt-sha256", reviewed_receipt, "--export-reviewed-companion-preview", str(destination),
                *windows_publication_args("--python-reader"),
            ], check=False, capture_output=True)
            self.assertTrue(process.stdout, process.stderr)
            return process.returncode, json.loads(process.stdout)

        code, refused = reopen(archive_sha, "0" * 64)
        self.assertEqual((code, refused["code"]), (2, "HANDOFF_RECEIPT_MISMATCH"))
        self.assertFalse(javascript_wav.exists())
        unavailable = self.root / "missing-output-directory" / "preview.wav"
        code, refused = reopen(archive_sha, destination=unavailable)
        self.assertEqual((code, refused["code"], refused["targetId"], refused["pointer"]),
                         (2, "HANDOFF_OUTPUT_UNAVAILABLE", "delivery", "/output"))
        self.assertEqual(refused["archiveIdentity"], expected["archiveIdentity"])
        self.assertFalse(unavailable.exists())
        self.assertEqual(project.read_bytes(), archive)
        code, actual = reopen(archive_sha)
        self.assertEqual(code, 0, actual)
        for field in ("archiveIdentity", "receiptSha256", "reviewedRequiredCompanions",
                      "coverage", "sourceClockBoundaries", "frames", "wavSha256", "pcmSha256"):
            with self.subTest(field=field):
                self.assertEqual(actual[field], expected[field])
        self.assertEqual(javascript_wav.read_bytes(), python_wav.read_bytes())
        code, duplicate = reopen(archive_sha)
        self.assertEqual((code, duplicate["code"]), (2, "HANDOFF_OUTPUT_EXISTS"))

        changed, _ = with_opaque_companion(source, "supplement", True,
                                           family=REFERENCE_RECEIPT_FAMILY, data=receipt + b"\\n")
        project.write_bytes(changed)
        code, refused = reopen(archive_sha)
        self.assertEqual((code, refused["code"]), (2, "SDK.STALE_ARTIFACT"))
        code, refused = reopen(sha256(changed).hexdigest())
        self.assertEqual((code, refused["code"]), (2, "HANDOFF_PREVIEW_BLOCKED"))
        self.assertEqual(javascript_wav.read_bytes(), python_wav.read_bytes())
        self.assertEqual(project.read_bytes(), changed)

        unsupported, _ = with_opaque_companion(source, "metadata", True,
                                               family=REFERENCE_RECEIPT_FAMILY, data=receipt)
        project.write_bytes(unsupported)
        code, refused = reopen(sha256(unsupported).hexdigest())
        self.assertEqual((code, refused["code"]), (2, "HANDOFF_PREVIEW_BLOCKED"))
        self.assertEqual(javascript_wav.read_bytes(), python_wav.read_bytes())

    def test_declines_a_changed_subject_or_range_before_creating_output(self):
        for subject in ("settings", "dsp", "input", "requestedCoverage"):
            with self.subTest(subject=subject):
                project = self.fixtures / ("handoff.ostfp" if subject == "requestedCoverage"
                                           else f"changed-{subject}.ostfp")
                destination = self.root / f"refused-{subject}.wav"
                exit_code, result = self.replay(project, destination,
                                                duration=961 if subject == "requestedCoverage" else 960)
                self.assertEqual(exit_code, 2)
                self.assertEqual(result["code"], "HANDOFF_SUBJECT_MISMATCH")
                self.assertIn(subject, result["changedSubjects"])
                self.assertFalse(destination.exists())

    def test_filter_delay_receive_binds_scan_and_preserves_original_state(self):
        sample = import_module("receive-retained-effect")
        project = self.fixtures / "portable-filter-delay-replay.ostfp"
        receipt = self.fixtures / "portable-filter-delay-replay-report.json"
        original = project.read_bytes()
        reviewed = receipt.read_bytes()
        pin = sha256(reviewed).hexdigest()
        inventory = {"format": sample.inventory_contract.INVENTORY_FORMAT, "rendererKind": "clap", "rendererIds": []}
        report, wav = sample.prepare(original, reviewed, pin, json.dumps(inventory).encode())
        self.assertEqual(report["targetFrameRange"], [12000, 42000])
        self.assertEqual(report["portableRender"]["compensationFrames"], 3)
        self.assertEqual(report["portableRender"]["tailFrames"], 8)
        self.assertTrue(report["portableRender"]["matches"])
        self.assertEqual(report["nativeEffectDiagnostic"]["pointer"], "/devices/0/plugin")
        self.assertEqual(report["savedState"]["byteLength"], 12)
        self.assertIsNotNone(wav)
        inventory["rendererIds"] = [report["nativeDiscovery"]["renderer"]["id"]]
        refused, payload = sample.prepare(original, reviewed, pin, json.dumps(inventory).encode())
        self.assertEqual(refused["code"], "HANDOFF_NATIVE_EFFECT_LISTED")
        self.assertIsNone(payload)
        self.assertEqual(original, project.read_bytes())

        listed, state = sample.prepare(original, reviewed, pin, json.dumps(inventory).encode(), select_native=True)
        self.assertEqual(listed["status"], "native-state-ready")
        self.assertTrue(listed["requiresHostStateLoad"])
        self.assertEqual(listed["targetFrameRange"], [12000, 42000])
        self.assertEqual(listed["inputAssetFrameRange"], [11, 30011])
        self.assertEqual(listed["savedState"]["sha256"], sha256(state).hexdigest())
        with ZipFile(project) as archive:
            self.assertEqual(state, archive.read("assets/example-native-state.bin"))
        inventory["rendererIds"] = []
        absent, absent_state = sample.prepare(original, reviewed, pin, json.dumps(inventory).encode(), select_native=True)
        self.assertEqual(absent["code"], "HANDOFF_NATIVE_EFFECT_NOT_LISTED")
        self.assertIsNone(absent_state)

    def test_missing_effect_linear_replay_requires_the_declared_preset(self):
        receiver = import_module("receive-retained-effect")
        archive = self.fixtures / "portable-linear-required-preset.ostfp"
        source = archive.read_bytes()
        receipt = (self.fixtures / "portable-linear-required-preset-report.json").read_bytes()
        preset = (self.fixtures / "external-preset.bin").read_bytes()
        inventory = json.dumps({"format": receiver.inventory_contract.INVENTORY_FORMAT,
                                "rendererKind": "clap", "rendererIds": []}).encode()
        for supplied, expected in ((None, "SDK.UNRESOLVED_RESOURCE"), (b"wrong", "SDK.STALE_ARTIFACT")):
            with self.subTest(preset=supplied):
                refused, payload = receiver.prepare(source, receipt, sha256(receipt).hexdigest(), inventory,
                                                    external_preset=supplied)
                self.assertEqual(refused["code"], "HANDOFF_PREVIEW_BLOCKED")
                self.assertIn(expected, [finding["code"] for finding in refused["findings"]])
                self.assertIsNone(payload)

        accepted, payload = receiver.prepare(source, receipt, sha256(receipt).hexdigest(), inventory,
                                             external_preset=preset)
        self.assertEqual(accepted["status"], "retained-audio")
        self.assertEqual(accepted["suppliedPreset"]["identity"]["sha256"], sha256(preset).hexdigest())
        self.assertEqual(accepted["portableRender"]["frameCount"], 30000)
        self.assertTrue(accepted["portableRender"]["matches"])
        self.assertEqual(accepted["wavSha256"], sha256(payload).hexdigest())
        self.assertEqual(archive.read_bytes(), source)
        inventory = json.loads(inventory)
        inventory["rendererIds"] = [accepted["nativeDiscovery"]["renderer"]["id"]]
        blocked, state = receiver.prepare(source, receipt, sha256(receipt).hexdigest(),
                                          json.dumps(inventory).encode(), external_preset=preset, select_native=True)
        self.assertEqual(blocked["code"], "HANDOFF_NATIVE_MAPPING_UNSUPPORTED")
        self.assertEqual(blocked["pointer"], "/automation")
        self.assertIsNone(state)

    def test_receiver_assessment_reports_optional_and_required_presets_without_writing(self):
        receiver = import_module("receive-retained-effect")
        inventory = self.root / "assess-scan.json"
        inventory.write_text(json.dumps({"format": receiver.inventory_contract.INVENTORY_FORMAT,
                                         "rendererKind": "clap", "rendererIds": []}), encoding="utf8")
        optional = self.fixtures / "portable-filter-delay-replay.ostfp"
        required = self.fixtures / "portable-linear-required-preset.ostfp"
        preset = self.fixtures / "external-preset.bin"
        wrong = self.root / "assess-wrong.bin"
        wrong.write_bytes(b"wrong")
        before = {path: path.read_bytes() for path in (optional, required, preset, wrong, inventory)}
        paths_before = set(self.root.rglob("*"))
        for project, supplied, expected in (
            (optional, None, None), (optional, preset, None), (optional, wrong, "SDK.STALE_ARTIFACT"),
            (required, None, "SDK.UNRESOLVED_RESOURCE"), (required, preset, None),
        ):
            with self.subTest(project=project.stem, supplied=supplied):
                receipt = project.with_name(f"{project.stem}-report.json")
                command = [sys.executable, "-B", str(HERE / "receive-retained-effect.py"),
                           str(project), str(receipt), "--receipt-sha256", sha256(receipt.read_bytes()).hexdigest(),
                           "--expected-archive-sha256", sha256(before[project]).hexdigest(),
                           "--inventory", str(inventory), "--assess-only"]
                if supplied is not None:
                    command.extend(("--external-preset", str(supplied)))
                result = subprocess.run(command, check=False, capture_output=True)
                report = json.loads(result.stdout)
                if expected is not None:
                    self.assertEqual(result.returncode, 1, report)
                    self.assertIn(expected, [report.get("code"), *(f["code"] for f in report.get("findings", []))])
                    self.assertNotIn("wavSha256", report)
                    continue
                self.assertEqual(result.returncode, 0, report)
                self.assertEqual(report["delivery"], "assessment-only")
                self.assertEqual(report["status"], "retained-audio")
                self.assertTrue(report["portableRender"]["matches"])
                self.assertEqual(report["targetFrameRange"], [12000, 42000])
                self.assertEqual(len(report["wavSha256"]), 64)
                subjects = json.loads(receipt.read_bytes())["subjects"]
                self.assertEqual(report["retainedRenderSubjects"],
                                 {name: subjects[name] for name in
                                  ("score", "production", "dsp", "input", "settings", "retainedWav")})
                if supplied is None:
                    finding, = report["externalAssetFindings"]
                    self.assertEqual((finding["code"], finding["targetId"], finding["pointer"]),
                                     ("unresolved-external-asset", "optional-preset", "/externalAssets/0"))
                else:
                    self.assertEqual(report["externalAssetFindings"], [])
        receipt = required.with_name(f"{required.stem}-report.json")
        stale = subprocess.run(
            [sys.executable, "-B", str(HERE / "receive-retained-effect.py"),
             str(required), str(receipt), "--receipt-sha256", sha256(receipt.read_bytes()).hexdigest(),
             "--expected-archive-sha256", sha256(before[optional]).hexdigest(),
             "--inventory", str(inventory), "--assess-only",
             "--external-asset", "required-preset", str(self.root / "never-open.bin")],
            check=False, capture_output=True)
        self.assertEqual(stale.returncode, 1)
        self.assertEqual(json.loads(stale.stdout), {
            "status": "refused", "code": "SDK.STALE_ARTIFACT", "targetId": "archive",
            "pointer": "/originalIdentity/sha256",
            "cause": "The archive changed since the previous assessment.",
        })
        self.assertEqual(set(self.root.rglob("*")), paths_before)
        self.assertEqual({path: path.read_bytes() for path in before}, before)

    def test_receiver_review_rechecks_the_inventory_and_required_preset_before_delivery(self):
        receiver = import_module("receive-retained-effect")
        project = self.fixtures / "portable-linear-required-preset.ostfp"
        receipt = project.with_name(f"{project.stem}-report.json")
        preset = self.fixtures / "external-preset.bin"
        saved = {path: path.read_bytes() for path in (project, receipt, preset)}
        with TemporaryDirectory(dir=self.root) as workspace:
            folder = Path(workspace)
            inventory = folder / "inventory.json"
            inventory_data = {"format": receiver.inventory_contract.INVENTORY_FORMAT,
                              "rendererKind": "clap", "rendererIds": []}
            inventory.write_text(json.dumps(inventory_data), encoding="utf-8")
            renamed_preset = folder / "same-preset.bin"
            renamed_preset.write_bytes(saved[preset])
            delivery = folder / "delivery.wav"
            common = [sys.executable, "-B", str(HERE / "receive-retained-effect.py"), str(project), str(receipt),
                      "--receipt-sha256", sha256(saved[receipt]).hexdigest(),
                      "--expected-archive-sha256", sha256(saved[project]).hexdigest(), "--inventory", str(inventory)]

            def run(*arguments):
                result = subprocess.run(common + list(arguments), check=False, capture_output=True)
                return result.returncode, json.loads(result.stdout)

            code, reviewed = run("--assess-only", "--external-preset", str(preset))
            self.assertEqual(code, 0, reviewed)
            self.assertFalse(delivery.exists())
            assessment = reviewed["assessment"]
            self.assertEqual(assessment["operation"], "retained-audio")
            self.assertEqual(assessment["payload"]["sha256"], reviewed["wavSha256"])
            approved = ["--expected-assessment-sha256", assessment["sha256"], "--output", str(delivery)]
            original_inventory = inventory.read_bytes()
            inventory.write_text(json.dumps({**inventory_data, "rendererIds": ["org.example.unrelated-effect"]}),
                                 encoding="utf-8")
            code, refused = run(*approved, "--external-preset", str(preset))
            self.assertEqual(code, 1, refused)
            self.assertEqual(refused["code"], "SDK.STALE_ARTIFACT")
            self.assertEqual(refused["pointer"], "/assessment/sha256")
            self.assertFalse(delivery.exists())
            inventory.write_bytes(original_inventory)
            code, withdrawn = run(*approved)
            self.assertEqual(code, 1, withdrawn)
            self.assertEqual(withdrawn["code"], "HANDOFF_PREVIEW_BLOCKED")
            self.assertEqual(withdrawn["findings"][0]["code"], "SDK.UNRESOLVED_RESOURCE")
            self.assertFalse(delivery.exists())

            code, exported = run(*approved, "--external-preset", str(renamed_preset))
            self.assertEqual(code, 0, exported)
            audio = delivery.read_bytes()
            self.assertEqual(sha256(audio).hexdigest(), assessment["payload"]["sha256"])
            code, duplicate = run(*approved, "--external-preset", str(preset))
            self.assertEqual((code, duplicate["code"]), (1, "HANDOFF_OUTPUT_EXISTS"))
            self.assertEqual(delivery.read_bytes(), audio)
        self.assertEqual({path: path.read_bytes() for path in saved}, saved)

    def test_javascript_host_commits_only_the_exact_python_reviewed_delivery(self):
        receiver = import_module("receive-retained-effect")
        project = self.fixtures / "portable-linear-required-preset.ostfp"
        receipt = project.with_name(f"{project.stem}-report.json")
        preset = self.fixtures / "external-preset.bin"
        with TemporaryDirectory(dir=self.root) as workspace:
            folder = Path(workspace)
            inventory = folder / "inventory.json"
            original_inventory = json.dumps({"format": receiver.inventory_contract.INVENTORY_FORMAT,
                                             "rendererKind": "clap", "rendererIds": []}).encode()
            inventory.write_bytes(original_inventory)
            prepared = folder / "prepared.wav"
            destination = folder / "adopted.wav"
            common = [sys.executable, "-B", str(HERE / "receive-retained-effect.py"), str(project), str(receipt),
                      "--receipt-sha256", sha256(receipt.read_bytes()).hexdigest(), "--inventory", str(inventory),
                      "--external-preset", str(preset)]
            result = subprocess.run(common + ["--assess-only"], check=True, capture_output=True)
            reviewed = json.loads(result.stdout)["assessment"]
            pin = ["--expected-assessment-sha256", reviewed["sha256"]]
            subprocess.run(common + pin + ["--output", str(prepared)], check=True, capture_output=True)
            original_audio = prepared.read_bytes()
            saved = {path: path.read_bytes() for path in (project, receipt, preset)}
            js = ["node", str(HERE / "commit-retained-delivery.mjs"), str(project), str(receipt),
                  str(prepared), "--inventory", str(inventory), "--output", str(destination), *pin,
                  *windows_publication_args("--python-publisher")]

            def run(*flags):
                result = subprocess.run(js + list(flags), check=False, capture_output=True)
                self.assertTrue(result.stdout, result.stderr)
                return result.returncode, json.loads(result.stdout)

            archive_pin = ["--expected-archive-sha256", reviewed["archive"]["sha256"]]
            expected_refusal = {"status": "refused", "code": "SDK.STALE_ARTIFACT", "targetId": "archive",
                                "pointer": "/originalIdentity/sha256",
                                "cause": "The archive changed since the previous assessment."}
            changed = folder / "changed.ostfp"
            changed.write_bytes(saved[project])
            with ZipFile(changed, "a") as archive:
                archive.comment = b"changed since approval"
            absent = str(folder / "must-not-open")
            protected = folder / "protected.wav"
            protected.write_bytes(b"existing output")
            python_stale = [sys.executable, "-B", str(HERE / "receive-retained-effect.py"), str(changed), absent,
                            "--receipt-sha256", reviewed["receipt"]["sha256"], "--inventory", absent,
                            "--external-preset", absent, "--output", str(protected), *archive_pin]
            js_stale = ["node", str(HERE / "commit-retained-delivery.mjs"), str(changed), absent, absent,
                        "--inventory", absent, "--external-preset", absent, "--output", str(protected),
                        *archive_pin, *pin]
            for command in (python_stale, js_stale):
                stale = subprocess.run(command, capture_output=True, timeout=20, check=False)
                self.assertEqual(stale.returncode, 1, stale.stderr)
                self.assertEqual(json.loads(stale.stdout), expected_refusal)
                self.assertEqual(protected.read_bytes(), b"existing output")
                self.assertFalse(Path(absent).exists())
            self.assertEqual(project.read_bytes(), saved[project])

            js.extend(archive_pin)
            args = ("--external-preset", str(preset))
            inventory.write_bytes(original_inventory + b" ")
            self.assertEqual(run(*args)[1]["code"], "SDK.STALE_ARTIFACT")
            inventory.write_bytes(original_inventory)
            prepared.write_bytes(original_audio[:-1] + bytes([original_audio[-1] ^ 1]))
            self.assertEqual(run(*args)[1]["pointer"], "/assessment/sha256")
            prepared.write_bytes(original_audio)
            self.assertEqual(run(*args, "--operation", "native-state")[1]["code"], "SDK.STALE_ARTIFACT")
            self.assertEqual(run()[1]["code"], "SDK.STALE_ARTIFACT")
            self.assertEqual(run("--external-preset", str(folder / "missing.bin"))[1]["code"], "SDK.UNRESOLVED_RESOURCE")
            self.assertFalse(destination.exists())

            # Even if an assessment's digest matches these bytes, the SDK must still verify the asset.
            def assessed_failure(preset_path):
                changed = {**reviewed}
                changed.pop("sha256")
                changed["preset"] = None
                flags = []
                if preset_path is not None:
                    data = preset_path.read_bytes()
                    changed["preset"] = {"sha256": sha256(data).hexdigest(), "byteLength": len(data)}
                    flags = ["--external-preset", str(preset_path)]
                derived = sha256(json.dumps(changed, sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()
                result = subprocess.run([derived if value == reviewed["sha256"] else value for value in js] + flags,
                                        capture_output=True, check=False, timeout=30)
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertFalse(destination.exists())
                return json.loads(result.stdout)

            missing = assessed_failure(None)
            self.assertEqual((missing["code"], missing["targetId"], missing["pointer"]),
                             ("SDK.UNRESOLVED_RESOURCE", "required-preset", "/externalAssets/0"))
            incorrect = folder / "incorrect.bin"
            incorrect.write_bytes(b"wrong preset")
            changed = assessed_failure(incorrect)
            self.assertEqual((changed["code"], changed["targetId"], changed["pointer"]),
                             ("SDK.STALE_ARTIFACT", "required-preset", "/externalAssets/0/sha256"))

            relocated = folder / "relocated-preset.bin"
            relocated.write_bytes(saved[preset])
            unavailable = folder / "missing-output-directory" / "adopted.wav"
            destination_arg = js.index(str(destination))
            js[destination_arg] = str(unavailable)
            code, refused = run("--external-preset", str(relocated))
            self.assertEqual((code, refused["code"], refused["targetId"], refused["pointer"]),
                             (1, "HANDOFF_OUTPUT_UNAVAILABLE", "delivery", "/output"))
            self.assertFalse(unavailable.exists())
            js[destination_arg] = str(destination)
            code, delivered = run("--external-preset", str(relocated))
            self.assertEqual(code, 0, delivered)
            self.assertEqual(delivered["assessment"], reviewed)
            self.assertFalse(delivered["cleanupPending"])
            self.assertEqual(destination.read_bytes(), original_audio)
            self.assertEqual(run(*args)[1]["code"], "HANDOFF_OUTPUT_EXISTS")
            self.assertEqual(destination.read_bytes(), original_audio)
            self.assertEqual({path: path.read_bytes() for path in saved}, saved)
            concurrent = folder / "concurrent.wav"
            js[js.index(str(destination))] = str(concurrent)
            with ThreadPoolExecutor(max_workers=2) as pool:
                outcomes = list(pool.map(lambda _: run(*args), range(2)))
            self.assertEqual(sorted(code for code, _ in outcomes), [0, 1])
            self.assertEqual([report["code"] for code, report in outcomes if code], ["HANDOFF_OUTPUT_EXISTS"])
            self.assertEqual(concurrent.read_bytes(), original_audio)
            self.assertEqual(list(folder.glob(".ostf-output-*")), [])

    def test_javascript_host_binds_native_automation_map_bytes(self):
        receiver = import_module("receive-retained-effect")
        project = self.fixtures / "portable-linear-replay.ostfp"
        receipt = project.with_name(f"{project.stem}-report.json")
        with TemporaryDirectory(dir=self.root) as workspace:
            folder = Path(workspace)
            inventory = folder / "inventory.json"
            inventory.write_text(json.dumps({"format": receiver.inventory_contract.INVENTORY_FORMAT,
                                             "rendererKind": "clap",
                                             "rendererIds": [receiver.REFERENCE_GAIN_MAPPING["renderer"]["id"]]}),
                                 encoding="utf-8")
            mapping = folder / "automation-map.json"
            original_mapping = json.dumps({**receiver.REFERENCE_GAIN_MAPPING, "interpolation": "linear",
                                           "delivery": "sample-hold-per-frame", "maxEvents": 30000}).encode()
            mapping.write_bytes(original_mapping)
            staged = folder / "staged.bin"
            destination = folder / "adopted.bin"
            common = [str(project), str(receipt), "--inventory", str(inventory), "--native-automation-map", str(mapping)]
            py = [sys.executable, "-B", str(HERE / "receive-retained-effect.py"), *common,
                  "--receipt-sha256", sha256(receipt.read_bytes()).hexdigest()]
            result = subprocess.run(py + ["--assess-only", "--assess-native"], check=True, capture_output=True)
            reviewed = json.loads(result.stdout)
            self.assertEqual(reviewed["automationPlan"]["eventCount"], 30000)
            pin = ["--expected-assessment-sha256", reviewed["assessment"]["sha256"]]
            subprocess.run(py + pin + ["--native-state-output", str(staged)], check=True, capture_output=True)
            js = ["node", str(HERE / "commit-retained-delivery.mjs"), *common, str(staged), *pin,
                  "--operation", "native-state", "--output", str(destination),
                  *windows_publication_args("--python-publisher")]
            mapping.write_bytes(original_mapping + b"\n")
            refused = subprocess.run(js, check=False, capture_output=True)
            self.assertEqual(refused.returncode, 1, refused.stderr)
            self.assertEqual(json.loads(refused.stdout)["code"], "SDK.STALE_ARTIFACT")
            self.assertFalse(destination.exists())

            mapping.write_bytes(original_mapping)
            committed = subprocess.run(js, check=True, capture_output=True)
            self.assertEqual(json.loads(committed.stdout)["assessment"], reviewed["assessment"])
            self.assertEqual(destination.read_bytes(), staged.read_bytes())
            self.assertEqual(mapping.read_bytes(), original_mapping)

    def test_retained_playback_approval_is_guarded_by_host_revision_and_undo(self):
        from retained_playback_host import PlaybackRefused, RetainedPlaybackHost, receiver

        source = self.fixtures / "portable-linear-required-preset.ostfp"
        archive = source.read_bytes()
        receipt = source.with_name(f"{source.stem}-report.json").read_bytes()
        pin = sha256(receipt).hexdigest()
        inventory = json.dumps({"format": receiver.inventory_contract.INVENTORY_FORMAT,
                                "rendererKind": "clap", "rendererIds": []}).encode()
        preset = (self.fixtures / "external-preset.bin").read_bytes()
        _, expected_wav = receiver.prepare(archive, receipt, pin, inventory, external_preset=preset)

        with TemporaryDirectory(dir=self.root) as workspace:
            database = Path(workspace) / "host.sqlite"
            opener = RetainedPlaybackHost(database)
            original = opener.open(archive)
            initial = opener.read()
            self.assertEqual(initial["revision"], original)
            with self.assertRaises(PlaybackRefused) as missing:
                opener.review(receipt, pin, inventory)
            self.assertEqual(missing.exception.report["findings"][0]["code"], "SDK.UNRESOLVED_RESOURCE")
            approval = opener.review(receipt, pin, inventory, preset=preset)
            self.assertEqual(opener.read(), initial)
            self.assertIsNone(opener.copy_playback(original))

            with self.assertRaises(PlaybackRefused) as changed_inventory:
                opener.apply(approval, receipt, pin, inventory + b" ", preset=preset)
            self.assertEqual(changed_inventory.exception.report["pointer"], "/assessment/sha256")
            self.assertEqual(opener.read(), initial)

            other = RetainedPlaybackHost(Path(workspace) / "other.sqlite")
            other.open(archive)
            with self.assertRaises(PlaybackRefused) as foreign:
                other.apply(approval, receipt, pin, inventory, preset=preset)
            self.assertEqual(foreign.exception.report["pointer"], "/project/revision")
            self.assertEqual(other.read()["undoDepth"], 0)

            commit_gate = Barrier(2, timeout=30)

            class ContendingHost(RetainedPlaybackHost):
                def _save(self, expected, state):
                    commit_gate.wait()
                    return super()._save(expected, state)

            def apply(_):
                try:
                    return ContendingHost(database).apply(approval, receipt, pin, inventory, preset=preset)
                except PlaybackRefused as error:
                    return error.report

            with ThreadPoolExecutor(max_workers=2) as pool:
                outcomes = list(pool.map(apply, range(2)))
            refused, = (value for value in outcomes if isinstance(value, dict))
            applied, = (value for value in outcomes if isinstance(value, str))
            self.assertEqual((refused["code"], refused["pointer"]), ("SDK.STALE_ARTIFACT", "/project/revision"))

            reopened = RetainedPlaybackHost(database)
            current = reopened.read()
            self.assertEqual((current["revision"], current["undoDepth"]), (applied, 1))
            self.assertEqual(current["playback"]["targetId"], approval.target_id)
            self.assertEqual(current["playback"]["targetFrameRange"], [12000, 42000])
            self.assertEqual(reopened.copy_playback(applied), expected_wav)
            reopen_command = [sys.executable, "-B", str(HERE / "retained_playback_host.py"), str(database)]
            process = subprocess.run(reopen_command, check=True, capture_output=True)
            self.assertEqual(json.loads(process.stdout), current)
            self.assertEqual(current["archiveSha256"], sha256(archive).hexdigest())

            undone = reopened.undo(applied)
            self.assertNotEqual(undone, original)
            after_undo = RetainedPlaybackHost(database)
            self.assertEqual(after_undo.read(), {**initial, "revision": undone})
            self.assertIsNone(after_undo.copy_playback(undone))
            process = subprocess.run(reopen_command, check=True, capture_output=True)
            self.assertEqual(json.loads(process.stdout), after_undo.read())
            with self.assertRaises(PlaybackRefused) as stale_playback:
                after_undo.copy_playback(applied)
            self.assertEqual(stale_playback.exception.report["pointer"], "/project/revision")
            with self.assertRaises(PlaybackRefused) as stale_after_undo:
                after_undo.apply(approval, receipt, pin, inventory, preset=preset)
            self.assertEqual(stale_after_undo.exception.report["pointer"], "/project/revision")
            fresh = after_undo.review(receipt, pin, inventory, preset=preset)
            self.assertEqual(fresh.assessment_sha256, approval.assessment_sha256)
            reapplied = after_undo.apply(fresh, receipt, pin, inventory, preset=preset)
            self.assertEqual(RetainedPlaybackHost(database).copy_playback(reapplied), expected_wav)
            self.assertEqual(source.read_bytes(), archive)
            self.assertEqual(other.read()["archiveSha256"], sha256(archive).hexdigest())

    def test_saved_retained_playback_binds_archive_and_render_subjects(self):
        from base64 import b64encode
        from copy import deepcopy

        from retained_playback_host import PlaybackRefused, RetainedPlaybackHost, receiver

        source = self.fixtures / "portable-linear-required-preset.ostfp"
        archive = source.read_bytes()
        receipt = source.with_name(f"{source.stem}-report.json").read_bytes()
        pin = sha256(receipt).hexdigest()
        inventory = json.dumps({"format": receiver.inventory_contract.INVENTORY_FORMAT,
                                "rendererKind": "clap", "rendererIds": []}).encode()
        preset = (self.fixtures / "external-preset.bin").read_bytes()
        expected, wav = receiver.prepare(archive, receipt, pin, inventory, external_preset=preset)
        database = self.root / "retained-provenance.sqlite"
        host = RetainedPlaybackHost(database)
        host.open(archive)
        approval = host.review(receipt, pin, inventory, preset=preset)
        saved = host.apply(approval, receipt, pin, inventory, preset=preset)
        reopened = RetainedPlaybackHost(database)
        route = reopened.read()["playback"]
        self.assertEqual(route["retainedRenderSubjects"], expected["retainedRenderSubjects"])
        self.assertEqual(route["reviewedDelivery"]["archive"], expected["archiveIdentity"])
        self.assertEqual(route["reviewedDelivery"]["receipt"]["sha256"], pin)
        self.assertEqual(route["reviewedDelivery"]["preset"]["sha256"], sha256(preset).hexdigest())
        self.assertEqual(route["reviewedDelivery"]["sha256"], approval.assessment_sha256)
        self.assertEqual(reopened.copy_playback(saved), wav)

        raw, original = reopened._read()
        changed = deepcopy(original)
        alternate = BytesIO(archive)
        with ZipFile(alternate, "a") as package:
            package.comment = b"Same media and render, different original bytes"
        alternate_bytes = alternate.getvalue()
        _, same_wav = receiver.prepare(alternate_bytes, receipt, pin, inventory, external_preset=preset)
        self.assertEqual(same_wav, wav)
        changed["archive"] = b64encode(alternate_bytes).decode("ascii")
        swapped = reopened._save(raw, changed)
        with self.assertRaises(PlaybackRefused) as stale:
            reopened.copy_playback(swapped)
        self.assertEqual((stale.exception.report["code"], stale.exception.report["pointer"]),
                         ("SDK.STALE_ARTIFACT", "/originalIdentity/sha256"))

        raw, _ = reopened._read()
        changed = deepcopy(original)
        changed["undo"][-1] = deepcopy(changed["playback"])
        changed["undo"][-1]["route"]["retainedRenderSubjects"]["settings"]["sha256"] = "0" * 64
        refused_revision = reopened._save(raw, changed)
        with self.assertRaises(PlaybackRefused) as invalid:
            reopened.undo(refused_revision)
        self.assertEqual((invalid.exception.report["code"], invalid.exception.report["pointer"]),
                         ("SDK.INVALID_STRUCTURE", "/project/playback/reviewedDelivery"))
        self.assertEqual(reopened.read()["revision"], refused_revision)
        self.assertEqual(reopened.copy_playback(refused_revision), wav)

        raw, _ = reopened._read()
        legacy = deepcopy(original)
        selection = legacy["playback"]
        for key in ("format", "routeSha256"):
            del selection[key]
        for key in ("reviewedDelivery", "retainedRenderSubjects", "verifiedOpeningAssets"):
            selection["route"].pop(key, None)
        legacy_token = reopened._save(raw, legacy)
        self.assertEqual(reopened.copy_playback(legacy_token), wav)
        self.assertNotIn("reviewedDelivery", reopened.read()["playback"])

    def test_checkpoint_rechecks_saved_external_assets_across_undo(self):
        from copy import deepcopy
        from ostf_sdk.validation import preflight_edition_ostfp
        from retained_playback_host import PlaybackRefused, RetainedPlaybackHost, receiver, route_digest

        source = self.fixtures / "portable-linear-required-preset.ostfp"
        archive = source.read_bytes()
        receipt = source.with_name(f"{source.stem}-report.json").read_bytes()
        pin = sha256(receipt).hexdigest()
        preset = (self.fixtures / "external-preset.bin").read_bytes()
        assets = {"required-preset": preset}
        opening = preflight_edition_ostfp(archive, receiver.LIMITS, external_assets=assets)
        expected = opening["verifiedExternalAssets"]
        self.assertEqual([asset["id"] for asset in expected], ["required-preset"])
        scan = {"format": receiver.inventory_contract.INVENTORY_FORMAT, "rendererKind": "clap", "rendererIds": []}
        inventory = json.dumps(scan).encode()
        other_inventory = json.dumps(scan, indent=2).encode()
        database = self.root / "retained-external-recheck.sqlite"
        host = RetainedPlaybackHost(database)
        host.open(archive)
        first = host.apply(host.review(receipt, pin, inventory, preset=preset), receipt, pin, inventory, preset=preset)
        wav = host.copy_playback(first)
        later = host.apply(host.review(receipt, pin, other_inventory, assets=assets),
                           receipt, pin, other_inventory, assets=assets)
        reopened = RetainedPlaybackHost(database)
        self.assertEqual(reopened.read()["playback"]["verifiedOpeningAssets"], expected)
        self.assertEqual(reopened.recheck_external_assets(later, assets)["verifiedExternalAssets"], expected)
        for provided, code in (({}, "SDK.UNRESOLVED_RESOURCE"), ({"required-preset": b"wrong"}, "SDK.STALE_ARTIFACT")):
            with self.subTest(code=code), self.assertRaises(PlaybackRefused) as refusal:
                reopened.recheck_external_assets(later, provided)
            finding = refusal.exception.report["findings"][0]
            self.assertEqual((finding["targetId"], finding["code"]), ("required-preset", code))
            self.assertEqual(reopened.read()["revision"], later)
            self.assertEqual(reopened.copy_playback(later), wav)
        undone = reopened.undo(later)
        restored = RetainedPlaybackHost(database)
        checked = restored.recheck_external_assets(undone, assets)
        self.assertEqual(checked["verifiedExternalAssets"], expected)
        self.assertEqual(checked["previewAssessment"]["status"], "requires-check")
        self.assertEqual(restored.copy_playback(undone), wav)
        cmd = [sys.executable, "-B", str(HERE / "retained_playback_host.py"), str(database),
               "--recheck-assets", "--external-asset", "required-preset", str(self.fixtures / "external-preset.bin")]
        process = subprocess.run(cmd, check=True, capture_output=True, timeout=30)
        self.assertEqual(json.loads(process.stdout), checked)
        self.assertEqual(restored.read()["revision"], undone)

        revision, snapshot = restored._read()
        changed = deepcopy(snapshot)
        selection = changed["playback"]
        selection["route"]["verifiedOpeningAssets"][0]["identity"]["sha256"] = "0" * 64
        selection["routeSha256"] = route_digest(selection["route"])
        invalid = restored._save(revision, changed)
        with self.assertRaises(PlaybackRefused) as refusal:
            restored.copy_playback(invalid)
        self.assertEqual(refusal.exception.report["pointer"], "/project/playback/verifiedOpeningAssets")
        self.assertEqual(source.read_bytes(), archive)

    def test_reference_checkpoint_readers_refuse_without_writing(self):
        from contextlib import closing
        import sqlite3

        missing = self.root / "absent %3F checkpoint.sqlite"
        unrelated = self.root / "unrelated # database.sqlite"
        wrong = self.root / "not-a-database.sqlite"
        absent_namespace = self.root / "empty-checkpoint.sqlite"
        invalid_data = self.root / "invalid-checkpoint.sqlite"
        wrong.write_bytes(b"not a SQLite database")
        with closing(sqlite3.connect(unrelated)) as db:
            db.execute("CREATE TABLE unrelated (value TEXT NOT NULL)")
        for db_path in (absent_namespace, invalid_data):
            with closing(sqlite3.connect(db_path)) as db:
                db.execute("CREATE TABLE ostf_checkpoints (namespace TEXT, revision INTEGER, data BLOB)")
                if db_path == invalid_data:
                    db.execute("INSERT INTO ostf_checkpoints VALUES (?, ?, ?)", ("retained-playback", 1, b"\xff"))
                    db.commit()
        cases = ((missing, "SDK.UNRESOLVED_RESOURCE"), (unrelated, "SDK.INVALID_STRUCTURE"),
                 (wrong, "SDK.INVALID_STRUCTURE"), (absent_namespace, "SDK.UNRESOLVED_RESOURCE"),
                 (invalid_data, "SDK.INVALID_STRUCTURE"))
        for path, code in cases:
            with self.subTest(path=path.name):
                before = path.read_bytes() if path.exists() else None
                for command in (
                    [sys.executable, "-B", str(HERE / "retained_playback_host.py"), str(path), "--recheck-assets"],
                    ["node", str(HERE / "check-retained-playback.mjs"), str(path)],
                ):
                    process = subprocess.run(command, check=False, capture_output=True, timeout=30)
                    self.assertEqual(process.returncode, 1)
                    result = json.loads(process.stdout or process.stderr)
                    self.assertEqual((result["code"], result["targetId"], result["pointer"]),
                                     (code, "project", "/project"))
                    if before is None:
                        self.assertFalse(path.exists())
                    else:
                        self.assertEqual(path.read_bytes(), before)

    def test_javascript_rechecks_python_playback_checkpoint(self):
        from retained_playback_host import PlaybackRefused, RetainedPlaybackHost, receiver, route_digest

        source = self.fixtures / "portable-linear-required-preset.ostfp"
        archive = source.read_bytes()
        preset_path = self.fixtures / "external-preset.bin"
        assets = {"required-preset": preset_path.read_bytes()}
        receipt = source.with_name(f"{source.stem}-report.json").read_bytes()
        pin = sha256(receipt).hexdigest()
        inventory = {"format": receiver.inventory_contract.INVENTORY_FORMAT, "rendererKind": "clap", "rendererIds": []}
        database = self.root / "cross-language-playback.sqlite"
        host = RetainedPlaybackHost(database)
        host.open(archive)

        def apply(indent=None, *, target=host):
            scan_bytes = json.dumps(inventory, indent=indent).encode()
            approval = target.review(receipt, pin, scan_bytes, assets=assets)
            return target.apply(approval, receipt, pin, scan_bytes, assets=assets)

        first = apply()
        second = apply(indent=2)
        expected = host.recheck_external_assets(second, assets)
        wav = host.copy_playback(second)
        original_db = database.read_bytes()
        command = ["node", str(HERE / "check-retained-playback.mjs")]
        correct = ["--external-asset", f"required-preset={preset_path}"]

        def js(*args, path=database):
            process = subprocess.run(command + [str(path), *args], capture_output=True, check=False, timeout=30)
            self.assertTrue(process.stdout, process.stderr)
            return process.returncode, json.loads(process.stdout)

        def check(revision):
            code, report = js("--expected-checkpoint-revision", revision.rsplit(":", 1)[1], *correct)
            self.assertEqual(code, 0, report)
            for key in ("archiveIdentity", "targetId", "previewAssessment", "verifiedExternalAssets", "playbackAudio"):
                self.assertEqual(report[key], expected[key])
            self.assertEqual(report["targetFrameRange"], host.read()["playback"]["targetFrameRange"])
            self.assertEqual(report["wavSha256"], sha256(wav).hexdigest())

            return report

        from base64 import b64decode

        def check_windows(revision):
            timeline = host.prepare_timeline(revision, 48000)
            clip_start = timeline.first_frame
            clip_end = clip_start + len(timeline.pcm) // 2
            for first, count in ((clip_start - 2, 7), (clip_end - 2, 5), (3, 4), (clip_end + 2, 4), (clip_start, 0)):
                process_code, result = js("--pcm-window", f"{first}:{count}", "--sample-rate-hz", "48000", *correct)
                self.assertEqual(process_code, 0, result)
                observed = result["pcmWindow"]
                pcm = timeline.render_pcm16(first, count)
                self.assertEqual(observed["frameRange"], [first, first + count])
                self.assertEqual(observed["sampleRateHz"], 48000)
                self.assertEqual(b64decode(observed["pcm16leBase64"], validate=True), pcm)
                self.assertEqual(observed["pcmIdentity"], {"byteLength": len(pcm), "sha256": sha256(pcm).hexdigest()})

        original = check(second)
        check_windows(second)
        from ostfp_handoff_preview import encode_mono_pcm16
        timeline = host.prepare_timeline(second, 48000)
        pcm = timeline.render_pcm16(0, 20)
        code, comparison_window = js("--pcm-window", "0:20", "--sample-rate-hz", "48000", *correct)
        self.assertEqual(code, 0, comparison_window)
        report_path = self.root / "pcm-comparison-window.json"
        report_path.write_text(json.dumps(comparison_window), encoding="utf-8")
        mixdown_path = self.root / "receiving-mixdown.wav"
        checkpoint_pin = original["checkpointIdentity"]["sha256"]
        comparator = [sys.executable, "-B", str(HERE / "check-retained-host-pcm-window.py"),
                      str(report_path), str(mixdown_path), "--expected-checkpoint-sha256"]
        expected_wav = encode_mono_pcm16(pcm, 48000)
        mixdown_path.write_bytes(expected_wav)
        completed = subprocess.run(comparator + [checkpoint_pin], check=True, capture_output=True, timeout=30)
        self.assertEqual(json.loads(completed.stdout)["pcmIdentity"], comparison_window["pcmWindow"]["pcmIdentity"])
        stale = subprocess.run(comparator + ["0" * 64], check=False, capture_output=True, timeout=30)
        self.assertEqual((stale.returncode, json.loads(stale.stderr)["code"]), (1, "SDK.STALE_ARTIFACT"))
        difference = bytearray(pcm)
        difference[6] ^= 1
        changed_mixdown = encode_mono_pcm16(bytes(difference), 48000)
        mixdown_path.write_bytes(changed_mixdown)
        refused = subprocess.run(comparator + [checkpoint_pin], check=False, capture_output=True, timeout=30)
        result = json.loads(refused.stderr)
        self.assertEqual((refused.returncode, result["code"], result["frame"], result["zone"]),
                         (1, "HANDOFF_PCM_MISMATCH", 3, "outside-clip"))
        self.assertEqual(mixdown_path.read_bytes(), changed_mixdown)
        for window, rate, expected_code in (
            ("12000:2", "44100", "HANDOFF_PLAYBACK_RATE_MISMATCH"),
            ("0:96001", "48000", "SDK.RESOURCE_LIMIT"),
            ("9007199254740991:1", "48000", "SDK.INVALID_ARGUMENT"),
        ):
            code, denied = js("--pcm-window", window, "--sample-rate-hz", rate, *correct)
            self.assertEqual((code, denied["code"]), (1, expected_code))
            self.assertNotIn("pcmWindow", denied)
        code, denied = js("--pcm-window", "12000:2", "--sample-rate-hz", "48000")
        self.assertEqual((code, denied["findings"][0]["code"]), (1, "SDK.UNRESOLVED_RESOURCE"))
        self.assertNotIn("pcmWindow", denied)
        same_number = ["--expected-checkpoint-revision", original["checkpointRevision"]]
        expected_checkpoint = ["--expected-checkpoint-sha256", original["checkpointIdentity"]["sha256"]]
        code, pinned = js(*same_number, *expected_checkpoint, *correct)
        self.assertEqual((code, pinned), (0, original))

        # Repack the identical members without changing the receipt, ranges or saved PCM.
        repacked_stream = BytesIO(archive)
        with ZipFile(repacked_stream, "a") as container:
            container.comment = b"Different physical archive, identical project members"
        repacked = repacked_stream.getvalue()
        self.assertNotEqual(sha256(repacked).hexdigest(), original["archiveIdentity"]["sha256"])
        replacement_db = self.root / "repacked-cross-language-playback.sqlite"
        replacement = RetainedPlaybackHost(replacement_db)
        replacement.open(repacked)
        apply(target=replacement)
        replacement_revision = apply(indent=2, target=replacement)
        self.assertEqual(replacement.copy_playback(replacement_revision), wav)
        replacement_bytes = replacement_db.read_bytes()

        code, independently_reviewed = js(*same_number, *correct, path=replacement_db)
        self.assertEqual(code, 0, independently_reviewed)
        self.assertEqual(independently_reviewed["verifiedExternalAssets"], original["verifiedExternalAssets"])
        self.assertNotEqual(independently_reviewed["checkpointIdentity"], original["checkpointIdentity"])
        unread_asset = ["--external-asset", f"required-preset={self.root / 'must-not-read.bin'}"]
        code, rejected = js(*same_number, *expected_checkpoint, *unread_asset, path=replacement_db)
        self.assertEqual((code, rejected["code"], rejected["pointer"]),
                         (1, "SDK.STALE_ARTIFACT", "/project/checkpointIdentity/sha256"))
        code, invalid = js("--expected-checkpoint-sha256", "invalid", *unread_asset)
        self.assertEqual((code, invalid["code"]), (1, "SDK.INVALID_ARGUMENT"))
        self.assertEqual(replacement_db.read_bytes(), replacement_bytes)
        code, stale = js("--expected-checkpoint-revision", first.rsplit(":", 1)[1], *correct)
        self.assertEqual((code, stale["code"], stale["pointer"]),
                         (1, "SDK.STALE_ARTIFACT", "/project/revision"))
        wrong = self.root / "different-preset.bin"
        wrong.write_bytes(b"wrong")
        for args, diagnostic in (([], "SDK.UNRESOLVED_RESOURCE"),
                                 (["--external-asset", f"required-preset={wrong}"], "SDK.STALE_ARTIFACT")):
            code, refused = js(*args)
            self.assertEqual((code, refused["findings"][0]["code"]), (1, diagnostic))
            self.assertEqual(refused["findings"][0]["targetId"], "required-preset")
        self.assertEqual(database.read_bytes(), original_db)
        undone = host.undo(second)
        after_undo = database.read_bytes()
        check(undone)
        check_windows(undone)
        self.assertEqual(database.read_bytes(), after_undo)
        self.assertEqual(host.copy_playback(undone), wav)
        with wave.open(BytesIO(wav)) as audio:
            frames = audio.getnframes()
            pcm = audio.readframes(frames)
            self.assertEqual(expected["playbackAudio"], {
                "sampleRateHz": audio.getframerate(), "frameCount": frames,
                "pcmIdentity": {"byteLength": len(pcm), "sha256": sha256(pcm).hexdigest()},
            })

        revision, state = host._read()
        route = state["playback"]["route"]
        route["targetFrameRange"][1] += 1
        state["playback"]["routeSha256"] = route_digest(route)
        malformed = host._save(revision, state)
        snapshot = database.read_bytes()
        for check in (lambda: host.recheck_external_assets(malformed, assets),
                      lambda: host.prepare_timeline(malformed, 48000)):
            with self.assertRaises(PlaybackRefused) as refused:
                check()
            self.assertEqual((refused.exception.report["code"], refused.exception.report["pointer"]),
                             ("SDK.INVALID_STRUCTURE", "/project/playback/targetFrameRange"))
        code, refused = js(*unread_asset)
        self.assertEqual((code, refused["code"], refused["pointer"]),
                         (1, "SDK.INVALID_STRUCTURE", "/project/playback/targetFrameRange"))
        self.assertEqual(database.read_bytes(), snapshot)
        self.assertEqual(host.copy_playback(malformed), wav)
        self.assertEqual(source.read_bytes(), archive)

    def test_required_receipt_handoff_survives_checkpoint_reload_and_undo(self):
        from ostfp_handoff_preview import REFERENCE_RECEIPT_FAMILY
        from retained_playback_host import PlaybackRefused, RetainedPlaybackHost, receiver
        from test_package_c_reviewed_opening import with_opaque_companion

        source = self.fixtures / "portable-linear-required-preset.ostfp"
        original_archive = source.read_bytes()
        receipt = source.with_name(f"{source.stem}-report.json").read_bytes()
        receipt_sha = sha256(receipt).hexdigest()
        archive, finding = with_opaque_companion(original_archive, "supplement", True,
                                                  family=REFERENCE_RECEIPT_FAMILY, data=receipt)
        pins = {"archive_sha256": sha256(archive).hexdigest()}
        inventory = json.dumps({"format": receiver.inventory_contract.INVENTORY_FORMAT,
                                "rendererKind": "clap", "rendererIds": []}).encode()
        preset = (self.fixtures / "external-preset.bin").read_bytes()
        _, expected = receiver.prepare(original_archive, receipt, receipt_sha, inventory, external_preset=preset)
        native, state = receiver.prepare(archive, receipt, receipt_sha, inventory, external_preset=preset,
                                         expected_archive_sha256=pins["archive_sha256"], select_native=True)
        self.assertEqual(native["code"], "HANDOFF_PREVIEW_BLOCKED")
        self.assertIsNone(state)

        database = self.root / "required-receipt.sqlite"
        host = RetainedPlaybackHost(database)
        original = host.open(archive)
        before = host.read()
        with self.assertRaises(PlaybackRefused) as missing_review:
            host.review(receipt, receipt_sha, inventory, preset=preset)
        self.assertEqual(missing_review.exception.report["code"], "HANDOFF_PREVIEW_BLOCKED")
        with self.assertRaises(PlaybackRefused) as missing_preset:
            host.review(receipt, receipt_sha, inventory, **pins)
        self.assertEqual(missing_preset.exception.report["findings"][0]["code"], "SDK.UNRESOLVED_RESOURCE")
        approval = host.review(receipt, receipt_sha, inventory, preset=preset, **pins)
        self.assertEqual(host.read(), before)
        self.assertIsNone(host.copy_playback(original))
        with self.assertRaises(PlaybackRefused) as stale:
            host.apply(approval, receipt, receipt_sha, inventory, preset=preset, archive_sha256="0" * 64)
        self.assertEqual(stale.exception.report["pointer"], "/originalIdentity/sha256")
        self.assertEqual(host.read(), before)
        applied = host.apply(approval, receipt, receipt_sha, inventory, preset=preset, **pins)
        reopened = RetainedPlaybackHost(database)
        result = reopened.read()
        self.assertEqual(result["revision"], applied)
        self.assertEqual(result["archiveSha256"], pins["archive_sha256"])
        self.assertEqual(result["playback"]["requiredCompanionReview"], {
            "archiveSha256": pins["archive_sha256"], "receiptSha256": receipt_sha,
            "documents": [{"id": finding["targetId"], "memberPath": finding["memberPath"],
                           "identity": {"sha256": receipt_sha, "byteLength": len(receipt)}}],
        })
        self.assertEqual(reopened.copy_playback(applied), expected)
        with wave.open(BytesIO(expected)) as wav:
            pcm = wav.readframes(wav.getnframes())
        self.assertEqual(reopened.prepare_timeline(applied, 48000).render_pcm16(12000, 30000), pcm)

        undone = reopened.undo(applied)
        again = RetainedPlaybackHost(database)
        self.assertIsNone(again.copy_playback(undone))
        self.assertEqual(again.prepare_timeline(undone, 48000).render_pcm16(12000, 10), bytes(20))
        self.assertEqual(again.read()["archiveSha256"], pins["archive_sha256"])
        with self.assertRaises(PlaybackRefused) as obsolete:
            again.apply(approval, receipt, receipt_sha, inventory, preset=preset, **pins)
        self.assertEqual(obsolete.exception.report["pointer"], "/project/revision")

    def test_guarded_retained_timeline_renders_absolute_pcm_and_removes_it_after_undo(self):
        from retained_playback_host import PlaybackRefused, RetainedPlaybackHost, receiver

        inventory = json.dumps({"format": receiver.inventory_contract.INVENTORY_FORMAT,
                                "rendererKind": "clap", "rendererIds": []}).encode()
        cases = (
            ("portable-linear-required-preset", 48000, 12000, 42000, "external-preset.bin"),
            ("portable-linear-replay-96000", 96000, 24000, 84000, None),
        )
        with TemporaryDirectory(dir=self.root) as workspace:
            for name, rate, first, end, preset_file in cases:
                with self.subTest(rate=rate):
                    archive_path = self.fixtures / f"{name}.ostfp"
                    archive = archive_path.read_bytes()
                    receipt = (self.fixtures / f"{name}-report.json").read_bytes()
                    pin = sha256(receipt).hexdigest()
                    preset = (self.fixtures / preset_file).read_bytes() if preset_file else None
                    _, wav = receiver.prepare(archive, receipt, pin, inventory, external_preset=preset)
                    with wave.open(BytesIO(wav)) as audio:
                        self.assertEqual((audio.getframerate(), audio.getnframes()), (rate, end - first))
                        expected_pcm = audio.readframes(end - first)
                    database = Path(workspace) / f"{rate}.sqlite"
                    host = RetainedPlaybackHost(database)
                    original = host.open(archive)
                    self.assertEqual(host.prepare_timeline(original, rate).render_pcm16(first, 10), bytes(20))
                    approval = host.review(receipt, pin, inventory, preset=preset)
                    applied = host.apply(approval, receipt, pin, inventory, preset=preset)
                    reopened = RetainedPlaybackHost(database)
                    timeline = reopened.prepare_timeline(applied, rate)
                    self.assertEqual((timeline.revision, timeline.target_id), (applied, approval.target_id))

                    origin, stop = first - 11, end + 17
                    expected = bytes(22) + expected_pcm + bytes(34)
                    self.assertEqual(timeline.render_pcm16(origin, stop - origin), expected)
                    self.assertEqual(timeline.render_pcm16(end, 1), bytes(2))
                    self.assertEqual(timeline.render_pcm16(first, 0), b"")
                    for block_size in (127, 1024, 3000):
                        blocks = (timeline.render_pcm16(offset, min(block_size, stop - offset))
                                  for offset in range(origin, stop, block_size))
                        self.assertEqual(b"".join(blocks), expected)

                    with self.assertRaises(PlaybackRefused) as wrong_rate:
                        reopened.prepare_timeline(applied, 44100)
                    self.assertEqual(wrong_rate.exception.report["code"], "HANDOFF_PLAYBACK_RATE_MISMATCH")
                    with self.assertRaises(PlaybackRefused) as over_limit:
                        timeline.render_pcm16(0, receiver.PCM_FRAME_LIMIT + 1)
                    self.assertEqual(over_limit.exception.report["code"], "SDK.RESOURCE_LIMIT")

                    undone = reopened.undo(applied)
                    again = RetainedPlaybackHost(database)
                    with self.assertRaises(PlaybackRefused) as stale:
                        again.prepare_timeline(applied, rate)
                    self.assertEqual(stale.exception.report["pointer"], "/project/revision")
                    self.assertEqual(again.prepare_timeline(undone, rate).render_pcm16(origin, stop - origin),
                                     bytes(len(expected)))
                    self.assertEqual(archive_path.read_bytes(), archive)

    def test_measured_retained_capture_applies_silence_tolerance_only_at_zero(self):
        compare = import_module("replay-retained-revision-host").compare_pcm
        expected = pack("<hh", 0, 4096)
        samples = pack("<ffff", 1.5e-16, 0, 0.125, 0.125)
        self.assertGreater(compare(samples, expected, "reopened"), 0)
        for capture, index in (([1e-10, 0, 0.125, 0.125], 0),
                               ([0, 0, 0.125001, 0.125], 1),
                               ([0, float("nan"), 0.125, 0.125], 0)):
            with self.subTest(capture=capture), self.assertRaisesRegex(ValueError, f"project frame {index}"):
                compare(pack("<ffff", *capture), expected, "reopened")

    def test_receiver_reviews_native_state_without_writing_then_checks_the_payload(self):
        receiver = import_module("receive-retained-effect")
        project = self.fixtures / "portable-filter-delay-replay.ostfp"
        receipt = project.with_name(f"{project.stem}-report.json")
        with ZipFile(project) as source:
            production = json.loads(source.read("production.json"))
        device, = production["devices"]
        with TemporaryDirectory(dir=self.root) as workspace:
            folder = Path(workspace)
            inventory = folder / "inventory.json"
            inventory.write_text(json.dumps({"format": receiver.inventory_contract.INVENTORY_FORMAT,
                                             "rendererKind": device["plugin"]["format"],
                                             "rendererIds": [device["plugin"]["pluginId"]]}), encoding="utf-8")
            destination = folder / "native-state.bin"
            command = [sys.executable, "-B", str(HERE / "receive-retained-effect.py"), str(project), str(receipt),
                       "--receipt-sha256", sha256(receipt.read_bytes()).hexdigest(), "--inventory", str(inventory)]
            review = subprocess.run(command + ["--assess-only", "--assess-native"], check=False, capture_output=True)
            approved = json.loads(review.stdout)
            self.assertEqual(review.returncode, 0, approved)
            self.assertFalse(destination.exists())
            self.assertEqual(approved["assessment"]["operation"], "native-state")
            args = ["--expected-assessment-sha256", approved["assessment"]["sha256"],
                    "--native-state-output", str(destination)]
            exported = subprocess.run(command + args, check=False, capture_output=True)
            self.assertEqual(exported.returncode, 0, exported.stdout)
            self.assertEqual(sha256(destination.read_bytes()).hexdigest(),
                             approved["assessment"]["payload"]["sha256"])

    def test_receiver_assesses_native_and_retained_routes_after_preset_recovery(self):
        receiver = import_module("receive-retained-effect")
        project = self.fixtures / "portable-linear-required-preset.ostfp"
        receipt = project.with_name(f"{project.stem}-report.json")
        preset = self.fixtures / "external-preset.bin"
        saved = {path: path.read_bytes() for path in (project, receipt, preset)}
        pin = sha256(saved[project]).hexdigest()
        with TemporaryDirectory(dir=self.root) as workspace:
            folder = Path(workspace)
            inventory = folder / "inventory.json"
            mapping = folder / "mapping.json"
            mapping.write_text(json.dumps({**receiver.REFERENCE_GAIN_MAPPING, "interpolation": "linear",
                                           "delivery": "sample-hold-per-frame", "maxEvents": 30000}), encoding="utf-8")

            def set_inventory(listed):
                inventory.write_text(json.dumps({"format": receiver.inventory_contract.INVENTORY_FORMAT,
                                                 "rendererKind": "clap",
                                                 "rendererIds": [receiver.REFERENCE_GAIN_MAPPING["renderer"]["id"]]
                                                 if listed else []}), encoding="utf-8")

            command = [sys.executable, "-B", str(HERE / "receive-retained-effect.py"), str(project), str(receipt),
                       "--expected-archive-sha256", pin, "--receipt-sha256", sha256(saved[receipt]).hexdigest(),
                       "--inventory", str(inventory), "--assess-routes"]
            allowed = ["--external-preset", str(preset)]
            set_inventory(False)
            missing = json.loads(subprocess.check_output(command, timeout=30))
            self.assertEqual(missing["format"], "OSTF-RetainedEffectRoutes-1")
            self.assertEqual(missing["status"], "assessed")
            self.assertEqual(missing["archiveIdentity"], {"sha256": pin, "byteLength": len(saved[project])})
            for route in missing["routes"].values():
                self.assertEqual(route["code"], "HANDOFF_PREVIEW_BLOCKED")
                self.assertEqual(route["findings"][0]["code"], "SDK.UNRESOLVED_RESOURCE")
                self.assertNotIn("assessment", route)

            recovered = json.loads(subprocess.check_output(command + allowed, timeout=30))["routes"]
            fallback = recovered["retainedAudio"]
            self.assertEqual(fallback["status"], "retained-audio")
            self.assertEqual(fallback["assessment"]["operation"], "retained-audio")
            self.assertEqual(fallback["assessment"]["archive"], missing["archiveIdentity"])
            self.assertEqual(recovered["nativeState"]["code"], "HANDOFF_NATIVE_EFFECT_NOT_LISTED")

            set_inventory(True)
            available = json.loads(subprocess.check_output(
                command + allowed + ["--native-automation-map", str(mapping)], timeout=30))["routes"]
            self.assertEqual(available["retainedAudio"]["code"], "HANDOFF_NATIVE_EFFECT_LISTED")
            self.assertEqual(available["nativeState"]["status"], "native-state-ready")
            self.assertEqual(available["nativeState"]["assessment"]["operation"], "native-state")
            self.assertEqual(available["nativeState"]["assessment"]["archive"], missing["archiveIdentity"])
            self.assertTrue(available["nativeState"]["requiresHostStateLoad"])
            self.assertTrue(available["nativeState"]["requiresHostRouting"])

            listed_inventory = json.loads(inventory.read_bytes())
            failure = {"archiveSha256": pin, "deviceId": available["nativeState"]["targetId"],
                       "reason": "state-restore-failed"}
            listed_inventory["nativeEffectFailure"] = failure
            inventory.write_text(json.dumps(listed_inventory), encoding="utf-8")
            restored = json.loads(subprocess.check_output(
                command + allowed + ["--native-automation-map", str(mapping)], timeout=30))["routes"]
            self.assertEqual(restored["nativeState"]["code"], "HANDOFF_NATIVE_EFFECT_UNUSABLE")
            self.assertEqual(restored["retainedAudio"]["nativeEffectDiagnostic"]["reason"], "state-restore-failed")
            reviewed = restored["retainedAudio"]["assessment"]
            staged = folder / "fallback-on-rejected-state.wav"
            subprocess.check_output(command[:-1] + allowed + [
                "--expected-assessment-sha256", reviewed["sha256"], "--output", str(staged)], timeout=30)
            published = folder / "peer-fallback.wav"
            peer = ["node", str(HERE / "commit-retained-delivery.mjs"), str(project), str(receipt), str(staged),
                    "--inventory", str(inventory), "--external-preset", str(preset),
                    "--expected-archive-sha256", pin, "--expected-assessment-sha256", reviewed["sha256"],
                    "--output", str(published), *windows_publication_args("--python-publisher")]
            failure["archiveSha256"] = "0" * 64
            inventory.write_text(json.dumps(listed_inventory), encoding="utf-8")
            stale = json.loads(subprocess.check_output(command + allowed, timeout=30))["routes"]
            for route in stale.values():
                self.assertEqual(route["code"], "SDK.STALE_ARTIFACT")
                self.assertEqual(route["pointer"], "/inventory/nativeEffectFailure")
            rejected = subprocess.run(peer, capture_output=True, timeout=30)
            self.assertTrue(rejected.stdout, rejected.stderr)
            self.assertEqual(json.loads(rejected.stdout)["code"], "SDK.STALE_ARTIFACT")
            self.assertFalse(published.exists())
            failure["archiveSha256"] = pin
            inventory.write_text(json.dumps(listed_inventory), encoding="utf-8")
            self.assertEqual(json.loads(subprocess.check_output(peer, timeout=30))["assessment"], reviewed)
            self.assertEqual(sha256(published.read_bytes()).hexdigest(), reviewed["payload"]["sha256"])
            staged.unlink()
            published.unlink()

            set_inventory(False)
            isolated = json.loads(subprocess.check_output(
                command + allowed + ["--native-automation-map", str(folder / "absent.json")], timeout=30))["routes"]
            self.assertEqual(isolated["retainedAudio"], fallback)
            self.assertEqual(isolated["nativeState"]["code"], "SDK.UNRESOLVED_RESOURCE")
            self.assertEqual(isolated["nativeState"]["targetId"], "automationMapping")
            self.assertEqual(isolated["nativeState"]["pointer"], "/automation")
            self.assertEqual(set(folder.iterdir()), {inventory, mapping})
            output = folder / "recovered.wav"
            delivery = json.loads(subprocess.check_output(command[:-1] + allowed + [
                "--expected-assessment-sha256", fallback["assessment"]["sha256"], "--output", str(output),
            ], timeout=30))
            self.assertEqual(delivery["assessment"], fallback["assessment"])
            self.assertEqual(sha256(output.read_bytes()).hexdigest(), fallback["assessment"]["payload"]["sha256"])
        self.assertEqual({path: path.read_bytes() for path in saved}, saved)

    def test_reference_clap_restore_chooses_retained_audio_only_on_real_refusal(self):
        host = os.environ.get("OSTF_TEST_CLAP_RESTORE_HOST")
        module = os.environ.get("OSTF_TEST_CLAP_RESTORE_MODULE")
        if not host or not module:
            self.skipTest("Set the CLAP reference host and gain module paths.")
        fixture = import_module("check-ostfp-handoff")
        receiver = import_module("receive-retained-effect")
        draft = fixture.migrate_ostfp_to_native_draft(BASELINE.read_bytes(), fixture.LIMITS)
        project = fixture.migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), fixture.LIMITS).inspection
        with TemporaryDirectory(dir=self.root) as workspace:
            folder = Path(workspace)
            source = folder / "song.ostfp"
            review = folder / "review.json"
            scan = folder / "scan.json"
            observed = folder / "observed.json"
            scan.write_text(json.dumps({"format": receiver.inventory_contract.INVENTORY_FORMAT,
                                        "rendererKind": "clap", "rendererIds": [
                                            receiver.REFERENCE_GAIN_MAPPING["renderer"]["id"]]}), encoding="utf-8")
            args = [sys.executable, "-B", str(HERE / "assess-retained-clap-state.py"), str(source), str(review),
                    str(scan), "--host", host, "--module", module, "--observed-inventory", str(observed),
                    "--check-offline"]
            for state, expected in ((None, "state-restored"), (b"unsupported-state", "state-refused")):
                archive = fixture.make_project(project, measured_fixture=True, with_filter=True, with_delay=True,
                                               with_tempo_change=True, with_media_offsets=True, state=state)
                source.write_bytes(archive)
                validated = fixture.inspect_edition_ostfp(archive, fixture.LIMITS)
                _, _, subjects, _ = fixture.inspect_subjects(validated)
                receipt = json.dumps({"subjects": subjects}).encode()
                review.write_bytes(receipt)
                pins = ["--expected-archive-sha256", sha256(archive).hexdigest(),
                        "--receipt-sha256", sha256(receipt).hexdigest()]
                completed = subprocess.run(args + pins, capture_output=True, timeout=30)
                self.assertEqual(completed.returncode, 0, completed.stdout or completed.stderr)
                response = json.loads(completed.stdout)
                self.assertEqual(response["restoreObservation"], {"status": expected})
                if expected == "state-restored":
                    self.assertEqual(response["status"], "native-state-ready")
                    measured = response["offlineObservation"]
                    self.assertEqual(measured["status"], "verified", measured)
                    self.assertEqual(measured["sampleRateHz"], 48000)
                    self.assertEqual(measured["channels"], 2)
                    self.assertEqual(measured["blockSizes"], [127, 256])
                    start, end = response["inputAssetFrameRange"]
                    self.assertEqual(measured["frames"], end - start)
                    self.assertEqual((start, end), (11, 30011))
                    self.assertEqual(measured["comparison"], "exact-sample-values")

                    target_start, target_end = response["targetFrameRange"]
                    preview = import_module("ostfp_handoff_preview")
                    _, pcm = preview.mono_pcm16(validated.read_member("assets/source.wav").copy_bytes())
                    active = b"".join(pack("<ff", sample * 0.75 / 32768, sample * 0.75 / 32768)
                                      for sample, in iter_unpack("<h", pcm[start * 2:end * 2]))
                    peer = folder / "independent-float.wav"
                    samples = bytes(target_start * 8) + active + bytes(128 * 8)
                    fmt = pack("<HHIIHH", 3, 2, 48000, 48000 * 8, 8, 32)
                    header = b"WAVEfmt " + pack("<I", len(fmt)) + fmt + b"data" + pack("<I", len(samples))
                    waveform = b"RIFF" + pack("<I", len(header) + len(samples)) + header + samples
                    peer.write_bytes(waveform)
                    peer_args = args + pins + ["--peer-wav", str(peer)]
                    reproduced = json.loads(subprocess.check_output(peer_args, timeout=30))
                    self.assertEqual(reproduced["peerObservation"]["status"], "verified")
                    self.assertEqual(reproduced["peerObservation"]["targetFrameRange"], [target_start, target_end])
                    self.assertEqual(reproduced["peerObservation"]["peerActiveFloat32Sha256"],
                                     sha256(active).hexdigest())
                    # One nonzero sample immediately before the project clip must be refused.
                    offset = 8 + len(header) + (target_start - 1) * 8 + 4
                    peer.write_bytes(waveform[:offset] + pack("<f", 0.5) + waveform[offset + 4:])
                    failed = subprocess.run(peer_args, capture_output=True, timeout=30)
                    self.assertEqual(failed.returncode, 1, failed.stdout or failed.stderr)
                    rejected = json.loads(failed.stdout)
                    self.assertEqual(rejected["offlineObservation"]["status"], "verified")
                    self.assertEqual(rejected["peerObservation"]["code"], "HANDOFF_PEER_PCM_MISMATCH")
                    self.assertEqual(rejected["peerObservation"]["firstDifferentFrame"], target_start - 1)
                    self.assertEqual(rejected["peerObservation"]["channel"], 1)
                    self.assertFalse(observed.exists())
                    continue
                self.assertNotIn("offlineObservation", response)
                self.assertEqual(response["status"], "retained-audio")
                self.assertEqual(json.loads(observed.read_bytes())["nativeEffectFailure"]["reason"],
                                 "state-restore-failed")
                wav = folder / "fallback.wav"
                confirm = [sys.executable, "-B", str(HERE / "receive-retained-effect.py"), str(source), str(review),
                           *pins, "--inventory", str(observed), "--output", str(wav),
                           "--expected-assessment-sha256", response["assessment"]["sha256"]]
                subprocess.check_output(confirm, timeout=30)
                self.assertEqual(sha256(wav.read_bytes()).hexdigest(), response["assessment"]["payload"]["sha256"])
                self.assertEqual(source.read_bytes(), archive)
                expected_inventory = observed.read_bytes()
                duplicate = subprocess.run(args + pins, capture_output=True, timeout=30)
                self.assertEqual(json.loads(duplicate.stdout)["code"], "HANDOFF_OUTPUT_EXISTS")
                self.assertEqual(observed.read_bytes(), expected_inventory)
                missing_host = args.copy()
                missing_host[args.index(host)] = str(folder / "missing-host")
                missing_host[args.index(str(observed))] = str(folder / "unused-inventory.json")
                unavailable = subprocess.run(missing_host + pins, capture_output=True, timeout=30)
                self.assertEqual(json.loads(unavailable.stdout)["code"], "HANDOFF_NATIVE_PROBE_UNAVAILABLE")
                self.assertFalse((folder / "unused-inventory.json").exists())

            automated = self.fixtures / "portable-linear-replay.ostfp"
            automated_review = automated.with_name(f"{automated.stem}-report.json")
            mapping = folder / "automation.json"
            mapping.write_text(json.dumps({**receiver.REFERENCE_GAIN_MAPPING, "interpolation": "linear",
                                           "delivery": "sample-hold-per-frame", "maxEvents": 30000}), encoding="utf-8")
            automated_args = args.copy()
            automated_args[3:5] = [str(automated), str(automated_review)]
            response = json.loads(subprocess.check_output(automated_args + [
                "--expected-archive-sha256", sha256(automated.read_bytes()).hexdigest(),
                "--receipt-sha256", sha256(automated_review.read_bytes()).hexdigest(),
                "--native-automation-map", str(mapping),
            ], timeout=30))
            self.assertEqual(response["restoreObservation"]["status"], "state-restored")
            self.assertEqual(response["offlineObservation"], {
                "status": "unsupported", "code": "HANDOFF_NATIVE_OFFLINE_UNSUPPORTED"})
            self.assertEqual(observed.read_bytes(), expected_inventory)

    def test_reference_clap_chain_keeps_each_instance_and_refuses_broken_active_state(self):
        host = os.environ.get("OSTF_TEST_CLAP_RESTORE_HOST")
        module = os.environ.get("OSTF_TEST_CLAP_RESTORE_MODULE")
        if not host or not module:
            self.skipTest("Set the CLAP reference host and gain module paths.")
        base = self.fixtures / "portable-filter-delay-replay.ostfp"

        def run(command, pin):
            result = subprocess.run(command + ["--expected-archive-sha256", pin], capture_output=True, timeout=45)
            self.assertTrue(result.stdout, result.stderr)
            return result.returncode, json.loads(result.stdout)

        with TemporaryDirectory(dir=self.root) as workspace:
            target = Path(workspace) / "chain.ostfp"
            command = [sys.executable, "-B", str(HERE / "assess-ostfp-clap-chain.py"), str(target),
                       "--host", host, "--module", module, "--region", "source-region"]
            good = b"PDSG\x01\x00\x00\x00" + pack("<f", 0.7)
            order = ["original", "gain-bypassed", "gain-two"]
            original, archive = chain_fixture(base, good, order)
            pin = sha256(archive).hexdigest()
            target.write_bytes(archive)
            code, report = run(command, pin)
            self.assertEqual(code, 0, report)
            self.assertEqual(report["targetFrameRange"], [12000, 42000])
            first, skipped, second = report["devices"]
            self.assertEqual([first["targetId"], skipped["targetId"], second["targetId"]],
                             [original, "gain-bypassed", "gain-two"])
            self.assertEqual(skipped["status"], "bypassed")
            self.assertEqual(first["savedState"]["sha256"],
                             sha256(b"PDSG\x01\x00\x00\x00" + pack("<f", 0.75)).hexdigest())
            self.assertEqual(second["savedState"]["sha256"], sha256(good).hexdigest())
            self.assertEqual(second["outputFloat32Sha256"], report["outputFloat32Sha256"])

            _, flipped = chain_fixture(base, good, [*reversed(order)])
            target.write_bytes(flipped)
            stale_code, stale = run(command, pin)
            self.assertEqual(stale_code, 1, stale)
            self.assertEqual(stale["code"], "SDK.STALE_ARTIFACT")
            flipped_code, reversed_result = run(command, sha256(flipped).hexdigest())
            self.assertEqual(flipped_code, 0, reversed_result)
            self.assertEqual([row["targetId"] for row in reversed_result["devices"]],
                             ["gain-two", "gain-bypassed", original])
            self.assertNotEqual(reversed_result["outputFloat32Sha256"], report["outputFloat32Sha256"])

            _, invalid = chain_fixture(base, b"incompatible", order)
            target.write_bytes(invalid)
            code, denied = run(command, sha256(invalid).hexdigest())
            self.assertEqual(code, 1, denied)
            self.assertEqual(denied["targetId"], "gain-two")
            self.assertEqual(denied["code"], "HANDOFF_NATIVE_EFFECT_UNUSABLE")
            self.assertTrue(denied["pointer"].endswith("/stateAssetId"))
            self.assertNotIn("outputFloat32Sha256", denied)
            self.assertEqual(target.read_bytes(), invalid)

    def test_reference_clap_chain_reports_missing_regions(self):
        production = self.fixtures / "portable-filter-delay-replay.ostfp"
        score_only = HERE.parent / "6.0" / "a-path-into-the-chorus.ostfp"
        view = import_module("assess-ostfp-clap-chain")
        for archive, member, pointer in (
            (production, "production.json", "/audioRegions"),
            (score_only, "manifest.json", "/documents"),
        ):
            with self.subTest(archive=archive.name):
                data = archive.read_bytes()
                pin = sha256(data).hexdigest()
                report, pcm, plan = view.prepare(data, pin, "unknown-region")
                self.assertEqual(report["status"], "refused")
                self.assertEqual(report["code"], "SDK.UNRESOLVED_RESOURCE")
                self.assertEqual(report["targetId"], "unknown-region")
                self.assertEqual(report["memberPath"], member)
                self.assertEqual(report["pointer"], pointer)
                self.assertEqual(report["archiveIdentity"]["sha256"], pin)
                self.assertIsNone(pcm)
                self.assertEqual(plan, ())
                self.assertEqual(archive.read_bytes(), data)

    def test_reference_clap_chain_rechecks_external_preset_against_named_device(self):
        base = self.fixtures / "portable-filter-delay-replay.ostfp"
        good = b"PDSG\x01\x00\x00\x00" + pack("<f", 0.7)
        original, archive = chain_fixture(base, good, ["original", "gain-bypassed", "gain-two"], external_preset=True)
        pin = sha256(archive).hexdigest()
        with TemporaryDirectory(dir=self.root) as workspace:
            folder = Path(workspace)
            source, preset = folder / "song.ostfp", folder / "second.bin"
            source.write_bytes(archive)
            command = [sys.executable, "-B", str(HERE / "assess-ostfp-clap-chain.py"), str(source),
                       "--region", "source-region"]
            match = ["--match-preset", "gain-two", "gain-two-preset"]
            assets = ["--external-asset", "gain-two-preset", str(preset)]

            def run(*flags, expected=pin):
                result = subprocess.run(command + ["--expected-archive-sha256", expected, *flags],
                                        capture_output=True, timeout=40)
                self.assertTrue(result.stdout, result.stderr)
                return result.returncode, json.loads(result.stdout)

            code, report = run("--assess-only", *match)
            self.assertEqual(code, 1, report)
            self.assertEqual(report["code"], "SDK.UNRESOLVED_RESOURCE")
            self.assertEqual(report["targetId"], "gain-two-preset")
            self.assertEqual(report["memberPath"], "manifest.json")
            self.assertIn("/externalAssets/", report["pointer"])

            code, report = run("--assess-only", *match, *assets, expected="0" * 64)
            self.assertEqual(code, 1, report)
            self.assertEqual(report["targetId"], "archive")
            self.assertEqual(report["code"], "SDK.STALE_ARTIFACT")
            self.assertFalse(preset.exists())

            preset.write_bytes(good[:-1] + bytes([good[-1] ^ 1]))
            code, report = run("--assess-only", *match, *assets)
            self.assertEqual(code, 1, report)
            self.assertEqual(report["targetId"], "gain-two-preset")
            self.assertEqual(report["code"], "SDK.STALE_ARTIFACT")
            self.assertTrue(report["pointer"].endswith("/sha256"))
            self.assertNotIn("outputFloat32Sha256", report)

            preset.write_bytes(good)
            code, report = run("--assess-only", "--match-preset", original, "gain-two-preset", *assets)
            self.assertEqual(code, 1, report)
            self.assertEqual(report["code"], "HANDOFF_CHAIN_PRESET_STATE_MISMATCH")
            self.assertEqual(report["targetId"], original)
            self.assertEqual(report["externalAssetId"], "gain-two-preset")

            code, report = run("--assess-only", *match, *assets)
            self.assertEqual(code, 0, report)
            self.assertEqual(report["status"], "prepared")
            self.assertNotIn("outputFloat32Sha256", report)
            verified = report["devices"][-1]["verifiedPreset"]
            self.assertEqual(verified, {"assetId": "gain-two-preset", "identity": {
                "sha256": sha256(good).hexdigest(), "byteLength": len(good)}})
            self.assertEqual(report["devices"][-1]["status"], "state-ready")
            host = os.environ.get("OSTF_TEST_CLAP_RESTORE_HOST")
            module = os.environ.get("OSTF_TEST_CLAP_RESTORE_MODULE")
            if host and module:
                code, report = run("--host", host, "--module", module, *match, *assets)
                self.assertEqual(code, 0, report)
                self.assertEqual(report["status"], "verified")
                self.assertEqual(report["devices"][-1]["verifiedPreset"], verified)
            self.assertEqual(preset.read_bytes(), good)
            self.assertEqual(source.read_bytes(), archive)

    def test_retained_effect_reports_unrelated_missing_audio_and_honors_required_audio_policy(self):
        receiver = import_module("receive-retained-effect")
        inventory = json.dumps({"format": receiver.inventory_contract.INVENTORY_FORMAT,
                                "rendererKind": "clap", "rendererIds": []}).encode()
        archive = self.fixtures / "portable-optional-audio.ostfp"
        source = archive.read_bytes()
        receipt = (self.fixtures / "portable-optional-audio-report.json").read_bytes()
        pin = sha256(receipt).hexdigest()
        report, rendered = receiver.prepare(source, receipt, pin, inventory)
        self.assertEqual(report["status"], "retained-audio", report)
        self.assertEqual(report["targetFrameRange"], [12000, 42000])
        self.assertEqual(report["retainedRenderSubjects"]["input"], json.loads(receipt)["subjects"]["input"])
        self.assertEqual([(f["targetId"], f["pointer"]) for f in report["externalAssetFindings"]],
                         [("optional-preset", "/externalAssets/0"), ("optional-audio", "/externalAssets/1")])
        reference_archive = self.fixtures / "portable-filter-delay-replay.ostfp"
        reference_receipt = (self.fixtures / "portable-filter-delay-replay-report.json").read_bytes()
        reference, expected = receiver.prepare(reference_archive.read_bytes(), reference_receipt,
                                               sha256(reference_receipt).hexdigest(), inventory)
        self.assertEqual(report["wavSha256"], reference["wavSha256"])
        self.assertEqual(rendered, expected)
        changed = BytesIO()
        with ZipFile(BytesIO(source)) as original, ZipFile(changed, "w") as modified:
            manifest = json.loads(original.read("manifest.json"))
            manifest["externalAssets"][1]["onMissing"] = "fail"
            for member in original.infolist():
                data = json.dumps(manifest).encode() if member.filename == "manifest.json" else original.read(member)
                modified.writestr(member, data)
        refused, payload = receiver.prepare(changed.getvalue(), receipt, pin, inventory)
        self.assertIsNone(payload)
        self.assertEqual(refused["code"], "HANDOFF_PREVIEW_BLOCKED")
        finding, = refused["findings"]
        self.assertEqual((finding["code"], finding["targetId"], finding["pointer"]),
                         ("SDK.UNRESOLVED_RESOURCE", "optional-audio", "/externalAssets/1"))

        def move_into_retained_range(production):
            optional = next(region for region in production["audioRegions"] if region["id"] == "external-region")
            optional["startTick"] = report["coverage"]["startTick"] + 240

        overlap = self.root / "optional-audio-overlap.ostfp"
        updated = replace_reviewed_automation(archive, self.fixtures / "portable-optional-audio-report.json",
                                              overlap, move_into_retained_range)
        refusal, payload = receiver.prepare(overlap.read_bytes(), updated, sha256(updated).hexdigest(), inventory)
        self.assertIsNone(payload)
        self.assertEqual((refusal["code"], refusal["targetId"], refusal["pointer"]),
                         ("HANDOFF_OVERLAPPING_REGION", "external-region", "/audioRegions/2"))
        self.assertEqual(archive.read_bytes(), source)

    def test_receiver_checks_multiple_authorized_files_without_binding_the_external_region(self):
        receiver = import_module("receive-retained-effect")
        archive = self.fixtures / "portable-optional-audio.ostfp"
        receipt = self.fixtures / "portable-optional-audio-report.json"
        audio = self.fixtures / "external-audio.wav"
        preset = self.fixtures / "external-preset.bin"
        before = {path: path.read_bytes() for path in (archive, receipt, audio, preset)}
        inventory = self.root / "asset-list-scan.json"
        inventory.write_text(json.dumps({"format": receiver.inventory_contract.INVENTORY_FORMAT,
                                         "rendererKind": "clap", "rendererIds": []}), encoding="utf8")
        cmd = [sys.executable, "-B", str(HERE / "receive-retained-effect.py"), str(archive), str(receipt),
               "--receipt-sha256", sha256(before[receipt]).hexdigest(), "--inventory", str(inventory), "--assess-only"]
        files = ["--external-asset", "optional-preset", str(preset), "--external-asset", "optional-audio", str(audio)]
        accepted = subprocess.run([*cmd, *files], check=True, capture_output=True)
        report = json.loads(accepted.stdout)
        self.assertEqual(report["status"], "retained-audio")
        self.assertEqual(report["externalAssetFindings"], [])
        self.assertEqual(report["verifiedExternalAssets"], [
            {"id": identifier, "status": "verified-host-bytes",
             "identity": {"sha256": sha256(before[path]).hexdigest(), "byteLength": len(before[path])}}
            for identifier, path in (("optional-audio", audio), ("optional-preset", preset))
        ])
        finding, = report["resourceBindingFindings"]
        self.assertEqual((finding["code"], finding["targetId"], finding["memberPath"]),
                         ("unbound-resource", "external-wave", "production.json"))
        for asset_id, expected, pointer in (
            ("optional-audio", "SDK.STALE_ARTIFACT", "/externalAssets/1/sha256"),
            ("unlisted-audio", "SDK.UNRESOLVED_RESOURCE", "/externalAssets"),
        ):
            rejected = subprocess.run([*cmd, "--external-asset", asset_id, str(preset)], check=False, capture_output=True)
            self.assertEqual(rejected.returncode, 1)
            failure = json.loads(rejected.stdout)
            finding, = failure["findings"]
            self.assertEqual((finding["code"], finding["targetId"], finding["pointer"]),
                             (expected, asset_id, pointer))
            self.assertNotIn("wavSha256", failure)
        duplicate = subprocess.run([*cmd, *files, "--external-asset", "optional-audio", "not-read"],
                                   check=False, capture_output=True)
        self.assertEqual(duplicate.returncode, 2)
        self.assertIn(b"one file per nonempty external asset ID", duplicate.stderr)
        alias = subprocess.run([*cmd, *files, "--external-preset", str(preset)], check=False, capture_output=True)
        self.assertEqual(alias.returncode, 1)
        refusal = json.loads(alias.stdout)
        self.assertEqual((refusal["code"], refusal["targetId"]), ("SDK.INVALID_ARGUMENT", "optional-preset"))
        mixed = subprocess.run([*cmd, "--external-asset", "optional-audio", str(audio), "--external-preset", str(preset)],
                               check=True, capture_output=True)
        mixed_report = json.loads(mixed.stdout)
        self.assertEqual(mixed_report["verifiedExternalAssets"], report["verifiedExternalAssets"][:1])
        self.assertEqual(mixed_report["suppliedPreset"], report["suppliedPreset"])
        self.assertEqual(mixed_report["wavSha256"], report["wavSha256"])
        missing = subprocess.run([*cmd, "--external-asset", "optional-audio", str(self.root / "absent.wav")],
                                 check=False, capture_output=True)
        self.assertEqual(missing.returncode, 1)
        local_failure = json.loads(missing.stdout)
        self.assertEqual((local_failure["code"], local_failure["targetId"], local_failure["pointer"]),
                         ("SDK.UNRESOLVED_RESOURCE", "optional-audio", "/externalAssets"))
        listed_inventory = json.loads(inventory.read_bytes())
        listed_inventory["rendererIds"] = [report["nativeDiscovery"]["renderer"]["id"]]
        native, state = receiver.prepare(before[archive], before[receipt], sha256(before[receipt]).hexdigest(),
                                         json.dumps(listed_inventory).encode(),
                                         external_assets={"optional-audio": before[audio]}, select_native=True)
        self.assertEqual(native["status"], "native-state-ready", native)
        self.assertIsNotNone(state)
        self.assertEqual(native["verifiedExternalAssets"], report["verifiedExternalAssets"][:1])
        self.assertEqual(native["resourceBindingFindings"], report["resourceBindingFindings"])
        self.assertEqual([f["targetId"] for f in native["externalAssetFindings"]], ["optional-preset"])
        placement = import_module("place-external-ostfp-audio").placement(
            before[archive], {"optional-audio": before[audio]}, sha256(before[archive]).hexdigest(),
            "optional-audio", "external-region",
        )
        self.assertEqual((placement["sourceFrameRange"], placement["targetFrameRange"]), ([17, 6017], [48000, 54000]))
        self.assertNotIn("presetSha256", placement)
        self.assertEqual({path: path.read_bytes() for path in before}, before)

    def test_two_region_dawproject_keeps_independent_placements_and_silent_gap(self):
        example = import_module("receive-two-region-dawproject")
        archive = self.fixtures / "portable-optional-audio.ostfp"
        source = archive.read_bytes()
        receipt = (self.fixtures / "portable-optional-audio-report.json").read_bytes()
        audio = (self.fixtures / "external-audio.wav").read_bytes()
        inventory = json.dumps({"format": example.receiver.inventory_contract.INVENTORY_FORMAT,
                                "rendererKind": "clap", "rendererIds": []}).encode()
        report, bundle, expected = example.prepare(source, receipt, sha256(receipt).hexdigest(), inventory,
                                                    audio, "optional-audio", "external-region")
        self.assertEqual(report["silenceBetweenClips"], [42000, 48000])
        self.assertEqual(report["external"]["sourceFrameRange"], [17, 6017])
        tracks = []
        with ZipFile(BytesIO(bundle)) as saved:
            self.assertEqual(sorted(saved.namelist()), ["audio/external.wav", "audio/retained.wav",
                                                       "metadata.xml", "project.xml"])
            root = ElementTree.fromstring(saved.read("project.xml"))
            for lane in root.findall("./Arrangement/Lanes/Lanes"):
                clip = lane.find("./Clips/Clip")
                first = round(float(clip.attrib["time"]) * 48000)
                audio_file = clip.find("./Audio/File").attrib["path"]
                frames, pcm = example.mono_pcm16(saved.read(audio_file))
                tracks.append((first, first + frames, pcm))
        self.assertEqual([(start, stop) for start, stop, _ in tracks], [(12000, 42000), (48000, 54000)])
        _, raw = example.mono_pcm16(audio)
        self.assertEqual(tracks[1][2], raw[34:12034])
        host_pcm = bytearray(54128 * 2)
        for first, end, pcm in tracks:
            host_pcm[first * 2:end * 2] = pcm
        match = example.compare_render(expected, example.encode_mono_pcm16(host_pcm), report)
        self.assertEqual((match["status"], match["frames"]), ("matched", 54128))
        for frame, zone in ((12000, "retained"), (42000, "silence-between"), (48000, "external")):
            with self.subTest(zone=zone):
                wrong = bytearray(host_pcm)
                wrong[frame * 2] ^= 1
                refused = example.compare_render(expected, example.encode_mono_pcm16(wrong), report)
                self.assertEqual((refused["code"], refused["zone"], refused["frame"]),
                                 ("HANDOFF_PCM_MISMATCH", zone, frame))
        stereo_pcm = bytearray()
        for offset in range(0, len(host_pcm), 2):
            stereo_pcm.extend(host_pcm[offset:offset + 2] * 2)

        def stereo_wave():
            buffer = BytesIO()
            with wave.open(buffer, "wb") as stream:
                stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
                stream.writeframes(stereo_pcm)
            return buffer.getvalue()

        match = example.compare_render(expected, stereo_wave(), report, stereo=True)
        self.assertEqual((match["status"], match["frames"]), ("matched", 54128))
        stereo_pcm[48000 * 4 + 2] ^= 1
        refused = example.compare_render(expected, stereo_wave(), report, stereo=True)
        self.assertEqual((refused["code"], refused["zone"], refused["frame"], refused["channels"]),
                         ("HANDOFF_PCM_MISMATCH", "external", 48000, ["right"]))
        self.assertEqual(archive.read_bytes(), source)

    def test_reviewing_saved_dawproject_refuses_stale_media_and_placement_before_browser(self):
        example = import_module("receive-two-region-dawproject")
        project = self.fixtures / "portable-optional-audio.ostfp"
        receipt = self.fixtures / "portable-optional-audio-report.json"
        audio = self.fixtures / "external-audio.wav"
        inventory = self.root / "receiving-review-inventory.json"
        inventory.write_text(json.dumps({"format": example.receiver.inventory_contract.INVENTORY_FORMAT,
                                        "rendererKind": "clap", "rendererIds": []}), encoding="utf-8")
        bundle = self.root / "receiving-review.dawproject"

        def run(archive, observation, *args):
            result = subprocess.run([
                sys.executable, "-B", str(HERE / "receive-two-region-dawproject.py"), str(archive),
                str(observation), str(inventory), str(audio), "--receipt-sha256",
                sha256(observation.read_bytes()).hexdigest(), "--asset-id", "optional-audio",
                "--region-id", "external-region", *map(str, args),
            ], capture_output=True)
            self.assertIn(result.returncode, (0, 1), result.stderr)
            return result.returncode, json.loads(result.stdout)

        status, exported = run(project, receipt, "--output", bundle)
        self.assertEqual((status, exported["status"]), (0, "exported"), exported)
        original = bundle.read_bytes()
        status, reviewed = run(project, receipt, "--verify-project", bundle)
        self.assertEqual((status, reviewed["receivingProject"]["status"]), (0, "matched"))
        wrong = self.root / "receiving-review-changed-media.dawproject"
        with ZipFile(BytesIO(original)) as saved, ZipFile(wrong, "w") as altered:
            for member in saved.infolist():
                data = saved.read(member)
                if member.filename == example.EXTERNAL_PATH:
                    data = data[:-1] + bytes([data[-1] ^ 1])
                altered.writestr(member, data)

        moved = self.root / "receiving-review-moved.ostfp"
        new_receipt = self.root / "receiving-review-moved.json"

        def move_region(production):
            region, = (region for region in production["audioRegions"] if region["id"] == "external-region")
            region["startTick"] += 240

        new_receipt.write_bytes(replace_reviewed_automation(project, receipt, moved, move_region))
        for source, observation, saved in ((project, receipt, wrong), (moved, new_receipt, bundle)):
            with self.subTest(saved=saved.name):
                before = {path: path.read_bytes() for path in (source, observation, saved, audio)}
                status, refusal = run(source, observation, "--verify-project", saved,
                                      "--browser", self.root / "not-launched")
                self.assertEqual((status, refusal["code"], refusal["pointer"]),
                                 (1, "SDK.STALE_ARTIFACT", "/receivingProject"), refusal)
                self.assertEqual(refusal["observedSha256"], sha256(before[saved]).hexdigest())
                self.assertNotIn("browserRenders", refusal)
                self.assertEqual({path: path.read_bytes() for path in before}, before)
        refreshed = self.root / "receiving-review-refreshed.dawproject"
        status, current = run(moved, new_receipt, "--output", refreshed)
        self.assertEqual((status, current["status"]), (0, "exported"), current)
        self.assertEqual(current["retained"], exported["retained"] | {"subjects": current["retained"]["subjects"]})
        self.assertEqual(current["external"]["targetFrameRange"], [54000, 60000])
        status, revised = run(moved, new_receipt, "--verify-project", refreshed)
        self.assertEqual((status, revised["receivingProject"]["status"]), (0, "matched"))

    def test_native_replay_refuses_another_source_or_receipt_before_reading_the_capture(self):
        project = self.fixtures / "portable-optional-audio.ostfp"
        receipt = self.fixtures / "portable-optional-audio-report.json"
        alternate = self.fixtures / "portable-linear-replay.ostfp"
        inputs = {path: path.read_bytes() for path in (project, receipt, alternate)}
        report = self.root / "native-review-identity.json"
        report.write_text(json.dumps({
            "status": "verified", "runs": {},
            "archiveIdentity": {"sha256": sha256(inputs[project]).hexdigest(), "byteLength": len(inputs[project])},
            "receiptSha256": sha256(inputs[receipt]).hexdigest(),
        }), encoding="utf-8")
        pin = sha256(report.read_bytes()).hexdigest()
        edited_receipt = self.root / "edited-native-handoff-receipt.json"
        edited_receipt.write_bytes(inputs[receipt] + b"\n")
        missing = self.root / "not-opened"
        retained = self.root / "retained-before-refusal"
        retained.mkdir()
        sentinel = retained / "saved.wav"
        sentinel.write_bytes(b"existing render")
        for source, reviewed, report_pin, pointer in (
            (project, receipt, "0" * 64, "/nativeReview"),
            (alternate, receipt, pin, "/nativeReview/archiveIdentity"),
            (project, edited_receipt, pin, "/nativeReview/receiptSha256"),
        ):
            with self.subTest(pointer=pointer):
                replay = subprocess.run([
                    sys.executable, "-B", str(HERE / "check-two-region-native.py"), str(source), str(reviewed),
                    str(missing), str(missing), str(missing), "--reaper", str(missing), "--retain", str(retained),
                    "--receipt-sha256", sha256(reviewed.read_bytes()).hexdigest(),
                    "--reviewed-native-report", str(report), "--reviewed-native-report-sha256", report_pin,
                ], capture_output=True)
                self.assertTrue(replay.stdout, replay.stderr)
                refusal = json.loads(replay.stdout)
                self.assertEqual((replay.returncode, refusal["code"], refusal["pointer"]),
                                 (1, "SDK.STALE_ARTIFACT", pointer), refusal)
                self.assertEqual(sentinel.read_bytes(), b"existing render")
                self.assertFalse(missing.exists())
        self.assertEqual({path: path.read_bytes() for path in inputs}, inputs)

    def test_native_assessment_checks_the_current_handoff_projection(self):
        example = import_module("receive-two-region-dawproject")
        archive = self.fixtures / "portable-optional-audio.ostfp"
        receipt = self.fixtures / "portable-optional-audio-report.json"
        audio = self.fixtures / "external-audio.wav"
        source = archive.read_bytes()
        pin = sha256(receipt.read_bytes()).hexdigest()
        scan = self.root / "native-assessment-scan.json"
        scan.write_text(json.dumps({"format": example.receiver.inventory_contract.INVENTORY_FORMAT,
                                    "rendererKind": "clap", "rendererIds": []}), encoding="utf-8")
        handoff, _, _ = example.prepare(source, receipt.read_bytes(), pin, scan.read_bytes(), audio.read_bytes(),
                                        "optional-audio", "external-region")
        review = self.root / "native-assessment-report.json"
        prior = {"status": "verified", "runs": {}, "archiveIdentity": handoff["archiveIdentity"],
                 "receiptSha256": pin, "host": {"dawprojectSha256": handoff["dawprojectSha256"]}}

        def assess(*options):
            review.write_text(json.dumps(prior), encoding="utf-8")
            result = subprocess.run([
                sys.executable, "-B", str(HERE / "check-two-region-native.py"), str(archive), str(receipt),
                str(scan), str(audio), "--receipt-sha256", pin, "--assess-only",
                "--reviewed-native-report", str(review),
                "--reviewed-native-report-sha256", sha256(review.read_bytes()).hexdigest(),
                *options,
            ], capture_output=True)
            self.assertTrue(result.stdout, result.stderr)
            return result.returncode, json.loads(result.stdout)

        status, ready = assess()
        self.assertEqual((status, ready["status"], ready["scope"]), (0, "ready", "reviewed-handoff-inputs"), ready)
        self.assertEqual(ready["dawprojectSha256"], handoff["dawprojectSha256"])
        prior["host"]["dawprojectSha256"] = "0" * 64
        status, refused = assess()
        self.assertEqual((status, refused["code"], refused["pointer"]),
                         (1, "SDK.STALE_ARTIFACT", "/nativeReview/host/dawprojectSha256"), refused)
        prior["host"]["dawprojectSha256"] = handoff["dawprojectSha256"]
        executable = self.root / "native-host.bin"
        executable.write_bytes(b"reviewed executable bytes")
        expected_hash = sha256(executable.read_bytes()).hexdigest()
        prior["reaper"] = {"host": {"dawprojectSha256": handoff["dawprojectSha256"],
                                   "hostBinarySha256": expected_hash}}
        options = ("--host-slot", "secondary", "--host-executable", str(executable))
        status, ready = assess(*options)
        self.assertEqual((status, ready["hostExecutable"]), (0, {"slot": "secondary", "sha256": expected_hash}))
        executable.write_bytes(b"unreviewed executable bytes")
        status, refused = assess(*options)
        pointer = "/nativeReview/reaper/host/hostBinarySha256"
        self.assertEqual((status, refused["code"], refused["pointer"]), (1, "SDK.STALE_ARTIFACT", pointer))
        self.assertEqual(executable.read_bytes(), b"unreviewed executable bytes")
        status, refused = assess(*options[:-1], str(self.root / "missing-host.bin"))
        self.assertEqual((status, refused["code"], refused["pointer"]), (1, "SDK.UNRESOLVED_RESOURCE", pointer))

    def test_refuses_repinning_static_fallback_over_saved_automation(self):
        sample = import_module("receive-retained-effect")
        project = self.fixtures / "portable-filter-delay-replay.ostfp"
        receipt = self.fixtures / "portable-filter-delay-replay-report.json"
        changed = self.root / "changed-automation.ostfp"
        def add_lane(production):
            production["automation"] = [{
                "id": "source-gain-step", "valueType": "number", "interpolation": "step",
                "target": {"kind": "channel", "channelId": "source", "parameter": "gainDb"},
                "points": [{"atTick": 240, "value": 0}, {"atTick": 480, "value": -6}],
            }]

        pin = replace_reviewed_automation(project, receipt, changed, add_lane)
        inventory = {"format": sample.inventory_contract.INVENTORY_FORMAT, "rendererKind": "clap", "rendererIds": []}
        report, payload = sample.prepare(changed.read_bytes(), pin, sha256(pin).hexdigest(),
                                         json.dumps(inventory).encode())
        self.assertIsNone(payload)
        self.assertEqual(report["reasonCode"], "HANDOFF_AUTOMATION_REPLAY_UNSUPPORTED")
        self.assertEqual((report["targetId"], report["memberPath"], report["pointer"]),
                         ("source-gain-step", "production.json", "/automation/0"))
        repinned = self.root / "changed-automation-report.json"
        repinned.write_bytes(pin)
        output = self.root / "existing-preview.wav"
        output.write_bytes(b"previous result")
        status, result = self.replay(changed, output, receipt=repinned, start_tick=240, check_portable_render=True)
        self.assertEqual(status, 2)
        self.assertEqual(result["reasonCode"], report["reasonCode"])
        self.assertEqual(output.read_bytes(), b"previous result")

    def test_replays_saved_input_gain_and_declines_a_stale_wav_after_edit(self):
        sample = import_module("receive-retained-effect")
        project = self.fixtures / "portable-automated-replay.ostfp"
        receipt = self.fixtures / "portable-automated-replay-report.json"
        archive = project.read_bytes()
        reviewed = receipt.read_bytes()
        inventory = json.dumps({"format": sample.inventory_contract.INVENTORY_FORMAT,
                                "rendererKind": "clap", "rendererIds": []}).encode()
        report, wav = sample.prepare(archive, reviewed, sha256(reviewed).hexdigest(), inventory)
        self.assertEqual(report["targetFrameRange"], [12000, 42000])
        self.assertEqual(report["portableRender"]["automation"], {
            "laneId": "input-gain-steps", "initialGain": 0.5,
            "steps": [{"frame": 12000, "linearGain": 1}, {"frame": 18000, "linearGain": 0.25}],
        })
        self.assertEqual(report["portableRender"]["comparedRawFrameRange"], [3, 30003])
        self.assertEqual(report["portableRender"]["inputAssetFrameRange"], [11, 30011])
        self.assertEqual(report["portableRender"]["retainedPcmSha256"],
                         report["portableRender"]["renderedPcmSha256"])
        self.assertEqual(len(wav), 60044)
        self.assertEqual(project.read_bytes(), archive)

        scan = json.loads(inventory)
        scan["rendererIds"] = [report["nativeDiscovery"]["renderer"]["id"]]
        scan_bytes = json.dumps(scan).encode()
        pin = sha256(reviewed).hexdigest()
        mapping = sample.REFERENCE_GAIN_MAPPING
        result, state = sample.prepare(archive, reviewed, pin, scan_bytes, select_native=True,
                                       automation_mapping=mapping)
        self.assertIsNotNone(state)
        self.assertEqual(result["automationPlan"], {
            "laneId": "input-gain-steps", "clock": "project-audio-frame", "parameter": mapping,
            "points": [
                {"frame": 12000, "value": 0.5, "normalizedValue": 0.25},
                {"frame": 24000, "value": 1, "normalizedValue": 0.5},
                {"frame": 30000, "value": 0.25, "normalizedValue": 0.125},
            ],
        })
        for wrong in ({**mapping, "maximum": 1}, {**mapping, "unit": "dB"}, {**mapping, "parameterId": False}):
            with self.subTest(mapping=wrong):
                rejected, data = sample.prepare(archive, reviewed, pin, scan_bytes, select_native=True,
                                                automation_mapping=wrong)
                self.assertEqual(rejected["code"], "HANDOFF_NATIVE_MAPPING_UNSUPPORTED")
                self.assertIsNone(data)

        changed = self.root / "edited-breakpoint.ostfp"
        def edit_step(production):
            production["automation"][0]["points"][2]["value"] = 0.5

        repinned = replace_reviewed_automation(project, receipt, changed, edit_step)
        rejected, payload = sample.prepare(changed.read_bytes(), repinned, sha256(repinned).hexdigest(), inventory)
        self.assertIsNone(payload)
        self.assertEqual(rejected["code"], "HANDOFF_PORTABLE_RENDER_MISMATCH")
        # The input is zero on the step frame; the following sample differs.
        self.assertEqual(rejected["portableRender"]["firstDifferentFrame"], 18005)

    def test_linear_fallback_changes_slope_at_tempo_and_reads_the_end_point(self):
        sample = import_module("receive-retained-effect")
        project = self.fixtures / "portable-linear-replay.ostfp"
        receipt = self.fixtures / "portable-linear-replay-report.json"
        reviewed = receipt.read_bytes()
        inventory = json.dumps({"format": sample.inventory_contract.INVENTORY_FORMAT,
                                "rendererKind": "clap", "rendererIds": []}).encode()
        report, wav = sample.prepare(project.read_bytes(), reviewed, sha256(reviewed).hexdigest(), inventory)
        self.assertIsNotNone(wav)
        self.assertEqual(report["portableRender"]["automation"], {
            "laneId": "input-gain-linear",
            "segments": [
                {"startFrame": 0, "endFrame": 12000, "startGain": 22384 / 65536, "endGain": 34384 / 65536},
                {"startFrame": 12000, "endFrame": 18000, "startGain": 34384 / 65536, "endGain": 46384 / 65536},
                {"startFrame": 18000, "endFrame": 30000, "startGain": 46384 / 65536, "endGain": 22384 / 65536},
            ],
        })
        self.assertTrue(report["portableRender"]["matches"])
        scan = json.loads(inventory)
        scan["rendererIds"] = [report["nativeDiscovery"]["renderer"]["id"]]
        scan_bytes = json.dumps(scan).encode()
        mapping = {**sample.REFERENCE_GAIN_MAPPING, "interpolation": "linear",
                   "delivery": "sample-hold-per-frame", "maxEvents": 30000}
        native, state = sample.prepare(project.read_bytes(), reviewed, sha256(reviewed).hexdigest(), scan_bytes,
                                       select_native=True, automation_mapping=mapping)
        self.assertIsNotNone(state)
        plan = native["automationPlan"]
        self.assertEqual(plan["eventCount"], 30000)
        self.assertEqual([(row["startFrame"], row["endFrame"]) for row in plan["segments"]],
                         [(12000, 24000), (24000, 30000), (30000, 42000)])
        refused, state = sample.prepare(project.read_bytes(), reviewed, sha256(reviewed).hexdigest(), scan_bytes,
                                        select_native=True, automation_mapping={**mapping, "maxEvents": 29999})
        self.assertEqual(refused["code"], "SDK.RESOURCE_LIMIT")
        self.assertIsNone(state)
        changed = self.root / "edited-linear-end.ostfp"

        def edit_end(production):
            production["automation"][0]["points"][-1]["value"] = 0.5

        repinned = replace_reviewed_automation(project, receipt, changed, edit_end)
        rejected, payload = sample.prepare(changed.read_bytes(), repinned, sha256(repinned).hexdigest(), inventory)
        self.assertIsNone(payload)
        self.assertEqual(rejected["code"], "HANDOFF_PORTABLE_RENDER_MISMATCH")
        self.assertEqual(rejected["portableRender"]["firstDifferentFrame"], 18010)

    def test_required_preset_recovery_rechecks_native_state_and_retained_render_separately(self):
        receiver = import_module("receive-retained-effect")
        source = self.fixtures / "portable-linear-required-preset.ostfp"
        receipt = source.with_name(f"{source.stem}-report.json")
        changed = self.root / "native-gain-with-stale-retained-render.ostfp"

        def edit_gain(production):
            production["automation"][0]["points"][-1]["value"] = 0.5

        reviewed = replace_reviewed_automation(source, receipt, changed, edit_gain)
        archive = changed.read_bytes()
        preset = self.fixtures / "external-preset.bin"
        allowed = preset.read_bytes()
        pin = sha256(reviewed).hexdigest()
        archive_pin = sha256(archive).hexdigest()
        mapping = {**receiver.REFERENCE_GAIN_MAPPING, "interpolation": "linear",
                   "delivery": "sample-hold-per-frame", "maxEvents": 30000}
        inventory = {"format": receiver.inventory_contract.INVENTORY_FORMAT,
                     "rendererKind": "clap", "rendererIds": [mapping["renderer"]["id"]]}
        listed = json.dumps(inventory).encode()

        missing, payload = receiver.prepare(archive, reviewed, pin, listed, select_native=True,
                                            automation_mapping=mapping, expected_archive_sha256=archive_pin)
        self.assertIsNone(payload)
        self.assertEqual(missing["findings"][0]["code"], "SDK.UNRESOLVED_RESOURCE")

        native, state = receiver.prepare(archive, reviewed, pin, listed, external_preset=allowed,
                                         select_native=True, automation_mapping=mapping,
                                         expected_archive_sha256=archive_pin)
        self.assertEqual(native["status"], "native-state-ready", native)
        self.assertEqual(native["targetFrameRange"], [12000, 42000])
        self.assertEqual(native["automationPlan"]["segments"][-1]["endGain"], 0.5)
        self.assertEqual(sha256(state).hexdigest(), native["savedState"]["sha256"])
        self.assertTrue(native["requiresHostStateLoad"])

        unlisted = json.dumps({**inventory, "rendererIds": []}).encode()
        retained, payload = receiver.prepare(archive, reviewed, pin, unlisted, external_preset=allowed,
                                             expected_archive_sha256=archive_pin)
        self.assertIsNone(payload)
        self.assertEqual(retained["code"], "HANDOFF_PORTABLE_RENDER_MISMATCH")
        self.assertEqual(retained["portableRender"]["firstDifferentFrame"], 18010)
        self.assertEqual(changed.read_bytes(), archive)
        self.assertEqual(preset.read_bytes(), allowed)

    def test_linear_gain_uses_media_rate_and_refuses_fractional_coverage(self):
        sample = import_module("receive-retained-effect")
        mapping = {**sample.REFERENCE_GAIN_MAPPING, "interpolation": "linear",
                   "delivery": "sample-hold-per-frame", "maxEvents": 60000}
        base = {"format": sample.inventory_contract.INVENTORY_FORMAT, "rendererKind": "clap"}
        missing = json.dumps({**base, "rendererIds": []}).encode()
        listed = json.dumps({**base, "rendererIds": [mapping["renderer"]["id"]]}).encode()
        name = "portable-linear-replay-96000"
        source = (self.fixtures / f"{name}.ostfp").read_bytes()
        receipt = (self.fixtures / f"{name}-report.json").read_bytes()
        identity = sha256(receipt).hexdigest()
        fallback, payload = sample.prepare(source, receipt, identity, missing)
        self.assertEqual(fallback["status"], "retained-audio")
        self.assertTrue(fallback["portableRender"]["matches"])
        with wave.open(BytesIO(payload)) as output:
            self.assertEqual((output.getframerate(), output.getnframes()), (96000, 60000))
        native, state = sample.prepare(source, receipt, identity, listed, select_native=True, automation_mapping=mapping)
        self.assertIsNotNone(state)
        self.assertEqual(native["sampleRateHz"], 96000)
        segments = native["automationPlan"]["segments"]
        self.assertEqual([(row["startFrame"], row["endFrame"]) for row in segments],
                         [(24000, 48000), (48000, 60000), (60000, 84000)])
        self.assertEqual(native["automationPlan"]["eventCount"], 60000)
        authored = json.loads((self.fixtures / f"{name}-native-reference.json").read_bytes())
        self.assertEqual(authored["archiveIdentity"], native["archiveIdentity"])
        self.assertEqual(import_module("check-native-linear-gain-playback").linear_reference(authored),
                         (24000, 84000, "c8509bb6740c76e519f7675a8ef72af6b67ea59702f85614e2958fd918206eb9", 96000))
        dawproject, payload = import_module("export-retained-dawproject").prepare_handoff(source, receipt)
        self.assertIsNone(payload)
        self.assertEqual(dawproject["code"], "HANDOFF_DAWPROJECT_SAMPLE_RATE_UNSUPPORTED")

        name = "portable-linear-refused-44100"
        project = self.fixtures / f"{name}.ostfp"
        receipt_path = self.fixtures / f"{name}-report.json"
        before = project.read_bytes()
        destination = self.root / "fractional-coverage.wav"
        destination.write_bytes(b"prior output")
        status, refused = self.replay(project, destination, receipt=receipt_path, duration=960,
                                      start_tick=240, check_portable_render=True)
        self.assertEqual(status, 2)
        self.assertEqual(refused["reasonCode"], "HANDOFF_FRAME_COVERAGE_MISMATCH")
        self.assertEqual(refused["sourceClockBoundaries"][-1]["denominator"], "2")
        self.assertEqual(project.read_bytes(), before)
        self.assertEqual(destination.read_bytes(), b"prior output")

    def test_verifies_an_optional_local_preset_without_using_it_for_preview(self):
        project = self.fixtures / "handoff.ostfp"
        original = project.read_bytes()
        destination = self.root / "verified-preset.wav"
        exit_code, result = self.replay(project, destination, preset=self.fixtures / "external-preset.bin")
        self.assertEqual(exit_code, 0)
        self.assertEqual(result["suppliedPreset"], {"id": "optional-preset", "status": "verified-host-bytes",
                                                   "identity": self.expected["suppliedPreset"]})
        self.assertEqual(result["unresolvedExternalAssetIds"], ["optional-preset"])
        self.assertEqual(result["settingsStatus"], "bound")
        self.assertEqual(result["wavSha256"], self.expected["subjects"]["retainedWav"]["sha256"])

        wrong = self.root / "wrong-preset.bin"
        refused = self.root / "refused-preset.wav"
        for payload, code in ((b"wrong preset", "SDK.STALE_ARTIFACT"), (b"x" * 4097, "SDK.RESOURCE_LIMIT")):
            with self.subTest(code=code):
                wrong.write_bytes(payload)
                exit_code, result = self.replay(project, refused, preset=wrong)
                self.assertEqual(exit_code, 2)
                self.assertEqual(result["code"], code)
                self.assertEqual(result["targetId"], "optional-preset")
                if code == "SDK.STALE_ARTIFACT":
                    self.assertEqual((result["memberPath"], result["pointer"]),
                                     ("manifest.json", "/externalAssets/0/sha256"))
                self.assertFalse(refused.exists())
        self.assertEqual(project.read_bytes(), original)

    def test_supplied_receipt_digest_must_match_exact_report_bytes(self):
        project = self.fixtures / "handoff.ostfp"
        expected_digest = sha256(self.receipt.read_bytes()).hexdigest()
        destination = self.root / "pinned-receipt.wav"
        exit_code, result = self.replay(project, destination, receipt_sha256=expected_digest)
        self.assertEqual(exit_code, 0)
        self.assertEqual(result["receiptSha256"], expected_digest)
        original_wav = destination.read_bytes()
        repacked = self.root / "reformatted-receipt.json"
        repacked.write_bytes(self.receipt.read_bytes() + b"\n")
        exit_code, result = self.replay(project, destination, receipt=repacked, receipt_sha256=expected_digest)
        self.assertEqual(exit_code, 2)
        self.assertEqual(result["code"], "HANDOFF_RECEIPT_MISMATCH")
        self.assertEqual(result["receiptSha256"], sha256(repacked.read_bytes()).hexdigest())
        self.assertEqual(destination.read_bytes(), original_wav)

    def test_preserves_output_when_preflight_blocks_or_report_is_incomplete(self):
        project = self.fixtures / "handoff.ostfp"
        damaged = self.root / "bad-digest.ostfp"
        with ZipFile(project) as original, ZipFile(damaged, "w") as changed:
            for item in original.infolist():
                payload = original.read(item)
                if item.filename == "assets/retained.wav":
                    payload = payload[:-1] + bytes([payload[-1] ^ 1])
                changed.writestr(item, payload)
        destination = self.root / "untouched.wav"
        destination.write_bytes(b"existing WAV")
        exit_code, result = self.replay(damaged, destination)
        self.assertEqual(exit_code, 2)
        self.assertEqual(result["code"], "HANDOFF_PREVIEW_BLOCKED")
        self.assertEqual(result["findings"][0]["memberPath"], "assets/retained.wav")
        incomplete = self.root / "incomplete-report.json"
        incomplete.write_text(json.dumps({"subjects": {"score": self.expected["subjects"]["score"]}}),
                              encoding="utf-8")
        exit_code, result = self.replay(project, destination, receipt=incomplete)
        self.assertEqual(exit_code, 2)
        self.assertEqual(result["code"], "HANDOFF_UNSUPPORTED_PREVIEW")
        self.assertEqual(destination.read_bytes(), b"existing WAV")

    def test_missing_required_preset_and_unhashed_optional_preset_are_distinct(self):
        source = self.fixtures / "handoff.ostfp"
        preset = self.fixtures / "external-preset.bin"
        for required in (True, False):
            with self.subTest(required=required):
                destination = self.root / f"preset-required-{required}.wav"
                changed = self.root / f"preset-required-{required}.ostfp"
                with ZipFile(source) as original, ZipFile(changed, "w") as archive:
                    for item in original.infolist():
                        payload = original.read(item)
                        if item.filename == "manifest.json":
                            manifest = json.loads(payload)
                            declaration, = manifest["externalAssets"]
                            if required:
                                declaration["onMissing"] = "fail"
                            else:
                                del declaration["sha256"]
                            payload = json.dumps(manifest).encode()
                        archive.writestr(item, payload)
                receipt = self.root / f"preset-required-{required}.json"
                subjects = {**self.expected["subjects"], "externalPreset": declaration}
                receipt.write_text(json.dumps({"subjects": subjects}), encoding="utf-8")
                original_bytes = changed.read_bytes()
                if required:
                    wrong = self.root / "wrong-required-preset.bin"
                    wrong.write_bytes(b"a different preset")
                    existing = self.root / "previous-preset-preview.wav"
                    previous_wav = (self.fixtures / "required-preset.wav").read_bytes()
                    existing.write_bytes(previous_wav)
                    for supplied, expected in ((None, "SDK.UNRESOLVED_RESOURCE"), (wrong, "SDK.STALE_ARTIFACT")):
                        exit_code, result = self.replay(changed, destination, receipt=receipt, preset=supplied)
                        self.assertEqual(exit_code, 2)
                        self.assertEqual(result["code"], "HANDOFF_PREVIEW_BLOCKED")
                        self.assertEqual(result["findings"][0]["code"], expected)
                        self.assertFalse(destination.exists())
                        exit_code, existing_result = self.replay(changed, existing, receipt=receipt, preset=supplied)
                        self.assertEqual(exit_code, 2)
                        self.assertEqual(existing_result, result)
                        self.assertEqual(existing.read_bytes(), previous_wav)
                        self.assertEqual(changed.read_bytes(), original_bytes)
                    exit_code, result = self.replay(changed, destination, receipt=receipt, preset=preset)
                    self.assertEqual(exit_code, 0, result)
                    self.assertEqual(result["unresolvedExternalAssetIds"], [])
                    self.assertEqual(result["suppliedPreset"]["identity"], self.expected["suppliedPreset"])
                    self.assertEqual(sha256(destination.read_bytes()).hexdigest(), subjects["retainedWav"]["sha256"])
                else:
                    exit_code, result = self.replay(changed, destination, receipt=receipt, preset=preset)
                    self.assertEqual(exit_code, 2)
                    self.assertEqual(result["code"], "HANDOFF_PRESET_DIGEST_MISSING")
                    self.assertEqual(result["targetId"], "optional-preset")
                    self.assertFalse(destination.exists())
                self.assertEqual(changed.read_bytes(), original_bytes)

    def test_concurrent_outputs_create_one_complete_file(self):
        project = self.fixtures / "handoff.ostfp"
        destination = self.root / "contested.wav"
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = [job.result() for job in (pool.submit(self.replay, project, destination),
                                                pool.submit(self.replay, project, destination))]
        self.assertEqual(sorted(code for code, _ in results), [0, 2])
        self.assertEqual(next(result["code"] for code, result in results if code == 2), "HANDOFF_OUTPUT_EXISTS")
        self.assertEqual(sha256(destination.read_bytes()).hexdigest(), self.expected["subjects"]["retainedWav"]["sha256"])
        self.assertEqual(list(self.root.glob(".ostf-preview-*")), [])

    def test_retained_binding_replay_recovers_required_preset_and_undo(self):
        # Authored receiver state and timeline; the OSTFP preflight, DSP replay and WAV comparison are live.
        evidence = import_module("check-retained-dawproject-evidence")
        source = (self.fixtures / "portable-offset-required-preset.ostfp").read_bytes()
        receipt = (self.fixtures / "portable-offset-required-preset-report.json").read_bytes()
        preset = (self.fixtures / "external-preset.bin").read_bytes()
        pins = {"expected_archive_sha256": evidence.EXPORT.digest(source),
                "expected_receipt_sha256": evidence.EXPORT.digest(receipt)}
        handoff, bundle = evidence.EXPORT.prepare_handoff(source, receipt, preset, **pins)
        self.assertIsNotNone(bundle, handoff)
        with ZipFile(BytesIO(bundle)) as archive:
            wave = archive.read(handoff["wavePath"])
        duration, pcm = evidence.mono_pcm16(wave)
        first, end = handoff["targetFrameRange"]
        self.assertEqual((first, end, duration), (12000, 42000, 30000))
        source_range = [first, end]
        moved_range = [first * 2, end + first]
        project_digest = handoff["dawprojectSha256"]
        profile = {"mediaEncoding": "pcm16", "mixdownEncoding": "pcm16", "gainsDb": []}
        extent = moved_range[-1] + 128

        def write_json(path, document):
            path.write_text(json.dumps(document) + "\n", encoding="utf-8")

        def receive(name, stages, active, *, previous=None):
            folder = self.root / name
            folder.mkdir()
            saved = json.dumps({"kind": "authored-receiver-project", "clipRange": active,
                                "emptyTrack": previous is not None}).encode()
            capture = evidence.CAPTURE.encode_mono_pcm16(bytes(active[0] * 2) + pcm + bytes((extent - active[1]) * 2))
            for file, value in {
                "source.ostfp": source, "receipt.json": receipt, "handoff.dawproject": bundle,
                "saved.project": saved, "saved-media.wav": wave, "reopened.wav": capture,
            }.items():
                (folder / file).write_bytes(value)
            timeline = {"format": evidence.CAPTURE.HOST_TIMELINE_FORMAT, "hostBuildDeclared": "Authored acceptance host",
                        "dawprojectSha256": project_digest, "sampleRateHz": 48000, "exportFrameRange": [0, extent],
                        "savedHostProjectSha256": evidence.EXPORT.digest(saved),
                        "exportWaveSha256": evidence.EXPORT.digest(capture),
                        "stages": [{"stage": stage, "clipFrameRange": frames} for stage, frames in stages]}
            if previous is None:
                timeline.update(inputMode="audio-media", inputWaveSha256=handoff["waveSha256"])
            else:
                timeline.update(inputMode="native-resave", previousSavedHostProjectSha256=previous)
                (folder / "preset.bin").write_bytes(preset)
            write_json(folder / "export.json", handoff)
            write_json(folder / "audio-profile.json", profile)
            write_json(folder / "project-timeline.json", {
                "format": "OSTF-RetainedDawprojectReopened-1", "dawprojectSha256": project_digest,
                "waveSha256": handoff["waveSha256"], "targetFrameRange": source_range,
            })
            write_json(folder / "receiving-timeline.json", timeline)
            return folder, timeline["savedHostProjectSha256"]

        previous, parent = receive("binding-initial", [
            ("import", [0, duration]), ("place", source_range), ("undo", [0, duration]),
            ("redo", source_range), ("reopen", source_range),
        ], source_range)
        moved, _ = receive("binding-moved", [
            ("open", source_range), ("edit", moved_range), ("reopen", moved_range),
        ], moved_range, previous=parent)
        recovered, _ = receive("binding-recovered", [
            ("open", source_range), ("edit", source_range), ("reopen", source_range),
        ], source_range, previous=parent)
        args = ["--expected-archive-sha256", pins["expected_archive_sha256"],
                "--receipt-sha256", pins["expected_receipt_sha256"]]

        def replay(folder, *flags):
            command = [sys.executable, "-B", evidence.__file__, str(folder), *args, *map(str, flags)]
            process = subprocess.run(command, capture_output=True, check=False, timeout=30)
            output = process.stderr if process.returncode else process.stdout
            try:
                return process.returncode, json.loads(output)
            except ValueError as error:
                raise AssertionError(output.decode("utf-8", errors="replace")) from error

        old_binding = self.root / "initial-binding.json"
        replacement = self.root / "recovered-binding.json"
        code, blocked = replay(previous, "--save-binding", old_binding)
        self.assertEqual((code, blocked["findings"][0]["code"], blocked["findings"][0]["targetId"]),
                         (1, "SDK.UNRESOLVED_RESOURCE", "required-preset"))
        self.assertFalse(old_binding.exists())
        provided = previous / "preset.bin"
        provided.write_bytes(b"wrong preset")
        code, corrupt = replay(previous, "--save-binding", old_binding)
        self.assertEqual((code, corrupt["findings"][0]["targetId"]), (1, "required-preset"))
        self.assertNotEqual(corrupt["findings"][0]["code"], blocked["findings"][0]["code"])
        self.assertFalse(old_binding.exists())
        provided.write_bytes(preset)
        code, initial = replay(previous, "--save-binding", old_binding)
        self.assertEqual((code, initial["savedBinding"]["status"]), (0, "saved"))
        saved_binding = old_binding.read_bytes()
        code, stale = replay(moved, "--save-binding", replacement, "--previous-save", previous, old_binding)
        self.assertEqual((code, stale["findings"][0]["code"], stale["findings"][0]["pointer"]),
                         (1, "HANDOFF_CLIP_RANGE_CHANGED", "/stages/1/clipFrameRange"))
        self.assertFalse(replacement.exists())
        code, approved = replay(recovered, "--save-binding", replacement, "--previous-save", previous, old_binding)
        self.assertEqual((code, approved["replacementReview"]["status"]), (0, "verified"))
        code, reopened = replay(recovered, "--reopen-binding", replacement)
        self.assertEqual((code, reopened["savedBinding"]["status"]), (0, "verified"))
        self.assertEqual(reopened["channels"]["mono"]["exportPcmSha256"],
                         initial["channels"]["mono"]["exportPcmSha256"])
        self.assertEqual(old_binding.read_bytes(), saved_binding)
        self.assertEqual((previous / "source.ostfp").read_bytes(), source)

    def test_dawproject_requires_matching_preset_and_preserves_the_offset_wav(self):
        source = self.fixtures / "portable-offset-required-preset.ostfp"
        receipt = self.fixtures / "portable-offset-required-preset-report.json"
        digest = sha256(receipt.read_bytes()).hexdigest()
        original = source.read_bytes()
        preset = self.fixtures / "external-preset.bin"
        destination = self.root / "required-offset.dawproject"
        command = [sys.executable, "-B", str(HERE / "export-retained-dawproject.py"), str(source),
                   str(receipt), str(destination)]
        missing = subprocess.run(command, capture_output=True, check=False)
        self.assertEqual(missing.returncode, 1)
        self.assertEqual(json.loads(missing.stderr)["findings"][0]["code"], "SDK.UNRESOLVED_RESOURCE")
        self.assertFalse(destination.exists())
        command.extend(("--external-preset", str(preset), "--receipt-sha256", digest))
        accepted = subprocess.run(command, capture_output=True, check=True)
        report = json.loads(accepted.stdout)
        self.assertEqual(report["suppliedPreset"]["identity"], self.expected["suppliedPreset"])
        self.assertEqual(report["targetFrameRange"], [12000, 42000])
        with ZipFile(destination) as exported:
            clip = ElementTree.fromstring(exported.read("project.xml")).find(".//Clip")
            self.assertEqual((clip.get("time"), clip.get("duration")), ("0.25", "0.625"))
            self.assertEqual(sha256(exported.read(report["wavePath"])).hexdigest(), report["waveSha256"])
        saved = destination.read_bytes()
        self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)
        self.assertEqual(destination.read_bytes(), saved)
        self.assertEqual(source.read_bytes(), original)
        for member in ("assets/source.wav", "assets/retained.wav", "assets/example-native-state.bin"):
            with self.subTest(missing_member=member):
                damaged = self.root / f"missing-{Path(member).stem}.ostfp"
                with ZipFile(source) as package, ZipFile(damaged, "w") as incomplete:
                    assets = json.loads(package.read("manifest.json"))["assets"]
                    index, target = next((index, row["id"]) for index, row in enumerate(assets)
                                         if row["path"] == member)
                    for item in package.infolist():
                        if item.filename != member:
                            incomplete.writestr(item, package.read(item))
                damaged_bytes = damaged.read_bytes()
                rejected = subprocess.run([*command[:3], str(damaged), *command[4:]], capture_output=True)
                self.assertEqual(rejected.returncode, 1, rejected.stderr)
                self.assertEqual(rejected.stdout, b"")
                failure = json.loads(rejected.stderr)
                self.assertEqual(failure["archiveIdentity"]["sha256"], sha256(damaged_bytes).hexdigest())
                self.assertEqual(failure["code"], "HANDOFF_PREVIEW_BLOCKED")
                self.assertEqual(failure["findings"][0], {
                    "code": "SDK.INVALID_MANIFEST", "cause": f'Declared member "{member}" is absent from the ZIP.',
                    "memberPath": "manifest.json", "pointer": f"/assets/{index}/path", "targetId": target,
                })
                self.assertEqual(destination.read_bytes(), saved)
                self.assertEqual(damaged.read_bytes(), damaged_bytes)
                self.assertEqual(source.read_bytes(), original)

    def test_dawproject_reports_the_reviewed_companion_as_retained_in_source(self):
        from ostfp_handoff_preview import REFERENCE_RECEIPT_FAMILY
        from test_package_c_reviewed_opening import with_opaque_companion

        source = self.fixtures / "portable-linear-required-preset.ostfp"
        receipt = self.fixtures / "portable-linear-required-preset-report.json"
        preset = self.fixtures / "external-preset.bin"
        raw_receipt = receipt.read_bytes()
        archive, finding = with_opaque_companion(source.read_bytes(), "supplement", True,
                                                  family=REFERENCE_RECEIPT_FAMILY, data=raw_receipt)
        project = self.root / "reviewed-dawproject.ostfp"
        project.write_bytes(archive)
        output = self.root / "from-reviewed-companion.dawproject"
        command = [sys.executable, "-B", str(HERE / "export-retained-dawproject.py"), str(project), str(receipt),
                   "--external-preset", str(preset), "--receipt-sha256", sha256(raw_receipt).hexdigest()]
        missing = subprocess.run([*command, "--preview"], capture_output=True)
        self.assertEqual((missing.returncode, json.loads(missing.stderr)["code"]), (1, "HANDOFF_PREVIEW_BLOCKED"))
        pins = ["--expected-archive-sha256", sha256(archive).hexdigest()]
        review = json.loads(subprocess.run([*command, *pins, "--preview"], capture_output=True, check=True).stdout)
        self.assertFalse(output.exists())
        omitted = next(loss for loss in review["losses"] if loss["code"] == "required-companion-documents")
        self.assertEqual((omitted["memberPath"], omitted["pointer"], omitted["targetIds"], omitted["retainedInSource"]),
                         ("manifest.json", "/documents", [finding["targetId"]], True))
        self.assertEqual(review["export"]["reviewedRequiredCompanions"][0]["memberPath"], finding["memberPath"])
        accepted = subprocess.run([*command, *pins, str(output), "--review-sha256", review["reviewSha256"]],
                                  capture_output=True, check=True)
        self.assertEqual(json.loads(accepted.stdout), review["export"])
        with ZipFile(output) as exported:
            self.assertEqual(set(exported.namelist()), {"project.xml", "metadata.xml", "audio/retained.wav"})
            self.assertEqual(sha256(exported.read("audio/retained.wav")).hexdigest(), review["export"]["waveSha256"])
            clip = ElementTree.fromstring(exported.read("project.xml")).find(".//Clip")
            self.assertEqual((clip.get("time"), clip.get("duration")), ("0.25", "0.625"))
        saved = output.read_bytes()
        _, prior_bundle = import_module("export-retained-dawproject").prepare_handoff(
            source.read_bytes(), raw_receipt, preset.read_bytes())
        self.assertEqual(saved, prior_bundle)
        self.assertEqual(project.read_bytes(), archive)
        changed, _ = with_opaque_companion(source.read_bytes(), "supplement", True,
                                           family=REFERENCE_RECEIPT_FAMILY, data=raw_receipt + b" ")
        project.write_bytes(changed)
        stale = subprocess.run([*command, *pins, str(output)], capture_output=True)
        self.assertEqual((stale.returncode, json.loads(stale.stderr)["pointer"]), (1, "/originalIdentity/sha256"))
        refused = subprocess.run([*command, "--expected-archive-sha256", sha256(changed).hexdigest(), str(output)],
                                 capture_output=True)
        self.assertEqual((refused.returncode, json.loads(refused.stderr)["code"]), (1, "HANDOFF_PREVIEW_BLOCKED"))
        self.assertEqual(output.read_bytes(), saved)
        self.assertEqual(project.read_bytes(), changed)

    def test_dawproject_bakes_checked_linear_automation_and_refuses_a_stale_render(self):
        source = self.fixtures / "portable-linear-required-preset.ostfp"
        receipt = self.fixtures / "portable-linear-required-preset-report.json"
        preset = self.fixtures / "external-preset.bin"
        destination = self.root / "required-linear.dawproject"
        original = source.read_bytes()
        reference_wave = self.root / "linear-preview.wav"
        code, preview = self.replay(source, reference_wave, receipt=receipt, preset=preset, start_tick=240,
                                    check_portable_render=True)
        self.assertEqual(code, 0, preview)
        command = [sys.executable, "-B", str(HERE / "export-retained-dawproject.py"), str(source), str(receipt),
                   str(destination), "--external-preset", str(preset)]
        accepted = json.loads(subprocess.run(command, check=True, capture_output=True).stdout)
        self.assertEqual(accepted["bakedAutomationLaneIds"], [preview["portableRender"]["automation"]["laneId"]])
        self.assertIn("editable-source-automation", accepted["omitted"])
        self.assertEqual(accepted["targetFrameRange"], [12000, 42000])
        saved = destination.read_bytes()
        with ZipFile(destination) as exported:
            self.assertEqual(set(exported.namelist()), {"project.xml", "metadata.xml", "audio/retained.wav"})
            self.assertEqual(exported.read(accepted["wavePath"]), reference_wave.read_bytes())
        changed = self.root / "edited-linear-end-for-dawproject.ostfp"
        changed_receipt = self.root / "edited-linear-end-for-dawproject.json"
        changed_receipt.write_bytes(replace_reviewed_automation(
            source, receipt, changed, lambda production: production["automation"][0]["points"][-1].update(value=0.5)))
        wanted = self.root / "refused-linear.dawproject"
        rejected = subprocess.run([*command[:3], str(changed), str(changed_receipt), str(wanted), *command[6:]],
                                  capture_output=True)
        self.assertEqual(rejected.returncode, 1, rejected.stderr)
        refusal = json.loads(rejected.stderr)
        self.assertEqual(refusal["code"], "HANDOFF_PORTABLE_RENDER_MISMATCH")
        self.assertEqual(refusal["portableRender"]["firstDifferentFrame"], 18010)
        self.assertFalse(wanted.exists())
        self.assertEqual(destination.read_bytes(), saved)
        self.assertEqual(source.read_bytes(), original)

    def test_dawproject_preview_records_omissions_and_pins_the_export(self):
        source = self.fixtures / "portable-linear-required-preset.ostfp"
        receipt = self.fixtures / "portable-linear-required-preset-report.json"
        preset = self.fixtures / "external-preset.bin"
        destination = self.root / "reviewed-linear.dawproject"
        command = [sys.executable, "-B", str(HERE / "export-retained-dawproject.py"), str(source), str(receipt)]
        options = ["--external-preset", str(preset)]
        before = source.read_bytes()
        preview = subprocess.run([*command, *options, "--preview"], check=True, capture_output=True)
        review = json.loads(preview.stdout)
        self.assertEqual(review["status"], "partial")
        self.assertFalse(destination.exists())
        self.assertEqual([loss["code"] for loss in review["losses"]], review["export"]["omitted"])
        self.assertEqual(review["losses"][-1], {
            "code": "editable-source-automation", "memberPath": "production.json", "pointer": "/automation",
            "cause": "The verified gain is baked into the retained WAV.", "retainedInSource": True,
            "renderedIn": "audio/retained.wav", "targetIds": ["input-gain-linear"],
        })
        pin = ["--review-sha256", review["reviewSha256"]]
        reissued = self.root / "reviewed-linear-reissued.json"
        reissued.write_bytes(receipt.read_bytes() + b"\n")
        stale = subprocess.run([*command[:-1], str(reissued), str(destination), *options, *pin], capture_output=True)
        self.assertEqual(stale.returncode, 1)
        self.assertEqual(json.loads(stale.stderr)["code"], "SDK.STALE_ARTIFACT")
        self.assertFalse(destination.exists())
        accepted = subprocess.run([*command, str(destination), *options, *pin], check=True, capture_output=True)
        self.assertEqual(json.loads(accepted.stdout), review["export"])
        self.assertEqual(sha256(destination.read_bytes()).hexdigest(), review["export"]["dawprojectSha256"])
        self.assertEqual(source.read_bytes(), before)

    def test_portable_replay_matches_independently_authored_gain_and_rejects_unrelated_audio(self):
        project = self.fixtures / "portable-replay.ostfp"
        original = project.read_bytes()
        receipt = self.fixtures / "portable-replay-report.json"
        destination = self.root / "replayed.wav"
        status, result = self.replay(project, destination, receipt=receipt, check_portable_render=True)
        self.assertEqual(status, 0)
        comparison = result["portableRender"]
        self.assertEqual(comparison["frameCount"], 48000)
        self.assertIs(comparison["matches"], True)
        self.assertIsNone(comparison["firstDifferentFrame"])
        self.assertEqual(comparison["renderedPcmSha256"], result["pcmSha256"])
        self.assertEqual(result["relationship"], "unassessed")
        with ZipFile(project) as archive:
            self.assertEqual(destination.read_bytes(), archive.read("assets/retained.wav"))
        self.assertEqual(project.read_bytes(), original)

        authored = self.fixtures / "handoff.ostfp"
        status, result = self.replay(authored, destination, check_portable_render=True)
        self.assertEqual(status, 2)
        self.assertEqual(result["code"], "HANDOFF_PORTABLE_RENDER_MISMATCH")
        self.assertIs(result["portableRender"]["matches"], False)
        self.assertIsInstance(result["portableRender"]["firstDifferentFrame"], int)
        with ZipFile(project) as archive:
            self.assertEqual(destination.read_bytes(), archive.read("assets/retained.wav"))

    def test_delay_tail_is_aligned_to_coverage_and_short_tail_is_refused(self):
        project = self.fixtures / "portable-delay-replay.ostfp"
        receipt = self.fixtures / "portable-delay-replay-report.json"
        destination = self.root / "aligned.wav"
        status, result = self.replay(project, destination, receipt=receipt, check_portable_render=True)
        self.assertEqual(status, 0)
        comparison = result["portableRender"]
        self.assertEqual(comparison["rawFrames"], 48007)
        plan = comparison["preflight"]["invocation"]
        self.assertEqual((plan["status"], plan["operation"]), ("ready", "offline-render"))
        self.assertEqual((plan["inputFrames"], plan["requestedFrames"], plan["compensationFrames"]),
                         (48000, 48007, 3))
        self.assertEqual(plan["main"]["channels"], 1)
        self.assertEqual(comparison["comparedRawFrameRange"], [3, 48003])
        self.assertEqual(comparison["compensationFrames"], 3)
        self.assertEqual(comparison["tailFrames"], 7)
        self.assertEqual(comparison["renderedPcmSha256"], comparison["retainedPcmSha256"])
        original_output = destination.read_bytes()
        self.assertEqual(original_output[44:52], bytes(8))

        for name, setting, value, code in (
            ("short-tail", "tailFrames", 2, "HANDOFF_UNSUPPORTED_PREVIEW"),
            ("wrong-graph-clock", "sampleRateHz", 44100, "SDK.INVALID_ARGUMENT"),
        ):
            with self.subTest(name=name):
                changed_project = self.root / f"{name}.ostfp"
                with ZipFile(project) as original, ZipFile(changed_project, "w") as changed:
                    dsp = json.loads(original.read("dsp.json"))
                    dsp["graphs"][0][setting] = value
                    replacement = json.dumps(dsp).encode()
                    manifest = json.loads(original.read("manifest.json"))
                    for entry in manifest["documents"]:
                        if entry["path"] == "dsp.json":
                            entry["sha256"] = sha256(replacement).hexdigest()
                    overrides = {"manifest.json": json.dumps(manifest).encode(), "dsp.json": replacement}
                    for entry in original.infolist():
                        changed.writestr(entry, overrides.get(entry.filename, original.read(entry)))
                witness = json.loads(receipt.read_bytes())
                witness["subjects"]["dsp"] = {"sha256": sha256(replacement).hexdigest(), "byteLength": len(replacement)}
                changed_receipt = self.root / f"{name}-report.json"
                changed_receipt.write_text(json.dumps(witness), encoding="utf-8")
                status, result = self.replay(changed_project, destination, receipt=changed_receipt, check_portable_render=True)
                self.assertEqual(status, 2)
                self.assertEqual(result["code"], code, result)
                if name == "wrong-graph-clock":
                    self.assertEqual(result["pointer"], "/invocation/sampleRateHz")
                    self.assertNotIn("portableRender", result)
                else:
                    self.assertIn("finite tail cannot cover", result["cause"])
                self.assertEqual(destination.read_bytes(), original_output)

    def test_exports_only_the_saved_nonzero_media_window(self):
        project = self.fixtures / "portable-offset-replay.ostfp"
        receipt = self.fixtures / "portable-offset-replay-report.json"
        destination = self.root / "offset-replay.wav"
        original = project.read_bytes()
        status, result = self.replay(project, destination, receipt=receipt, check_portable_render=True, start_tick=240)
        self.assertEqual(status, 0)
        self.assertEqual(result["frames"], 30_000)
        self.assertEqual(result["retainedAssetFrameRange"], [19, 30_019])
        comparison = result["portableRender"]
        self.assertEqual(comparison["inputAssetFrameRange"], [11, 30_011])
        self.assertEqual(comparison["comparedRawFrameRange"], [3, 30_003])
        self.assertEqual([(row["tick"], row["sampleFrame"]) for row in comparison["sourceClockBoundaries"]],
                         [(240, 12_000), (480, 24_000), (1200, 42_000)])
        exported = destination.read_bytes()
        with ZipFile(project) as package:
            archived = package.read("assets/retained.wav")
        self.assertEqual(exported[44:], archived[44 + 19 * 2:44 + 30_019 * 2])
        self.assertEqual(len(exported), 44 + 60_000)
        self.assertEqual(project.read_bytes(), original)
        status, result = self.replay(project, destination, receipt=receipt, check_portable_render=True, start_tick=239)
        self.assertEqual(status, 2)
        self.assertEqual(result["changedSubjects"], ["requestedCoverage"])
        self.assertEqual(destination.read_bytes(), exported)

    def test_tempo_change_derives_frame_coverage_from_the_score(self):
        project = self.fixtures / "portable-tempo-replay.ostfp"
        receipt = self.fixtures / "portable-tempo-replay-report.json"
        destination = self.root / "tempo-replay.wav"
        status, result = self.replay(project, destination, receipt=receipt, check_portable_render=True)
        self.assertEqual(status, 0)
        self.assertEqual(result["frames"], 36000)
        comparison = result["portableRender"]
        expected_clock = [(0, 0), (480, 24000), (960, 36000)]
        self.assertEqual(comparison["sourceClockBoundaries"], [
            {"tick": tick, "numerator": str(frame), "denominator": "1", "sampleFrame": frame}
            for tick, frame in expected_clock
        ])
        self.assertEqual(comparison["comparedRawFrameRange"], [3, 36003])
        self.assertEqual(comparison["renderedPcmSha256"], comparison["retainedPcmSha256"])

        displaced, changed_receipt = self.rebind_tempo(project, receipt, 120, "portable")
        original_output = destination.read_bytes()
        status, result = self.replay(displaced, destination, receipt=changed_receipt, check_portable_render=True)
        self.assertEqual(status, 2)
        self.assertEqual(result["code"], "HANDOFF_UNSUPPORTED_PREVIEW")
        self.assertIn("different frame coverage", result["cause"])
        self.assertEqual(destination.read_bytes(), original_output)

    def rebind_tempo(self, project, receipt, bpm, label):
        """Rebind the affected subjects and leave both WAV crops unchanged."""
        displaced = self.root / f"displaced-tempo-{label}.ostfp"
        with ZipFile(project) as original, ZipFile(displaced, "w") as changed:
            score, manifest, production, dsp = (json.loads(original.read(name))
                                               for name in ("score.ostf", "manifest.json", "production.json", "dsp.json"))
            score["timeline"]["tempoChanges"][-1]["bpm"] = bpm
            overrides = {"score.ostf": json.dumps(score).encode()}
            for owner in (manifest, production, dsp):
                owner["score"]["sha256"] = sha256(overrides["score.ostf"]).hexdigest()
            overrides["production.json"] = json.dumps(production).encode()
            dsp["productionSha256"] = sha256(overrides["production.json"]).hexdigest()
            overrides["dsp.json"] = json.dumps(dsp).encode()
            for entry in manifest["documents"]:
                if entry["path"] in overrides:
                    entry["sha256"] = sha256(overrides[entry["path"]]).hexdigest()
            overrides["manifest.json"] = json.dumps(manifest).encode()
            for entry in original.infolist():
                changed.writestr(entry, overrides.get(entry.filename, original.read(entry)))
        witness = json.loads(receipt.read_bytes())
        for name, member in (("score", "score.ostf"), ("production", "production.json"), ("dsp", "dsp.json")):
            payload = overrides[member]
            witness["subjects"][name] = {"sha256": sha256(payload).hexdigest(), "byteLength": len(payload)}
        changed_receipt = self.root / f"displaced-tempo-{label}-report.json"
        changed_receipt.write_text(json.dumps(witness), encoding="utf-8")
        return displaced, changed_receipt

    def test_retained_only_refuses_stale_clock_with_valid_rebound_digests(self):
        project, receipt = self.rebind_tempo(self.fixtures / "handoff.ostfp", self.receipt, 240, "stored")
        before = project.read_bytes()
        destination = self.root / "stored-clock-refused.wav"
        status, result = self.replay(project, destination, receipt=receipt)
        self.assertEqual(status, 2)
        self.assertEqual(result["code"], "HANDOFF_UNSUPPORTED_PREVIEW")
        self.assertIn("different frame coverage", result["cause"])
        self.assertFalse(destination.exists())
        self.assertEqual(project.read_bytes(), before)
        self.assertEqual(result["reasonCode"], "HANDOFF_FRAME_COVERAGE_MISMATCH")
        self.assertEqual(result["targetId"], "retained-alternative")
        self.assertEqual((result["memberPath"], result["pointer"]), ("dsp.json", "/renderAlternatives/0/coverage"))
        self.assertEqual(result["sourceClockBoundaries"][-1]["sampleFrame"], 24000)
        self.assertEqual(result["retainedAssetFrameRange"], [0, 48000])


if __name__ == "__main__":
    unittest.main()
