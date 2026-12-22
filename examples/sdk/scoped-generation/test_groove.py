# SPDX-License-Identifier: MIT
from base64 import b64encode
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
import unittest

from groove import subdivision
from groove_demo import example
from scoped import encode, sdk
from staged import Arrangement, CAPS, DRUM_GRID, digest
from test_staged import USE, inputs, select


class GrooveTests(unittest.TestCase):
    def test_section_endings(self):
        source, q, session, results = example()
        self.assertEqual(results, example()[-1])
        a, b = [json.loads(r["score"]) for r in results.values()]
        self.assertEqual(a["harmony"], b["harmony"])
        drums = b["tracks"][2]["clips"]
        self.assertEqual([len(c["notes"]) for c in drums], [8,10,8,10])
        self.assertEqual([c["notes"][1]["start"] for c in drums], [288]*4)
        self.assertEqual([n["start"] for n in drums[1]["notes"][-4:]], [1440,1584,1728,1824])
        self.assertEqual([len(c["notes"]) for c in a["tracks"][2]["clips"]], [8]*4)
        for track in b["tracks"][:2]:
            for clip in track["clips"]:
                for note in clip["notes"]:
                    at = clip["start"] + note["start"]
                    self.assertTrue(any(c["start"] <= at and at+note["duration"] <= c["start"]+c["duration"]
                                        for c in b["harmony"]["chords"]))

    def test_reuse_and_groups(self):
        source, q, session, results = example(False)
        score = json.loads(results["groove"]["score"])
        self.assertEqual(score["harmony"], json.loads(source)["harmony"])
        drums = score["tracks"][2]["clips"]
        self.assertEqual([n["start"] for n in drums[0]["notes"]], list(range(0,2400,480)))
        self.assertEqual([drums[1]["start"] + n["start"] for n in drums[1]["notes"]],
                         [4320,4560,4800,5040,*range(5280,6000,120)])
        self.assertEqual(score["tracks"][0]["clips"][2:], json.loads(source)["tracks"][0]["clips"][2:])
        self.assertEqual(drums[2:], json.loads(source)["tracks"][2]["clips"][2:])

    def test_pulses(self):
        for n,d,width,count,expected in [(3,4,480,3,[0,288,480,768,960,1248]),
                                          (6,8,720,2,list(range(0,1440,240)))]:
            steps = subdivision(0, [(i*width,width) for i in range(count)],
                                [dict(at=0,numerator=n,denominator=d)], [], dict(swing=60,fill=True))
            self.assertEqual([x for x,_,_ in steps], expected)

    def test_negotiation(self):
        source,q = inputs(True, ("rhythm",))
        host = dict(revisions=[1], operations=[o for o in CAPS["operations"] if o["operation"] != DRUM_GRID])
        session = Arrangement(source,q,host)
        select(session,"structure")
        select(session,"harmony")
        for invalid in (49,76,60.0,True):
            with self.assertRaises(ValueError):
                session.offer_groove("rhythm",1,swing=invalid)
        with self.assertRaises(sdk.SdkError):
            session.offer_groove("rhythm",1)

    def test_receiver(self):
        for create in (True, False):
            with self.subTest(create=create):
                self.check_receiver(create)

    def check_receiver(self, create):
        source,q,session,results = example(create)
        choices = {k:v["selected"] for k,v in results.items()}
        records = {cid:session.export_record(cid).decode("ascii") for ids in choices.values() for cid in ids.values()}
        with TemporaryDirectory() as folder:
            command = ["node",Path(__file__).with_name("saved-session.mjs"),Path(folder)/"demo.db"]
            def save(name):
                data = encode(dict(source=b64encode(source).decode(),context=q,selections=choices,records=records))
                return json.loads(subprocess.check_output(command+[name,"save"],input=data))
            saved = save("ok")
            compare = ["compare",USE,"straight","groove"]
            diff = json.loads(subprocess.check_output(command+["ok",*compare]))
            self.assertEqual(diff["right"],results["groove"]["resultSha256"])
            self.assertEqual(diff["left"],results["straight"]["resultSha256"])
            self.assertTrue(diff["events"])
            self.assertNotEqual(diff["left"], diff["right"])
            applied = json.loads(subprocess.check_output(command+["ok","apply",USE,"1","groove",diff["right"]]))
            self.assertEqual(applied["sha256"],diff["right"])
            restored = json.loads(subprocess.check_output(command+["ok","undo",USE,"2"]))
            self.assertEqual(restored["score"],saved["score"])
            item = json.loads(records[choices["groove"]["rhythm"]])
            item["request"]["input"]["settings"]["drumGrid"]["fill"] = False
            raw = encode(item)
            records[digest(raw)] = raw.decode("ascii")
            choices["groove"]["rhythm"] = digest(raw)
            save("broken")
            rejected = subprocess.run(command+["broken",*compare],capture_output=True)
            self.assertNotEqual(rejected.returncode,0)
            self.assertIn(b"AssertionError",rejected.stderr)


if __name__ == "__main__":
    unittest.main()
