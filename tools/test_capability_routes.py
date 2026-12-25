from dataclasses import replace
import json
import unittest
from unittest.mock import patch

import capability_routes as cr


class Registration(unittest.TestCase):
    def setUp(self):
        data = cr.sdk.describe_capabilities()
        self.profile = cr.sdk.inspect_implementation_profile(data, len(data))

    def test_version_boundary(self):
        reader = replace(cr.LOCAL[-1], source=("OSTF", "6.0.0"))
        self.assertFalse(cr.registry(self.profile, [reader]))
        self.assertFalse(list(cr.routes({reader.feature: reader}, cr.CORE, cr.NOTES)))

    def test_missing_dependency_or_feature(self):
        claim = next(c for c in self.profile["claims"] if c["id"] == cr.LOCAL[0].claim)
        claim["dependencyIds"] = ("missing",)
        self.assertEqual(len(cr.registry(self.profile)), 1)
        claim.update(dependencyIds=(), featureIds=("lite.expand",))
        self.assertNotIn("lite.collapse", cr.registry(self.profile))

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            cr.registry(self.profile, cr.LOCAL * 2)

    def test_order_and_cycle_bound(self):
        available = cr.registry(self.profile, reversed(cr.LOCAL))
        self.assertEqual(list(cr.routes(available, cr.LITE, cr.NOTES)),
                         [tuple(s.feature for s in cr.LOCAL), (cr.LOCAL[-1].feature,)])
        self.assertFalse(list(cr.routes(available, cr.LITE, ("unknown", "1"))))


class Integration(unittest.TestCase):
    def test_authored_windows(self):
        fixture = json.loads((cr.ROOT / "sdk/fixtures/lite-note-window.json").read_bytes())
        original = cr.SAMPLE.read_bytes()
        for case in fixture["cases"]:
            if "rows" not in case or "input" in case:
                continue
            with self.subTest(case=case):
                source = bytearray(original)
                report = cr.probe(source, tuple(case["range"]))
                self.assertEqual(source, original)
                self.assertTrue(report["agree"])
                self.assertEqual(len(report["runs"]), 2)
                for run in report["runs"]:
                    self.assertEqual(run["rows"], [fixture["rows"][i] for i in case["rows"]])
                    previous = cr.digest(original)
                    for step in run["steps"]:
                        self.assertEqual(step["inputSha256"], previous)
                        previous = step["outputSha256"]

    def test_no_partial_success(self):
        with patch.object(cr, "registry", return_value={cr.LOCAL[-1].feature: cr.LOCAL[-1]}):
            with self.assertRaisesRegex(ValueError, "composed"):
                cr.probe(cr.SAMPLE.read_bytes(), (0, 1))

    def test_disagreement(self):
        reader = cr.LOCAL[-1]
        calls = iter([b"[]", b"[[1]]"])
        adapters = (*cr.LOCAL[:2], replace(reader, process=lambda *_: next(calls)))
        with patch.object(cr, "registry", return_value={s.feature: s for s in adapters}):
            self.assertFalse(cr.probe(cr.SAMPLE.read_bytes(), (0, 1))["agree"])

    def test_limits_and_bad_source(self):
        with self.assertRaisesRegex(ValueError, "byte limit"):
            cr.probe(bytes(cr.MAX_BYTES + 1), (0, 1))
        with self.assertRaises(cr.sdk.SdkError):
            cr.probe(b"{}", (0, 1))
