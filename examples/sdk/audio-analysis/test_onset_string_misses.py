# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_compare import HOP
from onset_string_misses import METHODS, evaluate, trace
from test_onset_instruments import match_count


EXPECTED = [{"matched":5,"rejected":11,"timing-candidate":6,"distant-rejection":2},
            {"matched":13,"rejected":11}]


def peak(position,stage="kept"):
    return dict(frame=position+HOP,peak=position+3*HOP,stage=stage,relativeHeight=1.1,
                blockedBy=None,position=position)


class StringMissTests(unittest.TestCase):
    def test_causes(self):
        def reason(peaks,pairs=()):
            return trace(10000,peaks,dict(toleranceFrames=882,pairs=pairs))["reason"]
        self.assertEqual(reason([]),"no-local-peak")
        self.assertEqual(reason([peak(14411)]),"no-local-peak")
        self.assertEqual(reason([peak(10883)]),"timing-candidate")
        self.assertEqual(reason([peak(10882)],[(10500,10882)]),"competing-start")
        self.assertEqual(reason([peak(10883)],[(11000,10883)]),"occupied-neighbor")
        self.assertEqual(reason([peak(14410,"spacing")]),"distant-rejection")
        self.assertEqual(reason([peak(10000,"spacing"),peak(11000)]),"rejected")

    def test_stage_replay(self):
        row = evaluate({},0,[10000,20000],[peak(10000,"below-threshold"),peak(20000),
                                          peak(30000,"spacing")],[10000])
        item = row["audits"][0]["starts"][0]
        self.assertEqual(item["matchedWith"],["below-threshold","allPeaks"])
        self.assertEqual(row["methods"]["spacing"]["scores"][0]["fp"],1)
        self.assertEqual(row["methods"]["advance"]["detected"],[20000])

    def test_validation(self):
        for peaks in ([peak(10000,"unknown")],[peak(10000)]*2,[peak(0)]):
            with self.assertRaises(ValueError):
                evaluate({},0,[10000],peaks,[10000])

    @unittest.skipUnless(os.getenv("OSTF_MISS_REPORT"),"run onset_string_misses.py first")
    def test_report(self):
        d = json.loads(Path(os.environ["OSTF_MISS_REPORT"]).read_text())
        self.assertEqual(d["contract"],"onset-string-misses/1")
        self.assertEqual(len(d["recordings"]),20)
        for row in d["recordings"]:
            for key in METHODS:
                result = row["methods"][key]
                for score in result["scores"]:
                    self.assertEqual(match_count(row["reference"],result["detected"],
                                                 score["toleranceFrames"]),score["tp"])
            for i,audit in enumerate(row["audits"]):
                self.assertEqual([item["reference"] for item in audit["starts"]],row["repeats"])
                matched = row["methods"]["advance"]["scores"][i]["repeatMatches"]
                self.assertEqual([e["reference"] for e in audit["starts"] if e["reason"]=="matched"],
                                 matched)
        for score,expected in zip(d["overall"],EXPECTED):
            self.assertEqual(score["reasons"],expected)
            self.assertEqual(sum(expected.values()),24)
        weak = d["overall"][0]["below-threshold"]
        self.assertEqual((weak["repeatsGainedVsAdvance"],weak["extraFpVsAdvance"]),(9,1697))
        self.assertEqual(d["overall"][1]["allPeaks"]["matches"],24)
