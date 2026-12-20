# SPDX-License-Identifier: MIT
import math
import os
from pathlib import Path
import unittest

from onset_harmonics import (END, FIRST, HOP, LAST, RATE, SHIFT, classify, continuity,
                             partials, reference, study)


def tone(before, after, harmonic=0.3):
    result = []
    for i in range(-6*HOP, 6*HOP):
        phase = 2*math.pi*(before if i < 0 else after)*i/RATE
        result.append(0.5*(math.sin(phase)+harmonic*math.sin(2*phase)))
    return result


class TestHarmonics(unittest.TestCase):
    def test_continuous_and_changed(self):
        peak = 6*HOP
        stable = continuity(tone(440, 440), peak)
        self.assertEqual(stable["state"], "continuous")
        self.assertIn(2, stable["common"])
        self.assertLess(stable["spreadCents"], 5)
        self.assertEqual(continuity(tone(440, 660), peak)["state"], "pitch-change")
        self.assertEqual(continuity(tone(440, 440, 0), peak)["state"], "insufficient")
        self.assertEqual(continuity([0.0]*(12*HOP), peak)["state"], "insufficient")
        with self.assertRaises(ValueError):
            partials([0.0]*1024, 0)

    def test_repeat_dip_and_scope(self):
        peak = 6*HOP
        samples = tone(440, 440)
        events = [dict(peak=END+peak, frame=END+peak+SHIFT, decision=kind)
                  for kind in ("persistent", "transient", "rejected")]
        self.assertEqual([e["suppressed"] for e in classify(samples, events, END)],
                         [False, True, False])
        samples[peak-HOP:peak+HOP] = [0.0]*(2*HOP)
        result = classify(samples, events, END)[1]
        self.assertEqual(result["harmonic"]["state"], "level-dip")
        self.assertFalse(result["suppressed"])
        self.assertNotIn("suppressed", events[1])

    def test_reference_context(self):
        f = END+FIRST
        notes = [(f-20*HOP, f-10*HOP, 60), (f, f+15*HOP, 60), (f, f+HOP, 64),
                 (f+10*HOP, f+20*HOP, 60), (f+31*HOP, f+32*HOP, 60),
                 (END+LAST, END+LAST+HOP, 60)]
        self.assertEqual(reference(notes, END), [f, f+10*HOP])
        with self.assertRaises(ValueError):
            reference([(f, f, 60)], END)

    @unittest.skipUnless(os.getenv("OSTF_MUSICNET"), "requires the four harmonic study pairs")
    def test_recordings(self):
        report = study(Path(os.environ["OSTF_MUSICNET"]))
        self.assertEqual(report["processed"], [48*RATE, 60*RATE])
        self.assertEqual(len(report["recordings"]), 4)
        score = report["overall"][1]
        self.assertEqual((score["repeatStarts"], score["guarded"]["repeatMatches"], score["repeatLost"]),
                         (9, 6, 0))
        for name, expected in (("combined", (232, 41, 48)), ("guarded", (232, 37, 48))):
            self.assertEqual(tuple(score[name][k] for k in ("tp", "fp", "fn")), expected)
        for row in report["recordings"]:
            events = row["events"]
            self.assertTrue(set(row["repeats"]) <= set(row["reference"]))
            removed = {e["frame"] for e in events if e["suppressed"]}
            original, guarded = (set(row["methods"][k]["detected"]) for k in ("combined", "guarded"))
            self.assertEqual(guarded, original-removed)
        for i, score in enumerate(report["overall"]):
            for method in ("combined", "guarded"):
                for key in ("tp", "fp", "fn", "repeatMatches"):
                    self.assertEqual(score[method][key], sum(v[i][method][key]
                                                           for v in report["byInstrument"].values()))
