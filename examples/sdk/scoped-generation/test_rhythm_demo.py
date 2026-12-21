# SPDX-License-Identifier: MIT
from base64 import b64encode
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
import unittest

from rhythm_demo import GATES, rhythmic_example
from scoped import encode, sdk
from staged import Arrangement, CAPS, OP, TIMED, digest
from test_staged import USE, inputs, select


class TimingTests(unittest.TestCase):
    def test_offbeat(self):
        source, q, session, results = rhythmic_example()
        straight = json.loads(results["straight"]["score"])
        timed = json.loads(results["offbeat"]["score"])
        self.assertEqual(results["straight"]["resultSha256"],
                         "e64091327d164e4e823b8b7150261268010c0838d9603fa31c0a7baf516ce5b9")
        self.assertEqual(timed["timeline"], straight["timeline"])
        self.assertEqual(timed["harmony"], straight["harmony"])
        self.assertEqual([(n["start"],n["duration"]) for n in timed["tracks"][0]["clips"][0]["notes"]],
                         [(0,360),(720,600),(1440,360)])
        for original, part in zip(straight["tracks"],timed["tracks"]):
            for before, after in zip(original["clips"],part["clips"]):
                by_id = {n["id"]:n for n in before["notes"]}
                for n in after["notes"]:
                    expected = dict(by_id[n["id"]], start=n["start"], duration=n["duration"])
                    self.assertEqual(n,expected)
        replay = Arrangement(source,q)
        for stage,cid in results["offbeat"]["selected"].items():
            item = session.candidate(cid)
            self.assertEqual(item["request"]["operation"], TIMED if stage in GATES else OP)
            replay.choose(replay.restore(item)["id"])
        self.assertEqual(replay.preflight(source,"r17",USE), results["offbeat"])

    def test_invalid_and_unsupported(self):
        source, q = inputs(True)
        session = Arrangement(source,q)
        select(session,"structure")
        select(session,"harmony")
        for index, gate in [(0,[-1,240]),(0,[480,1]),(0,[0,0]),(0,[0,721]),(0,[False,240]),
                            (3,[240,241]),(1,[0,0.5])]:
            bad = deepcopy(GATES["melody"])
            bad["1920"][index] = gate
            with self.assertRaises(ValueError):
                session.offer("melody",dict(seed=1,gates=bad))
        bad = deepcopy(GATES["melody"])
        bad["5760"][1:3] = [[0,241],None]
        with self.assertRaisesRegex(ValueError,"crosses chord"):
            session.offer("melody",dict(seed=1,gates=bad))
        host = dict(revisions=[1],operations=[o for o in CAPS["operations"] if o["operation"] == OP])
        old = Arrangement(source,q,host)
        select(old,"structure")
        select(old,"harmony")
        with self.assertRaises(sdk.SdkError):
            old.offer("melody",dict(seed=1,gates=GATES["melody"]))

    def test_silent_bar_and_clip_offset(self):
        source, q = inputs(False,("melody",))
        session = Arrangement(source,q)
        select(session,"structure")
        select(session,"harmony")
        gates = {"1920":[None,None],"4320":[[120,300],None,[0,360]]}
        session.choose(session.offer("melody",dict(seed=1,gates=gates))["id"])
        result = json.loads(session.preflight(source,"r17",USE)["score"])
        clips = result["tracks"][0]["clips"]
        self.assertEqual(clips[0]["notes"],[])
        self.assertEqual([n["start"] for n in clips[1]["notes"]],[360,1200])
        self.assertEqual(clips[2:],json.loads(source)["tracks"][0]["clips"][2:])

    def test_receiver(self):
        source,q,session,results = rhythmic_example()
        choices = {k:v["selected"] for k,v in results.items()}
        records = {cid:session.export_record(cid).decode("ascii") for ids in choices.values() for cid in ids.values()}
        with TemporaryDirectory() as folder:
            command = ["node",Path(__file__).with_name("saved-session.mjs"),Path(folder)/"demo.db"]
            def save(name):
                data = encode(dict(source=b64encode(source).decode(),context=q,selections=choices,records=records))
                return json.loads(subprocess.check_output(command+[name,"save"],input=data))
            saved = save("ok")
            compare = ["compare",USE,"straight","offbeat"]
            diff = json.loads(subprocess.check_output(command+["ok",*compare]))
            self.assertEqual(diff["right"],results["offbeat"]["resultSha256"])
            self.assertEqual(diff["left"],results["straight"]["resultSha256"])
            self.assertTrue(any(e["after"] is None for e in diff["events"]))
            applied = json.loads(subprocess.check_output(command+["ok","apply",USE,"1","offbeat",diff["right"]]))
            self.assertEqual(applied["sha256"],diff["right"])
            restored = json.loads(subprocess.check_output(command+["ok","undo",USE,"2"]))
            self.assertEqual(restored["score"],saved["score"])
            item = json.loads(records[choices["offbeat"]["melody"]])
            item["request"]["input"]["settings"]["gates"]["5760"][1:3] = [[0,241],None]
            raw = encode(item)
            records[digest(raw)] = raw.decode("ascii")
            choices["offbeat"]["melody"] = digest(raw)
            save("broken")
            rejected = subprocess.run(command+["broken",*compare],capture_output=True)
            self.assertNotEqual(rejected.returncode,0)
            self.assertIn(b"chord boundary",rejected.stderr)


if __name__ == "__main__":
    unittest.main()
