# SPDX-License-Identifier: MIT
import json
from base64 import b64encode
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

from motif_demo import example
from scoped import encode
from staged import Arrangement
from test_staged import USE, inputs, select


class PatternTests(unittest.TestCase):
    def test_repeat_answer_and_harmonic_rhythm(self):
        source, context, session, results = example()
        original = json.loads(results["baseline"]["score"])
        answer = json.loads(results["answer"]["score"])
        self.assertEqual(answer["harmony"], original["harmony"])
        self.assertEqual(answer["timeline"], original["timeline"])
        self.assertEqual(results["baseline"]["resultSha256"],
                         "68399d098c30e6d140b5592779c8a7d891ebc3f0a60b9dad05a570c17db34bc1")
        lead, bass, drums = [t["clips"] for t in answer["tracks"]]
        pitches = [[n["pitch"] for n in c["notes"]] for c in lead]
        self.assertEqual(pitches[:2], [[60,64,67,64]]*2)
        self.assertEqual(pitches[-1], [60,67,64,60])
        self.assertEqual(abs(pitches[2][0]-pitches[1][-1]), 5)
        self.assertEqual([n["soundSlotId"] for n in drums[2]["notes"]], ["bd","sd","hh","sd"])
        self.assertEqual([(n["start"], n["pitch"]) for n in bass[2]["notes"][:3]],
                         [(0,45),(480,45),(720,43)])
        for clips in (lead, bass):
            for clip in clips:
                for n in clip["notes"]:
                    start = clip["start"] + n["start"]
                    chord = next(c for c in answer["harmony"]["chords"]
                                 if c["start"] <= start < c["start"]+c["duration"])
                    self.assertLessEqual(start+n["duration"], chord["start"]+chord["duration"])
                    root = {"C":0, "A":9, "G":7}[chord["root"]["step"]]
                    self.assertIn((n["pitch"]-root)%12, chord["intervals"])
        restored = Arrangement(source,context)
        for cid in results["answer"]["selected"].values():
            restored.choose(restored.restore(session.candidate(cid))["id"])
        self.assertEqual(restored.preflight(source,"r17",USE),results["answer"])

    def test_odd_meter_neighbors_and_scope(self):
        source, _, _, results = example(False)
        before = json.loads(source)
        score = json.loads(results["answer"]["score"])
        lead = score["tracks"][0]["clips"]
        self.assertEqual(lead[2:],before["tracks"][0]["clips"][2:])
        self.assertEqual([lead[0]["notes"][0]["pitch"],lead[1]["notes"][-1]["pitch"]], [72,70])
        self.assertEqual(score["harmony"],before["harmony"])
        self.assertEqual(score["timeline"],before["timeline"])

    def test_parameters(self):
        source, q = inputs(True)
        s = Arrangement(source,q)
        select(s,"structure")
        select(s,"harmony")
        options = dict(seed=2, pattern="motif-v1", motif=[2,1,0], variation="repeat")
        item = s.offer("melody", options)
        self.assertEqual(item["payload"][0]["indices"], [2,1,0,2])
        self.assertEqual(item, s.offer("melody",options))
        for bad in ({"motif":[]},{"motif":[0,True]},{"motif":[0,3]},{"ending":"unknown"},
                    {"pattern":"other"},{"variation":"other"},{"typo":1}):
            with self.assertRaises(ValueError):
                s.offer("melody", options | bad)
        with self.assertRaises(ValueError):
            s.offer("bass",options)

    def test_node_apply_and_undo(self):
        source, context, session, results = example()
        choices = {name:item["selected"] for name,item in results.items()}
        records = {cid:session.export_record(cid).decode("ascii")
                   for ids in choices.values() for cid in ids.values()}
        data = encode(dict(source=b64encode(source).decode(),context=context,selections=choices,records=records))
        with TemporaryDirectory() as folder:
            command = ["node", Path(__file__).with_name("saved-session.mjs"), Path(folder)/"test.db", "demo"]
            saved = json.loads(subprocess.check_output(command+["save"],input=data))
            diff = json.loads(subprocess.check_output(command+["compare",USE,"baseline","answer"]))
            self.assertEqual(diff["left"],results["baseline"]["resultSha256"])
            self.assertEqual(diff["right"],results["answer"]["resultSha256"])
            self.assertFalse(diff["chordsChanged"] or diff["sectionsChanged"])
            self.assertEqual({e["after"]["role"] for e in diff["events"]},{"melody","bass","rhythm"})
            applied = json.loads(subprocess.check_output(command+["apply",USE,"1","answer",diff["right"]]))
            self.assertEqual(applied["sha256"],diff["right"])
            restored = json.loads(subprocess.check_output(command+["undo",USE,"2"]))
            self.assertEqual(restored["score"],saved["score"])


if __name__ == "__main__":
    unittest.main()
