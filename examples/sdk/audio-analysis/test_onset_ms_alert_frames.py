# SPDX-License-Identifier: MIT
import math
import unittest

from onset_ms_alert_frames import StereoAlertBlocks
from onset_ms_correlation import LONG, matched


def meter(rate, **kw):
    return StereoAlertBlocks("take-1", 500, 2, sample_rate=rate, min_power=1e-12,
                             enter=-.1, release=.1, **kw)


class AlertFrames(unittest.TestCase):
    def test_partition_and_causes(self):
        _, x, _ = next(matched(8130))
        gains = [-1, -1, -1, 1, -1, -1, 0, -1, -1, 1e-8]
        a = x * len(gains) + x[:137]
        b = [v*g for g in gains for v in x] + x[:137]
        start = 9000
        for rate in (44100, 48000):
            ref = meter(rate, windows=1).process(a, b, start)
            self.assertEqual(ref["sourceId"], "take-1")
            self.assertEqual(ref["sampleRate"], rate)
            self.assertEqual(len(ref["transitions"]), 24)
            for order in (1, 3, 5, 7):
                changes = [e for e in ref["transitions"] if e["order"] == order]
                self.assertEqual([e["kind"] for e in changes],
                                 ["enter","release","enter","unavailable","enter","unavailable"])
                self.assertEqual([e["atFrame"] for e in changes],
                                 [start+i*LONG for i in (2,4,6,7,9,10)])
                self.assertEqual(changes[3]["status"], "silentChannel")
                self.assertEqual(changes[5]["status"], "belowFloor")
            for size in (64, 127, 2048, 4097):
                t = meter(rate, windows=1)
                changes = []
                pos = start
                for i in range(0, len(a), size):
                    r = t.process(a[i:i+size], b[i:i+size], start+i)
                    changes.extend(r["transitions"])
                    if r["processedFrames"]:
                        self.assertEqual(r["processedFrames"][0], pos)
                        pos = r["processedFrames"][1]
                self.assertEqual(changes, ref["transitions"])
                self.assertEqual(pos, start+10*LONG)
                self.assertEqual(t.reset()["pendingFrames"], [pos,pos+137])

    def test_band_isolation(self):
        for rate in (44100, 48000):
            k = round(500*LONG/rate) + 4
            x = [math.cos(math.tau*k*i/LONG) for i in range(LONG)] * 2
            t = meter(rate, windows=1)
            row = t.process(x, [-v for v in x], 0)
            self.assertEqual([e["order"] for e in row["transitions"]], [1])

    def test_pooled_history_and_seek(self):
        _, x, _ = next(matched(8130))
        t = meter(48000, duration_ms=100)
        start = 2**53 + 17
        y = [-v for v in x]
        # Two positive windows, one balanced window, then two negatives.
        row = t.process(x*5+x[:13], x*2+y*3+y[:13], start)
        e = row["transitions"][0]
        self.assertEqual(e["firstReadingFrames"], [start+2*LONG, start+4*LONG])
        self.assertEqual(e["frames"], [start+3*LONG, start+5*LONG])
        self.assertEqual(e["activatedAtFrame"], start+5*LONG)
        e["firstReadingFrames"].clear()
        reset = t.reset()
        self.assertEqual(reset["interrupted"], row["active"])
        self.assertEqual(len(reset["interrupted"]), 4)
        self.assertEqual(reset["pendingFrames"], [start+5*LONG, start+5*LONG+13])
        self.assertEqual(t.process(x,y,0)["transitions"], [])
        self.assertEqual(t.reset()["interrupted"], [])
        self.assertEqual(t.process(x,y,0)["transitions"], [])
        for pos, block in ((0,y), (LONG, [math.nan]*LONG)):
            with self.assertRaises(ValueError):
                t.process(x, block, pos)
        self.assertEqual(len(t.process(x,y,LONG)["transitions"]), 4)
        with self.assertRaises(ValueError):
            StereoAlertBlocks(" ", 500, 2, windows=1)
