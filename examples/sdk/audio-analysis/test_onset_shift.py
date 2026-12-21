# SPDX-License-Identifier: MIT
import os
from pathlib import Path
import unittest

from onset_compare import END, HOP, RATE
from onset_envelope import WINDOWS
from onset_shift import audit, interval, study, summarize
from onset_timing import timing


EXPECTED = [(403,466,5,0),(736,760,2,2)]


class ShiftTests(unittest.TestCase):
    def test_disjoint(self):
        self.assertEqual(interval({"id":"2196"}),12*RATE)
        self.assertEqual(interval({"id":"2307","startSeconds":1}),24*RATE)
        self.assertEqual(interval({"id":"2214","startSeconds":24}),12*RATE)
        with self.assertRaises(ValueError):
            interval({"id":"2214","startSeconds":18})

    def test_competing_starts(self):
        # The shifted detection is still eligible for the first label, but closer to the second.
        labels = [10000,10500,20000,30000,40000]
        frames = [10100,20800,30000]
        methods = {name:timing(labels,frames,offset)
                   for name,offset in (("guarded",0),("midpoint",HOP))}
        row = dict(reference=labels,repeats=[10000,10500],methods=methods)
        row["shiftAudit"] = [audit(row,0)]
        entries = row["shiftAudit"][0]["starts"]
        self.assertEqual([e["status"] for e in entries],["lost","gained","lost","kept","missed"])
        self.assertEqual(entries[0]["newReference"],10500)
        self.assertFalse(entries[0]["outside"])
        self.assertTrue(entries[2]["outside"])
        self.assertEqual(entries[1]["originalOfMatch"],10100)
        self.assertEqual(summarize([row],0)["repeatedStarts"]["lostWithinTolerance"],1)

    def test_reassigned_and_invalid(self):
        labels = [10000]
        methods = {name:timing(labels,[9500,10100],offset)
                   for name,offset in (("guarded",0),("midpoint",HOP))}
        row = dict(reference=labels,repeats=[],methods=methods)
        self.assertEqual(audit(row,0)["starts"][0]["status"],"reassigned")
        methods["midpoint"]["detected"].pop()
        with self.assertRaises(ValueError):
            audit(row,0)

    @unittest.skipUnless(os.getenv("OSTF_GROWTH_MUSICNET"), "needs 13 pinned piano pairs")
    def test_replay(self):
        result = study(Path(os.environ["OSTF_GROWTH_MUSICNET"]))
        for row in result["recordings"]:
            take = row["take"]
            self.assertGreaterEqual(abs(row["processed"][0]-WINDOWS.get(take["id"],36)*RATE),END)
        lost = [(r["take"]["id"], e["reference"], e["shiftedOriginal"]-e["reference"])
                for r in result["recordings"] for e in r["shiftAudit"][1]["starts"]
                if e["status"]=="lost" and e["repeated"]]
        self.assertEqual(sorted(lost),[("2405",593374,2488),("2442",595934,2574)])
        self.assertEqual(result["fixed50"]["midpoint"]["worsened"],276)
        for score,expected in zip(result["overall"],EXPECTED):
            old,new = score["guarded"],score["midpoint"]
            all_starts = score["shiftAudit"]["allStarts"]
            repeats = score["shiftAudit"]["repeatedStarts"]
            self.assertEqual(new["tp"]-old["tp"],all_starts["gained"]-all_starts["lost"])
            self.assertEqual((new["gained"],new["lost"]),(repeats["gained"],repeats["lost"]))
            self.assertEqual((old["tp"],new["tp"],new["gained"],new["lost"]),expected)
