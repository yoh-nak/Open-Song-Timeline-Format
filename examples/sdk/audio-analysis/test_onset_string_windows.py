# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_string_windows import RATE, compare, summarize


class WindowTests(unittest.TestCase):
    def test_cutoff(self):
        for hz in (110,440,1800):
            x = [math.sin(2*math.pi*hz*i/RATE) for i in range(6000)]
            m = compare(x,3000)
            for key in ("base","long","low","both"):
                self.assertEqual(m[key]["complete"],hz==440 or (hz==110 and key in ("low","both")))
                if m[key]["complete"]:
                    for w in m[key]["windows"]:
                        self.assertAlmostEqual(w["dominantHz"],hz,delta=1)

    def test_silence(self):
        x = [0.0]*6000
        m = compare(x,3000)
        self.assertFalse(m["fallback"]["complete"])
        self.assertEqual(m["fallback"]["selected"],"both")
        with self.assertRaises(ValueError):
            compare(x,2500)

    @unittest.skipUnless(os.getenv("OSTF_WINDOW_REPORT"),"run onset_string_windows.py first")
    def test_report(self):
        d = json.loads(Path(os.environ["OSTF_WINDOW_REPORT"]).read_text())
        items = [c for r in d["recordings"] for c in r["candidates"]]
        self.assertEqual(len(items),77)
        self.assertEqual(summarize(items),d["overall"])
        for key,expected in zip(("base","low","long","both","fallback"),
                                ((32,0,0,20),(56,24,0,28),(33,5,4,19),(58,27,1,39),(59,27,0,31))):
            self.assertEqual(tuple(d["overall"][key][k] for k in ("complete","gained","lost","common")),expected)
        for c in items:
            m = c["methods"]
            selected = "low" if all(m["low"]["windows"]) else "both"
            self.assertEqual(m["fallback"]["selected"],selected)
            self.assertEqual(m["fallback"]["complete"],all(m[selected]["windows"]))
            self.assertEqual(m["fallback"]["common"],m[selected]["common"])
        self.assertEqual(d["byReason"]["matched"]["fallback"]["complete"],12)
