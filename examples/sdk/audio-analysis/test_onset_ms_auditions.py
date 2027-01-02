# SPDX-License-Identifier: MIT
from copy import deepcopy
import json
import math
import unittest

from onset_ms_alert_review import StereoAlertReview
from onset_ms_auditions import group_auditions
from onset_ms_correlation import LONG, matched


def capture(rate, size, source="take-A", start=9000, reason="stop"):
    t = StereoAlertReview(source, 500, 2, sample_rate=rate, windows=1)
    _, x, _ = next(matched(8130))
    a = x*5 + x[:137]
    b = [-v for v in x]*2 + x + [-v for v in x]*2 + x[:137]
    rows = [t.process(a[i:i+size], b[i:i+size], start+i) for i in range(0, len(a), size)]
    return rows + [t.reset(reason)]


class Auditions(unittest.TestCase):
    def test_blocks_and_ownership(self):
        for rate in (44100, 48000):
            rows = capture(rate, 6*LONG)
            before = deepcopy(rows)
            groups = group_auditions(iter(rows))
            self.assertEqual(rows, before)
            self.assertEqual([g["auditionFrames"] for g in groups],
                             [[9000, 13096], [15144, 19240]])
            for g, row in zip(groups, rows, strict=True):
                self.assertEqual(g["evidence"], row["intervals"])
                self.assertEqual(len(g["evidence"]), 4)
            self.assertEqual(json.loads(json.dumps(groups, allow_nan=False)), groups)
            for size in (64, 127, 2048, 4097):
                self.assertEqual(group_auditions(capture(rate, size)), groups)
            groups[0]["evidence"][0]["firstReadingFrames"].clear()
            self.assertEqual(rows, before)

    def test_transitive_overlap_and_touch(self):
        rows = capture(48000, 6*LONG)
        row = rows[0]
        # Synthetic interval geometry to exercise containment and chain overlap.
        template = row["intervals"][0]
        row["processedFrames"] = [9000, 9000+9*LONG]
        row["intervals"] = [dict(template, order=o, reviewFrames=[9000+a*LONG, 9000+b*LONG])
                            for a,b,o in [(4,6,7), (1,2,3), (0,3,1), (2,5,5), (6,8,3)]]
        groups = group_auditions([row])
        self.assertEqual([g["auditionFrames"] for g in groups],
                         [[9000, 9000+6*LONG], [9000+6*LONG, 9000+8*LONG]])
        self.assertEqual([e["order"] for e in groups[0]["evidence"]], [1,3,5,7])

    def test_staggered_bands(self):
        # Non-overlapping Hann probe bins, with a different inversion schedule per band.
        for rate in (44100, 48000):
            hz = 20 * rate / LONG
            waves = [[.125*math.cos(math.tau*k*i/LONG) for i in range(LONG)]
                     for k in (24, 64, 104, 144)]
            x = [sum(v) for v in zip(*waves)]
            t = StereoAlertReview("staggered", hz, 1, sample_rate=rate,
                                  windows=1, min_power=1e-12)
            rows = []
            for j in range(8):
                spans = [(0, 4), (1, 2), (3, 6), (6, 7)]
                signs = [-1 if a <= j < b else 1 for a,b in spans]
                y = [sum(s*v for s,v in zip(signs, samples)) for samples in zip(*waves)]
                rows.append(t.process(x, y, j*LONG))
            groups = group_auditions(rows)
            self.assertEqual([g["auditionFrames"] for g in groups],
                             [[0, 6*LONG], [6*LONG, 7*LONG]])
            self.assertEqual([v["order"] for v in groups[0]["evidence"]], [1, 3, 5])
            self.assertEqual([v["reviewFrames"] for g in groups for v in g["evidence"]],
                             [[a*LONG, b*LONG] for a,b in spans])

    def test_boundaries(self):
        a = capture(44100, 6*LONG, reason="seek")
        b = capture(44100, 6*LONG)
        groups = group_auditions(a+b)
        self.assertEqual([g["passIndex"] for g in groups], [0,0,1,1])
        self.assertEqual(groups[1]["evidence"][0]["endReason"], "seek")
        self.assertEqual(groups[-1]["evidence"][0]["endReason"], "stop")
        for other in (capture(48000, 6*LONG), capture(44100, 6*LONG, source="other"), b):
            self.assertEqual(len(group_auditions([a[0], other[0]])), 2)
        t = StereoAlertReview("take-A", 500, 2, windows=1)
        empty = t.reset("seek")
        self.assertEqual(group_auditions([empty]), [])
        self.assertEqual(group_auditions([empty]+b)[0]["passIndex"], 1)

    def test_invalid_ranges_and_source(self):
        row = capture(48000, 6*LONG)[0]
        item = row["intervals"][0]
        for bad in (dict(sourceId="unknown"), dict(sampleRate=44100), dict(candidateHz=501),
                    dict(reviewFrames=[9000, 9000]), dict(reviewFrames=[9000, 19241]),
                    dict(reviewFrames=[9000, 9000+6*LONG])):
            with self.assertRaises(ValueError):
                group_auditions([dict(row, intervals=[dict(item, **bad)])])
