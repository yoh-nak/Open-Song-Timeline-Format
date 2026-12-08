"""Verify the draft descriptor inventory in isolated directories."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scan_discovery_layout import MANIFEST, MANIFEST_LIMIT, STDIO_TRANSPORT, scan_roots


TOOL = "org.example.velocity"
TARGET = ("windows", "x86_64", STDIO_TRANSPORT)
VELOCITY = {"operation": "edit-note-velocity", "target": "note-selection", "requiredHostFeatures": ["edit-transaction"]}


def make_descriptor(root, version, *, tool=TOOL, source=None, name=MANIFEST):
    path = root / tool / version / name
    path.parent.mkdir(parents=True, exist_ok=True)
    if source is None:
        source = json.dumps({"manifestVersion": 1, "toolId": tool, "version": version}).encode()
    path.write_bytes(source)
    return path


def make_target_descriptor(root, version, *, entries, operations=(VELOCITY,)):
    data = {
        "manifestVersion": 1, "toolId": TOOL, "version": version,
        "capabilities": {"revisions": [1], "operations": operations},
        "entryPoints": entries,
    }
    return make_descriptor(root, version, source=json.dumps(data).encode("utf-8"))


def entry(path="bin/velocity-editor", *, platform="windows", arch="x86_64", transport=STDIO_TRANSPORT):
    return {"os": platform, "arch": arch, "transport": transport, "executable": path}


class DiscoveryLayoutTests(unittest.TestCase):
    def test_documented_descriptor_matches_a_staged_target(self):
        source = Path(__file__).with_name("ostf-tool.example.json").read_bytes()
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            descriptor = make_descriptor(root, "1.2.0", source=source)
            executable = descriptor.parent / "bin" / "velocity-editor.exe"
            executable.parent.mkdir()
            executable.write_bytes(b"fixture for discovery only")
            result = scan_roots([root], target=TARGET)
            self.assertEqual(result["diagnostics"], [])
            self.assertEqual(len(result["candidates"]), 1)
            candidate = result["candidates"][0]
            self.assertEqual((candidate["toolId"], candidate["version"], candidate["entryPoint"]),
                             (TOOL, "1.2.0", "bin/velocity-editor.exe"))

    def test_matches_target_without_running_the_executable(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            manifest = make_target_descriptor(root, "1.0.0", entries=[
                entry("bin/other", arch="arm64"), entry(), entry("bin/macos", platform="macos"),
            ])
            executable = manifest.parent / "bin" / "velocity-editor"
            executable.parent.mkdir()
            executable.write_bytes(b"test data, not an executable program")
            for version, candidate in (
                ("1.1.0", entry(platform="linux")),
                ("1.2.0", entry(arch="arm64")),
                ("1.3.0", entry(transport="other-local-transport")),
            ):
                make_target_descriptor(root, version, entries=[candidate])
            results = scan_roots([root], target=TARGET)
            self.assertEqual([row["entryPoint"] for row in results["candidates"]],
                             ["bin/velocity-editor", None, None, None])
            first = results["candidates"][0]
            self.assertEqual(first["capabilities"]["operations"][0]["operation"], VELOCITY["operation"])
            self.assertEqual(results["diagnostics"], [])

    def test_target_rejects_invalid_paths_and_ambiguous_offers(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            entries = [
                [entry("../outside")], [entry("bin/.. /outside")], [entry("/absolute")],
                [entry("C:relative")], [entry(r"bin\tool")], [entry(), entry("bin/another")],
                [entry("bin/missing")],
            ]
            bad = [make_target_descriptor(root, f"1.{i}.0", entries=rows)
                   for i, rows in enumerate(entries)]
            bad.append(make_target_descriptor(root, "2.0.0", entries=[entry()], operations=[VELOCITY, VELOCITY]))
            bad.append(make_target_descriptor(root, "2.1.0", entries=[entry()], operations=[{"operation": "unknown"}]))
            results = scan_roots([root], target=TARGET)
            self.assertEqual(results["candidates"], [])
            self.assertEqual([row["path"] for row in results["diagnostics"]], [str(path.resolve()) for path in bad])
            self.assertTrue(all(row["reason"] == "invalid-descriptor" for row in results["diagnostics"]))

    def test_lists_exact_layout_in_root_order(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            user, shared = root / "user", root / "shared"
            expected = [
                make_descriptor(user, "1.2.0"),
                make_descriptor(user, "2.0.0-rc.1+build.01"),
                make_descriptor(shared, "9.0.0"),
            ]
            make_descriptor(user, ".installing")
            make_descriptor(user, "2.0.0-01")
            make_descriptor(user, "2.0.0", tool="org.example.Upper")
            make_descriptor(user, "2.1.0", name="OSTF-TOOL.JSON")
            make_descriptor(user / "more" / "depth", "3.0.0")
            incomplete = user / TOOL / "4.0.0"
            incomplete.mkdir()
            (incomplete / "tool-executable").write_bytes(b"placeholder executable")
            results = scan_roots([root / "missing", user, user / ".", shared])
            self.assertEqual([row["descriptor"] for row in results["candidates"]], [str(p.resolve()) for p in expected])
            self.assertEqual([row["rootRank"] for row in results["candidates"]], [1, 1, 3])
            self.assertEqual(results["diagnostics"], [])

    def test_invalid_descriptors_do_not_stop_the_scan(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            bad = {
                "1.0.0": b'{"manifestVersion": 1, "toolId": "org.example.velocity", "version": "1.9.0"}',
                "1.1.0": b'{"manifestVersion": 2, "toolId": "org.example.velocity", "version": "1.1.0"}',
                "1.2.0": b'{"manifestVersion": 1, "manifestVersion": 1}',
                "1.3.0": b"\xff",
                "1.4.0": b" " * (MANIFEST_LIMIT + 1),
            }
            invalid = [make_descriptor(root, version, source=source) for version, source in bad.items()]
            good = json.dumps({"manifestVersion": 1, "toolId": TOOL, "version": "2.0.0"}).encode()
            boundary = make_descriptor(root, "2.0.0", source=good.ljust(MANIFEST_LIMIT))
            results = scan_roots([root])
            self.assertEqual([row["descriptor"] for row in results["candidates"]], [str(boundary.resolve())])
            self.assertEqual([(row["path"], row["reason"]) for row in results["diagnostics"]],
                             [(str(path.resolve()), "invalid-descriptor") for path in invalid])

    def test_non_directory_root_reports_diagnostic_and_continues(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            bad = root / "file"
            bad.touch()
            make_descriptor(root / "valid", "1.0.0")
            results = scan_roots([bad, root / "valid"])
            self.assertEqual([row["rootRank"] for row in results["candidates"]], [1])
            self.assertEqual(results["diagnostics"][0]["reason"], "unreadable-directory")

    def test_relative_root_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "absolute search root"):
            scan_roots(["relative"])

    def test_resolved_root_alias_and_linked_child_descriptors(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            actual = root / "actual"
            good = make_descriptor(actual, "1.0.0")
            linked = actual / TOOL / "2.0.0" / MANIFEST
            linked.parent.mkdir()
            try:
                (root / "alias").symlink_to(actual, target_is_directory=True)
                linked.symlink_to(good)
            except OSError as error:
                self.skipTest(f"Creating test symbolic links is unavailable: {error}")
            results = scan_roots([root / "alias", actual])
            self.assertEqual([row["rootRank"] for row in results["candidates"]], [0])
            self.assertEqual([row["reason"] for row in results["diagnostics"]], ["linked-entry"])

            manifest = make_target_descriptor(root / "target", "3.0.0", entries=[entry()])
            executable = manifest.parent / "bin" / "velocity-editor"
            executable.parent.mkdir()
            executable.symlink_to(good)
            results = scan_roots([root / "target"], target=TARGET)
            self.assertEqual(results["candidates"], [])
            self.assertEqual([row["reason"] for row in results["diagnostics"]], ["linked-entry", "invalid-descriptor"])


if __name__ == "__main__":
    unittest.main()
