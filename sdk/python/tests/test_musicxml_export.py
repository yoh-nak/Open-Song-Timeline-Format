"""Exercise the public Python CLI and independently reconstruct note gates."""

from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from io import StringIO
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree as ET

from ostf_sdk import CoreNotePlacement as Note, preview_musicxml_initial_tempo, stage_notation_melody, stage_notation_repeats
from ostf_sdk.convert_cli import main


def melody(count, notes, **options):
    return stage_notation_melody(count, notes, **options).copy_bytes()


def gates(root):
    pending, result = {}, []
    tick = 0
    for measure in root.findall("part/measure"):
        start = tick
        for item in measure:
            if item.tag == "backup":
                tick -= int(item.findtext("duration"))
                assert tick == start
            if item.tag != "note":
                continue
            if item.find("chord") is None:
                onset = tick
                tick += int(item.findtext("duration"))
            end = onset + int(item.findtext("duration"))
            if item.find("rest") is not None:
                continue
            pitch = item.find("pitch")
            midi = (int(pitch.findtext("octave")) + 1) * 12 + "C D EF G A B".index(
                pitch.findtext("step")) + int(pitch.findtext("alter", "0"))
            key = (int(item.findtext("voice")), midi)
            edges = [t.get("type") for t in item.findall("tie")]
            assert edges == [t.get("type") for t in item.findall("notations/tied")]
            if "stop" in edges:
                beginning, previous = pending.pop(key)
                assert previous == onset
            else:
                beginning = onset
            if "start" in edges:
                pending[key] = beginning, end
            else:
                result.append((*key, beginning, end))
    assert not pending
    return sorted(result), tick


class MusicXmlExport(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = None
        if path := os.getenv("OSTF_MUSICXML_XSD"):
            from lxml import etree
            xsd = Path(path).resolve()
            local = xsd.read_bytes().replace(b"http://www.musicxml.org/xsd/", b"")
            cls.schema = etree.XMLSchema(etree.fromstring(local, base_url=xsd.as_uri()))

    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.source = Path(directory.name) / "score.ostf"
        self.target = self.source.with_suffix(".musicxml")

    def run_cli(self, data, error=None):
        self.source.write_bytes(data)
        out, err = StringIO(), StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            status = main(["export-musicxml", str(self.source), str(self.target)])
        self.assertEqual(self.source.read_bytes(), data)
        if error:
            self.assertEqual(status, 1)
            self.assertIn(error, err.getvalue())
            self.assertFalse(out.getvalue())
            return
        self.assertEqual(status, 0, err.getvalue())
        xml = self.target.read_bytes()
        self.target.unlink()
        report = json.loads(out.getvalue())
        self.assertEqual(report["sourceSha256"], sha256(data).hexdigest())
        self.assertEqual(report["outputSha256"], sha256(xml).hexdigest())
        if self.schema is not None:
            from lxml import etree
            self.schema.assertValid(etree.fromstring(xml))
        root = ET.fromstring(xml)
        self.assertEqual((root.tag, root.get("version")), ("score-partwise", "4.0"))
        score = json.loads(data)
        self.assertEqual(root.findtext("work/work-title"), score["song"]["title"])
        self.assertEqual(report["measures"], len(root.findall("part/measure")))
        expected = sorted((v, n["pitch"], n["start"], n["start"] + n["duration"])
                          for v, track in enumerate(score["tracks"], 1) for n in track["clips"][0]["notes"])
        self.assertEqual(gates(root), (expected, score["timeline"]["duration"]))
        preview = preview_musicxml_initial_tempo(xml, data, measure_id="bar:0", mark_id="opening")
        self.assertEqual(preview["playback"]["action"], "reuse")
        return xml

    def test_all_eighth_grid_gates(self):
        for start in range(0, 3840, 240):
            for end in range(start + 240, 3841, 240):
                with self.subTest(start=start, end=end):
                    self.run_cli(melody(2, [Note("n", start, end, 61)]))

    def test_voices_chords_and_unicode(self):
        source = melody(3, [Note("a", 240, 4320, 12), Note("b", 240, 4320, 127)],
                        lower_voice=[Note("c", 120, 840, 49)], allow_chords=True, dotted=True)
        score = json.loads(source)
        score["song"]["title"] = "空 & 海 <A>"
        score["timeline"]["tempoChanges"][0]["bpm"] = 108.125
        data = json.dumps(score).encode()
        xml = self.run_cli(data)
        self.assertEqual(xml, self.run_cli(data))
        self.assertIn(b'tempo="108.125"', xml)
        self.assertIn(b"<dot", xml)
        self.assertIn(b"<chord", xml)
        self.assertIn(b"<backup>", xml)

    def test_meters_pickup_and_tuplets(self):
        data = melody(3, [], meters=[(0, 3, 4), (1, 5, 8, (3, 2)), (2, 6, 8)], pickup_ticks=480)
        measures = ET.fromstring(self.run_cli(data)).findall("part/measure")
        self.assertEqual(measures[0].get("implicit"), "yes")
        self.assertEqual([m.findtext("attributes/time/beats") for m in measures], ["3", "3+2", "6"])
        for count in (3, 5):
            data = melody(1, [Note("a", 0, 480 // count, 60)], tuplets=[("melody", 0, count)])
            root = ET.fromstring(self.run_cli(data))
            self.assertEqual(len(root.findall(".//time-modification")), count)
            self.assertEqual([t.get("type") for t in root.findall(".//tuplet")], ["start", "stop"])

    def test_published_example(self):
        sample = Path(__file__).resolve().parents[3] / "examples/sdk/musicxml-playback/melody-export.ostf"
        self.assertEqual(self.run_cli(sample.read_bytes()), sample.with_suffix(".musicxml").read_bytes())

    def test_dense(self):
        self.run_cli(melody(64, [Note("n" + str(i), 240*i, 240*i+240, 12+i % 116) for i in range(512)]))

    def test_refusal(self):
        source = melody(1, [Note("a", 0, 480, 60)])
        repeated = stage_notation_repeats(melody(2, []), [(0, 2, 2)]).copy_bytes()
        self.run_cli(repeated, "SDK.UNSUPPORTED_FORMAT")
        self.run_cli(source.replace(b'"bpm":120', b'"bpm":0e999999999999999999999999'), "SDK.UNSUPPORTED_FORMAT")
        for invalid in (melody(1, [Note("a", 0, 480, 11)]), source.replace(b'"pitch":60', b'"pitch":61'),
                        source.replace(b'"bpm":120', b'"bpm":1001'), source.replace(b'"lyrics":', b'"extra":1,"lyrics":')):
            self.run_cli(invalid, "SDK.UNSUPPORTED_FORMAT")
            self.assertFalse(self.target.exists())
        self.run_cli(source.replace(b'"bpm":120', b'"bpm":120.0000001'), "SDK.UNSUPPORTED_FORMAT")
        self.run_cli(source.replace(b'"title":"Melody"', b'"title":"a\\u0001b"'), "SDK.UNSUPPORTED_FORMAT")
        self.run_cli(b"{", "SDK.")
        self.run_cli(b"x" * 1048577, "SDK.RESOURCE_LIMIT")
        self.assertFalse(self.target.exists())
        self.target.write_bytes(b"keep")
        self.run_cli(source, "CLI.OUTPUT_EXISTS")
        self.assertEqual(self.target.read_bytes(), b"keep")


if __name__ == "__main__":
    unittest.main()
