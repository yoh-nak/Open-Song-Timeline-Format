# SPDX-License-Identifier: MIT
"""Exercise the timestamp verifier without claiming a physical MIDI capture."""

from importlib import import_module
import unittest

check = import_module("check-mpe-winmm")
ROWS = [(0, "first-a", "note-on", 0, 4212113),
        (4, "first-a", "note-off", 85333, 17793)]
TRACE = ["start 100", "send 4212113 100000 100002 100030", "send 17793 185333 185334 185401",
         "recv 4212113 101", "recv 17793 186"]


class TestWinmmTrace(unittest.TestCase):
    def verify(self, *lines):
        return check.verify("\n".join(lines or TRACE), ROWS, 25_000)

    def expect_refusal(self, code, *, index=None, replacement=None):
        trace = TRACE.copy()
        if replacement is None:
            trace.pop(index)
        else:
            trace[index] = replacement
        with self.assertRaises(check.Refusal) as error:
            self.verify(*trace)
        self.assertEqual(error.exception.diagnostic["code"], code)
        return error.exception.diagnostic

    def test_match_respects_driver_quantization(self):
        result = self.verify()
        self.assertEqual(result["packets"][0]["receiveBoundsUs"], [100002, 102100])
        self.assertEqual(result["packets"][1]["sourceTick"], 4)

    def test_missing_packet(self):
        self.expect_refusal("MPE_WINMM_PACKET_COUNT", index=4)

    def test_changed_message_has_score_location(self):
        diagnostic = self.expect_refusal("MPE_WINMM_PACKET_MISMATCH", index=4, replacement="recv 17794 186")
        self.assertEqual((diagnostic["targetId"], diagnostic["sourceTick"]), ("first-a", 4))

    def test_timestamp_before_send(self):
        self.expect_refusal("MPE_WINMM_RECEIVE_BEFORE_SEND", index=3, replacement="recv 4212113 98")

    def test_timestamp_regression(self):
        self.expect_refusal("MPE_WINMM_CLOCK_ORDER", index=4, replacement="recv 17793 100")

    def test_substituted_clock(self):
        self.expect_refusal("MPE_WINMM_CLOCK_ORDER", index=2, replacement="send 17793 185334 185334 185401")

    def test_excess_delay(self):
        self.expect_refusal("MPE_WINMM_TIMING_BUDGET", index=4, replacement="recv 17793 240")

    def test_bad_driver_record(self):
        self.expect_refusal("MPE_WINMM_TRACE_INVALID", index=3, replacement="recv 4212113 -3")


if __name__ == "__main__":
    unittest.main()
