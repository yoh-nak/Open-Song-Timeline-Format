"""Exercise the optional PDF command without requiring it for base SDK installs."""
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from importlib.util import find_spec
from io import BytesIO, StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from ostf_sdk import CoreNotePlacement as Note, stage_notation_melody
from ostf_sdk.convert_cli import main


def melody(count, notes, **options):
    return stage_notation_melody(count, notes, **options).copy_bytes()


class ScorePdf(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.src = Path(temp.name) / "入力.ostf"
        self.dst = self.src.with_suffix(".pdf")

    def convert(self, source, error=None):
        self.src.write_bytes(source)
        out, err = StringIO(), StringIO()
        before = self.dst.read_bytes() if self.dst.exists() else None
        with redirect_stdout(out), redirect_stderr(err):
            status = main(["export-pdf", str(self.src), str(self.dst)])
        self.assertEqual(self.src.read_bytes(), source)
        if error:
            self.assertEqual(status, 1)
            self.assertIn(error, err.getvalue())
            self.assertEqual(out.getvalue(), "")
            self.assertEqual(self.dst.read_bytes() if self.dst.exists() else None, before)
            return
        self.assertEqual(status, 0, err.getvalue())
        pdf = self.dst.read_bytes()
        self.dst.unlink()
        report = json.loads(out.getvalue())
        self.assertTrue(pdf.startswith(b"%PDF-") and pdf.rstrip().endswith(b"%%EOF"))
        self.assertTrue(report["structureChecked"])
        self.assertEqual(report["operation"], "export-pdf")
        self.assertEqual(report["sourceSha256"], sha256(source).hexdigest())
        self.assertEqual(report["outputSha256"], sha256(pdf).hexdigest())
        if find_spec("pypdf"):
            from pypdf import PdfReader
            pages = PdfReader(BytesIO(pdf), strict=True).pages
            self.assertEqual(len(pages), report["pages"])
            for page in pages:
                self.assertAlmostEqual(float(page.mediabox.width), 595.28, places=1)
                self.assertAlmostEqual(float(page.mediabox.height), 841.89, places=1)
                self.assertIn("Quarter =", page.extract_text())
                self.assertIn(b" l ", page.get_contents().get_data())
        return report, pdf

    def test_optional_dependency(self):
        with patch.dict("sys.modules", {"reportlab.pdfgen.canvas": None}):
            self.convert(melody(1, []), "optional pdf extra")

    @unittest.skipUnless(find_spec("reportlab"), "optional pdf extra")
    def test_incomplete_document(self):
        with patch("reportlab.pdfgen.canvas.Canvas.save", return_value=None):
            self.convert(melody(1, []), "Incomplete PDF")

    @unittest.skipUnless(find_spec("reportlab"), "optional pdf extra")
    def test_playing_indications(self):
        score = json.loads(melody(2, [Note("tie", 1440, 2400, 66)]))
        attack, continuation = [e for e in score["notation"]["events"] if e["kind"] == "note"]
        attack["technical"] = dict(fingerings=["1", "3"], stringNumber=1, fret=2)
        continuation["technical"] = dict(fingerings=["p"], stringNumber=2, fret=0)
        raw = json.dumps(score, separators=(",", ":")).encode()
        report, pdf = self.convert(raw)
        self.assertEqual((report["fingeringEvents"], report["stringFretEvents"]), (2, 2))
        self.assertEqual(self.convert(raw)[1], pdf)
        if find_spec("pypdf"):
            from pypdf import PdfReader
            text = PdfReader(BytesIO(pdf)).pages[0].extract_text()
            for label in ("1/3", "fr. 2", "fr. 0"):
                self.assertIn(label, text)
        attack["technical"]["fingerings"] = ["W"*64]*2
        self.convert(json.dumps(score, separators=(",", ":")).encode(), "available bar width")

    @unittest.skipUnless(find_spec("reportlab"), "optional pdf extra")
    def test_pages_and_ties(self):
        data = melody(64, [Note("low", 0, 240, 57), Note("tie", 1440, 2400, 66),
                           Note("high", 2400, 3120, 84)], dotted=True)
        report, pdf = self.convert(data)
        self.assertEqual(report["measures"], 64)
        self.assertGreater(report["pages"], 1)
        self.assertFalse(report["notationRebuilt"])
        self.assertEqual(self.convert(data)[1], pdf)
        self.dst.write_bytes(b"keep")
        self.convert(data, "CLI.OUTPUT_EXISTS")

    @unittest.skipUnless(find_spec("reportlab"), "optional pdf extra")
    def test_reviewed_profile(self):
        data = json.loads(melody(2, [Note("m1b1", 0, 480, 66), Note("m2b2", 2400, 2880, 70)]))
        del data["notation"]
        report, _ = self.convert(json.dumps(data).encode())
        self.assertTrue(report["notationRebuilt"])
        data["unknown"] = 1
        self.convert(json.dumps(data).encode(), "SDK.UNSUPPORTED_FORMAT")

    @unittest.skipUnless(find_spec("reportlab"), "optional pdf extra")
    def test_refusals(self):
        for source in (melody(1, [Note("low", 0, 480, 56)]),
                       melody(1, [Note("a", 0, 480, 60), Note("b", 0, 480, 64)], allow_chords=True),
                       melody(1, [], lower_voice=[Note("bass", 0, 480, 60)]),
                       melody(1, [Note("a", 0, 160, 60)], tuplets=[("melody", 0, 3)])):
            self.convert(source, "SDK.UNSUPPORTED_FORMAT")
        self.convert(b"{", "SDK.")
        self.convert(b"x"*1048577, "SDK.RESOURCE_LIMIT")

    @unittest.skipUnless(find_spec("reportlab"), "optional pdf extra")
    def test_meter_changes_and_lyrics(self):
        data = json.loads(melody(2, [Note("a", 0, 480, 60)], meters=[(0, 4, 4), (1, 3, 4)]))
        data["lyrics"] = dict(documents=[dict(id="d")], phrases=[dict(id="p", documentId="d", text="la")],
                              voices=[dict(id="v", documentId="d", trackId="melody")],
                              units=[dict(id="u", phraseId="p", text="la")],
                              alignments=[dict(id="a1", voiceId="v", unitIds=["u"], noteIds=["a"])])
        _, pdf = self.convert(json.dumps(data).encode())
        if find_spec("pypdf"):
            from pypdf import PdfReader
            self.assertIn("la", PdfReader(BytesIO(pdf)).pages[0].extract_text())
