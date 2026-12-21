# SPDX-License-Identifier: MIT
"""Restart the Node.js host between save, comparison, Apply and Undo."""
from base64 import b64decode, b64encode
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import sqlite3
import subprocess
import unittest

from scoped import encode
from staged import Arrangement
from test_staged import USE, inputs, select

CLI = Path(__file__).with_name("saved-session.mjs")


def fixture():
    source, q = inputs(True, ("melody", "bass", "rhythm"))
    session = Arrangement(source, q)
    select(session, "structure")
    select(session, "harmony")
    select(session, "bass")
    select(session, "rhythm")
    selections, records, expected = {}, {}, {}
    for seed, name in enumerate(("A", "B"), 1):
        select(session, "melody", seed)
        result = session.preflight(source, q["revision"], USE)
        expected[name] = result
        selections[name] = result["selected"]
        for cid in selections[name].values():
            records[cid] = session.export_record(cid).decode("ascii")
    return dict(source=b64encode(source).decode(), context=q, selections=selections, records=records), expected


class SavedTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "session.sqlite"
        self.data, self.expected = fixture()
        self.saved = self.call("save", data=self.data)

    def call(self, *args, data=None, reject=None):
        proc = subprocess.run(["node", CLI, self.path, "song", *args],
                              input=encode(data) if data else b"", capture_output=True)
        if reject:
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn(reject, proc.stderr.decode(errors="replace"))
            return
        self.assertEqual(proc.returncode, 0, proc.stderr.decode(errors="replace"))
        return json.loads(proc.stdout)

    def regenerate(self, saved, role, seed=4):
        source = b64decode(saved["score"])
        score = json.loads(source)
        q = json.loads(encode(self.data["context"]))
        bridge = score["timeline"]["sections"][-1]
        roles = q["template"]["layouts"][0]["roles"]
        q.update(start=bridge["start"], revision=saved["revision"], sha256=saved["sha256"],
                 harmony="reuse", parts=[role])
        q["template"]["layouts"] = [dict(sections=[bridge], roles=roles)]
        track = next(t for t in score["tracks"] if t["id"] == roles[role]["track"])
        q["replace"] = {c["id"]: [n["id"] for n in c["notes"]] for c in track["clips"][2:]}
        session = Arrangement(source, q)
        select(session, "structure")
        select(session, "harmony")
        selections, records, outputs = {}, {}, {}
        for i, name in enumerate(("A", "B")):
            select(session, role, seed+i)
            result = session.preflight(source, q["revision"], USE)
            selections[name] = result["selected"]
            outputs[name] = result
            for cid in result["selected"].values():
                records[cid] = session.export_record(cid).decode("ascii")
        return dict(context=q, selections=selections, records=records), outputs

    def next_round(self, saved, role, seed=4):
        data, outputs = self.regenerate(saved, role, seed)
        staged = self.call("stage", USE, saved["version"], data=data)
        self.assertEqual(staged["score"], saved["score"])
        self.assertEqual(staged["revision"], saved["revision"])
        diff = self.call("compare", USE, "A", "B")
        self.assertEqual(diff["right"], outputs["B"]["resultSha256"])
        self.assertTrue(diff["events"])
        for event in diff["events"]:
            self.assertEqual(event["after"]["role"], role)
            self.assertGreaterEqual(event["after"]["start"], data["context"]["start"])
        applied = self.call("apply", USE, staged["version"], "B", diff["right"])
        self.assertEqual(b64decode(applied["score"]), outputs["B"]["score"])
        self.assertNotEqual(saved["score"], applied["score"])
        return applied

    def test_three_rounds_across_restarts(self):
        first = self.call("apply", USE, "1", "B", self.expected["B"]["resultSha256"])
        second = self.next_round(first, "melody")
        third = self.next_round(second, "bass")
        cursor = third
        revisions = {s["revision"] for s in (self.saved,first,second,third)}
        for action, targets in [("undo", [second,first,self.saved]), ("redo", [first,second,third])]:
            for target in targets:
                cursor = self.call(action, USE, cursor["version"])
                self.assertEqual(cursor["score"], target["score"])
                self.assertNotIn(cursor["revision"], revisions)
                revisions.add(cursor["revision"])
            self.call(action, USE, cursor["version"], reject="stale "+action)
        self.assertEqual(self.call("open", USE), cursor)
        self.assertEqual(self.call("candidate", USE, "B", "melody", "0")["id"], first["selections"]["B"]["melody"])
        self.assertEqual(self.call("candidate", USE, "B", "melody", "1")["id"], second["selections"]["B"]["melody"])
        self.assertEqual(self.call("candidate", USE, "B", "bass", "2")["id"], third["selections"]["B"]["bass"])

    def test_branch_retains_old_candidate(self):
        first = self.call("apply", USE, "1", "A", self.expected["A"]["resultSha256"])
        stale, _ = self.regenerate(first, "bass")
        second = self.next_round(first, "melody")
        restored = self.call("undo", USE, second["version"])
        self.assertEqual(restored["score"], first["score"])
        self.call("stage", USE, restored["version"], data=stale, reject="stale generation base")
        self.assertEqual(self.call("open", USE), restored)
        alternate = self.next_round(restored, "bass", 8)
        self.call("redo", USE, alternate["version"], reject="stale redo")
        self.assertEqual(self.call("candidate", USE, "B", "melody", "1")["id"], second["selections"]["B"]["melody"])
        self.assertEqual(self.call("undo", USE, alternate["version"])["score"], first["score"])

    def test_redo_from_original_session(self):
        first = self.call("apply", USE, "1", "B", self.expected["B"]["resultSha256"])
        self.call("undo", USE, "2")
        self.call("redo", USE, "2", reject="stale redo")
        again = self.call("redo", USE, "3")
        self.assertEqual(again["score"], first["score"])
        self.assertNotEqual(again["revision"], first["revision"])
        self.assertEqual(self.call("open", USE), again)

    def test_restart(self):
        self.assertEqual(self.call("open", USE), self.saved)
        diff = self.call("compare", USE, "A", "B")
        self.assertEqual(len(diff["events"]), 17)
        self.assertEqual(diff["left"], self.expected["A"]["resultSha256"])
        self.assertEqual(diff["right"], self.expected["B"]["resultSha256"])
        self.call("apply", USE, "1", "A", diff["right"], reject="reviewed result changed")
        self.assertEqual(self.call("open", USE), self.saved)
        applied = self.call("apply", USE, diff["version"], "B", diff["right"])
        self.assertEqual(b64decode(applied["score"]), self.expected["B"]["score"])
        self.assertEqual(applied["history"][0]["selected"], self.data["selections"]["B"])
        self.assertEqual(self.call("open", USE), applied)
        self.call("apply", USE, "1", "A", diff["left"], reject="stale selection")
        self.call("undo", USE, "1", reject="stale undo")
        undone = self.call("undo", USE, "2")
        self.assertEqual(undone["score"], self.data["source"])
        self.assertEqual([event["action"] for event in undone["history"]], ["apply","undo"])
        self.assertEqual(len({row["revision"] for row in [self.saved, applied, undone]}), 3)
        self.assertEqual(self.call("open", USE), undone)
        self.call("undo", USE, "3", reject="stale undo")
        self.call("save", data=self.data, reject="session already exists")
        retained = self.call("candidate", USE, "B", "melody")
        self.assertEqual(retained["id"], self.data["selections"]["B"]["melody"])
        self.assertEqual(retained["request"]["input"]["settings"]["seed"], 2)
        self.assertEqual(self.call("open", USE), undone)
        self.call("open", "different-use", reject="wrong use")

    def test_failed_apply_is_atomic(self):
        # Simulate failure after writing the snapshot but before recording its receipt.
        with sqlite3.connect(self.path) as db:
            db.execute("""CREATE TRIGGER fail_receipt BEFORE INSERT ON ostf_checkpoint_receipts
                          BEGIN SELECT RAISE(ABORT, 'receipt blocked'); END""")
        db.close()
        self.call("apply", USE, "1", "B", self.expected["B"]["resultSha256"], reject="receipt blocked")
        self.assertEqual(self.call("open", USE), self.saved)

    def test_competing_choices(self):
        jobs = {name: subprocess.Popen(["node", CLI, self.path, "song", "apply", USE, "1", name,
                                        self.expected[name]["resultSha256"]],
                                       stdout=subprocess.PIPE, stderr=subprocess.PIPE) for name in ("A","B")}
        outputs = {name: job.communicate(timeout=90) for name, job in jobs.items()}
        winners = [name for name, job in jobs.items() if job.returncode == 0]
        self.assertEqual(len(winners), 1, outputs)
        saved = self.call("open", USE)
        self.assertEqual(saved, json.loads(outputs[winners[0]][0]))
        self.assertEqual(saved["history"][0]["choice"], winners[0])
        self.assertEqual(self.call("undo", USE, "2")["score"], self.saved["score"])

    def test_damaged_checkpoint(self):
        with sqlite3.connect(self.path) as db:
            db.execute("UPDATE ostf_checkpoints SET data=?", (b"{}",))
        db.close()
        self.call("open", USE, reject="Operation ID belongs to a different checkpoint save")

    def test_missing_receipt(self):
        with sqlite3.connect(self.path) as db:
            db.execute("DELETE FROM ostf_checkpoint_receipts")
        db.close()
        self.call("open", USE, reject="missing or inconsistent receipt")


if __name__ == "__main__":
    unittest.main()
