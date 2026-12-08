"""Regression cases for the external DAW Project Sync evidence checker."""

import copy
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZIP_DEFLATED, ZipFile

import check_project_sync as checker


def view(identifier, revision, payload):
    return {"subscriptionId": identifier, "minimumRevision": revision, "projectRevision": revision, "view": payload}


def export_edit(output, original, replacements=None):
    manifest = json.loads(original.read("manifest.json"))
    score_path = manifest["score"]["path"]
    score = json.loads(original.read(score_path))
    checker.selected_note(score)["velocity"] = 90
    score_bytes = json.dumps(score).encode()
    manifest["score"]["sha256"] = checker.sha256(score_bytes)
    production = json.loads(original.read("production.json"))
    production["score"]["sha256"] = checker.sha256(score_bytes)
    audio_path = manifest["assets"][0]["path"]
    if replacements and audio_path in replacements:
        audio = replacements[audio_path]
        manifest["assets"][0].update(sha256=checker.sha256(audio), sizeBytes=len(audio))
        production["assets"][0].update(sha256=checker.sha256(audio), byteLength=len(audio))
    production_bytes = json.dumps(production).encode()
    manifest["documents"][0]["sha256"] = checker.sha256(production_bytes)
    changed = {"manifest.json": json.dumps(manifest).encode(), score_path: score_bytes,
               "production.json": production_bytes, **(replacements or {})}
    with ZipFile(output, "w") as package:
        for member in original.namelist():
            package.writestr(member, changed.get(member, original.read(member)))
    return score


