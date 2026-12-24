"""Installed SDK acceptance. The original example adapter is deliberately absent."""
from dataclasses import replace
import json
import unittest

from consumer import Acceptance, GROUP, TRACK, Memory, ProcessTool, ORIGINAL
from ostf_sdk.midi_session import EDIT, LISTEN, Session


class Handoff(unittest.TestCase):
    def setUp(self):
        self.host = Memory()
        self.tool = ProcessTool()
        self.session = Session(self.host, self.tool)

    def test_missing_callback_and_non_boolean_grant(self):
        self.host.output = None
        self.assertNotIn(LISTEN, self.session.available(TRACK))
        self.host.supports = lambda *_: "false"
        self.assertNotIn(EDIT, self.session.available(GROUP))

    def test_revoke_during_start(self):
        self.host.scope = TRACK
        start = self.host.start

        def revoke(*args):
            token = start(*args)
            self.host.features.remove("track-instrument-output")
            return token

        self.host.start = revoke
        plan = self.session.prepare(LISTEN, TRACK)
        with self.assertRaises(ValueError):
            self.session.apply(plan)
        self.assertEqual(self.host.events, [("start", TRACK), ("stop", "voice")])
        self.assertEqual(self.host.now.score, ORIGINAL)
        self.assertFalse(self.host.history)

    def test_exact_unrelated_tokens_and_revoked_undo(self):
        source = ORIGINAL.replace(b'"bpm": 120', b'"bpm": 1.200e2')
        self.assertNotEqual(source, ORIGINAL)
        self.host.now = replace(self.host.now, score=source)
        plan = self.session.prepare(EDIT, GROUP)
        candidate = self.session.validate(plan)
        self.assertIn(b'"bpm": 1.200e2', candidate)
        self.assertEqual(self.host.now.score, source)
        receipt = self.session.apply(plan)
        self.assertEqual(receipt.score, candidate)
        self.host.features.remove("undo")
        with self.assertRaises(ValueError):
            self.session.undo(receipt)
        self.assertEqual(self.host.now, receipt)
        self.host.features.add("undo")
        self.assertEqual(self.session.undo(receipt).score, source)

    def test_stop_during_edit_requires_fresh_selection(self):
        self.host.scope = TRACK
        self.session.apply(self.session.prepare(LISTEN, TRACK))
        self.host.scope = GROUP
        plan = self.session.prepare(EDIT, GROUP)
        stop = self.host.stop

        def change_selection(token):
            stop(token)
            self.host.scope = TRACK

        self.host.stop = change_selection
        with self.assertRaisesRegex(ValueError, "stale"):
            self.session.apply(plan)
        self.assertFalse(self.host.history)
        self.assertEqual(self.host.now.score, ORIGINAL)
        self.assertEqual(self.host.events[-1], ("stop", "voice"))

    def test_collision_with_an_unrelated_score_id(self):
        score = json.loads(ORIGINAL)
        score["tracks"][1]["id"] = "idea-7-take"
        self.host.now = replace(self.host.now, score=json.dumps(score).encode())
        with self.assertRaisesRegex(ValueError, "ID collision"):
            self.session.prepare(EDIT, GROUP)
        self.assertFalse(self.host.history)


if __name__ == "__main__":
    unittest.main(verbosity=2)
