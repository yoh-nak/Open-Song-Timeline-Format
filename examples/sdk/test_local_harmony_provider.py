# SPDX-License-Identifier: MIT
"""Probe the independent Harmony Provider process and SDK verification."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class LocalHarmonyProviderTests(unittest.TestCase):
    commands = (
        ["node", Path(__file__).with_name("local-harmony-provider.mjs"), sys.executable],
        [sys.executable, Path(__file__).with_name("local-harmony-provider.py")],
    )

    def test_review_four_chords(self):
        results = [json.loads(subprocess.run(command, capture_output=True, check=True, timeout=12).stdout)
                   for command in self.commands]
        self.assertEqual(*results)
        result = results[0]
        self.assertEqual(result["engine"], "org.ostf.example.local-harmony")
        self.assertEqual(result["scoreSha256"], "b9df672c00c49764bfea0107aa34ca0ed98b7798e79ab70ac3d447597e1ac5ff")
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
            ('print("x" * 500000)', b"exceeded its output limit"),
            ("time.sleep(6)", b"timed out"),
        )
        with tempfile.TemporaryDirectory() as directory:
            worker = Path(directory) / "worker.py"
            for statement, diagnostic in cases:
                worker.write_text(prelude + statement + "\n", encoding="utf-8")
                for command in self.commands:
                    with self.subTest(host=command[0], statement=statement):
                        reply = subprocess.run([*command, worker], capture_output=True, timeout=12)
                        self.assertNotEqual(reply.returncode, 0)
                        self.assertEqual(reply.stdout, b"")
                        self.assertIn(diagnostic, reply.stderr)

    def test_seed_is_forwarded_to_the_same_worker_by_both_hosts(self):
        results = [
            json.loads(subprocess.run([*command, "--seed", "9"], capture_output=True, check=True, timeout=12).stdout)
            for command in self.commands
        ]
        self.assertEqual(*results)
        output = results[0]
        self.assertEqual(output["seed"], 9)
        self.assertEqual(output["engineVersion"], "2")
        self.assertEqual(output["chords"], [
            {"label": "C", "start": 0},
            {"label": "Dm", "start": 3840},
            {"label": "F", "start": 7680},
            {"label": "G", "start": 11520},
        ])

    def test_three_beat_source_tick_grid_reaches_the_worker(self):
        with tempfile.TemporaryDirectory() as directory:
            worker = Path(directory) / "worker.py"
            worker.write_text(
                'import json, sys\n'
                'request = json.load(sys.stdin)\n'
                'assert request["context"] == {"key":"C","mode":"major","ending":"dominant",'
                '"ppq":960,"startTick":0,"ticksPerBar":2880,"seed":9}\n'
                'print(json.dumps({"version":1,"requestId":request["requestId"],"result":'
                '{"engineId":"probe","engineVersion":"1","degrees":[1,2,4,5]}}))\n',
                encoding="utf-8",
            )
            results = [json.loads(subprocess.run(
                [*command, worker, "--seed", "9", "--waltz"], capture_output=True, check=True, timeout=12,
            ).stdout) for command in self.commands]
        self.assertEqual(*results)
        self.assertEqual(results[0]["chords"], [
            {"label": "C", "start": 0},
            {"label": "Dm", "start": 2880},
            {"label": "F", "start": 5760},
            {"label": "G", "start": 8640},
        ])

    def test_harmonic_minor_uses_the_external_raised_seventh(self):
        results = [json.loads(subprocess.check_output(
            [*command, "--harmonic-minor", "--waltz", "--seed", "9"], timeout=12,
        )) for command in self.commands]
        self.assertEqual(*results)
        result = results[0]
        self.assertEqual(result["mode"], "harmonic-minor")
        self.assertEqual(result["seed"], 9)
        self.assertEqual(result["engineVersion"], "3")
        self.assertEqual(result["chords"], [
            {"label": "Am", "start": 0},
            {"label": "Bdim", "start": 2880},
            {"label": "G#dim", "start": 5760},
            {"label": "E", "start": 8640},
        ])

    def test_meter_aware_worker_distinguishes_equal_length_bars(self):
        with tempfile.TemporaryDirectory() as directory:
            worker = Path(directory) / "worker.py"
            worker.write_text(
                'import json, sys\n'
                'request = json.load(sys.stdin)\n'
                'context = request["context"]\n'
                'assert request["version"] == 2 and context["ticksPerBar"] == 2880\n'
                'degrees = {"3/4":[1,2,4,5], "6/8":[1,4,2,5]}[context["meter"]]\n'
                'print(json.dumps({"version":2,"requestId":request["requestId"],"result":'
                '{"engineId":"probe","engineVersion":"1","degrees":degrees}}))\n',
                encoding="utf-8",
            )
            for arg, labels in (("--waltz", ["C", "Dm", "F", "G"]), ("--six-eight", ["C", "F", "Dm", "G"])):
                with self.subTest(meter=arg):
                    results = [json.loads(subprocess.check_output(
                        [*command, worker, arg, "--meter-context"], timeout=12,
                    )) for command in self.commands]
                    self.assertEqual(*results)
                    self.assertEqual(results[0]["chords"], [
                        {"label": label, "start": index * 2880} for index, label in enumerate(labels)
                    ])
            worker.write_text(worker.read_text(encoding="utf-8").replace('"version":2', '"version":1'), encoding="utf-8")
            for command in self.commands:
                result = subprocess.run([*command, worker, "--six-eight", "--meter-context"],
                                        capture_output=True, timeout=12)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, b"")
                self.assertIn(b"Unexpected Harmony worker reply", result.stderr)

    def test_bundled_worker_preserves_output_and_checks_the_meter_grid(self):
        outputs = [subprocess.check_output([*command, "--six-eight", *opts], timeout=12)
                   for command in self.commands for opts in ([], ["--meter-context"])]
        self.assertTrue(all(json.loads(output) == json.loads(outputs[0]) for output in outputs))
        worker = Path(__file__).with_name("local-harmony-worker.py")
        context = {"key": "C", "mode": "major", "ending": "dominant", "ppq": 960,
                   "startTick": 0, "ticksPerBar": 3840, "meter": "6/8"}
        result = subprocess.run([sys.executable, worker], capture_output=True, timeout=12, input=json.dumps({
            "version": 2, "operation": "harmony-degrees", "requestId": "test", "context": context,
        }).encode())
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, b"")
        self.assertIn(b"does not match the source tick grid", result.stderr)


if __name__ == "__main__":
    unittest.main()
