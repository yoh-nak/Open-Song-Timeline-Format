"""Check both archive identity and the score recovered by the public CLI."""
from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from io import BytesIO, StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from ostf_sdk.convert_cli import main

FIXTURES = Path(__file__).resolve().parents[3] / "examples/sdk/musicxml-playback"


def bundle(xml, path="music/part.xml", extra=False):
    stream = BytesIO()
    with ZipFile(stream, "w") as z:
        z.writestr("META-INF/container.xml", (
            f'<container><rootfiles><rootfile full-path="{path}"/></rootfiles></container>'))
        z.writestr(path, xml)
        if extra:
            z.writestr("another.xml", xml)
    return stream.getvalue()


class Container(unittest.TestCase):
    def run_cli(self, action, source, reject=False, added=None, stems=None):
        with TemporaryDirectory() as folder:
            src, dst = Path(folder) / "入力", Path(folder) / "output"
            src.write_bytes(source)
            out, err = StringIO(), StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main([action, str(src), str(dst)])
            self.assertEqual(src.read_bytes(), source)
            if reject:
                self.assertEqual(code, 1)
                self.assertIn("SDK.", err.getvalue())
                self.assertFalse(dst.exists())
                return
            self.assertEqual(code, 0, err.getvalue())
            result = dst.read_bytes()
            report = json.loads(out.getvalue())
            self.assertTrue(report["projectionChecked"])
            self.assertEqual(report["sourceSha256"], sha256(source).hexdigest())
            self.assertEqual(report["outputSha256"], sha256(result).hexdigest())
            self.assertEqual(report.get("addedPickupRests"), added)
            self.assertEqual(report.get("addedStemCount"), stems)
            return result

    def test_tied_pickup_archive(self):
        xml = (FIXTURES / "tied-pickup.musicxml").read_bytes()
        added = [{"partNumber": 1, "voice": 2, "durationTicks": 720}]
        score = self.run_cli("import-musicxml", xml, added=added, stems=3)
        self.assertEqual(self.run_cli("import-musicxml", bundle(xml), added=added, stems=3), score)
        packed = self.run_cli("export-mxl", score)
        self.assertEqual(self.run_cli("import-musicxml", packed), score)

    def test_omitted_pickup_voice(self):
        xml = (FIXTURES / "mixed-pickup.musicxml").read_bytes()
        added = [{"partNumber": 2, "voice": 1, "durationTicks": 720}]
        score = self.run_cli("import-musicxml", xml, added=added)
        self.assertEqual(self.run_cli("import-musicxml", bundle(xml), added=added), score)
        packed = self.run_cli("export-mxl", score)
        self.assertEqual(self.run_cli("import-musicxml", packed), score)

    def test_grouped_beam_archive(self):
        from ostf_sdk import CoreNotePlacement, stage_notation_beams, stage_piano_score
        score = stage_piano_score(1, [CoreNotePlacement("entry", 720, 1200, 60)], [], [],
                                  meters=[(0, 5, 8, [3, 2])], tuplets=[("melody", 720, 5)]).copy_bytes()
        source = stage_notation_beams(score, ["event:entry:2"]).copy_bytes()
        packed = self.run_cli("export-mxl", source)
        reopened = self.run_cli("import-musicxml", packed)
        self.assertEqual(self.run_cli("export-musicxml", reopened), self.run_cli("export-musicxml", source))
        self.assertEqual(self.run_cli("export-mxl", reopened), packed)

    def test_archive_identity(self):
        for name in ("choir-input", "ensemble-input", "piano-input", "rests-input", "chord-input"):
            with self.subTest(name=name):
                xml = (FIXTURES / (name + ".musicxml")).read_bytes()
                core = self.run_cli("import-musicxml", xml)
                self.assertEqual(self.run_cli("import-musicxml", bundle(xml)), core)
                packed = self.run_cli("export-mxl", core)
                self.assertEqual(self.run_cli("export-mxl", core), packed)
                with ZipFile(BytesIO(packed)) as z:
                    self.assertEqual(z.namelist()[0], "mimetype")
                    self.assertEqual(z.read("score.musicxml"), self.run_cli("export-musicxml", core))
                self.assertEqual(self.run_cli("import-musicxml", packed), core)

    def test_refusals(self):
        xml = (FIXTURES / "choir-input.musicxml").read_bytes()
        for bad in (bundle(xml, "../song.xml"), bundle(xml, extra=True), bundle(xml)[:-10],
                    bundle(xml).replace(xml, b"!" + xml[1:]), bundle(b"not XML"),
                    bundle(xml).replace(b"<container>", b"<!DOCTYPE x")):
            self.run_cli("import-musicxml", bad, True)
