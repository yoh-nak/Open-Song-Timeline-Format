# SPDX-License-Identifier: MIT
from importlib import import_module
import sys
import unittest
from unittest.mock import Mock


winmm = import_module("check-mpe-ci-winmm")


class WinmmCiTests(unittest.TestCase):
    def test_exact_port_selection_rejects_missing_or_ambiguous_names(self):
        port = {"direction": "in", "index": 2, "name": "Reference"}
        self.assertEqual(winmm.select_port([port], "in", "Reference"), port)
        for ports in ([], [port, {**port, "index": 3}]):
            with self.assertRaisesRegex(ValueError, "exactly one"):
                winmm.select_port(ports, "in", "Reference")

    def test_midi_notes_cannot_be_forwarded_to_management_adapter(self):
        exchange = Mock()
        with self.assertRaisesRegex(ValueError, "MIDI-CI SysEx"):
            winmm.send_sysex(exchange, b"\x91\x45\x40")
        exchange.assert_not_called()

    def test_ready_send_receive_and_timeout_through_subprocess(self):
        packet = winmm.ci.packet(0, 0x20, 1, 2)
        adapter = (
            "import sys\n"
            "print('ready', flush=True)\n"
            "assert sys.stdin.readline().strip() == 'send ' + sys.argv[1]\n"
            "print('sent', flush=True)\n"
            "assert sys.stdin.readline().strip() == 'read 3001'\n"
            "print(sys.argv[1], flush=True)\n"
            "assert sys.stdin.readline().strip() == 'read 5'\n"
            "print('timeout', flush=True)\n"
            "assert not sys.stdin.readline()\n"
        )
        with winmm.probe_commands([sys.executable, "-u", "-c", adapter, packet.hex()]) as exchange:
            winmm.send_sysex(exchange, packet)
            self.assertEqual(winmm.receive_sysex(exchange, 3.0001), packet)
            self.assertIsNone(winmm.receive_sysex(exchange, .005))
