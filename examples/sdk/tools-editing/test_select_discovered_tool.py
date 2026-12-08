"""Exercise portable references and package selection without starting tools."""

import copy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from preflight_editing_profile import read_description
from scan_discovery_layout import scan_roots
from select_discovered_tool import select_tool
from test_scan_discovery_layout import TARGET, TOOL, VELOCITY, entry, make_descriptor


HOST = read_description(Path(__file__).with_name("preflight-host.json"))
FEATURES = {"edit-transaction"}
SCHEMA = "velocity-style/1"
REFERENCE_EXAMPLE = Path(__file__).with_name("ostf-tool-reference.example.json")


def reference(version_range=None):
    return {
        "instanceId": "vocal.velocity", "toolId": TOOL, "profileRevision": 1,
        "versionRange": version_range or {"minInclusive": "1.0.0", "maxExclusive": "2.0.0"},
        "requiredOperations": [{"operation": VELOCITY["operation"], "target": VELOCITY["target"]}],
        "settings": {"schema": SCHEMA, "value": {"delta": 10, "unknown": [2, "preserve"]}},
    }


def install(root, version, *, tool_id=TOOL, offered=None, schemas=(SCHEMA,), target=None):
    manifest = {
        "manifestVersion": 1, "toolId": tool_id, "version": version, "settingsSchemas": schemas,
        "capabilities": offered or {"revisions": [1], "operations": [VELOCITY]},
        "entryPoints": [target or entry()],
    }
    path = make_descriptor(root, version, tool=tool_id, source=json.dumps(manifest).encode("utf-8"))
    executable = path.parent / manifest["entryPoints"][0]["executable"]
    executable.parent.mkdir()
    executable.write_bytes(b"test placeholder")
    return path.resolve()


