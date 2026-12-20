# SPDX-License-Identifier: MIT
import math
import os
from pathlib import Path
import unittest

from onset_coincidence import GATES, coincidence, filter_peaks, study
from onset_phase import HOP, SIZE, evidence


class TestCoincidence(unittest.TestCase):
    def test_distinct_bins_and_shared_step(self):
        a = dict(bin=10, steps=[0.35, 0.0])
        b = dict(bin=20, steps=[0.0, 0.35])
        c = dict(bin=30, steps=[0.175, 0.0])
        self.assertFalse(coincidence([a, b], GATES["strict"])["passes"])
        self.assertFalse(coincidence([a, a], GATES["strict"])["passes"])
        self.assertFalse(coincidence([a, c], GATES["strict"])["passes"])
        self.assertEqual(coincidence([a, c], GATES["relaxed"]),
                         dict(bins=[[10, 30], []], passes=True))
        self.assertFalse(coincidence([], GATES["relaxed"])["passes"])

    def test_opt_in_evidence(self):
        peak = 4*HOP
        def signal(jump):
            angles = [2*math.pi*10*i/SIZE+(jump if i >= peak else 0) for i in range(8*HOP)]
            return [0.5*math.cos(t)+0.2*math.cos(2*t) for t in angles]
        for jump in (0, 1.2):
            samples = signal(jump)
            old = evidence(samples, peak)
            detail = evidence(samples, peak, include_steps=True)
            self.assertEqual(coincidence(detail["partials"], GATES["strict"])["passes"], bool(jump))
            for p in detail["partials"]:
                self.assertEqual(max(p.pop("steps")), p["radians"])
            self.assertEqual(detail, old)

    def test_control_and_original_selection(self):
        def peak(frame, steps):
            return dict(frame=frame, evidence=dict(radians=max(steps), partials=[
                dict(bin=10, steps=[steps[0], 0]), dict(bin=20, steps=[steps[1], 0])]))
        data = dict(base=[0], additions=dict(phase=[10, 20]), candidates=[
            peak(10, [0.6, 0.0]), peak(20, [0.4, 0.4]), peak(30, [1, 1])])
        result = filter_peaks(data)
        self.assertEqual(result["additions"]["strict"], [20])
        self.assertEqual(result["additions"]["strictControl"], [10])
        self.assertEqual(result["additions"]["phase"], [10, 20])
        self.assertNotIn("coincidence", data["candidates"][0])

    @unittest.skipUnless(os.getenv("OSTF_MUSICNET"), "requires the four phase recordings")
    def test_recordings(self):
        report = study(Path(os.environ["OSTF_MUSICNET"]))
        summary = report["overall"][1]
        self.assertEqual(summary["repeats"], 19)
        for name, counts in (("phase", (211, 72, 16)), ("strict", (208, 63, 16)),
                             ("relaxed", (211, 66, 16)), ("relaxedControl", (208, 69, 16))):
            self.assertEqual(tuple(summary[name][key] for key in ("tp", "fp", "matches")), counts)
        for row in report["recordings"]:
            additions = row["additions"]
            for prior, current in zip(row["methods"]["phase"]["scores"],
                                      row["methods"]["relaxed"]["scores"], strict=True):
                self.assertEqual(prior["pairs"], current["pairs"])
            self.assertTrue(set(additions["strict"]) <= set(additions["relaxed"]) <= set(additions["phase"]))
            for key in GATES:
                self.assertEqual(len(additions[key]), len(additions[key+"Control"]))
                for score in row["methods"][key]["scores"]:
                    self.assertEqual(score["tp"]+score["fn"], len(row["reference"]))
        for score in report["overall"]:
            for key in GATES:
                method = score[key]
                self.assertEqual(method["matches"], score["phase"]["matches"]-
                                 method["lostVsPhase"]+method["gainedVsPhase"])
