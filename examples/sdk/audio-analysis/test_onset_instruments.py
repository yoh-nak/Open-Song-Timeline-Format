# SPDX-License-Identifier: MIT
import os
from pathlib import Path
import unittest

from onset_compare import END, HOP
from onset_instruments import VARIANTS, STARTS, TAKES, select, study, summary


EXPECTED = {
    "Solo Piano": (112,116,93,209,209,203),
    "Solo Flute": (67,65,70,124,123,120),
    "Solo Violin": (88,78,91,191,174,200),
    "Solo Cello": (64,56,77,173,161,191),
}


def match_count(refs, hits, tolerance):
    """Independent chronological greedy count, without optimizing residuals."""
    j = count = 0
    for ref in refs:
        while j < len(hits) and hits[j] < ref-tolerance:
            j += 1
        if j < len(hits) and hits[j] <= ref+tolerance:
            count += 1
            j += 1
    return count


class InstrumentTests(unittest.TestCase):
    def test_identity(self):
        takes = [dict(id=key,instrument=name,program=program,wavSha256=key,csvSha256=key)
                 for name,(program,ids) in TAKES.items() for key in ids]
        self.assertEqual(select(takes[::-1]),takes)
        for invalid in (takes[1:],takes+takes[:1],
                        [dict(takes[0],program=74)]+takes[1:],
                        [dict(takes[0],csvSha256=takes[1]["csvSha256"])]+takes[1:]):
            with self.assertRaises(ValueError):
                select(invalid)

    def test_take_local_labels(self):
        def row(old,new):
            methods = {}
            for k in VARIANTS:
                f = old if k=="guarded" else new
                score = dict(tp=1,fp=0,fn=1,pairs=[(f,100)],repeatMatches=[])
                methods[k] = dict(detected=[100],scores=[score,score])
            return dict(events=[100],reference=[80,120],held=[],advanceHeld=[],repeats=[],methods=methods)
        data = summary([row(80,120),row(120,80)])
        shifted = data["scores"][0]["midpoint"]
        self.assertEqual((shifted["gainedStarts"],shifted["lostStarts"]),(2,2))
        self.assertEqual(data["fixed50"]["midpoint"]["count"],2)

    def test_empty(self):
        data = summary([])
        self.assertIsNone(data["fixed50"]["guarded"]["medianAbsFrames"])
        self.assertIsNone(data["scores"][0]["midpoint"]["f1"])

    @unittest.skipUnless(os.getenv("OSTF_GROWTH_MUSICNET"), "needs eight pinned solo pairs")
    def test_replay(self):
        result = study(Path(os.environ["OSTF_GROWTH_MUSICNET"]))
        self.assertEqual(len(result["recordings"]),16)
        self.assertEqual(STARTS[1]-STARTS[0],END)
        for row in result["recordings"]:
            for method in row["methods"].values():
                for score in method["scores"]:
                    self.assertEqual(match_count(row["reference"],method["detected"],
                                                 score["toleranceFrames"]),score["tp"])
            a,b = (row["methods"][key]["detected"] for key in ("guarded","midpoint"))
            self.assertEqual([f if f in row["held"] else f+HOP for f in a],b)
        for name,group in result["instruments"].items():
            counts = group["combined"]["scores"]
            self.assertEqual(tuple(s[key]["tp"] for s in counts
                                   for key in ("guarded","midpoint","advance")),EXPECTED[name])
            for parts in (group["byTake"].values(),group["byStart"]):
                for i,s in enumerate(counts):
                    for key in VARIANTS:
                        self.assertEqual(sum(p["scores"][i][key]["tp"] for p in parts),s[key]["tp"])
