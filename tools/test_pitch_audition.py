# SPDX-License-Identifier: MIT
"""Run with the local controlled and vocal sessions. No listener responses are collected."""
import base64
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
import wave

from pitch_audition import TASKS, VARIANTS, check, page, prepare


class Audition(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.digest, cls.clips = prepare(ROOT)

    def test_clips(self):
        self.assertEqual(len(self.clips), 20)
        content = page(self.digest, self.clips)
        for task, folder, start, end, *_ in TASKS:
            for name in ("source", *VARIANTS):
                data = self.clips[task + "/" + name]
                self.assertIn(base64.b64encode(data).decode(), content)
                with wave.open(str(ROOT / folder / (name + ".wav"))) as original, \
                        wave.open(io.BytesIO(data)) as clip:
                    original.setpos(start)
                    self.assertEqual(clip.getframerate(), original.getframerate())
                    self.assertEqual(clip.getnframes(), end-start)
                    self.assertEqual(clip.readframes(end-start), original.readframes(end-start))

    def test_synthetic_answers(self):
        answers = {t[0] + "/" + key: "unsure" for t in TASKS for key in VARIANTS}
        answers["edges/up"] = "issue"
        answers["gap/down"] = "ok"
        report = dict(format="pitch-ratings/1", sessionSha256=self.digest, answers=answers)
        raw = json.dumps(report)
        result = check(raw, self.digest)
        self.assertEqual(result["counts"], dict(ok=1, issue=1, unsure=13))
        self.assertEqual(len(result["review"]), 14)
        for bad in ("[]", raw.replace(self.digest, "0"*64), raw.replace('"issue"', 'false'),
                    raw.replace('"issue"', '"unknown"'), raw.replace('"edges/up"', '"extra"'),
                    raw.replace('"answers":', '"answers": {}, "answers":'),
                    json.dumps(dict(report, extra=True)), json.dumps(dict(report, answers={})),
                    json.dumps(dict(report, answers=dict(answers, extra="ok")))):
            with self.subTest(bad=bad[:80]), self.assertRaises(ValueError):
                check(bad, self.digest)

    def test_stale_inputs(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp) / "controlled"
            folder.mkdir()
            for name in ("source.wav", "analysis.json", "up.curve.json",
                         "up.receipt.json", "up.wav"):
                target = folder / name
                shutil.copyfile(ROOT / "controlled" / name, target)
                original = target.read_bytes()
                target.write_bytes(original[:-1] + bytes([original[-1] ^ 1]))
                with self.subTest(name=name), self.assertRaises(ValueError):
                    prepare(Path(temp))
                target.write_bytes(original)


if __name__ == "__main__":
    ROOT = Path(sys.argv.pop(1))
    unittest.main()
