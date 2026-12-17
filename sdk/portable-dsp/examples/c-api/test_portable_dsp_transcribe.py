# SPDX-License-Identifier: MIT
import base64
import hashlib
import math
import os
from pathlib import Path
import struct
import tempfile
import unittest
import wave

from portable_dsp_transcribe import transcribe_wav, windows_provider


class TranscriptTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.wav = Path(tmp.name) / "input.wav"
        self.right = struct.pack("<1000h", *range(1000))
        stereo = b"".join(struct.pack("<hh", -i, i) for i in range(1000))
        with wave.open(str(self.wav), "wb") as stream:
            stream.setparams((2, 2, 10000, 0, "NONE", ""))
            stream.writeframes(stereo)
        self.word = dict(text="音", startTicks=1500, durationTicks=8000, confidence=0.7)
        self.phrase = dict(text="音", pcm=base64.b64encode(self.right[260:300]).decode(),
                           words=[self.word])
        self.report = dict(engine="fixture", language="ja-JP", phrases=[self.phrase])

    def run_fixture(self, **changes):
        args = dict(layer_id="take-2", language="ja-JP", start_frame=100, frame_count=800,
                    channel=1, provider=lambda *args: self.report)
        return transcribe_wav(self.wav, **(args | changes))

    def test_selection_and_word_clock(self):
        before = self.wav.read_bytes()

        def check(pcm, rate, language):
            self.assertEqual((pcm, rate, language), (self.right[200:1800], 10000, "ja-JP"))
            return self.report

        result = self.run_fixture(provider=check)
        self.assertEqual(self.wav.read_bytes(), before)
        self.assertEqual(result["pcmSha256"], hashlib.sha256(self.right[200:1800]).hexdigest())
        self.assertEqual(result["layerId"], "take-2")
        phrase = result["phrases"][0]
        self.assertEqual((phrase["startFrame"], phrase["endFrameExclusive"]), (130, 150))
        self.assertEqual(phrase["words"], [dict(text="音", startFrame=132, endFrameExclusive=140,
                                                confidence=0.7)])
        self.assertNotIn("pcm", phrase)

    def test_reject_wrong_channel_duplicate_or_reversed_audio(self):
        with self.assertRaises(ValueError):
            self.run_fixture(channel=0)
        self.phrase["pcm"] = base64.b64encode(bytes(20)).decode()
        with wave.open(str(self.wav), "wb") as stream:
            stream.setparams((2, 2, 10000, 0, "NONE", ""))
            stream.writeframes(bytes(4000))
        with self.assertRaisesRegex(ValueError, "Ambiguous"):
            self.run_fixture()

    def test_reject_reused_fragment(self):
        self.report["phrases"].append(self.phrase)
        with self.assertRaises(ValueError):
            self.run_fixture()

    def test_reject_invalid_word(self):
        for change in (dict(startTicks=-1), dict(confidence=math.nan), dict(durationTicks=0),
                       dict(durationTicks=30000), dict(text=" "), dict(confidence=True)):
            self.phrase["words"] = [self.word | change]
            with self.assertRaises(ValueError):
                self.run_fixture()
        self.phrase["words"] = [self.word, self.word]
        with self.assertRaises(ValueError):
            self.run_fixture()

    def test_no_recognition_and_invalid_selection(self):
        self.report["phrases"] = []
        self.assertEqual(self.run_fixture()["status"], "no-recognition")
        for change in (dict(channel=True), dict(channel=2), dict(frame_count=0),
                       dict(start_frame=-1), dict(language="en-US"), dict(layer_id="")):
            with self.assertRaises(ValueError):
                self.run_fixture(**change)

    @unittest.skipUnless(os.getenv("OSTF_SPEECH_TEST_WAV"), "optional local Japanese speech probe")
    def test_installed_recognizer(self):
        options = dict(layer_id="voice", language="ja-JP", provider=windows_provider)
        result = transcribe_wav(os.environ["OSTF_SPEECH_TEST_WAV"], **options)
        self.assertGreaterEqual(len(result["phrases"]), 2)
        for phrase in result["phrases"]:
            self.assertTrue(phrase["words"])
            print(phrase["text"], phrase["startFrame"], phrase["endFrameExclusive"])
        with wave.open(str(self.wav), "wb") as stream:
            stream.setparams((1, 2, 16000, 0, "NONE", ""))
            stream.writeframes(bytes(32000))
        self.assertEqual(transcribe_wav(self.wav, **options)["status"], "no-recognition")


if __name__ == "__main__":
    unittest.main()
