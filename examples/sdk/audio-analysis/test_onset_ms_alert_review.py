# SPDX-License-Identifier: MIT
import json
import unittest

from onset_ms_alert_review import StereoAlertReview
from onset_ms_correlation import LONG, matched


class ReviewIntervals(unittest.TestCase):
    def test_partition_and_endings(self):
        _, x, _ = next(matched(8130))
        gains = [-1, -1, -1, 1, -1, -1, 0, -1, -1, 1e-8, -1, -1]
        a = x * len(gains) + x[:137]
        b = [v*g for g in gains for v in x] + x[:137]
        start = 9000
        for rate in (44100, 48000):
            for size in (len(a), 64, 127, 2048, 4097):
                t = StereoAlertReview("take-A", 500, 2, windows=1,
                                      sample_rate=rate, min_power=1e-12)
                intervals = []
                for i in range(0, len(a), size):
                    row = t.process(a[i:i+size], b[i:i+size], start+i)
                    intervals.extend(row["intervals"])
                final = t.reset("stop")
                self.assertEqual(final["pendingFrames"], [start+12*LONG, start+len(a)])
                self.assertEqual(t.reset("stop")["intervals"], [])
                intervals.extend(final["intervals"])
                self.assertEqual(len(intervals), 16)
                if size == len(a):
                    reference = intervals
                self.assertEqual(intervals, reference)
                self.assertEqual(json.loads(json.dumps(intervals, allow_nan=False)), intervals)
                for order in (1, 3, 5, 7):
                    items = [v for v in intervals if v["order"] == order]
                    expected = [(0,3,"release"), (4,6,"silentChannel"),
                                (7,9,"belowFloor"), (10,12,"stop")]
                    for v, (first, end, why) in zip(items, expected, strict=True):
                        self.assertEqual(v["sourceId"], "take-A")
                        self.assertEqual(v["sampleRate"], rate)
                        self.assertEqual(v["endReason"], why)
                        self.assertEqual(v["reviewFrames"], [start+first*LONG, start+end*LONG])
                        self.assertEqual(v["activatedAtFrame"], start+(first+2)*LONG)
                        self.assertEqual(v["endDecisionFrame"],
                                         None if why == "stop" else start+(end+1)*LONG)

    def test_pooled_overlap(self):
        _, x, _ = next(matched(8150))
        y = [-v for v in x]
        t = StereoAlertReview("take-B", 500, 2, duration_ms=100, sample_rate=48000)
        row = t.process(x*3, y*2+x, 0)
        interval = row["intervals"][0]
        self.assertEqual(interval["reviewFrames"], [0, 4096])
        self.assertEqual(interval["endReadingFrames"], [2048, 6144])
        self.assertEqual(interval["endDecisionFrame"], 6144)
        interval["endReadingFrames"].clear()
        self.assertEqual(row["transitions"][-4]["frames"], [2048, 6144])

    def test_seek_and_retry(self):
        _, x, _ = next(matched(8111))
        y = [-v for v in x]
        t = StereoAlertReview("take-C", 440, 2, windows=1)
        pos = 2**53+1
        self.assertFalse(t.process(x*2, y*2, pos)["intervals"])
        t.process(x[:5], y[:5], pos+4096)
        with self.assertRaises(ValueError):
            t.reset("unknown")
        with self.assertRaises(ValueError):
            t.process(x, x, 0)
        end = t.reset("seek")
        self.assertEqual(end["pendingFrames"], [pos+4096, pos+4101])
        for item in end["intervals"]:
            self.assertEqual(item["reviewFrames"], [pos, pos+4096])
            self.assertEqual(item["endReason"], "seek")
            self.assertIsNone(item["endDecisionFrame"])
        self.assertEqual(len(end["intervals"]), 4)
        self.assertFalse(t.process(x, y, 0)["active"])
        self.assertEqual(t.reset("stop")["intervals"], [])
