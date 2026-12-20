#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Regression checks for the source ZIP's adoption replay inputs."""

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZipFile

import package_source
from verify_edition_source import ADOPTION_SOURCE_MEMBERS, DETACHED_ADOPTION_MEMBERS, verify


class AdoptionSourceTest(unittest.TestCase):
    def test_archive_includes_generated_index_and_refuses_missing_replay_inputs(self):
        commit = "a" * 40
        baseline = b"pinned test fixture"
        files = dict.fromkeys(ADOPTION_SOURCE_MEMBERS | DETACHED_ADOPTION_MEMBERS, b"")
        inventories = {
            f"sdk/{path}FEATURES.tsv" for path in (
                "", "typescript/", "python/src/ostf_sdk/", "instrument-dsp/",
                "portable-dsp/", "source-separation/", "grouped-meter/", "score-layout/",
            )
        }
        files.update(dict.fromkeys(inventories, b"Feature\tDistribution\n"))
        npm = {"name": "ostf-sdk-development", "version": "1.0.0"}
        files.update({
            "baseline/test.zip": baseline,
            "baseline.lock.json": json.dumps({
                "archive": "baseline/test.zip", "byteLength": len(baseline),
                "sha256": package_source.sha(baseline),
            }).encode(),
            "registry/specification-plan.json": b'{"targetSpecificationVersion":"6.0.0"}',
            "sdk/typescript/package.json": json.dumps(npm).encode(),
            "sdk/typescript/package-lock.json": json.dumps({**npm, "packages": {"": npm}}).encode(),
            "sdk/python/pyproject.toml": b'[project]\nversion="1.0.0"\n',
            "sdk/SCOPE.json": b'{"sdkVersion":"1.0.0","pythonPackageVersion":"1.0.0"}',
            "spec/6.0/SPECIFICATION.md": b"",
            "examples/sdk/adoption-vectors.json": json.dumps({
                "version": 1, "offerWorkflows": "adoption-offer-workflows.json", "profile": {
                    "offerId": "fixture", "expectedStatus": "supported", "expectedFinding": "bounded-claim-scope",
                },
                "offlineDsp": {"cases": [{"project": "graph.ostfp", "output": [0.0]}]},
            }).encode(),
            "examples/sdk/graph.ostfp": b"",
            "examples/sdk/adoption-offer-workflows.json": (Path(__file__).resolve().parents[1]
                / "examples/sdk/adoption-offer-workflows.json").read_bytes(),
        })
        variants = {
            None: None,
            **{path: "Missing " + path for path in sorted(inventories)},
            "examples/sdk/tools-editing/host.py": "lacks SDK adoption inputs",
            "examples/sdk/graph.ostfp": "fixture project is missing",
            "examples/sdk/adoption-offer-workflows.json": "offer workflow fixture is missing",
            "examples/sdk/check-vst3-host-seek-master.py": "lacks detached adoption inputs",
        }
        for missing, error in variants.items():
            with self.subTest(missing=missing), TemporaryDirectory() as directory:
                tree = {key: value for key, value in files.items() if key != missing}
                log = StringIO()
                with (patch.object(package_source, "ROOT", Path(directory)),
                      patch.object(package_source, "committed_sources", return_value=(tree, dict.fromkeys(tree, 0o100644))),
                      patch.object(package_source.subprocess, "check_output", return_value=commit + "\n"),
                      redirect_stdout(log)):
                    if missing in inventories:
                        with self.assertRaisesRegex(ValueError, error):
                            package_source.package_edition()
                        continue
                    package_source.package_edition()
                output = Path(log.getvalue().strip())
                archive, = output.glob("*.zip")
                receipt = output / "source-package-receipt.json"
                with ZipFile(archive) as bundle:
                    index, = (name for name in bundle.namelist() if name.endswith("/FILE_INDEX.md"))
                    self.assertIn(b"docs/SDK_ADOPTION.md#replay-from-an-edition-source-zip", bundle.read(index))
                self.assertGreater(verify(archive, receipt, commit), 0)
                if error:
                    with self.assertRaisesRegex(ValueError, error):
                        verify(archive, receipt, commit, require_detached_adoption=True)
                    if missing == "examples/sdk/check-vst3-host-seek-master.py":
                        self.assertGreater(verify(archive, receipt, commit, require_adoption=True), 0)
                else:
                    extracted = output / "extracted"
                    with ZipFile(archive) as bundle:
                        bundle.extractall(extracted)
                    root, = extracted.iterdir()
                    self.assertGreater(verify(archive, receipt, commit, require_detached_adoption=True, extracted=root), 0)
                    (root / "examples/sdk/tools-editing/host.py").write_bytes(b"changed host")
                    with self.assertRaisesRegex(ValueError, "Extracted edition member differs"):
                        verify(archive, receipt, commit, require_adoption=True, extracted=root)


if __name__ == "__main__":
    unittest.main()
