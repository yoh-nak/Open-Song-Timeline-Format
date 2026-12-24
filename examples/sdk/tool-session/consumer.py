# SPDX-License-Identifier: MIT
"""Independent control-thread consumers of the optional Tools session adapter."""
from dataclasses import replace
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import unittest

from ostf_sdk import read_core_note_window

if os.environ.get("OSTF_MIDI_INSTALLED") == "1":
    from ostf_sdk.midi_session import EDIT, LISTEN, Selection, Session, Snapshot
else:
    from session import EDIT, LISTEN, Selection, Session, Snapshot

HERE = Path(__file__).resolve().parent
ORIGINAL = (HERE.parent / "core-note-window/selection.ostf").read_bytes()
TRACK = Selection("melody", 0, 960)
GROUP = replace(TRACK, group="melody-takes")


class ProcessTool:
    def describe(self):
        return subprocess.check_output(["node", HERE / "tool.mjs", "describe"])

    def propose(self, wire):
        return subprocess.check_output(["node", HERE / "tool.mjs"], input=wire)


class Memory:
    def __init__(self):
        self.scope = GROUP
        self.now = Snapshot("project-A", 7, ORIGINAL)
        self.history = []
        self.events = []
        self.features = {"audition-start", "audition-stop", "track-instrument-output",
                         "midi-take-add", "comp-select", "edit-transaction", "undo"}

    def selection(self):
        return self.scope

    def supports(self, feature, scope):
        return feature in self.features and scope.track == "melody"

    def snapshot(self):
        return self.now

    def commit(self, base, scope, score):
        if self.now != base or scope != self.selection():
            raise ValueError("commit conflict")
        self.history.append(base)
        self.now = replace(base, revision=base.revision+1, score=score)
        return self.now

    def undo(self, receipt):
        if receipt != self.now or not self.history:
            raise ValueError("undo conflict")
        self.now = replace(self.now, revision=self.now.revision+1, score=self.history.pop().score)
        return self.now

    def start(self, base, scope):
        if base != self.snapshot() or scope != self.selection():
            raise ValueError("stale audition")
        self.events.append(("start", scope))
        return "voice"

    def output(self, token, track, notes):
        self.events.append(("output", token, track, notes))

    def stop(self, token):
        self.events.append(("stop", token))


class Database:
    """The conditional write and history entry share a SQLite transaction."""
    def __init__(self, path):
        self.path = path
        self.db = sqlite3.connect(path)
        with self.db:
            self.db.execute("CREATE TABLE IF NOT EXISTS project (id TEXT, rev INTEGER, score BLOB)")
            self.db.execute("CREATE TABLE IF NOT EXISTS history (id TEXT, rev INTEGER, old BLOB)")
            if not self.db.execute("SELECT 1 FROM project").fetchone():
                self.db.execute("INSERT INTO project VALUES ('project-B', 31, ?)", (ORIGINAL,))

    def selection(self):
        return GROUP

    def supports(self, feature, scope):
        return feature in ("midi-take-add", "comp-select", "edit-transaction", "undo")

    def snapshot(self):
        return Snapshot(*self.db.execute("SELECT * FROM project").fetchone())

    def write(self, base, score):
        changed = self.db.execute("UPDATE project SET score=?, rev=rev+1 WHERE id=? AND rev=? AND score=?",
                                  (score, base.project, base.revision, base.score))
        if changed.rowcount != 1:
            raise ValueError("commit conflict")

    def commit(self, base, scope, score):
        with self.db:
            if scope != self.selection():
                raise ValueError("selection changed")
            self.write(base, score)
            receipt = self.snapshot()
            self.db.execute("INSERT INTO history VALUES (?,?,?)", (base.project, receipt.revision, base.score))
        return receipt

    def undo(self, receipt):
        with self.db:
            row = self.db.execute("DELETE FROM history WHERE id=? AND rev=? RETURNING old",
                                  (receipt.project, receipt.revision)).fetchone()
            if not row:
                raise ValueError("undo conflict")
            self.write(receipt, row[0])
            return self.snapshot()


def pitches(raw):
    return [n.pitch for n in read_core_note_window(raw, 0, 960, 262144, 100000, "melody")]


