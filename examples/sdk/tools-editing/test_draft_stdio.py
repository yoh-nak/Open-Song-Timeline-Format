"""Test the draft framing and static-to-live startup checks with an independent Tool."""

import asyncio
from io import BytesIO
import json
import os
from pathlib import Path
import platform
from shutil import copytree
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from check import HOSTS, check_project_outputs, fixture_selection, load_fixture_inputs
from check_discovered_tool_approval import identify_selected_tool
from draft_stdio import FRAME_LIMIT, close_tool, encode_frame, initialize_tool, json_bytes, propose_edit, read_frame
from host import SqliteProject, open_score, run, tool
from publish_staged_tool import begin_stage, publish_stage, restore_retired_version, retire_version, review_stage
from resolve_approved_tool_startup import APPROVAL_BOUNDS, ToolStartupError, resolve_approved_entry_point
from scan_discovery_layout import STDIO_TRANSPORT, scan_roots
from select_discovered_tool import select_tool
from test_scan_discovery_layout import VELOCITY, entry
from test_saved_reference_persistence import fixture_reference
from test_select_discovered_tool import FEATURES, HOST, install, reference


FIXTURE = Path(__file__).with_name("tool-framed-initialize.py")
TARGET_PLATFORM = {"win32": "windows", "darwin": "macos", "linux": "linux"}[sys.platform]
TARGET_ARCH = {"amd64": "x86_64", "aarch64": "arm64"}.get(platform.machine().lower(), platform.machine().lower())
TARGET = TARGET_PLATFORM, TARGET_ARCH, STDIO_TRANSPORT


