"""Check offline project saves with unresolved draft reference settings."""

from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from shutil import copyfile
import subprocess
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from check import load_fixture_inputs, verify_saved
from host import LIMIT, LIMITS, open_score, replace, sdk
from scan_discovery_layout import scan_roots
from select_discovered_tool import select_tool
from test_scan_discovery_layout import TARGET
from test_select_discovered_tool import FEATURES, HOST, REFERENCE_EXAMPLE, install


JS_WRITER = Path(__file__).with_name("reference-project-writer.mjs")
ATTACHMENT = "fixtures/tool-reference.json"
EDITED_TITLE = "Edit while the Tool is unavailable"


def fixture_reference():
    document = json.loads(REFERENCE_EXAMPLE.read_bytes())
    document["settings"]["value"]["future"] = {"text": "保存とUndo", "choice": [0, False, None]}
    document["futureReferenceField"] = ["opaque", {"enabled": True}]
    return (json.dumps(document, ensure_ascii=False, indent=3) + "\n").encode("utf-8")


def package_with_fixture_document(package, payload, *, project_id=None, declared_payload=None, descriptor_updates=None):
    """Use the edition's opaque metadata role for this test fixture only."""
    output = BytesIO()
    with ZipFile(BytesIO(package)) as original, ZipFile(output, "w") as edited:
        manifest = json.loads(original.read("manifest.json"))
        if project_id is not None:
            manifest["projectId"] = project_id
        digest = sha256(payload if declared_payload is None else declared_payload).hexdigest()
        descriptor = {
            "id": "test-tool-reference", "role": "metadata", "family": "org.example.tool-reference",
            "version": "1", "path": ATTACHMENT, "sha256": digest, "required": False,
        }
        declaration = descriptor | (descriptor_updates or {})
        manifest["documents"].append(declaration)
        for member in original.infolist():
            body = json.dumps(manifest).encode("utf-8") if member.filename == "manifest.json" else original.read(member)
            edited.writestr(member, body)
        edited.writestr(declaration["path"], payload)
    return output.getvalue()


def python_title_bytes(project):
    source = project.read_bytes()
    if project.suffix == ".ostfp":
        return sdk.replace_candidate_score_title(source, LIMITS, EDITED_TITLE)["output"].copy_bytes()
    return sdk.replace_candidate_core_title(
        source, sdk.ByteSequence.capture(source, LIMIT).identify(), EDITED_TITLE, LIMIT,
    ).copy_bytes()


class SavedReferencePersistenceTests(unittest.TestCase):
    def check_unresolved(self, payload, roots):
        self.assertEqual(
            select_tool(scan_roots(roots, target=TARGET)["candidates"], json.loads(payload), HOST, FEATURES),
            {"status": "unavailable", "instanceId": "vocal.velocity"},
        )

    def test_offline_save_and_reopen_preserve_adjacent_reference(self):
        core, _, package = load_fixture_inputs()
        payload = fixture_reference()
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            missing = root / "missing"
            incompatible = root / "incompatible"
            install(incompatible, "1.2.0", schemas=["velocity-style/2"])
            for extension, source in ((".ostf", json.dumps(core).encode("utf-8")), (".ostfp", package)):
                for host in ("python", "javascript"):
                    with self.subTest(extension=extension, host=host):
                        folder = root / (host + extension)
                        folder.mkdir()
                        project = folder / ("work" + extension)
                        project.write_bytes(source)
                        sidecar = folder / "fixture-reference.json"
                        sidecar.write_bytes(payload)
                        self.check_unresolved(sidecar.read_bytes(), [missing])

                        if host == "python":
                            edited = python_title_bytes(project)
                        else:
                            edited = subprocess.check_output(["node", JS_WRITER, "replace-title", project, EDITED_TITLE], timeout=25)
                        replace(project, edited)
                        destination = folder / "reopened"
                        destination.mkdir()
                        reopened = Path(copyfile(project, destination / project.name)).read_bytes()
                        copied_reference = Path(copyfile(sidecar, destination / sidecar.name)).read_bytes()
                        expected_score = json.loads(open_score(project, source))
                        expected_score["song"]["title"] = EDITED_TITLE
                        self.assertEqual(json.loads(verify_saved(reopened, source, extension)), expected_score)
                        self.assertEqual(copied_reference, payload)
                        self.check_unresolved(copied_reference, [incompatible])
                        self.assertEqual(sidecar.read_bytes(), payload)
                        self.assertEqual(project.read_bytes(), reopened)

    def test_opaque_package_reference_is_readable_and_candidate_write_is_refused(self):
        _, _, package = load_fixture_inputs()
        payload = fixture_reference()
        source = package_with_fixture_document(package, payload)
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            path = root / "opaque.ostfp"
            path.write_bytes(source)
            project = sdk.open_project(source, LIMITS)
            self.assertIn(ATTACHMENT, project.opaque_document_paths)
            self.assertEqual(project.read_member(ATTACHMENT).copy_bytes(), payload)
            self.check_unresolved(payload, [root / "missing"])
            self.assertEqual(subprocess.check_output(
                ["node", JS_WRITER, "read-member", path, ATTACHMENT], timeout=25,
            ), payload)
            with self.assertRaises(sdk.SdkError) as refused:
                python_title_bytes(path)
            self.assertEqual(refused.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
            result = subprocess.run(["node", JS_WRITER, "replace-title", path, EDITED_TITLE], capture_output=True, timeout=25)
            self.assertEqual((result.returncode, result.stdout, result.stderr.strip()),
                             (1, b"", b"SDK.UNSUPPORTED_FORMAT"))
            self.assertEqual(path.read_bytes(), source)


if __name__ == "__main__":
    unittest.main()