class Acceptance(unittest.TestCase):
    def setUp(self):
        self.host = Memory()
        self.tool = ProcessTool()
        self.session = Session(self.host, self.tool)
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)

    def database(self):
        host = Database(Path(self.folder.name) / "project.db")
        self.addCleanup(host.db.close)
        return host

    def test_audition(self):
        base = self.host.snapshot()
        scope = replace(TRACK, start=240, end=720)
        self.host.scope = scope
        plan = self.session.prepare(LISTEN, scope)
        self.session.apply(plan)
        self.session.stop()
        self.session.stop()
        start, output, stop = self.host.events
        self.assertEqual(start, ("start", scope))
        self.assertEqual(output[:3], ("output", "voice", "melody"))
        self.assertEqual([(n["start"], n["pitch"]) for n in output[3]], [(0, 64), (240, 71)])
        self.assertEqual(stop, ("stop", "voice"))
        self.assertEqual(self.host.snapshot(), base)
        self.assertFalse(self.host.history)

    def test_capabilities(self):
        for f in tuple(self.host.features):
            self.host.features.remove(f)
            op = LISTEN if f in ("audition-start", "audition-stop", "track-instrument-output") else EDIT
            self.assertNotIn(op, self.session.available(TRACK if op == LISTEN else GROUP))
            self.host.features.add(f)
        self.assertFalse(self.session.available(replace(TRACK, track="rhythm")))
        self.tool.propose = None
        self.assertFalse(self.session.available(GROUP))

    def test_failed_instrument_stops(self):
        self.host.scope = TRACK
        plan = self.session.prepare(LISTEN, TRACK)
        def fail(*args):
            raise RuntimeError("route lost")
        self.host.output = fail
        with self.assertRaises(RuntimeError):
            self.session.apply(plan)
        self.assertEqual(self.host.events[-1], ("stop", "voice"))
        self.assertEqual(self.host.now.score, ORIGINAL)

    def test_two_consumers(self):
        for host in (self.host, self.database()):
            session = Session(host, self.tool)
            base = host.snapshot()
            plan = session.prepare(EDIT, GROUP)
            self.assertEqual(base, host.snapshot())
            receipt = session.apply(plan)
            if isinstance(host, Database):
                host.db.close()
                host = self.database()
                session = Session(host, self.tool)
            self.assertEqual(host.snapshot(), receipt)
            self.assertEqual(receipt.revision, base.revision+1)
            before, after = map(json.loads, (ORIGINAL, receipt.score))
            old, new = [s["takeGroups"][0] for s in (before, after)]
            self.assertEqual(new["takes"][:-1], old["takes"])
            self.assertEqual(new["comps"][:-1], old["comps"])
            self.assertEqual(old["activeCompId"], "comp-second")
            self.assertEqual(new["activeCompId"], new["comps"][-1]["id"])
            self.assertEqual(new["comps"][-1]["compRegions"][0]["takeId"], new["takes"][-1]["id"])
            clips = after["tracks"][0]["clips"]
            self.assertEqual([c["enabled"] for c in clips], [False]*5+[True])
            self.assertEqual(new["takes"][-1]["clipIds"], [clips[-2]["id"]])
            self.assertEqual(new["comps"][-1]["outputClipIds"], [clips[-1]["id"]])
            self.assertEqual([n["pitch"] for n in clips[-2]["notes"]], [64, 71])
            self.assertEqual(pitches(receipt.score), [64, 71])
            before["tracks"][0]["clips"][3]["enabled"] = False
            del clips[-2:]
            new["takes"].pop()
            new["comps"].pop()
            new["activeCompId"] = old["activeCompId"]
            self.assertEqual(after, before)
            with self.assertRaises(ValueError):
                session.apply(plan)
            restored = session.undo(receipt)
            self.assertEqual(restored.score, ORIGINAL)
            self.assertEqual(pitches(restored.score), [67])
            with self.assertRaises(ValueError):
                session.undo(receipt)
            with self.assertRaises(ValueError):
                session.apply(plan)

    def test_scope_change(self):
        plan = self.session.prepare(EDIT, GROUP)
        self.host.scope = replace(GROUP, end=480)
        with self.assertRaisesRegex(ValueError, "stale"):
            self.session.apply(plan)
        self.assertFalse(self.host.history)

    def test_discovery_without_execution(self):
        descriptor = json.loads(self.tool.describe())
        # A native class may also offer unrelated operations.
        descriptor["operations"] = [row for row in descriptor["operations"]
                                    if row["operation"] in (LISTEN, EDIT)]
        self.tool.describe = lambda: json.dumps(descriptor).encode()
        self.assertEqual(len(self.session.discover()["operations"]), 2)
        descriptor["revisions"] = [2]
        self.assertFalse(self.session.available(TRACK))
        descriptor["revisions"] = [1]
        row = next(row for row in descriptor["operations"] if row["operation"] == LISTEN)
        row["target"] = "another-target"
        self.assertFalse(self.session.available(TRACK))
        row["target"] = "track-tick-range"
        row["requiredHostFeatures"] = []
        self.host.features.remove("audition-stop")
        self.assertFalse(self.session.available(TRACK))
        self.host.features.add("audition-stop")
        row["requiredHostFeatures"] = ["other-route"]
        self.assertFalse(self.session.available(TRACK))
        self.assertEqual(self.session.available(GROUP), (EDIT,))

    def test_disconnect(self):
        self.host.scope = TRACK
        self.session.apply(self.session.prepare(LISTEN, TRACK))
        self.session.disconnect()
        self.assertEqual(self.host.events[-1], ("stop", "voice"))
        with self.assertRaisesRegex(ValueError, "disconnected"):
            self.session.prepare(LISTEN, TRACK)

    def test_stale(self):
        plan = self.session.prepare(EDIT, GROUP)
        base = self.host.now
        for other in (replace(base, revision=8), replace(base, project="other"),
                      replace(base, score=ORIGINAL+b" ")):
            self.host.now = other
            with self.assertRaises(ValueError):
                self.session.apply(plan)
            self.assertEqual(self.host.now, other)
            self.assertFalse(self.host.history)

    def test_atomic_race(self):
        host, writer = self.database(), self.database()
        session = Session(host, self.tool)
        plan = session.prepare(EDIT, GROUP)
        commit = host.commit
        def raced(base, scope, score):
            writer.commit(base, scope, ORIGINAL+b" ")
            return commit(base, scope, score)
        host.commit = raced
        with self.assertRaisesRegex(ValueError, "commit conflict"):
            session.apply(plan)
        self.assertEqual(host.snapshot().score, ORIGINAL+b" ")
        self.assertEqual(host.db.execute("SELECT count(*) FROM history").fetchone()[0], 1)

    def test_rollback_and_stale_undo(self):
        host = self.database()
        session = Session(host, self.tool)
        plan = session.prepare(EDIT, GROUP)
        host.db.execute("CREATE TRIGGER fail BEFORE INSERT ON history BEGIN SELECT RAISE(ABORT,'fail'); END")
        with self.assertRaises(sqlite3.IntegrityError):
            session.apply(plan)
        self.assertEqual(host.snapshot(), plan[2])
        host.db.execute("DROP TRIGGER fail")
        receipt = session.apply(plan)
        newer = host.commit(receipt, GROUP, receipt.score+b" ")
        with self.assertRaises(ValueError):
            session.undo(receipt)
        self.assertEqual(host.snapshot(), newer)

    def test_scope_and_proposal(self):
        self.host.scope = replace(GROUP, start=1)
        with self.assertRaisesRegex(ValueError, "whole owned group"):
            self.session.prepare(EDIT, self.host.scope)
        self.host.scope = GROUP
        plan = self.session.prepare(EDIT, GROUP)
        for field, value in (("trackId", "rhythm"), ("endTick", 961), ("activeCompId", "comp-first"),
                             ("duration", 961), ("pitch", True), ("id", "first")):
            obj = json.loads(plan[-1])
            target = obj if field == "id" else obj["notes"][1] if field in ("duration", "pitch") else obj["context"]
            target[field] = value
            with self.assertRaises(ValueError):
                self.session.apply((*plan[:-1], json.dumps(obj).encode()))
        self.host.features.remove("undo")
        with self.assertRaises(ValueError):
            self.session.apply(plan)
        self.assertFalse(self.host.history)
        self.assertEqual(self.host.now.score, ORIGINAL)


if __name__ == "__main__":
    unittest.main(verbosity=2)