class SelectionTests(unittest.TestCase):
    def test_documented_saved_reference_selects_compatible_package(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            compatible = install(root, "1.2.0")
            install(root, "2.0.0")
            saved = json.loads(REFERENCE_EXAMPLE.read_bytes())
            self.assertEqual(saved, reference())
            inventory = scan_roots([root], target=TARGET)["candidates"]
            self.assertEqual(select_tool(inventory, saved, HOST, FEATURES)["candidate"]["descriptor"], str(compatible))

    def test_identical_full_versions_use_the_preferred_root_until_bytes_differ(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            user = install(root / "user", "1.2.0")
            shared = install(root / "shared", "1.2.0")
            inventory = scan_roots([root / "user", root / "shared"], target=TARGET)["candidates"]
            selected = select_tool(inventory, reference(), HOST, FEATURES)
            self.assertEqual(selected["candidate"]["descriptor"], str(user))
            for content in (b"different reviewed package", b"x" * 65537):
                extra = shared.parent / "settings.bin"
                (user.parent / extra.name).write_bytes(b"original")
                extra.write_bytes(content)
                self.assertEqual(select_tool(inventory, reference(), HOST, FEATURES)["status"], "conflict")
            extra.unlink()
            (user.parent / extra.name).unlink()
            shared.write_bytes(shared.read_bytes() + b"\n")
            self.assertEqual(select_tool(inventory, reference(), HOST, FEATURES)["status"], "conflict")

    def test_explicit_selection_requires_a_current_compatible_descriptor(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            user = install(root / "user", "1.2.0")
            shared = install(root / "shared", "1.2.0")
            (shared.parent / "bin" / "tool.py").write_bytes(b"different reviewed package")
            incompatible = install(root / "user", "2.0.0")
            inventory = scan_roots([root / "user", root / "shared"], target=TARGET)["candidates"]
            saved = reference()
            original = copy.deepcopy(saved)
            self.assertEqual(select_tool(inventory, saved, HOST, FEATURES)["status"], "conflict")
            selected = select_tool(inventory, saved, HOST, FEATURES, preferred_descriptor=str(shared))
            self.assertEqual(selected["candidate"]["descriptor"], str(shared))
            self.assertEqual(selected["candidate"]["rootRank"], 1)
            for candidate in (incompatible, user.with_name("missing.json")):
                result = select_tool(inventory, saved, HOST, FEATURES, preferred_descriptor=str(candidate))
                self.assertEqual(result["status"], "selection-unavailable")
            self.assertEqual(saved, original)

    def test_installed_tool_requires_host_edit_transaction(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            expected = install(root, "1.2.0")
            inventory = scan_roots([root], target=TARGET)["candidates"]
            self.assertEqual([item["descriptor"] for item in inventory], [str(expected)])
            saved = reference()
            original = copy.deepcopy(saved)
            self.assertEqual(select_tool(inventory, saved, HOST, set()), {
                "status": "host-feature-unavailable", "instanceId": saved["instanceId"],
                "requiredHostFeature": "edit-transaction",
            })
            self.assertEqual(select_tool([], saved, HOST, set())["status"], "unavailable")
            self.assertEqual(select_tool(inventory, reference({"exact": "1.3.0"}), HOST, set())["status"], "unavailable")
            self.assertEqual(select_tool(inventory, saved, HOST, FEATURES)["candidate"]["descriptor"], str(expected))
            self.assertEqual(saved, original)

    def test_prefers_first_compatible_root_then_highest_stable_version(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            user, shared = root / "user", root / "shared"
            install(user, "1.2.0")
            winner = install(user, "1.10.0")
            install(user, "1.11.0-rc.1")
            install(user, "2.0.0")
            install(shared, "1.12.0")
            result = select_tool(scan_roots([user, shared], target=TARGET)["candidates"], reference(), HOST, FEATURES)
            self.assertEqual(result["status"], "selected")
            self.assertEqual(result["candidate"]["descriptor"], str(winner))

    def test_incompatible_candidates_do_not_hide_a_compatible_lower_root(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            user, shared = root / "user", root / "shared"
            install(user, "1.9.0", tool_id="org.example.other")
            install(user, "1.8.0", schemas=["velocity-style/2"])
            install(user, "1.7.0", target=entry(arch="arm64"))
            install(user, "1.6.0", offered={"revisions": [2], "operations": [VELOCITY]})
            install(user, "1.5.0", offered={"revisions": [1], "operations": [VELOCITY | {"target": "harmony-range"}]})
            install(user, "1.4.0", offered={
                "revisions": [1], "operations": [VELOCITY | {"requiredHostFeatures": ["edit-transaction", "automation"]}],
            })
            expected = install(shared, "1.1.0")
            inventory = scan_roots([user, shared], target=TARGET)["candidates"]
            saved = reference()
            result = select_tool(inventory, saved, HOST, FEATURES)
            self.assertEqual(result["candidate"]["descriptor"], str(expected))

            saved["requiredOperations"].append({"operation": "edit-scale", "target": "harmony-range"})
            original = copy.deepcopy(saved)
            self.assertEqual(select_tool(inventory, saved, HOST, FEATURES),
                             {"status": "unavailable", "instanceId": "vocal.velocity"})
            self.assertEqual(saved, original)

    def test_preserves_unresolved_reference_and_refuses_invalid_range(self):
        saved = reference()
        original = copy.deepcopy(saved)
        self.assertEqual(select_tool([], saved, HOST, FEATURES)["status"], "unavailable")
        self.assertEqual(saved, original)
        for constraint in (
            {"exact": "1.0.0", "minInclusive": "1.0.0", "maxExclusive": "2.0.0"},
            {"minInclusive": "1.0.0+build.a", "maxExclusive": "1.0.0+build.b"},
            {"exact": "01.0.0"},
        ):
            with self.subTest(constraint=constraint), self.assertRaises(ValueError):
                select_tool([], reference(constraint), HOST, FEATURES)

    def test_ambiguous_builds_and_exact_prerelease(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            first, second = root / "first", root / "second"
            a = install(first, "1.2.0+one")
            b = install(second, "1.2.0+two")
            rc = install(second, "1.3.0-rc.1")
            inventory = scan_roots([first, second], target=TARGET)["candidates"]
            self.assertEqual(select_tool(inventory, reference(), HOST, FEATURES)["descriptors"], [str(a), str(b)])
            for version, expected in (("1.2.0+two", b), ("1.3.0-rc.1", rc)):
                result = select_tool(inventory, reference({"exact": version}), HOST, FEATURES)
                self.assertEqual(result["candidate"]["descriptor"], str(expected))
            self.assertEqual(select_tool(inventory, reference({"exact": "1.2.0"}), HOST, FEATURES)["status"], "unavailable")


if __name__ == "__main__":
    unittest.main()
