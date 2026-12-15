# SPDX-License-Identifier: MIT

import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from unittest import TestCase

from archive_edit_profile import assess, profile_for_host


class ArchiveEditProfileTests(TestCase):
    def setUp(self):
        self.profile = profile_for_host(
            {"id": "org.example.host", "name": "Reference host", "version": "1.0.0"},
            ["edit-transaction", "standalone-ostfp-export"],
        )

    def resolve(self, *, mode="standalone-export", size=4000, offer="standalone-export"):
        return assess(json.dumps(self.profile).encode(), offer, mode, size)

    def test_bounded_offer_requires_operation_specific_host_check(self):
        result = self.resolve()
        self.assertEqual(result["profileStatus"], "unknown")
        self.assertEqual(result["status"], "requires-live-check")
        self.assertEqual({finding["code"] for finding in result["findings"]},
                         {"bounded-claim-scope", "feature-semantics-unchecked"})

    def test_does_not_treat_a_write_offer_as_an_embedded_edit(self):
        self.assertEqual(self.resolve(mode="embedded-project")["status"], "refused")
        self.assertEqual(self.resolve(offer="embedded-project")["findings"][0]["code"], "offer-not-in-profile")

    def test_missing_size_or_feature_does_not_pass(self):
        claim = self.profile["claims"][0]
        self.assertEqual(self.resolve(size=1_000_001)["status"], "refused")
        del claim["limits"]
        self.assertEqual(self.resolve()["status"], "refused")
        claim["limits"] = {"maxProjectBytes": 1_000_000}
        claim["featureIds"] = []
        result = self.resolve()
        self.assertEqual(result["status"], "refused")
        self.assertIn("feature-not-declared", {item["code"] for item in result["findings"]})

    def test_unknown_dependency_does_not_defer_as_an_operation_check(self):
        self.profile["dependencies"] = [{"id": "host", "kind": "environment",
                                         "identifier": "org.example.native-host", "availability": "unknown"}]
        self.profile["offers"][0]["dependencyIds"] = ["host"]
        result = self.resolve()
        self.assertEqual(result["status"], "refused")
        self.assertIn("dependency-availability-unknown", {item["code"] for item in result["findings"]})

    def test_guarded_profile_requires_the_specific_feature(self):
        implementation = self.profile["implementation"]
        legacy = ["edit-transaction", "project-owned-ostfp", "shared-archive-note-undo"]
        plain = profile_for_host(implementation, legacy)
        guarded = profile_for_host(implementation, [*legacy, "native-revision-guard"])
        for profile, expected in ((plain, "refused"), (guarded, "requires-live-check")):
            with self.subTest(expected=expected):
                result = assess(json.dumps(profile).encode(), "embedded-project", "embedded-project", 4000,
                                require_native_revision_guard=True)
                self.assertEqual(result["status"], expected)

    def test_generic_findings_match_javascript(self):
        adapter = Path(__file__).with_name("reference-sdk.mjs").resolve().as_uri()
        with TemporaryDirectory() as directory:
            profile = Path(directory) / "host.json"
            profile.write_text(json.dumps(self.profile), encoding="utf-8")
            with_cases = [self.resolve(), self.resolve(mode="embedded-project"), self.resolve(size=1_000_001)]
            js = """
import { readFile } from "node:fs/promises";
const { sdkModule } = await import(process.argv[1]);
const sdk = await import(sdkModule("index.js"));
const profile = await readFile(process.argv[2]);
for (const row of JSON.parse(process.argv[3])) {
  const result = sdk.checkImplementationOffer(profile, 1000000, row.offerId, row.request);
  console.log(JSON.stringify({ status: result.status, findings: result.findings }));
}
"""
            lines = subprocess.check_output(
                ["node", "--input-type=module", "-e", js, adapter, str(profile), json.dumps(with_cases)], timeout=15,
            ).splitlines()
        self.assertEqual([json.loads(line) for line in lines],
                         [{"status": row["profileStatus"], "findings": row["findings"]} for row in with_cases])
