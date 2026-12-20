# SPDX-License-Identifier: MIT
import os
from pathlib import Path
import unittest

from onset_transient import (CELL, END, FIRST, GATE, HOP, SHIFT, SHORT, aggregate,
                             compare, rescue, study, transient)


class TestTransient(unittest.TestCase):
    def test_peak_and_context(self):
        peak = 10*CELL
        samples = [0.0]*(20*CELL)
        self.assertEqual(transient(samples, peak)["ratio"], 0)
        samples[peak] = 0.5
        event = dict(peak=END+peak, frame=END+peak+SHIFT, persistence=0)
        result, = rescue(samples, [event], END)
        self.assertEqual(result["decision"], "transient")
        self.assertEqual(result["frame"], event["frame"])
        self.assertNotIn("decision", event)
        for i in (6*CELL, len(samples)-6*CELL+1):
            with self.assertRaises(ValueError):
                transient(samples, i)

    def test_steady_and_persistent(self):
        peak = 10*CELL
        samples = [0.5, -0.5]*(10*CELL)
        self.assertEqual(transient(samples, peak)["ratio"], 1)
        events = [dict(peak=peak, persistence=p) for p in (0, GATE)]
        self.assertEqual([e["decision"] for e in rescue(samples, events, 0)],
                         ["rejected", "persistent"])

    def test_short_boundary_and_rematching(self):
        f = END+FIRST
        labels = {f: SHORT, f+20*HOP: SHORT+1}
        events = [dict(peak=x-SHIFT, decision="transient") for x in labels]
        row = compare(events, labels, END)
        self.assertEqual(row["changes"][1]["shortRecovered"], [f])
        self.assertEqual(aggregate([row, row])[1]["shortRecovered"], 2)
        self.assertEqual(aggregate([row, row])[1]["recovered"], 4)
        self.assertIsNone(aggregate([])[0]["combined"]["f1"])
        events = [dict(peak=f-SHIFT+HOP, decision="persistent"),
                  dict(peak=f-SHIFT, decision="transient")]
        row = compare(events, {f: SHORT}, END)
        self.assertEqual(row["changes"][1]["recovered"], [])
        self.assertEqual(row["methods"]["combined"]["scores"][1]["fp"], 1)

    @unittest.skipUnless(os.getenv("OSTF_MUSICNET"), "requires the new five pairs")
    def test_recordings(self):
        report = study(Path(os.environ["OSTF_MUSICNET"]))
        self.assertEqual(len(report["recordings"]), 5)
        summary = report["overall"][1]
        self.assertEqual([summary[k] for k in ("lost", "shortLost", "recovered", "shortRecovered")],
                         [10, 6, 5, 2])
        self.assertEqual([summary["combined"][k] for k in ("tp", "fp", "fn")], [272, 58, 93])
        self.assertEqual(report["overall"][0]["shortRecovered"], 0)
        for row in report["recordings"]:
            for i, change in enumerate(row["changes"]):
                self.assertTrue(set(change["shortRecovered"]) <= set(change["shortLost"]))
                ranked, kept, combined = (set(row["methods"][k]["detected"])
                                          for k in ("ranked", "persistent", "combined"))
                self.assertTrue(kept <= combined <= ranked)
        for i, score in enumerate(report["overall"]):
            self.assertEqual(score["combined"]["tp"], score["persistent"]["tp"]+
                             score["recovered"]+score["otherGains"]-score["displaced"])
            self.assertEqual(score["recovered"],
                             sum(group[i]["recovered"] for group in report["byInstrument"].values()))
