import json
import unittest
from unittest.mock import patch

import capability_routes as cr
import check_route_timing as timing
from compare_route_timing import compare, delayed_reader


def refuse(data, window):
    raise cr.sdk.SdkError("SDK.RESOURCE_LIMIT", "private exception text")


class Diagnostics(unittest.TestCase):
    def setUp(self):
        self.source = (cr.ROOT / "sdk/fixtures/routes-five.ostfl").read_bytes()
        self.window = (2400, 2592)

    def test_sdk_failure_retains_direct_route(self):
        overrides = {"lite.collapse": refuse}
        with self.assertRaises(cr.sdk.SdkError):
            cr.probe(self.source, self.window, overrides=overrides)
        result = timing.assess(self.source, self.window, overrides)
        self.assertFalse(result["passed"])
        self.assertIsNone(result["routeAgreement"])
        self.assertEqual((result["checks"], result["checkpoints"]), (1, 2))
        failure, = result["failures"]
        self.assertEqual((failure["phase"], failure["code"]), ("execute", "SDK.RESOURCE_LIMIT"))
        self.assertEqual(failure["step"]["feature"], "lite.collapse")
        expanded = cr.LOCAL[0].process(self.source, self.window)
        self.assertEqual(failure["step"]["inputSha256"], cr.digest(expanded))
        self.assertNotIn("outputSha256", failure["step"])
        self.assertNotIn("private exception text", json.dumps(result))

    def test_unreadable_intermediate(self):
        result = timing.assess(self.source, self.window, {"lite.expand": lambda *_: b"{"})
        failure, = result["failures"]
        self.assertEqual(failure["phase"], "evaluate")
        self.assertEqual(failure["step"]["outputSha256"], cr.digest(b"{"))
        self.assertEqual(result["checkpoints"], 1)

    def test_divergence_before_failure(self):
        def drift(data, window):
            core = json.loads(cr.LOCAL[0].process(data, window))
            core["tracks"][0]["clips"][1]["notes"][0]["start"] += 1
            return json.dumps(core).encode()

        result = timing.assess(self.source, self.window, {"lite.expand": drift, "lite.collapse": refuse})
        finding, = result["findings"]
        self.assertEqual(finding["firstDivergence"]["feature"], "lite.expand")
        self.assertIsNone(finding["observed"])
        self.assertFalse(finding["finalMatches"])
        self.assertEqual(len(result["failures"]), 1)

    def test_output_limit(self):
        result = timing.assess(self.source, self.window, {"lite.expand": lambda *_: bytes(cr.MAX_BYTES + 1)})
        self.assertEqual(result["failures"][0]["phase"], "output")
        self.assertFalse(result["passed"])


class Comparison(unittest.TestCase):
    def setUp(self):
        self.delayed = {cr.LOCAL[-1].feature: delayed_reader}

    def test_resolved_and_unchanged(self):
        result = compare(self.delayed, {})
        self.assertEqual(result["decision"], "review")
        self.assertEqual(len(result["changes"]), 12)
        self.assertEqual(result["candidate"]["checkpoints"], 72)
        self.assertEqual(compare({}, {})["decision"], "no-measured-gain")

    def test_regression(self):
        result = compare({}, self.delayed)
        self.assertEqual(result["decision"], "reject")
        self.assertEqual({x["outcome"] for x in result["changes"]}, {"regressed"})

    def test_incomplete(self):
        broken = {"lite.expand": refuse}
        baseline = compare(broken, {})
        self.assertEqual(baseline["decision"], "incomplete-baseline")
        self.assertEqual({x["outcome"] for x in baseline["changes"]}, {"incomplete"})
        result = compare({}, broken)
        self.assertEqual(result["decision"], "reject")
        self.assertEqual(result["candidate"]["failedRoutes"], 18)
        self.assertEqual(result["candidate"]["comparisons"], 18)

    def test_empty_suite(self):
        with patch.object(timing, "fixtures", return_value=()):
            with self.assertRaisesRegex(ValueError, "missing comparison"):
                compare({}, {})
