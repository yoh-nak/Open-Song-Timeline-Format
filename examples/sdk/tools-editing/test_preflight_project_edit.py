"""Check project identity, selection and capability decisions before requesting an edit."""

from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from companion_edit_fixtures import PACKAGE, write_expression_package, write_routing_package
from host import run
from preflight_project_edit import check_project, sdk


HERE = Path(__file__).resolve().parent
HOST = HERE / "preflight-host.json"
TOOL = HERE / "preflight-tool.json"
SCORE = HERE.parent / "stacked-notes.ostf"
COMPANION = HERE.parent / "portable-gain-audio-region.ostfp"
FEATURES = {"edit-transaction"}
SELECTION = {"operation": "edit-note-velocity", "target": {"trackId": "lead", "clipId": "stacked"},
             "noteIds": ["first-a"]}
PACKAGE_SELECTION = {"operation": "edit-note-velocity", "target": {"trackId": "lite.melody", "clipId": "lite.clip.1"},
                     "noteIds": ["lite.note.1.1"]}


class ProjectEditPreflightTests(unittest.TestCase):
    def test_live_hosts_recheck_an_explicit_asset_before_contacting_tool(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            working = root / "working.ostfp"
            preset = root / "preset.bin"
            preset.write_bytes(b"synthetic preset")
            wrong = root / "wrong.bin"
            wrong.write_bytes(b"wrong preset")
            with ZipFile(PACKAGE) as source, ZipFile(working, "w") as archive:
                for member in source.infolist():
                    data = source.read(member)
                    if member.filename == "manifest.json":
                        manifest = json.loads(data)
                        manifest["externalAssets"] = [{
                            "id": "required-preset", "purpose": "pluginPreset",
                            "uri": "https://example.invalid/preset",
                            "sha256": sha256(preset.read_bytes()).hexdigest(),
                            "authorizationRequired": True, "onMissing": "fail",
                        }]
                        data = json.dumps(manifest).encode("utf8")
                    archive.writestr(member, data)
            original = working.read_bytes()
            digest = sha256(original).hexdigest()
            selection = root / "selection.json"
            selection.write_text(json.dumps({
                **PACKAGE_SELECTION, "mode": "preview-apply", "transport": "stdio",
                "stdioTool": str(root / "absent.mjs"), "stdioToolCommand": [str(root / "absent")],
            }), encoding="utf8")
            output = root / "output"
            output.mkdir()
            commands = ([sys.executable, "-B", str(HERE / "host.py"), "--sqlite"],
                        ["node", str(HERE / "host.mjs")])
            for label, expected, file, status, code, pointer in (
                ("missing", digest, None, "asset-recovery-required", "SDK.UNRESOLVED_RESOURCE", "/externalAssets/0"),
                ("wrong", digest, wrong, "asset-recovery-required", "SDK.STALE_ARTIFACT", "/externalAssets/0/sha256"),
                ("verified", digest, preset, "dependency-review-required", "TOOLS.PROJECT_DEPENDENCIES_REQUIRE_CHECK", None),
                ("stale", "0" * 64, root / "absent.bin", "stale-before-proposal", "SDK.STALE_ARTIFACT", "/project/sha256"),
                ("unreadable", digest, root / "absent.bin", "asset-recovery-required", "SDK.UNRESOLVED_RESOURCE", "/suppliedAssets/0"),
            ):
                with self.subTest(case=label):
                    arguments = [str(working), str(selection), str(output), "--project-sha256", expected]
                    if file is not None:
                        arguments.extend(["--external-asset", f"required-preset={file}"])
                    observations = [json.loads(subprocess.check_output([*command, *arguments], timeout=30))
                                    for command in commands]
                    report = observations[0]
                    self.assertEqual(report, observations[1])
                    self.assertEqual(report["status"], status)
                    self.assertEqual(report["undoDepth"], [0, 0, 0])
                    if label in {"missing", "wrong"}:
                        self.assertEqual(report["opening"]["operations"]["read"]["status"], "blocked")
                        self.assertTrue(any((row["code"], row["targetId"], row["pointer"])
                                            == (code, "required-preset", pointer)
                                            for row in report["opening"]["findings"]))
                    else:
                        self.assertEqual(report["diagnostic"], code)
                        self.assertEqual(report.get("pointer"), pointer)
                    if label == "verified":
                        self.assertEqual(report["opening"]["operations"]["read"]["status"], "ready")
                        self.assertTrue(report["packageDependencies"]["packageReviewRequired"])
                    self.assertEqual(working.read_bytes(), original)
                    self.assertEqual(list(output.iterdir()), [])

    def assess(self, project, selection, *, expected=None, features=FEATURES, runtime=None):
        with TemporaryDirectory() as directory:
            captured = Path(directory) / "selection.json"
            captured.write_text(json.dumps(selection), encoding="utf8")
            source = project.read_bytes()
            report = check_project(project, captured, expected or sha256(source).hexdigest(), HOST, TOOL,
                                   features, runtime)
            self.assertEqual(project.read_bytes(), source)
            return report

    def test_core_binds_selection_and_exact_request_but_requires_live_negotiation(self):
        report = self.assess(SCORE, SELECTION)
        self.assertEqual(report["proposal"], "requires-live-negotiation")
        self.assertEqual(report["scoreVersion"], "6.0.0")
        self.assertEqual(report["proposalRevision"], 1)
        self.assertEqual(report["input"]["selectedNoteIds"], ["first-a"])
        self.assertEqual(report["requestIdentity"]["sha256"], self.assess(SCORE, SELECTION, runtime=TOOL)["requestIdentity"]["sha256"])

    def test_score_only_package_reports_its_own_version(self):
        report = self.assess(PACKAGE, PACKAGE_SELECTION, runtime=TOOL)
        self.assertEqual(report["proposal"], "eligible-for-request")
        self.assertEqual(report["packageVersion"], "2.0.0")
        self.assertEqual(report["scoreVersion"], "6.0.0")

    def test_stale_revision_and_invalid_scope_are_refused(self):
        stale = self.assess(SCORE, SELECTION, expected="0" * 64)
        self.assertEqual(stale["findings"][0]["code"], "SDK.STALE_ARTIFACT")
        self.assertNotIn("input", stale)
        for ids in ([], ["first-a", "first-a"], ["unknown"]):
            with self.subTest(ids=ids):
                invalid = self.assess(SCORE, {**SELECTION, "noteIds": ids})
                self.assertEqual(invalid["findings"][0]["code"], "TOOLS.INVALID_SELECTION")

    def test_host_refuses_changed_source_before_exchange(self):
        with TemporaryDirectory() as directory:
            output = Path(directory)
            working = output / "working.ostfp"
            write_routing_package(working, instrumental=True, title_suffix=" (competitor)")
            captured = PACKAGE.read_bytes()
            current = working.read_bytes()

            def unexpected_exchange(*args):
                self.fail("The host must refuse before requesting an edit.")

            observation = {}
            status = run(working, {**PACKAGE_SELECTION, "mode": "preview-apply"}, output,
                         observation, exchange=unexpected_exchange, expected_source=captured)
            self.assertEqual(status, "stale-before-proposal")
            self.assertEqual(observation["diagnostic"], "SDK.STALE_ARTIFACT")
            self.assertEqual(observation["undoDepth"], [0, 0, 0])
            self.assertEqual(working.read_bytes(), current)
            self.assertEqual(list(output.iterdir()), [working])

    def test_companions_and_missing_feature_do_not_reach_proposal(self):
        companion = self.assess(COMPANION, SELECTION)
        self.assertEqual(companion["findings"][0]["code"], "TOOLS.PROJECT_DEPENDENCIES_REQUIRE_CHECK")
        missing = self.assess(SCORE, SELECTION, features=set(), runtime=TOOL)
        self.assertEqual(missing["findings"][0]["code"], "TOOLS.PRELAUNCH_UNAVAILABLE")

    def test_production_routing_passes_and_expression_requires_review(self):
        with TemporaryDirectory() as directory:
            clean = Path(directory) / "routing.ostfp"
            write_routing_package(clean)
            routed = self.assess(clean, PACKAGE_SELECTION, runtime=TOOL)
            self.assertEqual(routed["proposal"], "eligible-for-request")
            self.assertEqual(routed["packageDependencies"], {"packageReviewRequired": False, "reviews": []})
            expression = Path(directory) / "expression.ostfp"
            write_expression_package(expression)
            active = self.assess(expression, PACKAGE_SELECTION, runtime=TOOL)
            self.assertEqual(active["proposal"], "blocked")
            self.assertEqual(active["packageDependencies"]["reviews"], [
                {"memberPath": "expression.json", "role": "expression", "reasons": ["expression-state"]},
            ])
            original = expression.read_bytes()
            observation = {}

            def unexpected_exchange(*args):
                self.fail("The host must refuse before contacting the Tool.")

            status = run(expression, {**PACKAGE_SELECTION, "mode": "preview-apply"}, Path(directory),
                         observation, exchange=unexpected_exchange)
            self.assertEqual(status, "dependency-review-required")
            self.assertEqual(observation["undoDepth"], [0, 0, 0])
            self.assertEqual(observation["packageDependencies"], active["packageDependencies"])
            self.assertEqual(expression.read_bytes(), original)
            self.assertFalse((Path(directory) / "request.json").exists())

    def test_a_live_revision_change_withdraws_the_offer(self):
        with TemporaryDirectory() as directory:
            live = Path(directory) / "runtime.json"
            descriptor = json.loads(TOOL.read_bytes())
            live.write_text(json.dumps({**descriptor, "revisions": [2]}), encoding="utf8")
            report = self.assess(SCORE, SELECTION, runtime=live)
        self.assertEqual(report["proposal"], "blocked")
        self.assertEqual(report["capabilities"]["runtime"]["status"], "revision-unavailable")
        self.assertEqual(report["findings"][0]["code"], "TOOLS.RUNTIME_UNAVAILABLE")

    def test_scale_and_split_preflight_distinguishes_package_and_score_scope(self):
        limits = sdk.OstfpLimits(1_000_000, 64, 1_000_000)
        with TemporaryDirectory() as directory:
            root = Path(directory)
            instrumental = root / "instrumental.ostfp"
            vocal = root / "vocal.ostfp"
            write_routing_package(instrumental, instrumental=True)
            write_routing_package(vocal)
            body = instrumental.read_bytes()
            self.assertEqual(sdk.inspect_ostfp_tools_edit_scope(body, limits, candidate=True),
                             sdk.inspect_ostfp_velocity_edit_scope(body, limits, candidate=True))
            descriptions = root / "description.json"
            descriptions.write_text(json.dumps({"revisions": [1], "operations": [
                {"operation": "split-notes", "target": "note-selection", "requiredHostFeatures": []},
                {"operation": "edit-scale", "target": "harmony-range", "requiredHostFeatures": []},
            ]}), encoding="utf8")
            cases = {"split-notes": {**PACKAGE_SELECTION, "operation": "split-notes"},
                     "edit-scale": {"operation": "edit-scale", "startTick": 480, "endTick": 960}}
            selection = root / "selection.json"
            for operation, values in cases.items():
                selection.write_text(json.dumps(values), encoding="utf8")
                for project in (instrumental, vocal):
                    with self.subTest(operation=operation, project=project.name):
                        source = project.read_bytes()
                        report = check_project(project, selection, sha256(source).hexdigest(), descriptions,
                                               descriptions, FEATURES, descriptions)
                        self.assertEqual(report["packageDependencies"], {"packageReviewRequired": False, "reviews": []})
                        if operation == "split-notes" and project == vocal:
                            self.assertEqual(report["proposal"], "blocked")
                            self.assertEqual(report["findings"][0]["pointer"], "/project/score")
                            self.assertNotIn("requestIdentity", report)
                        else:
                            self.assertEqual(report["proposal"], "eligible-for-request")
                        self.assertEqual(project.read_bytes(), source)


if __name__ == "__main__":
    unittest.main()