class DraftStdioTests(unittest.IsolatedAsyncioTestCase):
    async def test_stale_sqlite_export_refuses_discovered_tool_before_launch(self):
        _, _, original = load_fixture_inputs()
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            installed = root / "installed"
            manifest = install(installed, "1.2.0", target=entry("bin/tool.py", platform=TARGET_PLATFORM, arch=TARGET_ARCH))
            (manifest.parent / "bin/tool.py").write_bytes(FIXTURE.read_bytes())
            saved = reference()
            candidate = self.select_fixture([installed], saved)["candidate"]
            marker = root / "tool-started"
            database = SqliteProject(root)
            revision = database.prepare(original)
            project = root / "working.ostfp"
            project.write_bytes(original)
            with ZipFile(project, "a") as archive:
                archive.comment = b"a stale copy with identical Score"
            stale = project.read_bytes()
            output = root / "output"
            output.mkdir()
            selection = fixture_selection("edit-note-velocity", "preview-apply", False)
            selection.update(reopenSqlite=str(database.database), toolDiscovery={"roots": [str(installed)], "target": TARGET},
                             framedTool={"reference": saved, "approval": identify_selected_tool(candidate, **APPROVAL_BOUNDS),
                                         "interpreter": sys.executable, "fixtureArgs": ["propose", str(marker)]})
            case = root / "selection.json"
            case.write_bytes(json_bytes(selection))
            command = [sys.executable, str(FIXTURE.with_name("host-framed-adapter.py")), "--sqlite", project, case, output]
            result = await asyncio.to_thread(subprocess.check_output, command, timeout=20)
            report = json.loads(result)
            self.assertEqual((report["status"], report["diagnostic"], report["pointer"]),
                             ("stale-before-proposal", "SDK.STALE_ARTIFACT", "/project/sha256"))
            self.assertFalse(marker.exists())
            self.assertFalse(any(output.iterdir()))
            self.assertEqual(project.read_bytes(), stale)
            self.assertEqual((database.read().revision, database.read().bytes.copy_bytes()), (revision, original))

            project.write_bytes(original)
            result = await asyncio.to_thread(subprocess.check_output, command, timeout=20)
            report = json.loads(result)
            self.assertEqual((report["status"], report["undoDepth"]), ("committed-and-undone", [0, 1, 0]))
            self.assertTrue(marker.is_file())
            saved = (output / "saved.ostfp").read_bytes()
            self.assertNotEqual(saved, original)
            self.assertEqual(open_score(project, saved), (output / "reopened.ostf").read_bytes())
            self.assertEqual(project.read_bytes(), original)
            self.assertNotEqual(database.read().revision, revision)
            self.assertEqual(database.read().bytes.copy_bytes(), original)

    async def test_reopened_sqlite_edit_requires_fresh_revision_even_for_identical_bytes(self):
        _, _, original = load_fixture_inputs()
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            database = SqliteProject(root)
            old_revision = database.prepare(original)
            updated = database.write("project", old_revision, original)
            project = root / "working.ostfp"
            project.write_bytes(original)
            selection = fixture_selection("edit-note-velocity", "preview-apply", False)
            selection["stdioToolCommand"] = [sys.executable, str(FIXTURE.with_name("tool.py"))]
            result = {}

            def exchange(mode, selection, output, request=None):
                reply = tool(mode, selection, output, request)
                if request is not None:
                    database.write("project", updated.revision, original)
                return reply

            def unexpected_exchange(*args):
                self.fail("The obsolete revision reached proposal negotiation.")

            self.assertEqual(run(project, selection, root, result, database, reopen=True,
                                 expected_revision=old_revision, exchange=unexpected_exchange),
                             "stale-before-proposal")
            self.assertEqual(result["pointer"], "/project/revision")
            self.assertEqual(run(project, selection, root, result, database, reopen=True,
                                 expected_revision=updated.revision, exchange=exchange),
                             "stale-before-preview")
            self.assertEqual((result["diagnostic"], result["pointer"], result["undoDepth"]),
                             ("SDK.STALE_ARTIFACT", "/project/revision", [0, 0, 0]))
            self.assertFalse((root / "preview.ostfp").exists())
            self.assertFalse((root / "saved.ostfp").exists())
            self.assertEqual(project.read_bytes(), original)

    def test_reference_hosts_refuse_missing_installed_sdk(self):
        with TemporaryDirectory() as directory:
            missing = str(Path(directory) / "missing-sdk")
            for host, variable in (("js", "OSTF_TEST_INSTALLED_NPM"), ("py", "OSTF_TEST_INSTALLED_PYTHON")):
                with self.subTest(host=host):
                    result = subprocess.run(HOSTS[host], env={**os.environ, variable: missing},
                                            capture_output=True, timeout=15)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(b"missing-sdk", result.stderr)

    async def test_fragmented_child_initialization(self):
        result = await self.initialize_fixture("ok")
        self.assertEqual(result["capabilities"]["revisions"], (1,))
        self.assertEqual(result["settingsSchemas"], ["velocity-style/1"])

    async def test_child_identity_capabilities_and_settings_must_match(self):
        for mode, message in (
            ("wrong-id", "response ID"), ("wrong-tool", "runtime tool identity"),
            ("wrong-package", "runtime tool identity"), ("wrong-transport", "transport version mismatch"),
            ("expanded-capabilities", "runtime capabilities exceed"),
            ("withdrawn-operation", "do not satisfy the saved reference"),
            ("unknown-settings-schema", "runtime settings schemas exceed"),
            ("missing-settings-schema", "do not satisfy the saved reference"),
            ("rejected", "initialization rejected"),
        ):
            with self.subTest(mode=mode):
                await self.initialize_fixture(mode, message=message)

    async def test_initialization_timeout(self):
        await self.initialize_fixture("stall", timeout=0.1)

    async def test_hosts_block_reused_candidate_when_host_cannot_commit(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            install(root, "1.2.0", target=entry("bin/tool.py", platform=TARGET_PLATFORM, arch=TARGET_ARCH))
            saved = reference()
            candidate = self.select_fixture([root], saved)["candidate"]
            writer = BytesIO()
            with self.assertRaisesRegex(ValueError, "candidate does not match the reference before initialization"):
                await initialize_tool(asyncio.StreamReader(), writer, candidate, saved, HOST, set())
            self.assertEqual(writer.getvalue(), b"")

            core, _, package = load_fixture_inputs()
            marker = root / "started"
            executable = Path(candidate["descriptor"]).parent / candidate["entryPoint"]
            executable.write_text("from pathlib import Path\nimport sys\nPath(sys.argv[1]).touch()\n", encoding="utf-8")
            approval = identify_selected_tool(candidate, **APPROVAL_BOUNDS)
            for extension, source in ((".ostf", json_bytes(core)), (".ostfp", package)):
                with self.subTest(extension=extension):
                    project = root / ("working" + extension)
                    project.write_bytes(source)
                    output = root / ("output" + extension)
                    output.mkdir()
                    case = root / "case.json"
                    framed = {"candidate": candidate, "reference": saved, "approval": approval,
                              "interpreter": sys.executable, "fixtureArgs": [str(marker)]}
                    selection = fixture_selection("edit-note-velocity", "unavailable", False)
                    case.write_bytes(json_bytes(selection | {"framedTool": framed}))
                    stdout = await asyncio.to_thread(
                        subprocess.check_output, [*HOSTS["js"], str(project), str(case), str(output)], timeout=25,
                    )
                    self.assertEqual(json.loads(stdout), {
                        "status": "connection-failed", "diagnostic": "host-feature-unavailable",
                        "reason": "host cannot commit edits", "undoDepth": [0, 0, 0],
                    })
                    self.assertFalse(marker.exists())
                    self.assertEqual(project.read_bytes(), source)
                    self.assertEqual(list(output.iterdir()), [])

    async def test_startup_rechecks_saved_version_and_approved_bytes(self):
        core, _, _ = load_fixture_inputs()
        with TemporaryDirectory() as folder:
            root = Path(folder)
            saved = reference()
            manifest = install(root, "1.2.0", target=entry("bin/tool.py", platform=TARGET_PLATFORM, arch=TARGET_ARCH))
            candidate = self.select_fixture([root], saved)["candidate"]
            entry_point = manifest.parent / candidate["entryPoint"]
            entry_point.write_text("from pathlib import Path\nimport sys\nPath(sys.argv[1]).touch()\n", encoding="utf-8")
            approval = identify_selected_tool(candidate, **APPROVAL_BOUNDS)
            marker = root / "started"
            output = root / "output"
            output.mkdir()
            project = root / "working.ostf"
            original = json_bytes(core)
            project.write_bytes(original)
            case = root / "case.json"

            async def check_blocked(saved_reference, diagnostic, reason):
                with self.assertRaisesRegex(ToolStartupError, reason) as startup_error:
                    resolve_approved_entry_point(candidate, saved_reference, HOST, FEATURES, approval)
                self.assertEqual(startup_error.exception.diagnostic, diagnostic)
                framed = {"candidate": candidate, "reference": saved_reference, "approval": approval,
                          "interpreter": sys.executable, "fixtureArgs": [str(marker)]}
                selection = fixture_selection("edit-note-velocity", "preview-apply", False)
                case.write_bytes(json_bytes(selection | {"framedTool": framed}))
                stdout = await asyncio.to_thread(
                    subprocess.check_output, [*HOSTS["js"], str(project), str(case), str(output)], timeout=25,
                )
                self.assertEqual(json.loads(stdout), {
                    "status": "connection-failed", "diagnostic": diagnostic, "reason": reason, "undoDepth": [0, 0, 0],
                })
                self.assertFalse(marker.exists())
                self.assertEqual(list(output.iterdir()), [])
                self.assertEqual(project.read_bytes(), original)

            await check_blocked(reference({"exact": "1.3.0"}), "reference-incompatible",
                                "selected package no longer satisfies the saved reference")
            descriptor = manifest.read_bytes()
            manifest.write_bytes(descriptor + b"\n")
            await check_blocked(saved, "rescan-required", "selected descriptor changed after scanning")
            manifest.write_bytes(descriptor)
            entry_point.write_bytes(entry_point.read_bytes() + b"\n")
            await check_blocked(saved, "approval-required", "selected package requires local approval")
            entry_point.unlink()
            await check_blocked(saved, "package-unavailable", "selected package could not be verified")

    async def test_preview_cancel_and_apply_undo_on_the_framed_connection(self):
        for extension in (".ostf", ".ostfp"):
            for mode in ("preview", "preview-apply"):
                with self.subTest(extension=extension, mode=mode):
                    await self.initialize_fixture("ack-propose", edit=(extension, mode))

    async def test_decline_and_wrong_proposal_id_leave_project_intact(self):
        for extension in (".ostf", ".ostfp"):
            for mode in ("decline", "wrong-proposal-id"):
                with self.subTest(extension=extension, mode=mode):
                    await self.initialize_fixture(mode, edit=(extension, "preview-apply"))

    async def test_legacy_eof_still_allows_an_edit(self):
        await self.initialize_fixture("propose", edit=(".ostf", "preview-apply"))

    async def test_tool_exit_before_transaction_leaves_checkpoint_and_undo_intact(self):
        core, _, package = load_fixture_inputs()
        python_host = [sys.executable, str(FIXTURE.with_name("host-framed-adapter.py"))]
        for mode in ("exit-proposal", "truncate-proposal", "exit-after-proposal",
                     "wrong-shutdown-id", "rejected-shutdown", "stall-shutdown"):
            for label, command, extension, original in (
                ("JavaScript", HOSTS["js"], ".ostf", json_bytes(core)),
                ("Python SQLite", [*python_host, "--sqlite"], ".ostfp", package),
            ):
                with self.subTest(mode=mode, host=label), TemporaryDirectory() as folder:
                    root = Path(folder)
                    manifest = install(root, "1.2.0",
                                       target=entry("bin/tool.py", platform=TARGET_PLATFORM, arch=TARGET_ARCH))
                    (manifest.parent / "bin" / "tool.py").write_bytes(FIXTURE.read_bytes())
                    saved = reference()
                    candidate = self.select_fixture([root], saved)["candidate"]
                    approval = identify_selected_tool(candidate, **APPROVAL_BOUNDS)
                    selection = fixture_selection("edit-note-velocity", "preview-apply", False)
                    selection["framedTool"] = {"candidate": candidate, "reference": saved, "approval": approval,
                                               "interpreter": sys.executable, "fixtureArgs": [mode]}
                    database = None
                    if label == "Python SQLite":
                        database = SqliteProject(root)
                        revision = database.prepare(original)
                        selection["reopenSqlite"] = str(database.database)
                    project = root / ("working" + extension)
                    project.write_bytes(original)
                    output = root / "transaction"
                    output.mkdir()
                    case = root / "case.json"
                    case.write_bytes(json_bytes(selection))
                    result = await asyncio.to_thread(subprocess.run, [*command, project, case, output],
                                                     capture_output=True, timeout=25, check=True)
                    observed = json.loads(result.stdout)
                    self.assertEqual(observed["status"], "connection-failed")
                    expected_reason = "incomplete frame"
                    if mode == "exit-after-proposal":
                        expected_reason = ("Tool did not exit cleanly" if label == "JavaScript"
                                           else "Tool process returned an error")
                    elif mode == "wrong-shutdown-id":
                        expected_reason = "unexpected response ID"
                    elif mode == "rejected-shutdown":
                        expected_reason = "shutdown rejected"
                    elif mode == "stall-shutdown":
                        expected_reason = "framed connection timed out"
                    self.assertEqual(observed["reason"], expected_reason)
                    self.assertEqual(observed["undoDepth"], [0, 0, 0])
                    self.assertEqual(project.read_bytes(), original)
                    self.assertEqual({path.name for path in output.iterdir()}, {"request.json"})
                    if database is not None:
                        checkpoint = database.read()
                        self.assertEqual(checkpoint.revision, revision)
                        self.assertEqual(checkpoint.bytes.copy_bytes(), original)

    async def test_saved_reference_restores_editing_after_reinstallation(self):
        for extension in (".ostf", ".ostfp"):
            with self.subTest(extension=extension):
                await self.initialize_fixture("propose", edit=(extension, "preview-apply"), reinstall=True)

    async def test_exact_reference_edits_after_retirement_and_restore(self):
        for extension in (".ostf", ".ostfp"):
            with self.subTest(extension=extension):
                await self.initialize_fixture("propose", edit=(extension, "preview-apply"), restore=True)

    async def test_common_request_keeps_its_original_bytes_in_the_frame(self):
        class Writer(BytesIO):
            async def drain(self):
                pass

        request = b'{ "revision": 1, "operation": "edit-note-velocity",\n "target": "note-selection", "input": [] }'
        writer = Writer()
        reader = asyncio.StreamReader()
        reader.feed_data(encode_frame({"id": "r2", "status": "declined"}))
        self.assertEqual(await propose_edit(reader, writer, request), b"")
        raw = writer.getvalue()
        self.assertEqual(int.from_bytes(raw[:4], "big"), len(raw) - 4)
        self.assertEqual(raw[4:], b'{"id":"r2","method":"propose","params":{"request":' + request + b"}}")

    async def check_transaction(self, child, live, saved, root, mode, edit):
        extension, apply_mode = edit
        unpackaged, _, package = load_fixture_inputs()
        project = root / ("working" + extension)
        source = json_bytes(unpackaged) if extension == ".ostf" else package
        core = json.loads(open_score(project, source))
        project.write_bytes(source)
        output = root / "transaction"
        output.mkdir()
        observation = {}
        operation = "edit-note-velocity"
        selection = fixture_selection(operation, apply_mode, False)
        loop = asyncio.get_running_loop()

        async def request_proposal(request):
            proposal = await propose_edit(child.stdout, child.stdin, request, saved["settings"])
            await close_tool(child, live["shutdownAcknowledgement"])
            return proposal

        def exchange(method, _selection, _output, request=None):
            if method == "describe":
                return json_bytes(live["capabilities"])
            return asyncio.run_coroutine_threadsafe(request_proposal(request), loop).result()

        if mode == "wrong-proposal-id":
            with self.assertRaisesRegex(ValueError, "unexpected response ID"):
                await asyncio.to_thread(run, project, selection, output, observation, exchange=exchange)
            status = "connection-failed"
        else:
            status = await asyncio.to_thread(run, project, selection, output, observation, exchange=exchange)
            expected = {"preview": "previewed", "preview-apply": "committed-and-undone"}
            self.assertEqual(status, "declined" if mode == "decline" else expected[apply_mode])
        self.assertEqual(project.read_bytes(), source)
        files = {item.name: item.read_bytes() for item in output.iterdir()}
        if mode in {"propose", "ack-propose"}:
            check_project_outputs(files, source, observation, core, source, extension, operation, "python", apply_mode)
        else:
            self.assertEqual(set(files), {"request.json"})
            self.assertEqual(observation["undoDepth"], [0, 0, 0])
        return source, core, observation | {"status": status}, files

    async def compare_js_transaction(self, candidate, saved, approval, root, mode, edit, previous):
        extension, apply_mode = edit
        source, core, python_result, python_files = previous
        operation = "edit-note-velocity"
        project = root / ("js-working" + extension)
        project.write_bytes(source)
        output = root / "js-transaction"
        output.mkdir()
        case = root / "js-case.json"
        local = {"candidate": candidate, "reference": saved, "approval": approval,
                 "interpreter": sys.executable, "fixtureArgs": [mode]}
        case.write_bytes(json_bytes(fixture_selection(operation, apply_mode, False) | {"framedTool": local}))
        child = await asyncio.create_subprocess_exec(
            *HOSTS["js"], str(project), str(case), str(output),
            stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
        )
        try:
            stdout, stderr = await asyncio.wait_for(child.communicate(), timeout=40)
        finally:
            if child.returncode is None:
                child.kill()
                await child.wait()
        self.assertEqual(child.returncode, 0, stderr.decode("utf-8", errors="replace"))
        result = json.loads(stdout)
        self.assertEqual(result["status"], python_result["status"])
        self.assertEqual(result["undoDepth"], python_result["undoDepth"])
        if mode in {"propose", "ack-propose"} and apply_mode == "preview-apply":
            self.assertEqual(result["previewUndoDepth"], python_result["previewUndoDepth"])
        self.assertEqual(project.read_bytes(), source)
        files = {item.name: item.read_bytes() for item in output.iterdir()}
        self.assertEqual(files.keys(), python_files.keys())
        self.assertEqual(files["request.json"], python_files["request.json"])
        if mode in {"propose", "ack-propose"}:
            self.assertEqual(files["proposal.json"], python_files["proposal.json"])
            check_project_outputs(files, source, result, core, source, extension, operation, "js", apply_mode)
        elif mode == "wrong-proposal-id":
            self.assertIn("unexpected response ID", result["reason"])

    async def test_invalid_frames_are_rejected(self):
        for payload, message in (
            (b"\x00\x00", "incomplete frame"),
            ((0).to_bytes(4, "big"), "frame size out of bounds"),
            ((FRAME_LIMIT + 1).to_bytes(4, "big"), "frame size out of bounds"),
            ((3).to_bytes(4, "big") + b"{", "incomplete frame"),
            ((1).to_bytes(4, "big") + b"\xff", "utf-8"),
            ((2).to_bytes(4, "big") + b"[]", "JSON object"),
            ((13).to_bytes(4, "big") + b'{"a":1,"a":2}', "duplicate JSON key"),
        ):
            with self.subTest(payload=payload):
                stream = asyncio.StreamReader()
                stream.feed_data(payload)
                stream.feed_eof()
                with self.assertRaisesRegex(ValueError, message):
                    await read_frame(stream)
        with self.assertRaisesRegex(ValueError, "frame size out of bounds"):
            encode_frame({"value": "x" * FRAME_LIMIT})

    def publish_fixture(self, discovery, saved, version, source):
        tool_id = saved["toolId"]
        stage = begin_stage(discovery, tool_id)
        copytree(source.parent, stage, dirs_exist_ok=True)
        self.assertEqual(scan_roots([discovery], target=TARGET)["candidates"], [])
        approval = review_stage(discovery, tool_id, version, stage, TARGET, **APPROVAL_BOUNDS)
        package = publish_stage(discovery, tool_id, version, stage, TARGET, approval, **APPROVAL_BOUNDS)
        return package, approval

    def select_fixture(self, roots, saved):
        return select_tool(scan_roots(roots, target=TARGET)["candidates"], saved, HOST, FEATURES)

    def reinstall_fixture(self, root, discovery, saved, version, source):
        reference_file = root / "saved-tool-reference.json"
        payload = fixture_reference()
        reference_file.write_bytes(payload)
        with TemporaryDirectory(dir=root) as old_root:
            old_discovery = Path(old_root)
            old_package, old_approval = self.publish_fixture(old_discovery, saved, version, source)
            old_selection = self.select_fixture([old_discovery], saved)
            self.assertEqual(Path(old_selection["candidate"]["descriptor"]), old_package / source.name)
        self.assertFalse(old_discovery.exists())
        reopened = json.loads(reference_file.read_bytes())
        self.assertEqual(self.select_fixture([old_discovery, discovery], reopened),
                         {"status": "unavailable", "instanceId": saved["instanceId"]})
        package, approval = self.publish_fixture(discovery, reopened, version, source)
        self.assertEqual(approval, old_approval)
        self.assertEqual(reference_file.read_bytes(), payload)
        return reopened, package, old_approval

    async def initialize_fixture(self, mode, *, message=None, timeout=None, edit=None, reinstall=False, restore=False):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            version = "1.2.0"
            saved = reference({"exact": version}) if restore else reference()
            source = install(root / "distribution", version, schemas=["velocity-style/1", "velocity-style/legacy"],
                             offered={"revisions": [1, 2], "operations": [VELOCITY]},
                             target=entry("bin/tool.py", platform=TARGET_PLATFORM, arch=TARGET_ARCH))
            (source.parent / "bin" / "tool.py").write_bytes(FIXTURE.read_bytes())
            discovery = root / "installed"
            discovery.mkdir()
            if reinstall:
                saved, package, approval = self.reinstall_fixture(root, discovery, saved, version, source)
            else:
                package, approval = self.publish_fixture(discovery, saved, version, source)
            if restore:
                reference_file = root / "saved-tool-reference.json"
                reference_payload = json_bytes(saved)
                reference_file.write_bytes(reference_payload)
                tool_id = saved["toolId"]
                retired = retire_version(discovery, tool_id, version, TARGET, approval, **APPROVAL_BOUNDS)
                self.assertEqual(self.select_fixture([discovery], saved),
                                 {"status": "unavailable", "instanceId": saved["instanceId"]})
                restored = restore_retired_version(discovery, tool_id, version, retired, TARGET, approval,
                                                   **APPROVAL_BOUNDS)
                self.assertEqual(restored, package)
                saved = json.loads(reference_file.read_bytes())
            selection = self.select_fixture([discovery], saved)
            candidate = selection["candidate"]
            self.assertEqual(Path(candidate["descriptor"]), package / source.name)
            executable = resolve_approved_entry_point(candidate, saved, HOST, FEATURES, approval)
            child = await asyncio.create_subprocess_exec(
                sys.executable, str(executable), mode, stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            )
            try:
                args = child.stdout, child.stdin, candidate, saved, HOST, FEATURES
                if timeout is not None:
                    with self.assertRaises(TimeoutError):
                        await initialize_tool(*args, timeout=timeout)
                    return None
                if message:
                    with self.assertRaisesRegex(ValueError, message):
                        await initialize_tool(*args)
                    result = None
                else:
                    result = await initialize_tool(*args)
                    previous = await self.check_transaction(child, result, saved, root, mode, edit) if edit else None
                child.stdin.close()
                self.assertEqual(await asyncio.wait_for(child.wait(), timeout=2), 0)
                if edit:
                    await self.compare_js_transaction(candidate, saved, approval, root, mode, edit, previous)
                if restore:
                    self.assertEqual(reference_file.read_bytes(), reference_payload)
                return result
            finally:
                if child.returncode is None:
                    child.kill()
                    await child.wait()


if __name__ == "__main__":
    unittest.main()
