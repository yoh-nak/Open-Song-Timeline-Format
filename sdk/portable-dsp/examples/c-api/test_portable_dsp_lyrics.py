# SPDX-License-Identifier: MIT
import base64
import json
import math
import os
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
import wave

from portable_dsp_lyrics import lyric_candidates_wav, lyric_lrc
from portable_dsp_transcribe import windows_provider


class LyricsTest(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.audio = Path(folder.name) / "take.wav"
        self.options = dict(layer_id="lead", language="ja-JP", channel=1, start_frame=800)
        # Left is continuous accompaniment. Right has two identical two-note runs.
        note = lambda hz: [round(9000 * math.sin(math.tau * hz * i / 16000)) for i in range(3200)]
        run = note(220) + [0] * 800 + note(330)
        values = [0] * 2400 + run + [0] * 4800 + run + [0] * 1600
        with wave.open(str(self.audio), "wb") as wav:
            wav.setparams((2, 2, 16000, 0, "NONE", ""))
            wav.writeframes(b"".join(struct.pack("<hh", 4000, x) for x in values))

    def test_repeated_lines_melisma_and_offsets(self):
        before = self.audio.read_bytes()
        report = lyric_candidates_wav(self.audio, lines=["空", "空"], **self.options)
        self.assertEqual(report["textOrigin"], "supplied")
        self.assertEqual([(x["startFrame"], x["endFrameExclusive"], x["words"])
                          for x in report["lines"]], [(2400, 9600, []), (14400, 21600, [])])
        self.assertNotEqual(report["lines"][0]["lineId"], report["lines"][1]["lineId"])
        self.assertEqual(lyric_lrc(report), "[00:00.15]空\n[00:00.90]空\n")
        self.assertEqual(before, self.audio.read_bytes())

    def test_count_mismatch_including_continuous_accompaniment(self):
        for change in (dict(channel=0), dict(gap_ms=301), dict(threshold=0.9), dict(gap_ms=50)):
            with self.assertRaisesRegex(ValueError, "active regions"):
                lyric_candidates_wav(self.audio, lines=["a", "b"], **(self.options | change))

    def test_provider_preserves_word_times(self):
        length = 5000
        def recognize(raw, rate, language):
            word = dict(text="海", confidence=0.8, startTicks=100000, durationTicks=100000)
            phrase = dict(text="海", pcm=base64.b64encode(raw[:length]).decode(), words=[word])
            return dict(engine="fixture", language=language, phrases=[phrase])

        # Identical audio appears twice, so a short fragment cannot establish its position.
        with self.assertRaisesRegex(ValueError, "Ambiguous"):
            lyric_candidates_wav(self.audio, provider=recognize, **self.options)
        length = 26000  # include the whole intervening rest and the second onset
        report = lyric_candidates_wav(self.audio, provider=recognize, **self.options)
        self.assertEqual(report["textOrigin"], "recognizer")
        self.assertEqual(report["lines"][0]["words"][0]["startFrame"], 960)
        self.assertEqual(lyric_lrc(report), "[00:00.05]海\n")
        with self.assertRaises(ValueError):
            lyric_candidates_wav(self.audio, provider=recognize, lines=["海"], **self.options)

    def test_ambiguous_preview_and_unsafe_labels(self):
        report = lyric_candidates_wav(self.audio, lines=["a", "b"], **self.options)
        report["lines"][1]["startFrame"] = 2401
        with self.assertRaises(ValueError):
            lyric_lrc(report)
        report["lines"][0]["text"] = "[00:01.00]extra"
        with self.assertRaisesRegex(ValueError, "Unsafe"):
            lyric_lrc(report)
        with self.assertRaises(ValueError):
            lyric_candidates_wav(self.audio, lines=["a\nb", "c"], **self.options)

    def test_cli_never_overwrites_preview(self):
        lines = self.audio.with_suffix(".txt")
        lines.write_text("空\n光\n", encoding="utf8")
        preview = self.audio.with_suffix(".lrc")
        cmd = [sys.executable, str(Path(__file__).with_name("portable_dsp_lyrics.py")), str(self.audio),
               "--lines", str(lines), "--layer-id", "lead", "--language", "ja-JP",
               "--channel", "1", "--lrc", str(preview)]
        report = json.loads(subprocess.check_output(cmd))
        self.assertEqual(preview.read_text(encoding="utf8"), lyric_lrc(report))
        preview.write_bytes(b"keep")
        self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
        self.assertEqual(preview.read_bytes(), b"keep")

    @unittest.skipUnless(os.getenv("OSTF_SPEECH_TEST_WAV"), "optional local Japanese speech probe")
    def test_real_provider_to_lyric_preview(self):
        result = lyric_candidates_wav(os.environ["OSTF_SPEECH_TEST_WAV"], layer_id="test",
                                      language="ja-JP", provider=windows_provider)
        self.assertEqual(result["status"], "candidate")
        self.assertGreaterEqual(len(result["lines"]), 2)
        print(lyric_lrc(result))


if __name__ == "__main__":
    unittest.main()
