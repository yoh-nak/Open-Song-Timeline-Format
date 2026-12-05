# SPDX-License-Identifier: MIT
"""Probe the independent Harmony Provider process and SDK verification."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class LocalHarmonyProviderTests(unittest.TestCase):
    command = ["node", Path(__file__).with_name("local-harmony-provider.mjs"), sys.executable]

    def test_review_four_chords(self):
        reply = subprocess.run(self.command, capture_output=True, check=True, timeout=12)
        result = json.loads(reply.stdout)
        self.assertEqual(result["engine"], "org.ostf.example.local-harmony")
        self.assertEqual(result["chords"], [
            {"label": "C", "start": 0},
            {"label": "F", "start": 3840},
            {"label": "Dm", "start": 7680},
            {"label": "G", "start": 11520},
        ])

    def test_invalid_worker_replies(self):
        prelude = (
            'import json, sys, time\n'
            'request = json.load(sys.stdin)\n'
            'assert set(request["context"]) == {"key", "mode", "ending", "ppq", "startTick", "ticksPerBar"}\n'
            'def reply(request_id, degrees):\n'
            '    print(json.dumps({"version": 1, "requestId": request_id, "result": {\n'
            '        "engineId": "example", "engineVersion": "1", "degrees": degrees}}))\n'
        )
        cases = (
            ('reply("stale", [1, 4, 2, 5])', b"Unexpected Harmony worker reply"),
            ('reply(request["requestId"], [1, 4, 2, 1])', b"does not end on the requested degree"),
            ('print("x" * 5000)', b"exceeded its output limit"),
            ("time.sleep(6)", b"timed out"),
        )
        with tempfile.TemporaryDirectory() as directory:
            worker = Path(directory) / "worker.py"
            for statement, diagnostic in cases:
                with self.subTest(statement=statement):
                    worker.write_text(prelude + statement + "\n", encoding="utf-8")
                    reply = subprocess.run([*self.command, worker], capture_output=True, timeout=12)
                    self.assertNotEqual(reply.returncode, 0)
                    self.assertEqual(reply.stdout, b"")
                    self.assertIn(diagnostic, reply.stderr)


if __name__ == "__main__":
    unittest.main()
