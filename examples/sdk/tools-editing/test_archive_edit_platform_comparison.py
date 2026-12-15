# SPDX-License-Identifier: MIT

from io import BytesIO
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from unittest import TestCase
from zipfile import ZipFile, ZipInfo

from check import read_wire, sha256
from check_archive_edit_acceptance import capture, write_json
from compare_archive_edit_acceptance import compare_captures


class ArchiveEditPlatformComparisonTests(TestCase):
    def test_reproducible_content_and_platform_scope(self):
        commit = "a" * 40
        with TemporaryDirectory(prefix="ostf-archive-compare-") as location:
            root = Path(location)
            measured = root / "measured"
            capture(measured, commit)
            control = root / "synthetic-control"
            shutil.copytree(measured, control)
            environment_path = control / "environment.json"
            environment = read_wire(environment_path.read_bytes())
            actual = environment["os"]
            test_label = "Darwin" if actual != "Darwin" else "Linux"
            environment["os"] = test_label
            # Exercise a different ZIP envelope without claiming a second OS was run.
            source_path = control / "source.ostfp"
            original = source_path.read_bytes()
            repacked = BytesIO()
            with ZipFile(BytesIO(original)) as source, ZipFile(repacked, "w") as target:
                for name in source.namelist():
                    target.writestr(ZipInfo(name, (2001, 1, 1, 0, 0, 0)), source.read(name))
            replacement = repacked.getvalue()
            self.assertNotEqual(original, replacement)
            source_path.write_bytes(replacement)
            report_path = control / "report.json"
            report = read_wire(report_path.read_bytes())
            report["sourceSha256"] = sha256(replacement)
            write_json(report_path, report)
            environment["reportSha256"] = sha256(report_path.read_bytes())
            write_json(environment_path, environment)
            for mode in report["modes"]:
                binding_path = control / mode / "tool-preview" / "archive-apply-binding.json"
                binding = read_wire(binding_path.read_bytes())
                binding["preflight"]["source"]["packageSha256"] = report["sourceSha256"]
                write_json(binding_path, binding)

            inputs = [(actual, measured), (test_label, control)]
            matched = compare_captures(inputs, commit)
            self.assertEqual(matched["comparison"], {"parsedManifests": "equal", "otherMemberBytes": "equal"})
            self.assertNotEqual(matched["captures"][actual]["sourceSha256"],
                                matched["captures"][test_label]["sourceSha256"])
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                compare_captures([(actual, measured), (actual, measured)], commit)
            with self.assertRaisesRegex(ValueError, "environment does not match"):
                compare_captures([(test_label, measured), (actual, control)], commit)
            with self.assertRaisesRegex(ValueError, "different source commit"):
                compare_captures(inputs, "b" * 40)

            changed = control / "standalone-export" / "standalone.ostfp"
            changed.write_bytes(original)
            with self.assertRaises(AssertionError):
                compare_captures(inputs, commit)
