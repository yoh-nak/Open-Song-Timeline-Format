"""Check that a draft local approval binds the selected package contents."""

from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest

from check_discovered_tool_approval import check_local_approval, identify_selected_tool
from scan_discovery_layout import scan_roots
from test_scan_discovery_layout import TARGET
from test_select_discovered_tool import install, reference


BOUNDS = {"max_members": 32, "max_bytes": 65536}


def selected(root):
    result = scan_roots([root], target=TARGET)
    assert not result["diagnostics"] and len(result["candidates"]) == 1
    return result["candidates"][0]


class DiscoveryApprovalTests(unittest.TestCase):
    def test_approval_is_local_and_identity_survives_a_package_copy(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            installed = root / "installed"
            install(installed, "1.2.0")
            candidate = selected(installed)
            request = check_local_approval(candidate, None, **BOUNDS)
            self.assertEqual(request["status"], "approval-required")
            identity = request["identity"]
            self.assertEqual(check_local_approval(candidate, reference(), **BOUNDS)["status"], "approval-required")
            self.assertEqual(check_local_approval(candidate, identity, **BOUNDS)["status"], "matched")
            copied = copytree(installed, root / "other-root")
            self.assertEqual(identify_selected_tool(selected(copied), **BOUNDS), identity)

    def test_entry_point_library_and_settings_changes_require_review(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            package = install(root, "1.2.0").parent
            library = package / "lib" / "fixture.library"
            library.parent.mkdir()
            library.write_bytes(b"initial library")
            settings = package / "defaults.json"
            settings.write_bytes(b'{"delta":10}')
            candidate = selected(root)
            identity = identify_selected_tool(candidate, **BOUNDS)
            for member in (package / candidate["entryPoint"], library, settings):
                with self.subTest(member=member.name):
                    previous = member.read_bytes()
                    member.write_bytes(previous + b"changed")
                    self.assertEqual(check_local_approval(candidate, identity, **BOUNDS)["status"], "approval-required")
                    member.write_bytes(previous)
            (package / "new-file").write_bytes(b"new")
            self.assertEqual(check_local_approval(candidate, identity, **BOUNDS)["status"], "approval-required")

    def test_changed_descriptor_invalidates_original_candidate(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            descriptor = install(root, "1.2.0")
            candidate = selected(root)
            approval = identify_selected_tool(candidate, **BOUNDS)
            descriptor.write_bytes(descriptor.read_bytes() + b"\n")
            with self.assertRaisesRegex(ValueError, "descriptor changed after scanning"):
                check_local_approval(candidate, approval, **BOUNDS)
            self.assertEqual(check_local_approval(selected(root), approval, **BOUNDS)["status"], "approval-required")

    def test_bounded_review_and_missing_entry_point_fail_closed(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            descriptor = install(root, "1.2.0")
            candidate = selected(root)
            for limits, error in (
                ({"max_members": 1, "max_bytes": 65536}, "member limit"),
                ({"max_members": 32, "max_bytes": 1}, "byte limit"),
            ):
                with self.subTest(error=error), self.assertRaisesRegex(ValueError, error):
                    identify_selected_tool(candidate, **limits)
            (descriptor.parent / candidate["entryPoint"]).unlink()
            with self.assertRaisesRegex(ValueError, "selected executable is missing"):
                identify_selected_tool(candidate, **BOUNDS)


if __name__ == "__main__":
    unittest.main()