class ProjectSyncEvidenceTests(unittest.TestCase):
    def setUp(self):
        with ZipFile(checker.FIXTURE) as original:
            path = json.loads(original.read("manifest.json"))["score"]["path"]
            self.note = checker.selected_note(json.loads(original.read(path)))
        original = {"notes": [self.note]}
        changed = {"notes": [{**self.note, "velocity": 90}]}
        pitch = {"pitch": 77}
        initial = {"editor": "A", "observer": "B"}
        narrowed = {"editor": "A", "observer": "C"}
        reopened = {"editor": "D", "observer": "E"}

        def notices(ids, revision):
            return [{"subscriptionId": identifier, "projectRevision": revision} for identifier in ids]

        def row(stage, revision, subscriptions, reads=(), announced=(), **extra):
            return {"stage": stage, "revision": revision, "subscriptions": subscriptions,
                    "notices": list(announced), "reads": list(reads), **extra}

        self.trace = {"traceVersion": 1, "stages": [
            row("open", 1, initial, [view("B", 1, original), view("A", 1, original)]),
            row("edit", 2, initial, [view("A", 2, changed), view("B", 2, changed)], notices(("B", "A"), 2),
                attempt={"subscriptionId": "A", "proposalId": "edit", "outcome": "committed",
                         "proposal": checker.VELOCITY_PROPOSAL}),
            row("narrow", 2, narrowed, [view("C", 2, pitch)]),
            row("late", 2, narrowed, replayed={
                "notice": {"subscriptionId": "B", "projectRevision": 2},
                "reply": {"subscriptionId": "B", "projectRevision": 2, "view": changed},
            }),
            row("save", 2, narrowed),
            row("undo", 3, narrowed, [view("A", 3, original), view("C", 3, pitch)], notices(("A", "C"), 3)),
            row("denied", 3, narrowed, attempt={"subscriptionId": "C", "proposalId": "denied",
                                               "outcome": "not-authorized", "proposal": checker.VELOCITY_PROPOSAL}),
            row("redo", 4, narrowed, [view("A", 4, changed), view("C", 4, pitch)], notices(("A", "C"), 4)),
            row("reopen", 1, reopened, [view("D", 1, changed), view("E", 1, pitch)]),
        ]}

    def test_valid_transcript(self):
        checker.check_trace(self.trace, self.note)

    def test_rejects_scope_leak_late_read_and_extra_save_notice(self):
        for index, key, value, diagnostic in (
            (2, "reads", [view("C", 2, {"pitch": 77, "velocity": 90})], "outside the grant"),
            (3, "reads", [view("B", 2, {"notes": [self.note]})], "wrong reads"),
            (4, "notices", [{"subscriptionId": "C", "projectRevision": 2}], "notification"),
            (8, "subscriptions", {"editor": "D", "observer": "B"}, "reused an old ID"),
        ):
            with self.subTest(index=index, key=key):
                evidence = copy.deepcopy(self.trace)
                evidence["stages"][index][key] = value
                with self.assertRaisesRegex(ValueError, diagnostic):
                    checker.check_trace(evidence, self.note)

    def test_saved_project_preserves_audio_and_both_score_bindings(self):
        with TemporaryDirectory() as directory, ZipFile(checker.FIXTURE) as original:
            output = Path(directory) / "saved.ostfp"
            score = export_edit(output, original)
            checker.check_package(output.name, output.read_bytes(), score, original)
            audio = original.read("assets/phrase.wav")
            export_edit(output, original, {"assets/phrase.wav": audio[:-1] + bytes([audio[-1] ^ 1])})
            with self.assertRaisesRegex(ValueError, "changed member"):
                checker.check_package(output.name, output.read_bytes(), score, original)
            export_edit(output, original, {"production.json": original.read("production.json")})
            with self.assertRaisesRegex(ValueError, "export cannot be reopened as OSTFP"):
                checker.check_package(output.name, output.read_bytes(), score, original)

    def test_rejects_archive_and_expanded_size_over_the_fixture_limits(self):
        with TemporaryDirectory() as directory, ZipFile(checker.FIXTURE) as original:
            root = Path(directory)
            limit = checker.SYNC_EXPORT_LIMITS.max_archive_bytes
            (root / "saved.ostfp").write_bytes(b"0" * (limit + 1))
            with self.assertRaisesRegex(ValueError, "saved.ostfp: export exceeds the OSTFP archive limit"):
                checker.read_exports(root)
            valid = BytesIO()
            score = export_edit(valid, original)
            expanded = BytesIO()
            with ZipFile(valid) as expected, ZipFile(expanded, "w") as oversized:
                for name in expected.namelist():
                    oversized.writestr(name, expected.read(name))
                oversized.writestr("large.txt", b"0" * checker.SYNC_EXPORT_LIMITS.max_expanded_bytes, ZIP_DEFLATED)
            self.assertLess(len(expanded.getvalue()), limit)
            with self.assertRaisesRegex(ValueError, r"reopened.ostfp: .*SDK\.RESOURCE_LIMIT"):
                checker.check_package("reopened.ostfp", expanded.getvalue(), score, original)

    def test_rejects_exports_with_valid_members_but_invalid_ostfp_layout(self):
        valid = BytesIO()
        with ZipFile(checker.FIXTURE) as original:
            score = export_edit(valid, original)
            reordered = BytesIO()
            with ZipFile(valid) as expected, ZipFile(reordered, "w") as invalid:
                for name in reversed(expected.namelist()):
                    invalid.writestr(name, expected.read(name))
            with self.assertRaisesRegex(ValueError, "reopened.ostfp: export cannot be reopened as OSTFP"):
                checker.check_package("reopened.ostfp", reordered.getvalue(), score, original)

    def test_cli_writes_report_only_for_checked_outputs(self):
        with TemporaryDirectory() as directory, ZipFile(checker.FIXTURE) as original:
            root = Path(directory)
            edited = root / "expected.ostfp"
            export_edit(edited, original)
            trace_path = root / "trace.json"
            trace_path.write_text(json.dumps(self.trace), encoding="utf-8")
            adapter = root / "mock_adapter.py"
            adapter.write_text(
                "import json, shutil, sys\n"
                "from pathlib import Path\n"
                "source, trace, working, case, directory = map(Path, sys.argv[1:])\n"
                "assert working.is_file() and json.loads(case.read_text())['mode'] == 'project-sync'\n"
                "shutil.copyfile(trace, directory / 'project-sync.json')\n"
                "for name in ('saved.ostfp', 'reopened.ostfp'):\n"
                "    shutil.copyfile(source, directory / name)\n",
                encoding="utf-8",
            )
            command = [
                sys.executable, checker.__file__, "--vst3", str(adapter), str(adapter),
                "--host-adapter", sys.executable, "--adapter-script", str(adapter),
                "--adapter-arg", str(edited), "--adapter-arg", str(trace_path), "--host-build", "Mock adapter",
            ]
            evidence = root / "valid.json"
            exports = root / "exports"
            source_commit = "a" * 40
            result = subprocess.run([*command, "--evidence", evidence, "--artifacts", exports],
                                    capture_output=True, check=True, timeout=15)
            self.assertIn(b"9 Project Sync stages", result.stdout)
            report = json.loads(evidence.read_bytes())
            self.assertEqual(report["trace"], self.trace)
            self.assertEqual(report["outputs"]["reopened.ostfp"], checker.sha256(edited.read_bytes()))
            self.assertEqual({path.name for path in exports.iterdir()}, set(checker.EXPORTS))
            offline = [sys.executable, checker.__file__, "--verify-evidence", evidence, "--artifacts", exports]
            result = subprocess.run(offline, capture_output=True, check=True, timeout=15)
            self.assertIn(b"verified offline", result.stdout)
            subprocess.run([*offline, "--verify-adapter-executable", sys.executable, "--adapter-script", adapter,
                            "--verify-native", adapter, adapter], capture_output=True, check=True, timeout=15)
            self.assertEqual(report["adapterScriptSha256"], checker.sha256(adapter.read_bytes()))
            for args, digest in (
                (["--verify-adapter-executable", trace_path], b"adapterSha256"),
                (["--adapter-script", trace_path], b"adapterScriptSha256"),
                (["--verify-native", trace_path, adapter], b"loaderSha256"),
                (["--verify-native", adapter, trace_path], b"toolSha256"),
            ):
                with self.subTest(args=args):
                    result = subprocess.run([*offline, *args], capture_output=True, timeout=15)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(b"supplied file differs from recorded " + digest, result.stderr)
            bound_evidence = root / "commit-bound.json"
            subprocess.run([*command, "--evidence", bound_evidence, "--source-commit", source_commit],
                           capture_output=True, check=True, timeout=15)
            strict = [sys.executable, checker.__file__, "--verify-evidence", bound_evidence,
                      "--artifacts", exports, "--source-commit"]
            subprocess.run([*strict, source_commit], capture_output=True, check=True, timeout=15)
            for path, commit, diagnostic in (
                (bound_evidence, "b" * 40, b"Recorded source commit differs"),
                (bound_evidence, "latest", b"requires a 40-digit lowercase Git SHA"),
                (evidence, source_commit, b"Recorded source commit differs"),
            ):
                with self.subTest(path=path, commit=commit):
                    result = subprocess.run([sys.executable, checker.__file__, "--verify-evidence", path,
                                             "--artifacts", exports, "--source-commit", commit],
                                            capture_output=True, timeout=15)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(diagnostic, result.stderr)
            bound = json.loads(bound_evidence.read_bytes())
            bound["checkerSha256"] = "0" * 64
            bound_evidence.write_text(json.dumps(bound), encoding="utf-8")
            result = subprocess.run([*strict, source_commit], capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"Recorded checker differs", result.stderr)
            reopened = exports / "reopened.ostfp"
            reopened.write_bytes(reopened.read_bytes() + b"extra bytes")
            result = subprocess.run(offline, capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"SHA-256 differs", result.stderr)
            audio = original.read("assets/phrase.wav")
            export_edit(reopened, original, {"assets/phrase.wav": audio[:-1] + bytes([audio[-1] ^ 1])})
            altered_report = copy.deepcopy(report)
            altered_report["outputs"]["reopened.ostfp"] = checker.sha256(reopened.read_bytes())
            evidence.write_text(json.dumps(altered_report), encoding="utf-8")
            result = subprocess.run(offline, capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"changed member assets/phrase.wav", result.stderr)
            reopened.write_bytes(edited.read_bytes())
            report["trace"]["stages"][0]["revision"] = 2
            evidence.write_text(json.dumps(report), encoding="utf-8")
            result = subprocess.run(offline, capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"Embedded trace differs", result.stderr)
            self.trace["stages"][4]["notices"] = [{"subscriptionId": "C", "projectRevision": 2}]
            trace_path.write_text(json.dumps(self.trace), encoding="utf-8")
            failed_evidence = root / "invalid.json"
            result = subprocess.run([*command, "--evidence", failed_evidence], capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"save: unexpected notification", result.stderr)
            self.assertFalse(failed_evidence.exists())

    def test_live_run_refuses_script_changed_after_launch(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            script = root / "changing.py"
            script.write_text(
                "import sys\n"
                "from pathlib import Path\n"
                "for name in ('saved.ostfp', 'reopened.ostfp', 'project-sync.json'):\n"
                "    (Path(sys.argv[-1]) / name).touch()\n"
                "Path(__file__).write_text('# changed')\n",
                encoding="utf-8",
            )
            evidence = root / "report.json"
            result = subprocess.run([
                sys.executable, checker.__file__, "--vst3", sys.executable, sys.executable,
                "--host-adapter", sys.executable, "--adapter-script", script, "--host-build", "Mock adapter",
                "--evidence", evidence,
            ], capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"changed during Project Sync verification", result.stderr)
            self.assertFalse(evidence.exists())


if __name__ == "__main__":
    unittest.main()
