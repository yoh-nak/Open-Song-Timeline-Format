# SPDX-License-Identifier: MIT
import json
from pathlib import Path
from struct import pack
from tempfile import TemporaryDirectory
import unittest

from check_vst3_address_fallback import CONTROL_REFERENCE_FRAMES, FRAMES, RATE, read_case, reference_voice, verify


class Vst3AddressFallbackTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        for case in ("split", "same"):
            split = case == "split"
            case_dir = self.root / case
            values = ((0, 0, 0, 64 / 127, 0), (2400, 0, int(split), 96 / 127, 0 if split else 11),
                      (3600, 3, 0, 32 / 127, 0), (4800, 1, 0, 0, 0), (7200, 1, int(split), 0, 0 if split else 5))
            rows = [dict(type=kind, bus=0, channel=channel, key=69, noteId=-1, expressionTypeId=-1,
                         blockError=error, processMode=0, projectBlockFrame=frame, blockFrame=10000 + frame,
                         offset=0, value=value)
                    for frame, kind, channel, value, error in values]
            trace = json.dumps(dict(sampleRate=RATE, omitted=0, events=rows))
            pcm = bytearray()
            for frame in range(FRAMES):
                sample = (reference_voice(frame, 0, 4800, 64 / 127, expression_gain=32 / 127)
                          if split or frame < CONTROL_REFERENCE_FRAMES else 0)
                if split:
                    sample += reference_voice(frame, 2400, 7200, 96 / 127)
                pcm.extend(pack("<ff", sample, sample))
            for run in (case_dir, case_dir / "reopen"):
                (run / "trace").mkdir(parents=True)
                (run / "trace/notes-0.json").write_text(trace, encoding="utf-8")
                (run / "audio.f32le").write_bytes(pcm)
                (run / "stored-notes.txt").write_text(
                    f"0 4800 0 69 64\n2400 {7200 if split else 4800} {int(split)} 69 96\n", encoding="utf-8")
            (case_dir / "project.bin").write_bytes(b"saved test project")

    def test_replay_distinguishes_capabilities(self):
        retained = self.root / "retained"
        observed = verify(self.root, retained)
        self.assertEqual(observed, verify(retained))
        self.assertEqual(observed["capabilities"]["nativeNoteIdentity"]["status"], "refused")
        self.assertEqual(observed["capabilities"]["channelPitchFallback"]["status"], "verified")
        self.assertEqual(observed["capabilities"]["sameAddressOverlap"]["status"], "refused")
        self.assertEqual(observed["capabilities"]["savedProjectReopen"]["status"], "verified")

    def test_equal_but_wrong_pcm_is_rejected(self):
        for run in ("split", "split/reopen"):
            (self.root / run / "audio.f32le").write_bytes(bytes(FRAMES * 8))
        with self.assertRaisesRegex(ValueError, "Split-channel PCM"):
            verify(self.root)
        for run in ("same", "same/reopen"):
            (self.root / run / "audio.f32le").write_bytes(bytes(FRAMES * 8))
        with self.assertRaisesRegex(ValueError, "Ambiguity control prefix"):
            read_case(self.root / "same", split=False)

    def test_refused_events_cannot_qualify_as_accepted(self):
        for run in ("same", "same/reopen"):
            path = self.root / run / "trace/notes-0.json"
            report = json.loads(path.read_bytes())
            report["events"][1]["blockError"] = 0
            path.write_text(json.dumps(report), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "ambiguity control"):
            verify(self.root)
