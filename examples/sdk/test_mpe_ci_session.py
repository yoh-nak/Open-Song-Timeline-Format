# SPDX-License-Identifier: MIT
from copy import deepcopy
from importlib import import_module
import json
import unittest
from unittest.mock import Mock


session = import_module("check-mpe-ci-session")
ci = session.ci
ROUTE = {"manager": 1, "members": [2, 3]}


class MpeSessionTests(unittest.TestCase):
    def test_saved_negotiation_replays_and_rejects_changed_requests(self):
        planner = import_module("check-mpe-adoption")
        vector = json.loads((planner.HERE / "mpe-adoption-vectors.json").read_bytes())["cases"][0]
        score = planner.fixture_score((planner.HERE / "stacked-notes.ostf").read_bytes(), vector)
        captured = session.check_session(score, "complete")
        self.assertEqual(captured["status"], "sent")
        discovery, transcript = captured["discovery"], captured["profileExchange"]
        self.assertEqual(session.replay_route(discovery, transcript)[2], captured["route"])
        changed = deepcopy(transcript)
        changed[0]["request"] = changed[1]["request"]
        with self.assertRaisesRegex(ValueError, "Recorded requests differ"):
            session.replay_route(discovery, changed)

    def test_invalidate_local_or_peer_only(self):
        for target, expected in ((1, "MPE_CI_MUID_INVALIDATED"), (2, "MPE_CI_MUID_INVALIDATED"), (3, None)):
            with self.subTest(target=target):
                message = ci.packet(0x7f, 0x7e, 4, ci.BROADCAST, ci.uint7(target, 4))
                self.assertEqual(session.withdrawal(message, 1, 2, ROUTE), expected)

    def test_malformed_report_does_not_hide_packets_already_sent(self):
        send = Mock()
        messages = [[0, "first", "note-on", [0x91, 69, 64]], [4, "first", "note-off", [0x81, 69, 0]]]
        truncated = ci.packet(0, 0x25, 2, ci.BROADCAST, ci.PROFILE)
        sent, failure = session.send_performance(send, lambda: truncated, messages, 1, 2, ROUTE)
        self.assertEqual(sent, messages[:1])
        self.assertEqual(failure["heldNoteIds"], ["first"])
        self.assertEqual(failure["code"], "MPE_CI_MALFORMED_REPLY")
        send.assert_called_once_with(b"\x91\x45\x40")
