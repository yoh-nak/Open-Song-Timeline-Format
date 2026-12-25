from dataclasses import replace
import json
import unittest
from unittest.mock import patch

import check_route_timing as check
from lite_timing_oracle import expected_rows, ticks


class Oracle(unittest.TestCase):
    def test_exact_units(self):
        self.assertEqual(ticks([2, 6]), 320)
        self.assertEqual(ticks([1, 960]), 1)
        for value in ([7, 7], [1, 0], -0.1, True):
            with self.assertRaises(ValueError):
                ticks(value)

    def test_boundaries(self):
        data = (check.cr.ROOT / "sdk/fixtures/routes-seven.ostfl").read_bytes()
        self.assertEqual(expected_rows(data, (10079, 10080)),
                         [["lite.note.2.1", "lite.clip.2", 10079, 10080, 84, 1]])
        self.assertEqual(expected_rows(data, (6721, 6721)), [])
        self.assertEqual([r[0] for r in expected_rows(data, (6720, 7040))],
                         ["lite.note.2.2", "lite.note.2.3"])


class Audit(unittest.TestCase):
    def test_both_routes(self):
        report = check.audit()
        self.assertTrue(report["passed"])
        self.assertEqual((report["windows"], report["comparisons"]), (18, 36))

        self.assertEqual(report["checkpoints"], 72)

    def inject(self, stage, change, restore=False):
        data = (check.cr.ROOT / "sdk/fixtures/routes-five.ostfl").read_bytes()
        adapters = list(check.cr.LOCAL)
        original = adapters[stage]

        def faulty(source, window):
            result = json.loads(original.process(source, window))
            change(result)
            return json.dumps(result).encode()

        adapters[stage] = replace(original, process=faulty)
        if restore:
            adapters[1] = replace(adapters[1], process=lambda *_: data)
        with patch.object(check.cr, "registry", return_value={a.feature: a for a in adapters}):
            return check.assess(data, (2400, 2592))

    def test_common_error(self):
        def shift(rows):
            rows[0][2] += 1

        result = self.inject(2, shift)
        self.assertTrue(result["routeAgreement"])
        self.assertFalse(result["passed"])
        self.assertEqual(len(result["findings"]), 2)
        for finding in result["findings"]:
            self.assertEqual(finding["expected"][0][2], 2400)
            self.assertEqual(finding["observed"][0][2], 2401)
            self.assertEqual(finding["firstDivergence"]["feature"], check.cr.LOCAL[2].feature)

    def test_expansion_then_recovery(self):
        def shift(core):
            core["tracks"][0]["clips"][1]["notes"][0]["start"] = 1

        for restore in (False, True):
            result = self.inject(0, shift, restore)
            self.assertFalse(result["passed"])
            self.assertEqual(result["routeAgreement"], restore)
            finding, = result["findings"]
            self.assertEqual(finding["finalMatches"], restore)
            first = finding["firstDivergence"]
            self.assertEqual(first["feature"], "lite.expand")
            self.assertEqual(first["evaluation"], dict(row=0, field="startTick",
                                                       expected=2400, observed=2401))
            self.assertEqual(finding["candidate"]["kind"], "review-only")
            self.assertEqual(finding["candidate"]["regressionTarget"],
                             dict(noteId="lite.note.2.1", clipId="lite.clip.2", field="startTick",
                                  expectedTick=2400, errorTicks=1))

    def test_collapse(self):
        def shift(lite):
            lite["sections"][1]["notes"][0]["at"] = [1, 960]

        result = self.inject(1, shift)
        finding, = result["findings"]
        self.assertEqual(finding["candidate"]["feature"], "lite.collapse")
        self.assertFalse(finding["finalMatches"])

    def test_missing_row(self):
        result = self.inject(2, lambda rows: rows.clear())
        self.assertEqual(result["findings"][0]["firstDivergence"]["evaluation"]["field"], "count")
        self.assertNotIn("regressionTarget", result["findings"][0]["candidate"])
