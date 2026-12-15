"""Compare draft package-relative bindings before an OSTFP role is adopted."""

from io import BytesIO
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from check import load_fixture_inputs, verify_saved
from check_ostfp_reference import (
    PROPOSED_FAMILY, PROPOSED_PATH, SdkError, inspect_package_reference, plan_reference_title_write,
    prepare_reference_member, select_package_reference, verify_prepared_companion, verify_reference_title_edit,
)
from check_reference_binding import inspect_reference_binding
from test_reference_binding import companion_bytes
from test_saved_reference_persistence import (
    ATTACHMENT, EDITED_TITLE, JS_WRITER, LIMITS, fixture_reference, package_with_fixture_document, python_title_bytes, sdk,
)


def fixture_payload(package):
    with ZipFile(BytesIO(package)) as archive:
        project_id = json.loads(archive.read("manifest.json"))["projectId"]
    instances = [json.loads(fixture_reference())]
    document = {"companionVersion": 1, "projectId": project_id, "instances": instances}
    return (json.dumps(document, ensure_ascii=False, indent=3) + "\n").encode("utf-8"), instances


class PackageReferenceTests(unittest.TestCase):
    def test_select_package_reference_and_exact_score_for_handoff(self):
        _, _, package = load_fixture_inputs()
        _, instances = fixture_payload(package)
        proposal = prepare_reference_member(package, instances)
        staged = package_with_fixture_document(package, proposal["memberUtf8"].encode(),
                                               descriptor_updates=proposal["declaration"])
        selected, score, binding = select_package_reference(staged, instances[0]["instanceId"])
        self.assertEqual(selected, instances[0])
        with ZipFile(BytesIO(package)) as archive:
            manifest = json.loads(archive.read("manifest.json"))
            self.assertEqual(score, archive.read(manifest["score"]["path"]))
        self.assertEqual(binding, {
            "projectId": manifest["projectId"], "instanceId": selected["instanceId"],
            "packageSha256": sha256(staged).hexdigest(), "memberPath": PROPOSED_PATH,
            "memberSha256": proposal["declaration"]["sha256"],
        })
        with self.assertRaisesRegex(ValueError, "instance is absent"):
            select_package_reference(staged, "other")
        with self.assertRaisesRegex(ValueError, "reference-absent"):
            select_package_reference(package, selected["instanceId"])
        transplanted = package_with_fixture_document(package, proposal["memberUtf8"].encode(),
                                                     project_id="other-project",
                                                     descriptor_updates=proposal["declaration"])
        with self.assertRaisesRegex(ValueError, "project-mismatch"):
            select_package_reference(transplanted, selected["instanceId"])

    def test_verify_exact_title_edit_preserving_the_prepared_companion(self):
        _, _, package = load_fixture_inputs()
        _, instances = fixture_payload(package)
        prepared = prepare_reference_member(package, instances)
        companion = prepared["memberUtf8"].encode("utf-8")
        declaration = prepared["declaration"]
        source = package_with_fixture_document(package, companion, descriptor_updates=declaration)
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            clean = root / "clean.ostfp"
            clean.write_bytes(package)
            title_package = python_title_bytes(clean)
            edited = package_with_fixture_document(title_package, companion, descriptor_updates=declaration)
            verified = verify_reference_title_edit(source, EDITED_TITLE, edited)
            self.assertEqual(verified["status"], "draft-title-edit-verified")
            self.assertEqual(verified["preserve"], {"path": declaration["path"], "sha256": declaration["sha256"]})
            with self.assertRaisesRegex(ValueError, "expected Score digest"):
                verify_reference_title_edit(source, "A different title", edited)
            with self.assertRaisesRegex(ValueError, "expected Score digest"):
                changed = package_with_fixture_document(title_package, companion + b"\n",
                                                        descriptor_updates=declaration | {"sha256": sha256(companion + b"\n").hexdigest()})
                verify_reference_title_edit(source, EDITED_TITLE, changed)
            original_path, edited_path = root / "source.ostfp", root / "edited.ostfp"
            original_path.write_bytes(source)
            edited_path.write_bytes(edited)
            report = subprocess.check_output(
                [sys.executable, Path(__file__).with_name("check_ostfp_reference.py"), original_path,
                 "--verify-title-edit", EDITED_TITLE, edited_path], timeout=20,
            )
            self.assertEqual(json.loads(report), verified)
            self.assertEqual((original_path.read_bytes(), edited_path.read_bytes()), (source, edited))

    def test_verify_composition_preserves_unrelated_members_and_manifest(self):
        _, _, package = load_fixture_inputs()
        _, instances = fixture_payload(package)
        unrelated = {"id": "session-metadata", "path": "fixtures/session.json", "family": "org.example.session"}
        source = package_with_fixture_document(package, b'{"session":1}', descriptor_updates=unrelated)
        prepared = prepare_reference_member(source, instances)
        member = prepared["memberUtf8"].encode("utf-8")
        declaration = prepared["declaration"]
        staged = package_with_fixture_document(source, member, descriptor_updates=declaration)
        expected = {"status": "draft-companion-composition-verified", "sourceSha256": sha256(source).hexdigest(),
                    "composedSha256": sha256(staged).hexdigest(), "path": declaration["path"],
                    "sha256": declaration["sha256"]}
        self.assertEqual(verify_prepared_companion(source, prepared, staged), expected)
        with self.assertRaisesRegex(ValueError, "does not match the source"):
            verify_prepared_companion(package, prepared, staged)
        with self.assertRaisesRegex(ValueError, "does not match its declaration"):
            verify_prepared_companion(source, prepared | {"memberUtf8": prepared["memberUtf8"] + "\n"}, staged)
        with self.assertRaisesRegex(ValueError, "Manifest differs"):
            changed = package_with_fixture_document(package, b'{"session":2}', descriptor_updates=unrelated)
            verify_prepared_companion(source, prepared, package_with_fixture_document(
                changed, member, descriptor_updates=declaration,
            ))
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            original, proposal, composed = (root / name for name in ("source.ostfp", "proposal.json", "composed.ostfp"))
            original.write_bytes(source)
            proposal.write_text(json.dumps(prepared), encoding="utf-8")
            composed.write_bytes(staged)
            report = subprocess.check_output(
                [sys.executable, Path(__file__).with_name("check_ostfp_reference.py"),
                 original, "--verify-companion", proposal, composed],
                timeout=20,
            )
            self.assertEqual(json.loads(report), expected)
            self.assertEqual((original.read_bytes(), composed.read_bytes()), (source, staged))

    def test_prepare_companion_pins_the_project_and_exact_member_bytes(self):
        _, _, package = load_fixture_inputs()
        _, instances = fixture_payload(package)
        prepared = prepare_reference_member(package, instances)
        declaration = prepared["declaration"]
        payload = prepared["memberUtf8"].encode("utf-8")
        self.assertEqual(prepared["sourceSha256"], sha256(package).hexdigest())
        self.assertEqual(declaration["sha256"], sha256(payload).hexdigest())
        self.assertEqual(json.loads(payload)["instances"], instances)
        self.assertFalse(declaration["required"])
        staged = package_with_fixture_document(package, payload, descriptor_updates=declaration)
        self.assertEqual(plan_reference_title_write(staged)["status"], "draft-companion-eligible")
        with self.assertRaisesRegex(ValueError, "already declares"):
            prepare_reference_member(staged, instances)
        occupied = package_with_fixture_document(package, b"{}", descriptor_updates={
            "family": "org.example.other", "path": PROPOSED_PATH.upper(),
        })
        with self.assertRaisesRegex(ValueError, "member path is already in use"):
            prepare_reference_member(occupied, instances)
        with self.assertRaisesRegex(ValueError, "unique nonempty instanceId"):
            prepare_reference_member(package, instances * 2)
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            project = root / "source.ostfp"
            source = root / "instances.json"
            project.write_bytes(package)
            source.write_text(json.dumps(instances), encoding="utf-8")
            result = subprocess.check_output(
                [sys.executable, Path(__file__).with_name("check_ostfp_reference.py"),
                 project, "--prepare-companion", source],
                timeout=20,
            )
            self.assertEqual(json.loads(result), prepared)
            self.assertEqual(project.read_bytes(), package)

    def test_write_plan_compares_proposed_companion_with_current_writer(self):
        _, _, package = load_fixture_inputs()
        payload, _ = fixture_payload(package)
        family = {"family": PROPOSED_FAMILY}
        proposed = package_with_fixture_document(package, payload, descriptor_updates=family)
        self.assertEqual(inspect_package_reference(proposed), {"status": "reference-absent"})
        self.assertEqual(plan_reference_title_write(package), {"status": "reference-absent"})
        plan = plan_reference_title_write(proposed)
        self.assertEqual(plan["status"], "draft-companion-eligible")
        self.assertEqual(plan["instanceIds"], ["vocal.velocity"])
        with ZipFile(BytesIO(proposed)) as archive:
            declaration, = [row for row in json.loads(archive.read("manifest.json"))["documents"]
                            if row["path"] == ATTACHMENT]
            self.assertEqual(plan["preserve"], {"path": ATTACHMENT, "sha256": declaration["sha256"]})
        with TemporaryDirectory() as temporary:
            path = Path(temporary) / "project.ostfp"
            path.write_bytes(proposed)
            report = subprocess.check_output(
                [sys.executable, Path(__file__).with_name("check_ostfp_reference.py"), path, "--plan-title-write"],
                timeout=20,
            )
            self.assertEqual(json.loads(report), plan)
            with self.assertRaises(SdkError) as refused:
                python_title_bytes(path)
            self.assertEqual(refused.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
            js = subprocess.run(["node", JS_WRITER, "replace-title", path, EDITED_TITLE],
                                capture_output=True, timeout=25)
            self.assertEqual((js.returncode, js.stdout, js.stderr.strip()), (1, b"", b"SDK.UNSUPPORTED_FORMAT"))
            self.assertEqual(path.read_bytes(), proposed)
        copied = package_with_fixture_document(package, payload, project_id="unrelated", descriptor_updates=family)
        self.assertEqual(plan_reference_title_write(copied)["status"], "project-mismatch")
        mandatory = package_with_fixture_document(package, payload, descriptor_updates=family | {"required": True})
        with self.assertRaisesRegex(ValueError, "optional opaque"):
            plan_reference_title_write(mandatory)
        corrupt = package_with_fixture_document(package, payload + b"\n", declared_payload=payload, descriptor_updates=family)
        with self.assertRaises(SdkError):
            plan_reference_title_write(corrupt)
        other = package_with_fixture_document(proposed, b"{}", descriptor_updates={
            "id": "unrelated-metadata", "path": "fixtures/unrelated.json", "family": "org.example.other",
        })
        self.assertEqual(plan_reference_title_write(other), {"status": "additional-opaque-document"})
        duplicate = package_with_fixture_document(proposed, payload, descriptor_updates=family | {
            "id": "duplicate-reference", "path": "fixtures/duplicate.json",
        })
        with self.assertRaisesRegex(ValueError, "single fixture reference document"):
            plan_reference_title_write(duplicate)

    def test_title_edit_witness_refuses_a_package_with_a_production_document(self):
        clean = Path(__file__).resolve().parents[1].joinpath("phrase-routing.ostfp").read_bytes()
        _, instances = fixture_payload(clean)
        prepared = prepare_reference_member(clean, instances)
        source = package_with_fixture_document(
            clean, prepared["memberUtf8"].encode("utf-8"), descriptor_updates=prepared["declaration"],
        )
        self.assertEqual(plan_reference_title_write(source), {"status": "additional-companion-document"})
        with self.assertRaisesRegex(ValueError, "outside the draft companion scope: additional-companion-document"):
            verify_reference_title_edit(source, EDITED_TITLE, source)

    def test_binding_checkers_share_saved_reference_validation(self):
        core, _, package = load_fixture_inputs()
        score = json.dumps(core).encode("utf-8")
        payload, instances = fixture_payload(package)
        original = json.loads(payload)
        for changes, reason in (
            ({"versionRange": {"minInclusive": "2.0.0", "maxExclusive": "1.0.0"}}, "nonempty minInclusive"),
            ({"requiredOperations": []}, "requiredOperations"),
            ({"settings": {"schema": "velocity-style/1"}}, "settings schema and value"),
        ):
            with self.subTest(changes=changes):
                malformed = [instances[0] | changes]
                packaged = package_with_fixture_document(package, json.dumps(original | {"instances": malformed}).encode())
                for inspect, inputs in (
                    (inspect_reference_binding, (score, companion_bytes(score, malformed))),
                    (inspect_package_reference, (packaged,)),
                ):
                    with self.assertRaisesRegex(ValueError, rf"instances\[0\].*{reason}"):
                        inspect(*inputs)
        self.assertEqual(inspect_reference_binding(score, companion_bytes(score, instances))["instances"], instances)
        self.assertEqual(inspect_package_reference(package_with_fixture_document(package, payload))["instances"], instances)

    def test_mixed_binding_is_rejected_in_both_forms(self):
        core, _, package = load_fixture_inputs()
        score = json.dumps(core).encode("utf-8")
        payload, instances = fixture_payload(package)
        mixed = json.loads(payload) | json.loads(companion_bytes(score, instances))
        raw = json.dumps(mixed).encode()
        with self.assertRaisesRegex(ValueError, "only the standalone Score binding"):
            inspect_reference_binding(score, raw)
        with self.assertRaisesRegex(ValueError, "only the OSTFP project binding"):
            inspect_package_reference(package_with_fixture_document(package, raw))

    def test_documented_companion_matches_the_demonstration_package_id(self):
        _, _, package = load_fixture_inputs()
        companion = Path(__file__).with_name("ostf-tool-companion-ostfp.example.json").read_bytes()
        reference = Path(__file__).with_name("ostf-tool-reference.example.json").read_bytes()
        self.assertEqual(inspect_package_reference(package_with_fixture_document(package, companion)),
                         {"status": "matched", "path": ATTACHMENT, "instances": [json.loads(reference)]})
        different = package_with_fixture_document(package, companion, project_id="other-project")
        self.assertEqual(inspect_package_reference(different), {"status": "project-mismatch", "path": ATTACHMENT})

    def test_descriptor_family_can_remain_opaque_but_a_new_role_is_rejected(self):
        _, _, package = load_fixture_inputs()
        payload, _ = fixture_payload(package)
        family = "OSTF-Tool-References"
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            for role, required, is_readable in (
                ("metadata", False, True),
                ("metadata", True, True),
                ("toolReferences", False, False),
            ):
                with self.subTest(role=role, required=required):
                    source = package_with_fixture_document(package, payload, descriptor_updates={
                        "role": role, "family": family, "required": required,
                    })
                    path = root / "descriptor-test.ostfp"
                    path.write_bytes(source)
                    js = subprocess.run(
                        ["node", JS_WRITER, "read-member", path, ATTACHMENT], capture_output=True, timeout=25,
                    )
                    if is_readable:
                        opened = sdk.open_project(source, LIMITS)
                        self.assertEqual(opened.read_member(ATTACHMENT).copy_bytes(), payload)
                        self.assertIn(ATTACHMENT, opened.opaque_document_paths)
                        self.assertEqual(ATTACHMENT in opened.required_opaque_document_paths, required)
                        self.assertEqual((js.returncode, js.stdout), (0, payload))
                    else:
                        with self.assertRaises(SdkError) as refused:
                            sdk.open_project(source, LIMITS)
                        self.assertEqual(refused.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
                        self.assertEqual((js.returncode, js.stderr.strip()), (1, b"SDK.UNSUPPORTED_FORMAT"))

                    with self.assertRaises(SdkError) as refused:
                        python_title_bytes(path)
                    self.assertEqual(refused.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
                    save = subprocess.run(
                        ["node", JS_WRITER, "replace-title", path, EDITED_TITLE], capture_output=True, timeout=25,
                    )
                    self.assertEqual((save.returncode, save.stdout, save.stderr.strip()), (1, b"", b"SDK.UNSUPPORTED_FORMAT"))
                    self.assertEqual(path.read_bytes(), source)

    def test_title_change_with_same_project_id_preserves_the_reference_binding(self):
        _, _, package = load_fixture_inputs()
        payload, instances = fixture_payload(package)
        self.assertEqual(inspect_package_reference(package), {"status": "reference-absent"})
        original = package_with_fixture_document(package, payload)
        with TemporaryDirectory() as temporary:
            path = Path(temporary) / "metadata-free.ostfp"
            path.write_bytes(package)
            edited_score_package = python_title_bytes(path)
            self.assertNotEqual(verify_saved(package, package, ".ostfp"),
                                verify_saved(edited_score_package, package, ".ostfp"))
            # Compose two test packages; existing SDK writers still decline the opaque package.
            revised = package_with_fixture_document(edited_score_package, payload)
            desired = {"status": "matched", "path": ATTACHMENT, "instances": instances}
            for source in (original, revised):
                self.assertEqual(inspect_package_reference(source), desired)
                with ZipFile(BytesIO(source)) as archive:
                    self.assertEqual(archive.read(ATTACHMENT), payload)

            copied = path.with_name("renamed.ostfp")
            copied.write_bytes(revised)
            report = subprocess.check_output([
                sys.executable, Path(__file__).with_name("check_ostfp_reference.py"), copied,
            ], timeout=20)
            self.assertEqual(json.loads(report),
                             {"status": "matched", "path": ATTACHMENT, "instanceIds": ["vocal.velocity"]})
            self.assertEqual(copied.read_bytes(), revised)

    def test_document_copied_into_a_different_project_is_not_associated(self):
        _, _, package = load_fixture_inputs()
        payload, _ = fixture_payload(package)
        copied = package_with_fixture_document(package, payload, project_id="unrelated-project")
        self.assertEqual(inspect_package_reference(copied), {"status": "project-mismatch", "path": ATTACHMENT})
        with ZipFile(BytesIO(copied)) as archive:
            self.assertEqual(archive.read(ATTACHMENT), payload)

    def test_changed_reference_bytes_fail_the_manifest_digest(self):
        _, _, package = load_fixture_inputs()
        payload, _ = fixture_payload(package)
        corrupt = package_with_fixture_document(package, payload + b"\n", declared_payload=payload)
        with self.assertRaises(SdkError) as refused:
            inspect_package_reference(corrupt)
        self.assertEqual(refused.exception.diagnostic.code, "SDK.INVALID_MANIFEST")


if __name__ == "__main__":
    unittest.main()
