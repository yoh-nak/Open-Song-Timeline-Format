# SPDX-License-Identifier: MIT
import os
from pathlib import Path
import unittest

from onset_envelope import END, METHODS, RATE, audit, level_context, select, study


class TestEnvelope(unittest.TestCase):
    def test_source_frames_and_states(self):
        for rate in (24000, 44100, 48000):
            hop = rate//100
            for before, after, state in ((0, 0, "quiet"), (0.1, 0.2, "rising"),
                                          (0.2, 0.1, "decaying"), (0.2, 0.2, "steady")):
                samples = [before]*(3*hop)+[0.9 if before else 0]*(2*hop)+[after]*(3*hop)
                level = level_context(samples, 37+4*hop, rate, start=37)
                self.assertEqual(level["frames"], [37, 37+8*hop])
                self.assertEqual(level["state"], state)
                self.assertIsNone(level["confidence"])
                if state == "decaying":
                    self.assertAlmostEqual(level["changeDb"], -6.0206, places=4)

    def test_bounds(self):
        for samples, frame, rate in (([], 0, RATE), ([0]*3840, 1920, 32000),
                                      ([float("nan")]*3840, 1920, 48000),
                                      ([0]*3839, 1920, 48000), ([0]*3840, 1919, 48000)):
            with self.assertRaises(ValueError):
                level_context(samples, frame, rate)

    def test_edge_exception_and_base(self):
        hop = RATE//100
        frame = END+4*hop
        analysis = dict(base=[END+1], candidates=[dict(frame=frame)], additions=dict(phase=[frame]))
        samples = [0.5]*(4*hop)+[0.1, -0.1]*(2*hop)
        output = select(analysis, samples, END)
        self.assertEqual(output["base"], [END+1])
        self.assertEqual(output["additions"]["level"], [])
        self.assertEqual(output["additions"]["withEdge"], [frame])
        self.assertNotIn("context", analysis["candidates"][0])

    def test_annotation_context(self):
        candidates = [dict(frame=f, context=dict(state="steady")) for f in (0, 2205, 2206, 9000)]
        phase = dict(scores=[{}, dict(pairs=[(0, 0)])])
        rows = audit(candidates, [(0, 9000, 60)], phase)
        self.assertEqual([e["category"] for e in rows],
                         ["matched", "near-start", "inside-note", "outside-note"])

    @unittest.skipUnless(os.getenv("OSTF_BALANCED_MUSICNET"), "requires six piano pairs")
    def test_recordings(self):
        report = study(Path(os.environ["OSTF_BALANCED_MUSICNET"]))
        summary = report["overall"][1]
        self.assertEqual(summary["phaseAdditions"]["decaying"], dict(paired=2, unpaired=5))
        self.assertEqual(summary["level"]["lostRepeatsVsPhase"], 0)
        self.assertEqual((summary["level"]["tp"], summary["level"]["fp"]), (228, 163))
        for row in report["recordings"]:
            self.assertGreaterEqual(abs(row["processed"][0]-row["take"]["startSeconds"]*RATE), END)
            added = row["additions"]
            self.assertTrue(set(added["riseOnly"]) <= set(added["level"]) <=
                            set(added["withEdge"]) <= set(added["phase"]))
            for name in METHODS:
                self.assertEqual(row["methods"][name]["detected"], sorted(row["base"]+added[name]))
        for entry in report["overall"]:
            self.assertEqual(sum(sum(v.values()) for v in entry["phaseAdditions"].values()),
                             sum(len(row["candidates"]) for row in report["recordings"]))
            for name in METHODS:
                m = entry[name]
                self.assertEqual(m["tp"], entry["phase"]["tp"]-m["lostStartsVsPhase"]+
                                 m["gainedStartsVsPhase"])
