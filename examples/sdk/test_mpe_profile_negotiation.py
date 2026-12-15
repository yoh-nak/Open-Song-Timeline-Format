# SPDX-License-Identifier: MIT
from importlib import import_module
import unittest
from unittest.mock import Mock


negotiation = import_module("check-mpe-profile-negotiation")


class MpeProfileNegotiationTests(unittest.TestCase):
    def test_invalid_zone_or_peer_is_refused_before_transmitting(self):
        for initiator, responder, manager, members in ((1, 1, 0, 2), (1, 2, 14, 2), (1, 2, 0, 0)):
            with self.subTest(manager=manager, members=members):
                exchange = Mock()
                with self.assertRaisesRegex(ValueError, "contiguous MPE zone"):
                    negotiation.negotiate(exchange, initiator, responder, manager, members)
                exchange.assert_not_called()

    def test_rejects_sys_ex_payload_containing_status_byte(self):
        malformed = bytes.fromhex("f0 7e 00 0d 21 02 02 00 00 00 01 00 00 00 80 00 00 00 f7")
        exchange = Mock(return_value=malformed)
        with self.assertRaises(negotiation.NegotiationRefusal) as caught:
            negotiation.negotiate(exchange, 1, 2, 0, 2)
        self.assertEqual(caught.exception.diagnostic["code"], "MPE_CI_MALFORMED_REPLY")
        exchange.assert_called_once()

    def test_profile_lists_require_exact_payload(self):
        with self.assertRaisesRegex(negotiation.NegotiationRefusal, "Profile count"):
            negotiation.profile_lists(bytes.fromhex("00 00 01 00 7e 31 00 01 01 00"))
