# SPDX-License-Identifier: MIT
"""Check the two-bar composition example with both SDKs."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class PhraseSequenceTests(unittest.TestCase):
    directory = Path(__file__).resolve().parent
    source = directory / "phrase-two-bars.ostf"
    commands = (
        [os.environ.get("OSTF_TEST_NODE", "node"), directory / "offline-phrase-sequence.mjs"],
        [sys.executable, directory / "offline-phrase-sequence.py"],
    )

    def setUp(self):
        self.environment = os.environ.copy()
        installed = self.environment.get("OSTF_TEST_INSTALLED_PYTHON")
        if installed:
            self.environment.pop("NODE_OPTIONS", None)
            bootstrap = (
                "import runpy, sys; script, target = sys.argv[1:3]; "
                "sys.argv = [script, *sys.argv[3:]]; sys.path.insert(0, target); "
                "runpy.run_path(script, run_name='__main__')"
            )
            self.commands = (
                self.commands[0],
                [sys.executable, "-I", "-c", bootstrap, self.commands[1][1], installed],
            )

    def test_both_sdks_write_the_same_two_bars(self):
        waltz = self.directory / "phrase-two-bars-waltz.ostf"
        for score, arguments, ticks, counts in (
            (self.source, [], 1920, (4, 3, 12)),
            (waltz, [waltz], 1440, (3, 2, 9)),
        ):
            with self.subTest(score=score.name):
                outputs = [subprocess.check_output([*command, *arguments], env=self.environment, timeout=12)
                           for command in self.commands]
                self.assertEqual(*outputs)
                source = json.loads(score.read_bytes())
                result = json.loads(outputs[0])
                for track, count, offset in zip(result["tracks"], counts, (240, 480, 0), strict=True):
                    for clip, bar_start, local in zip(track["clips"], (0, ticks), (0, offset), strict=True):
                        self.assertEqual(len(clip["notes"]), count)
                        self.assertEqual(clip["notes"][0]["start"], local)
                        for note in clip["notes"]:
                            start = clip["start"] + note["start"]
                            self.assertGreaterEqual(start, bar_start)
                            self.assertLessEqual(start + note["duration"], bar_start + ticks)
                        clip["notes"] = []
                self.assertEqual(result, source)

    def test_unavailable_second_bar_emits_no_intermediate_score(self):
        source = json.loads(self.source.read_bytes())
        source["tracks"][2]["clips"][1]["enabled"] = False
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "disabled.ostf"
            original = json.dumps(source).encode()
            path.write_bytes(original)
            for command in self.commands:
                with self.subTest(executable=command[0]):
                    result = subprocess.run([*command, path], env=self.environment, capture_output=True, timeout=12)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(result.stdout, b"")
                    self.assertIn(b"enabled empty Clip", result.stderr)
                    self.assertEqual(path.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
