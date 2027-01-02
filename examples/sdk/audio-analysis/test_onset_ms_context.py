# SPDX-License-Identifier: MIT
from copy import deepcopy
import unittest

from onset_ms_alert_review import StereoAlertReview
from onset_ms_auditions import group_auditions
from onset_ms_correlation import LONG, matched
from test_onset_ms_auditions import capture


class AuditionContext(unittest.TestCase):
    def test_partition_and_overlap(self):
        for rate in (44100, 48000):
            for size in (64, 127, 2048, 4097, 6*LONG):
                rows = capture(rate, size)
                original = deepcopy(rows)
                raw = group_auditions(rows)
                self.assertEqual(raw, group_auditions(rows, pre_frames=0, post_frames=0))
                self.assertNotIn("contextFrames", raw[0])
                groups = group_auditions(iter(rows), pre_frames=1201, post_frames=1503)
                self.assertEqual(rows, original)
                self.assertEqual([g["contextFrames"] for g in groups],
                                 [[9000, 14599], [13943, 19240]])
                self.assertEqual([(g["appliedPreFrames"], g["appliedPostFrames"])
                                  for g in groups], [(0, 1503), (1201, 0)])
                for g, ref in zip(groups, raw, strict=True):
                    self.assertEqual({k:g[k] for k in ref}, ref)
                    self.assertEqual(g["measuredFrames"], [9000, 19240])
                    self.assertEqual(g["requestedPreFrames"], 1201)
                    self.assertEqual(g["requestedPostFrames"], 1503)

    def test_seek_source_and_gap(self):
        for rate in (44100, 48000):
            a = capture(rate, 4097, reason="seek")
            b = capture(rate, 127, start=19240)
            groups = group_auditions(a+b, pre_frames=10**8, post_frames=10**8)
            self.assertEqual([g["contextFrames"] for g in groups],
                             [[9000,19240]]*2 + [[19240,29480]]*2)
            for source, start in (("other", 19240), ("take-A", 20000)):
                c = capture(rate, 4097, source=source, start=start)
                separate = group_auditions(a[:-1]+c, pre_frames=50000, post_frames=50000)
                self.assertEqual(separate[0]["contextFrames"], [9000,19240])
                self.assertEqual(separate[1]["contextFrames"], [start,start+5*LONG])

    def test_later_blocks_and_partial_tail(self):
        t = StereoAlertReview("take", 500, 1, windows=1)
        _, x, _ = next(matched(8130))
        start = 2**53+1
        first = t.process(x*3, x+[-v for v in x]+x, start)
        later = t.process(x+x[:137], x+x[:137], start+3*LONG)
        short, = group_auditions([first], post_frames=3*LONG)
        full, = group_auditions([first, later, t.reset("stop")], post_frames=3*LONG)
        self.assertEqual(short["appliedPostFrames"], LONG)
        self.assertEqual(full["contextFrames"], [start+LONG,start+4*LONG])
        self.assertEqual(full["appliedPostFrames"], 2*LONG)

    def test_validation(self):
        self.assertEqual(group_auditions([], pre_frames=1), [])
        for value in (True, -1, 1., "64", None):
            with self.assertRaises(ValueError):
                group_auditions([], pre_frames=value)
            with self.assertRaises(ValueError):
                group_auditions([], post_frames=value)
