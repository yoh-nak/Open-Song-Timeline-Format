from dataclasses import replace
from io import BytesIO
import json
import unittest
from unittest.mock import patch
from zipfile import ZipFile

import check_route_dependencies as deps


class Reuse(unittest.TestCase):
    def setUp(self):
        self.snapshot = deps.Snapshot("1.4.0", "project", "zip", "score",
                                      (("score.ostf", "score"),), "analysis/1")

    def test_scope(self):
        for edit in (dict(project="another"), dict(edition="2.0.0"), dict(analysis="analysis/2")):
            self.assertFalse(deps.compare(self.snapshot, replace(self.snapshot, **edit))["reusable"])

    def test_member_add_remove(self):
        other = replace(self.snapshot, members=self.snapshot.members + (("extra", "other"),))
        for a, b in ((self.snapshot, other), (other, self.snapshot)):
            result = deps.compare(a, b)
            self.assertEqual(result["changedMembers"], ["extra"])
            self.assertFalse(result["reusable"])

    def test_missing_scope_and_unknown_edition(self):
        for version, scope in (("1.4.0", ""), ("1.5.0", "test")):
            with self.assertRaises(ValueError):
                deps.capture(b"", version, scope)


class PackageChecks(unittest.TestCase):
    def test_all_cases(self):
        report = deps.audit()
        self.assertTrue(report["passed"])
        self.assertEqual(len(report["results"]), 9)
        self.assertEqual(sum(r["reusable"] for r in report["results"]), 3)
        self.assertEqual([r["samples"] for r in report["measurements"]], [48000, 1508])
        for result in report["results"]:
            if result["change"] == "audio":
                self.assertTrue({"production.json", "dsp.json", "manifest.json"} <= set(result["changedMembers"]))

    def test_invalid_audio_digest_never_hits_cache(self):
        for path, version, changes in deps.CASES:
            if "audio" not in changes:
                continue
            data = (deps.cr.ROOT / path).read_bytes()
            prior, _ = deps.measure(data, version)
            with ZipFile(BytesIO(data)) as z:
                members = {p: z.read(p) for p in z.namelist()}
            wav, = [p for p in members if p.endswith(".wav")]
            members[wav] = members[wav][:-1] + bytes([members[wav][-1] ^ 1])
            with self.assertRaises(deps.cr.sdk.SdkError):
                deps.measure(deps.pack(members), version, prior)

    def test_stale_production_pin(self):
        path, version, _ = deps.CASES[1]
        data = (deps.cr.ROOT / path).read_bytes()
        with ZipFile(BytesIO(deps.variant(data, "audio"))) as z:
            members = {p: z.read(p) for p in z.namelist()}
        with ZipFile(BytesIO(data)) as z:
            members["dsp.json"] = z.read("dsp.json")
        manifest = json.loads(members["manifest.json"])
        dsp, = [d for d in manifest["documents"] if d["role"] == "dsp"]
        dsp["sha256"] = deps.cr.digest(members["dsp.json"])
        members["manifest.json"] = deps.encode(manifest)
        with self.assertRaises(deps.cr.sdk.SdkError):
            deps.capture(deps.pack(members), version, "test")

    def test_repack_skips_decoder_and_keeps_archive_identity(self):
        path, version, _ = deps.CASES[2]
        data = (deps.cr.ROOT / path).read_bytes()
        prior, _ = deps.measure(data, version)
        with patch.object(deps.wave, "open", side_effect=AssertionError):
            current, action = deps.measure(deps.variant(data, "repack"), version, prior)
        self.assertEqual(action, "reuse")
        self.assertNotEqual(current.snapshot.archive, prior.snapshot.archive)
        self.assertEqual(current.sum_squares, prior.sum_squares)
