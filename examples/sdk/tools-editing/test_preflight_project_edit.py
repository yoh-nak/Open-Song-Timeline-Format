"""Check project identity, selection and capability decisions before requesting an edit."""

from hashlib import sha256
import json
import os
import platform
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from companion_edit_fixtures import (
    PACKAGE, PACKAGE_NOTE_SELECTION, write_expression_package, write_required_preset_package, write_routing_package,
)
from host import LIMIT, SqliteProject, run
from preflight_project_edit import check_project, sdk


HERE = Path(__file__).resolve().parent
NODE = os.environ.get("OSTF_TEST_NODE", "node")
HOST = HERE / "preflight-host.json"
TOOL = HERE / "preflight-tool.json"
SCORE = HERE.parent / "stacked-notes.ostf"
COMPANION = HERE.parent / "portable-gain-audio-region.ostfp"
FEATURES = {"edit-transaction"}
SELECTION = {"operation": "edit-note-velocity", "target": {"trackId": "lead", "clipId": "stacked"},
             "noteIds": ["first-a"]}
PACKAGE_SELECTION = PACKAGE_NOTE_SELECTION


class ProjectEditPreflightTests(unittest.TestCase):
    def test_reference_host_commits_reviewed_recovery_reopens_and_undoes(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            working, preset, routing = (root / name for name in ("working.ostfp", "preset.bin", "routing.ostfp"))
            preset.write_bytes(b"synthetic preset")
            write_routing_package(routing)
            write_required_preset_package(working, preset.read_bytes(), package=routing)
            original = working.read_bytes()
            digest = sha256(original).hexdigest()
            selection = root / "selection.json"

            def observe(label, mode, reviewed=None, proposal=None, *, javascript=False,
                        project=working, expected=original, source_digest=digest, **inputs):
                output = root / label
                output.mkdir()
                selection.write_text(json.dumps({
                    "operation": "edit-note-velocity", "mode": mode,
                    "target": {"trackId": "lite.melody", "clipId": "lite.clip.2"},
                    "noteIds": ["lite.note.2.1", "lite.note.2.2"], **inputs,
                }), encoding="utf-8")
                runtime = [NODE, str(HERE / "host.mjs")] if javascript else [
                    sys.executable, "-B", str(HERE / "host.py"), "--sqlite",
                ]
                command = [*runtime, project, selection, output, "--project-sha256", source_digest,
                           "--external-asset", f"required-preset={preset}", "--review-external-dependencies"]
                if reviewed is not None:
                    command.extend(["--reviewed-score-sha256", reviewed, "--reviewed-proposal",
                                    proposal or preview / "proposal.json"])
                observed = json.loads(subprocess.check_output(command, timeout=30))
                self.assertEqual(project.read_bytes(), expected)
                self.assertFalse(project.with_suffix(".ostfp.staged").exists())
                return output, observed

            preview, pending = observe("preview", "preview")
            self.assertEqual(pending["status"], "previewed")
            self.assertEqual(pending["undoDepth"], [0, 0, 0])
            self.assertFalse((preview / "host.sqlite").exists())
            reviewed = (preview / "preview.ostf").read_bytes()
            self.assertEqual(pending["reviewedScore"], {"sha256": sha256(reviewed).hexdigest(), "byteLength": len(reviewed)})

            changed = json.loads((preview / "proposal.json").read_bytes())
            changed[0]["after"] += 1
            changed_path = root / "changed.json"
            changed_path.write_text(json.dumps(changed), encoding="utf-8")
            rejected, stale = observe("stale", "preview-apply", pending["reviewedScore"]["sha256"], changed_path)
            self.assertEqual((stale["status"], stale["diagnostic"], stale["pointer"]),
                             ("stale-reviewed-score", "SDK.STALE_ARTIFACT", "/score"))
            self.assertEqual(stale["undoDepth"], [0, 0, 0])
            self.assertFalse((rejected / "host.sqlite").exists())
            self.assertFalse((rejected / "saved.ostfp").exists())

            raced, competing = observe("race", "preview-stale", pending["reviewedScore"]["sha256"],
                                       concurrent=str(working))
            self.assertEqual((competing["status"], competing["diagnostic"], competing["pointer"]),
                             ("stale", "SDK.STALE_ARTIFACT", "/project/revision"))
            self.assertNotEqual(competing["expectedProjectRevision"], competing["currentProjectRevision"])
            self.assertEqual(competing["undoDepth"], [0, 0, 0])
            self.assertFalse((raced / "saved.ostfp").exists())

            saved, applied = observe("apply", "preview-apply", pending["reviewedScore"]["sha256"])
            self.assertEqual(applied["status"], "committed-and-undone")
            self.assertEqual(applied["undoDepth"], [0, 1, 0])
            self.assertEqual((saved / "reopened.ostf").read_bytes(), reviewed)
            output = (saved / "saved.ostfp").read_bytes()
            assets = {"required-preset": preset.read_bytes()}
            limits = sdk.OstfpLimits(1_000_000, 64, 1_000_000)
            reopened = sdk.inspect_edition_ostfp(output, limits, external_assets=assets)
            self.assertEqual(reopened.score.original.copy_bytes(), reviewed)
            before = sdk.inspect_edition_ostfp(original, limits, external_assets=assets)
            self.assertEqual(reopened.read_member("assets/attachment.bin").copy_bytes(),
                             before.read_member("assets/attachment.bin").copy_bytes())
            self.assertEqual(SqliteProject(saved).read().bytes.copy_bytes(), original)

            js_preview, js_pending = observe("js-preview", "preview", javascript=True)
            self.assertEqual(js_pending, pending)
            self.assertEqual((js_preview / "preview.ostf").read_bytes(), reviewed)
            self.assertEqual((js_preview / "proposal.json").read_bytes(), (preview / "proposal.json").read_bytes())
            approved_sha = pending["reviewedScore"]["sha256"]
            for name, approved_proposal in (("js-apply", preview / "proposal.json"),
                                            ("js-apply-own", js_preview / "proposal.json")):
                js_saved, js_applied = observe(name, "preview-apply", approved_sha, approved_proposal, javascript=True)
                self.assertEqual(js_applied["status"], applied["status"])
                self.assertEqual(js_applied["undoDepth"], [0, 1, 0])
                self.assertEqual((js_saved / "reopened.ostf").read_bytes(), reviewed)
                self.assertEqual((js_saved / "saved.ostfp").read_bytes(), output)

            py_saved, py_applied = observe("python-apply-js", "preview-apply", approved_sha, js_preview / "proposal.json")
            self.assertEqual(py_applied["undoDepth"], [0, 1, 0])
            self.assertEqual((py_saved / "saved.ostfp").read_bytes(), output)

            # Each peer edits the exact archive saved by the other host in a fresh process.
            saved_digest = sha256(output).hexdigest()
            second_saves = []
            handoff_observations = {}
            for peer, javascript in ((saved, True), (js_saved, False)):
                name = "javascript" if javascript else "python"
                project = root / f"{name}-reopened.ostfp"
                project.write_bytes((peer / "saved.ostfp").read_bytes())
                _, old_pin = observe(f"{name}-old-pin", "preview", javascript=javascript,
                                     project=project, expected=output)
                self.assertEqual((old_pin["status"], old_pin["diagnostic"], old_pin["undoDepth"]),
                                 ("stale-before-proposal", "SDK.STALE_ARTIFACT", [0, 0, 0]))
                second_preview, opened_again = observe(f"{name}-reopen", "preview", javascript=javascript,
                                                       project=project, expected=output, source_digest=saved_digest)
                self.assertEqual(opened_again["status"], "previewed")
                first_edit = json.loads((preview / "proposal.json").read_bytes())[0]
                second_edit = json.loads((second_preview / "proposal.json").read_bytes())[0]
                self.assertEqual(second_edit["noteId"], first_edit["noteId"])
                self.assertEqual(second_edit["before"], first_edit["after"])
                second_committed, second = observe(
                    f"{name}-apply-reopened", "preview-apply", opened_again["reviewedScore"]["sha256"],
                    second_preview / "proposal.json", javascript=javascript, project=project,
                    expected=output, source_digest=saved_digest,
                )
                self.assertEqual((second["status"], second["undoDepth"]), ("committed-and-undone", [0, 1, 0]))
                edited_twice = (second_committed / "saved.ostfp").read_bytes()
                self.assertNotEqual(edited_twice, output)
                self.assertEqual((second_committed / "reopened.ostf").read_bytes(),
                                 (second_preview / "preview.ostf").read_bytes())
                inspected = sdk.inspect_edition_ostfp(edited_twice, limits, external_assets=assets)
                self.assertEqual(inspected.read_member("assets/attachment.bin").copy_bytes(),
                                 before.read_member("assets/attachment.bin").copy_bytes())
                with self.assertRaises(sdk.SdkError) as required_again:
                    sdk.inspect_edition_ostfp(edited_twice, limits)
                self.assertEqual(required_again.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
                restored = project.read_bytes() if javascript else SqliteProject(second_committed).read().bytes.copy_bytes()
                self.assertEqual(restored, output)
                second_saves.append(edited_twice)
                handoff_observations[name] = (edited_twice, restored, old_pin, second)
            self.assertEqual(second_saves[0], second_saves[1])

            js_rejected, js_stale = observe("js-stale", "preview-apply", approved_sha, changed_path, javascript=True)
            self.assertEqual(js_stale, stale)
            self.assertFalse((js_rejected / "saved.ostfp").exists())

            alternate = root / "alternate.ostfp"
            write_routing_package(alternate, title_suffix=" (competing edit)")
            competitor = alternate.read_bytes()
            for label, field, status, undo_depth in (
                ("js-race", "concurrent", "stale", [0, 0, 0]),
                ("js-undo-race", "concurrentUndo", "undo-stale", [0, 1, 1]),
            ):
                working.write_bytes(original)
                _, js_race = observe(label, "preview-apply", approved_sha, javascript=True,
                                     expected=competitor, **{field: str(alternate)})
                self.assertEqual((js_race["status"], js_race["diagnostic"], js_race["pointer"]),
                                 (status, "SDK.STALE_ARTIFACT", "/project/sha256"))
                self.assertEqual(js_race["undoDepth"], undo_depth)

            evidence = os.environ.get("OSTF_TEST_RECOVERY_EVIDENCE")
            if evidence:
                capture = Path(evidence)
                capture.mkdir()
                files = {"source.ostfp": original, "preset.bin": preset.read_bytes()}
                results = {}
                for name, first, peer in (("python", output, "javascript"),
                                          ("javascript", (js_saved / "saved.ostfp").read_bytes(), "python")):
                    edited, restored, old_pin, committed = handoff_observations[name]
                    files.update({f"{name}-first.ostfp": first, f"{name}-second.ostfp": edited,
                                  f"{name}-undo.ostfp": restored})
                    results[name] = {
                        "firstWriter": peer, "staleStatus": old_pin["status"], "staleCode": old_pin["diagnostic"],
                        "status": committed["status"], "undoDepth": committed["undoDepth"],
                    }
                for name, body in files.items():
                    (capture / name).write_bytes(body)
                (capture / "report.json").write_text(json.dumps({
                    "version": 1, "sourceCommit": os.environ["GITHUB_SHA"], "os": platform.system(),
                    "architecture": platform.machine(), "sdkVersion": sdk.SDK_VERSION,
                    "files": {name: sha256(body).hexdigest() for name, body in files.items()},
                    "paths": results,
                }, indent=2) + "\n", encoding="utf-8")

    def test_reviewed_velocity_recovery_reopens_exact_score_and_preserves_preset_reference(self):
        limits = sdk.OstfpLimits(1_000_000, 64, 1_000_000)
        with TemporaryDirectory() as directory:
            root = Path(directory)
            working = root / "working.ostfp"
            preset = root / "preset.bin"
            preset.write_bytes(b"synthetic preset")
            assets = {"required-preset": preset.read_bytes()}
            routing = root / "routing.ostfp"
            write_routing_package(routing)
            write_required_preset_package(working, assets["required-preset"], package=routing)
            original = working.read_bytes()
            opened = sdk.inspect_edition_ostfp(original, limits, external_assets=assets)
            identity = opened.original.identify()
            selection = dict(track_id="lite.melody", clip_id="lite.clip.1", selected_note_ids=["lite.note.1.1"])
            changes = [sdk.DraftVelocityChange("lite.note.1.1", 80, 77)]
            preview = sdk.write_draft_core_note_velocities(opened.score.original.copy_bytes(), limits.max_expanded_bytes,
                                                           **selection, changes=changes)
            reviewed = preview.output.identify()
            options = dict(candidate=True, external_assets=assets, reviewed_score=reviewed)

            def write(*, pin=identity, **overrides):
                arguments = {**options, **overrides}
                proposed = arguments.pop("changes", changes)
                return sdk.write_ostfp_note_velocities(original, pin, limits, **selection,
                                                       changes=proposed, **arguments)

            for override, code in (
                ({"reviewed_score": None}, "SDK.INVALID_ARGUMENT"),
                ({"candidate": False}, "SDK.INVALID_ARGUMENT"),
                ({"external_assets": {}}, "SDK.UNRESOLVED_RESOURCE"),
                ({"external_assets": {"required-preset": b"wrong"}}, "SDK.STALE_ARTIFACT"),
                ({"pin": sdk.ArtifactIdentity("0" * 64, identity.byte_length)}, "SDK.STALE_ARTIFACT"),
                ({"changes": [sdk.DraftVelocityChange("lite.note.1.1", 80, 78)]}, "SDK.STALE_ARTIFACT"),
            ):
                with self.subTest(code=code, override=override):
                    with self.assertRaises(sdk.SdkError) as refused:
                        write(**override)
                    self.assertEqual(refused.exception.diagnostic.code, code)

            edited = write().copy_bytes()
            reopened = sdk.inspect_edition_ostfp(edited, limits, external_assets=assets)
            self.assertEqual(reopened.score.original.identify(), reviewed)
            old_manifest = json.loads(opened.read_member("manifest.json").copy_bytes())
            new_manifest = json.loads(reopened.read_member("manifest.json").copy_bytes())
            old_manifest["score"]["sha256"] = reviewed.sha256
            new_production = reopened.read_member("production.json").copy_bytes()
            old_manifest["documents"][0]["sha256"] = sha256(new_production).hexdigest()
            self.assertEqual(old_manifest, new_manifest)
            self.assertEqual(reopened.member_paths, opened.member_paths)
            old_production = json.loads(opened.read_member("production.json").copy_bytes())
            old_production["score"]["sha256"] = reviewed.sha256
            self.assertEqual(json.loads(new_production), old_production)
            self.assertEqual(reopened.read_member("assets/attachment.bin").copy_bytes(),
                             opened.read_member("assets/attachment.bin").copy_bytes())
            with self.assertRaises(sdk.SdkError) as unresolved:
                sdk.inspect_edition_ostfp(edited, limits)
            self.assertEqual(unresolved.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
            self.assertEqual(working.read_bytes(), original)
            javascript = root / "javascript.ostfp"
            subprocess.run([NODE, str(HERE / "check-reviewed-velocity-recovery.mjs"), working, preset, javascript],
                           timeout=30, check=True)
            self.assertEqual(javascript.read_bytes(), edited)

    def test_hosts_refuse_changed_project_before_exporting_preview(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            working, selection, adapter = (root / name for name in ("selected.ostf", "selection.json", "peer.py"))
            adapter.write_text(
                "import subprocess, sys\n"
                "from pathlib import Path\n"
                "node, tool, project, action, operation = sys.argv[1:]\n"
                "reply = subprocess.check_output([node, tool, operation], input=sys.stdin.buffer.read())\n"
                "if operation != 'describe':\n"
                "    if action == 'remove':\n"
                "        Path(project).unlink()\n"
                "    else:\n"
                f"        Path(project).write_bytes(bytes({LIMIT + 1}))\n"
                "sys.stdout.buffer.write(reply)\n",
                encoding="utf8",
            )
            hosts = ([sys.executable, "-B", str(HERE / "host.py")], [NODE, str(HERE / "host.mjs")])
            original = PACKAGE.with_suffix(".ostf").read_bytes()
            for action in ("remove", "replace"):
                selection.write_text(json.dumps({
                    **PACKAGE_SELECTION, "mode": "preview",
                    "target": {"trackId": "lite.melody", "clipId": "lite.clip.2"},
                    "noteIds": ["lite.note.2.1", "lite.note.2.2"],
                    "stdioToolCommand": [sys.executable, str(adapter), NODE, str(HERE / "tool.mjs"),
                                         str(working), action],
                }), encoding="utf8")
                reports = []
                for index, host in enumerate(hosts):
                    output = root / f"{action}-{index}"
                    output.mkdir()
                    working.write_bytes(original)
                    with self.subTest(action=action, host=index):
                        reports.append(json.loads(subprocess.check_output(
                            [*host, str(working), str(selection), str(output)], timeout=30,
                        )))
                        self.assertTrue((output / "proposal.json").is_file())
                        self.assertFalse(any(output.glob("preview*")))
                        self.assertFalse((output / "saved.ostf").exists())
                        if action == "remove":
                            self.assertFalse(working.exists())
                        else:
                            self.assertEqual(working.read_bytes(), bytes(LIMIT + 1))
                self.assertEqual(reports, [{
                    "status": "stale-before-preview", "diagnostic": "SDK.STALE_ARTIFACT",
                    "pointer": "/project/sha256", "undoDepth": [0, 0, 0],
                }] * 2)

    def test_hosts_bound_the_project_before_recovery_or_checkpoint_export(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            working, selection, output = (root / name for name in ("selected.ostfp", "selection.json", "output"))
            output.mkdir()
            database = SqliteProject(output)
            previous = PACKAGE.read_bytes()
            revision = database.prepare(previous)
            selection.write_text(json.dumps({
                **PACKAGE_SELECTION, "mode": "preview", "transport": "stdio",
                "stdioTool": str(root / "absent.mjs"), "stdioToolCommand": [str(root / "absent")],
            }), encoding="utf8")
            args = [str(working), str(selection), str(output), "--project-sha256", sha256(previous).hexdigest()]
            commands = ([sys.executable, "-B", str(HERE / "host.py"), "--sqlite"],
                        [NODE, str(HERE / "host.mjs")])
            members = sorted(output.iterdir())
            for code, source in (("SDK.UNRESOLVED_RESOURCE", None), ("SDK.RESOURCE_LIMIT", bytes(LIMIT + 1))):
                with self.subTest(code=code):
                    if source is not None:
                        working.write_bytes(source)
                    reports = [json.loads(subprocess.check_output([*command, *args], timeout=30))
                               for command in commands]
                    self.assertEqual(reports[0], reports[1])
                    self.assertEqual(reports[0]["status"], "project-read-refused")
                    self.assertEqual(reports[0]["diagnostic"], code)
                    self.assertEqual(reports[0]["pointer"], "/project")
                    self.assertEqual(reports[0]["undoDepth"], [0, 0, 0])
                    self.assertEqual(sorted(output.iterdir()), members)
                    snapshot = database.read()
                    self.assertEqual(snapshot.revision, revision)
                    self.assertEqual(snapshot.bytes.copy_bytes(), previous)
                    if source is None:
                        self.assertFalse(working.exists())
                    else:
                        self.assertEqual(working.read_bytes(), source)

    def test_live_hosts_recheck_an_explicit_asset_before_contacting_tool(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            working = root / "working.ostfp"
            preset = root / "preset.bin"
            preset.write_bytes(b"synthetic preset")
            wrong = root / "wrong.bin"
            wrong.write_bytes(b"wrong preset")
            write_required_preset_package(working, preset.read_bytes())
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
                        [NODE, str(HERE / "host.mjs")])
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
