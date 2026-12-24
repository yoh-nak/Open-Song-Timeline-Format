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

from ostf_sdk import CoreNotePlacement as Note, preview_musicxml_initial_tempo, stage_notation_melody, stage_notation_repeats, stage_piano_score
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
        cls.reader = None
        if os.getenv("OSTF_MUSICXML_VEROVIO") == "1":
            import verovio
            cls.reader = verovio.toolkit()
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

    def import_cli(self, xml, error=None, splits=0):
        target = self.source.with_name("reopened.ostf")
        self.target.write_bytes(xml)
        out, err = StringIO(), StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            status = main(["import-musicxml", str(self.target), str(target)])
        self.assertEqual(self.target.read_bytes(), xml)
        self.target.unlink()
        if error:
            self.assertEqual(status, 1)
            self.assertIn(error, err.getvalue())
            self.assertFalse(out.getvalue())
            if error != "CLI.OUTPUT_EXISTS":
                self.assertFalse(target.exists())
            return
        self.assertEqual(status, 0, err.getvalue())
        data = target.read_bytes()
        target.unlink()
        report = json.loads(out.getvalue())
        self.assertTrue(report["projectionChecked"])
        self.assertEqual(report["splitNoteCount"], splits)
        self.assertEqual(report["sourceSha256"], sha256(xml).hexdigest())
        self.assertEqual(report["outputSha256"], sha256(data).hexdigest())
        return data

    def test_external_quarter_tempo_forms(self):
        for tempo in ('<sound tempo="90"/>',
                      '<direction><direction-type><metronome><beat-unit>quarter</beat-unit>'
                      '<per-minute>90</per-minute></metronome></direction-type></direction>'):
            xml = ('<score-partwise version="4.0"><part-list><score-part id="A"><part-name>Flute</part-name>'
                   '</score-part></part-list><part id="A"><measure number="1"><attributes><divisions>1</divisions>'
                   '<time><beats>4</beats><beat-type>4</beat-type></time></attributes>' + tempo +
                   '<note><pitch><step>A</step><octave>4</octave></pitch><duration>4</duration>'
                   '<type>whole</type></note></measure></part></score-partwise>').encode()
            if self.schema is not None:
                from lxml import etree
                self.schema.assertValid(etree.fromstring(xml))
            score = json.loads(self.import_cli(xml))
            self.assertEqual(score["timeline"]["tempoChanges"], [{"at": 0, "bpm": 90}])
            self.assertEqual(score["song"]["title"], "Flute")

    def test_choir_lyrics(self):
        from ostf_sdk import validate_core_vocal_references, read_core_lyric_window
        fixture = Path(__file__).resolve().parents[3] / "examples/sdk/musicxml-playback/choir-input.musicxml"
        xml = fixture.read_bytes()
        if self.schema is not None:
            from lxml import etree
            self.schema.assertValid(etree.fromstring(xml))
        data = self.import_cli(xml, splits=1)
        validate_core_vocal_references(data, len(data))
        score = json.loads(data)
        written = score["notation"]["lyrics"]
        self.assertEqual([r["verse"] for r in written], ["1", "2", "1", "2", "1"])
        self.assertEqual(written[0]["name"], "日本語")
        self.assertEqual(written[0]["placement"], "below")
        self.assertEqual(written[1]["components"][0],
                         dict(kind="text", text="morn", syllabic="begin", language="en"))
        lyrics = score["lyrics"]
        self.assertEqual([p["text"] for p in lyrics["phrases"]], ["あさ", "morning", "光 & 風"])
        self.assertEqual([v["trackId"] for v in lyrics["voices"]], ["p1:melody", "p1:melody", "p2:melody"])
        window = read_core_lyric_window(data, "p2:melody", 0, 1440, len(data), 2000000)
        self.assertEqual(window.unit_text[window.alignments[0].unit_ids[0]], "光 & 風")
        self.assertEqual(window.alignments[0].note_ids, ("p2:xml1.0",))
        replay = self.export_ensemble(data)
        self.assertEqual(self.import_cli(replay), data)
        self.assertEqual(len(ET.fromstring(replay).findall(".//lyric")), 5)
        for old, new in [(b'number="2"', b'number="1"'), (b'</text>', b'</text><extend/>'),
                         (b'>morn<', b'> <'), (b'<lyric>', b'<lyric color="#FF0000">')]:
            self.assertIn(old, xml)
            self.import_cli(xml.replace(old, new, 1), "SDK.")
        for old, new in [(b'"text":"morn"', b'"text":"noon"'),
                         (b'"noteIds":["p2:xml1.0"]', b'"noteIds":["p1:xml1.0"]'),
                         (b'"eventId":"p2:event:xml1.0:0"', b'"eventId":"p1:event:xml1.0:0"')]:
            self.assertIn(old, data)
            self.run_cli(data.replace(old, new, 1), "SDK.")
            self.assertFalse(self.target.exists())

    def test_syncopated_spelling(self):
        for ticks, value, pieces in [(480, "quarter", [240, 240]), (960, "half", [240, 480, 240])]:
            with self.subTest(value=value):
                source = self.run_cli(melody(1, [Note("n", 240, 240 + ticks, 60)]))
                root = ET.fromstring(source)
                bar = root.find("part/measure")
                attack, *tail = [n for n in bar.findall("note") if n.find("pitch") is not None]
                for note in tail:
                    bar.remove(note)
                attack.remove(attack.find("tie"))
                attack.remove(attack.find("notations"))
                attack.find("duration").text = str(ticks)
                attack.find("type").text = value
                ET.SubElement(ET.SubElement(attack, "lyric"), "text").text = "la"
                xml = ET.tostring(root)
                data = self.import_cli(xml, splits=1)
                replay = self.run_cli(data)
                result = ET.fromstring(replay)
                self.assertEqual(gates(result), ([(1, 60, 240, 240 + ticks)], 1920))
                pitched = [n for n in result.findall(".//note") if n.find("pitch") is not None]
                self.assertEqual([int(n.findtext("duration")) for n in pitched], pieces)
                self.assertEqual([n.findtext("lyric/text") for n in pitched], ["la"] + [None] * len(tail))
                self.assertEqual(self.import_cli(replay), data)
                for bad in [xml.replace(f"<type>{value}</type>".encode(), b"<type>whole</type>"),
                            xml.replace(b"</type><lyric>", b"</type><dot/><lyric>"),
                            xml.replace(b"<lyric>", b"<notations><fermata/></notations><lyric>")]:
                    self.assertNotEqual(bad, xml)
                    self.import_cli(bad, "SDK.UNSUPPORTED_FORMAT")

    def test_written_rest_groups(self):
        fixture = Path(__file__).resolve().parents[3] / "examples/sdk/musicxml-playback/rests-input.musicxml"
        xml = fixture.read_bytes()
        if self.schema is not None:
            from lxml import etree
            self.schema.assertValid(etree.fromstring(xml))
        data = self.import_cli(xml)
        replay = self.run_cli(data)
        root = ET.fromstring(replay)
        self.assertEqual(gates(root), ([(1, 62, 480, 960)], 3840))
        self.assertEqual(root.findtext(".//lyric/text"), "星")
        rests = root.findall(".//note[rest]")
        self.assertEqual([(n.findtext("type"), len(n.findall("dot"))) for n in rests],
                         [("eighth", 0), ("eighth", 0), ("quarter", 1), ("eighth", 0),
                          ("half", 0), ("half", 0)])
        self.assertTrue(all(n.find("rest").get("measure") is None for n in rests))
        self.assertEqual(self.import_cli(replay), data)
        for old, new in [(b"<dot/>", b""), (b"<rest/>", b'<rest measure="yes"/>'),
                         (b"<rest/>", b'<rest/><lyric><text>x</text></lyric>'),
                         (b"<type>half</type>", b"<type>quarter</type>")]:
            self.import_cli(xml.replace(old, new, 1), "SDK.")

    def test_lower_voice_rest_groups(self):
        from ostf_sdk import stage_notation_rests
        base = melody(1, [Note("a", 0, 1920, 72)], lower_voice=[Note("b", 960, 1920, 60)])
        grouped = stage_notation_rests(base, [("lower", 0, 0, 480), ("lower", 0, 480, 480)]).copy_bytes()
        xml = self.run_cli(grouped)
        self.assertEqual(gates(ET.fromstring(xml)), ([(1, 72, 0, 1920), (2, 60, 960, 1920)], 1920))
        self.assertEqual([n.findtext("voice") for n in ET.fromstring(xml).findall(".//note[rest]")], ["2", "2"])
        self.assertEqual(self.run_cli(self.import_cli(xml)), xml)

    def test_syncopated_triad(self):
        fixture = Path(__file__).resolve().parents[3] / "examples/sdk/musicxml-playback/chord-input.musicxml"
        xml = fixture.read_bytes()
        if self.schema is not None:
            from lxml import etree
            self.schema.assertValid(etree.fromstring(xml))
        data = self.import_cli(xml, splits=3)
        score = json.loads(data)
        self.assertEqual(score["lyrics"]["alignments"][0]["noteIds"], ["xml1.1"])
        replay = self.run_cli(data)
        root = ET.fromstring(replay)
        self.assertEqual(gates(root), ([(1, p, 240, 1200) for p in (60, 64, 67)], 1920))
        notes = root.findall(".//note[pitch]")
        self.assertEqual([n.findtext("pitch/step") for n in notes], list("CEG" * 3))
        self.assertEqual([n.findtext("lyric/text") for n in notes], [None, "海"] + [None] * 7)
        self.assertEqual(self.import_cli(replay), data)
        for tag, value in [("duration", "6"), ("type", "quarter"), ("pitch/step", "C")]:
            bad = ET.fromstring(xml)
            bad.findall(".//note[pitch]")[1].find(tag).text = value
            self.import_cli(ET.tostring(bad), "SDK.")
        for extra in ["dot", "notations", "tie"]:
            bad = ET.fromstring(xml)
            ET.SubElement(bad.findall(".//note[pitch]")[2], extra)
            self.import_cli(ET.tostring(bad), "SDK.")

    def test_dotted_chord_limit(self):
        for size in (2, 8, 9):
            fixture = Path(__file__).resolve().parents[3] / "examples/sdk/musicxml-playback/dotted-input.musicxml"
            root = ET.fromstring(fixture.read_bytes())
            bar = root.find("part/measure")
            for i in range(1, size):
                note = ET.fromstring(ET.tostring(bar.find("note[pitch]")))
                note.remove(note.find("lyric"))
                note.insert(0, ET.Element("chord"))
                note.find("pitch/step").text = "CDEFGAB"[i % 7]
                note.find("pitch/octave").text = str(4 + i // 7)
                bar.append(note)
            if size == 9:
                self.import_cli(ET.tostring(root), "SDK.")
                continue
            data = self.import_cli(ET.tostring(root), splits=size)
            replay = self.run_cli(data)
            self.assertEqual(gates(ET.fromstring(replay)),
                             ([(1, p, 240, 1920) for p in (60, 62, 64, 65, 67, 69, 71, 72)[:size]], 1920))
            self.assertEqual(self.import_cli(replay), data)

    def test_double_dotted_input(self):
        fixture = Path(__file__).resolve().parents[3] / "examples/sdk/musicxml-playback/dotted-input.musicxml"
        xml = fixture.read_bytes()
        if self.schema is not None:
            from lxml import etree
            self.schema.assertValid(etree.fromstring(xml))
        data = self.import_cli(xml, splits=1)
        replay = self.run_cli(data)
        root = ET.fromstring(replay)
        self.assertEqual(gates(root), ([(1, 60, 240, 1920)], 1920))
        notes = root.findall(".//note[pitch]")
        self.assertEqual([(n.findtext("type"), len(n.findall("dot")), n.findtext("lyric/text"))
                          for n in notes], [("eighth", 0, "空"), ("half", 1, None)])
        self.assertEqual(self.import_cli(replay), data)
        for dots in [b"<dot/>", b'<dot color="#000000"/><dot/>', b"<dot>bad</dot><dot/>",
                     b"<dot><extra/></dot><dot/>", b"<dot/><dot/><dot/>"]:
            self.import_cli(xml.replace(b"<dot/><dot/>", dots), "SDK.UNSUPPORTED_FORMAT")
        self.import_cli(xml.replace(b"<dot/><dot/>", b"").replace(b"</lyric>", b"</lyric><dot/><dot/>"),
                        "SDK.UNSUPPORTED_FORMAT")

    def test_dotted_subdivisions(self):
        for start, ticks, value, dots, pieces in [
                (120, 360, "eighth", 1, [120, 240]),
                (240, 720, "quarter", 1, [240, 480]),
                (240, 840, "quarter", 2, [240, 480, 120]),
                (240, 1440, "half", 1, [240, 480, 720])]:
            with self.subTest(ticks=ticks):
                source = self.run_cli(melody(1, [Note("n", start, start + ticks, 60)], dotted=True))
                root = ET.fromstring(source)
                bar = root.find("part/measure")
                attack, *tail = bar.findall("note[pitch]")
                for note in tail:
                    bar.remove(note)
                attack.remove(attack.find("tie"))
                attack.remove(attack.find("notations"))
                attack.find("duration").text = str(ticks)
                attack.find("type").text = value
                for _ in range(dots):
                    ET.SubElement(attack, "dot")
                data = self.import_cli(ET.tostring(root), splits=1)
                replay = self.run_cli(data)
                result = ET.fromstring(replay)
                self.assertEqual(gates(result), ([(1, 60, start, start + ticks)], 1920))
                self.assertEqual([int(n.findtext("duration")) for n in result.findall(".//note[pitch]")], pieces)
                self.assertEqual(self.import_cli(replay), data)

    def test_core_only_lyric(self):
        score = json.loads(melody(1, [Note("a", 0, 480, 60)]))
        score["lyrics"] = dict(documents=[dict(id="d")], phrases=[dict(id="p", documentId="d", text="海")],
                               voices=[dict(id="v", trackId="melody", documentId="d")],
                               units=[dict(id="u", phraseId="p", text="海")],
                               alignments=[dict(id="a1", voiceId="v", unitIds=["u"], noteIds=["a"])])
        xml = self.run_cli(json.dumps(score).encode())
        self.assertEqual(ET.fromstring(xml).findtext(".//lyric/text"), "海")
        score["lyrics"]["units"][0]["pronunciation"] = "うみ"
        self.run_cli(json.dumps(score).encode(), "SDK.UNSUPPORTED_FORMAT")
        self.assertFalse(self.target.exists())

    def test_tied_lyric(self):
        xml = self.run_cli(melody(2, [Note("n", 1440, 2400, 60)]))
        root = ET.fromstring(xml)
        first, second = root.findall(".//note[pitch]")
        ET.SubElement(ET.SubElement(first, "lyric"), "text").text = "  la & <a> "
        data = self.import_cli(ET.tostring(root))
        self.assertEqual(len(json.loads(data)["lyrics"]["units"]), 1)
        replay = ET.fromstring(self.run_cli(data))
        self.assertEqual([t.text for t in replay.findall(".//lyric/text")], ["  la & <a> "])
        ET.SubElement(ET.SubElement(second, "lyric"), "text").text = "again"
        self.import_cli(ET.tostring(root), "SDK.")

    def test_ensemble(self):
        fixture = Path(__file__).resolve().parents[3] / "examples/sdk/musicxml-playback/ensemble-input.musicxml"
        xml = fixture.read_bytes()
        if self.schema is not None:
            from lxml import etree
            self.schema.assertValid(etree.fromstring(xml))
        data = self.import_cli(xml)
        score = json.loads(data)
        self.assertEqual([p["name"] for p in score["notation"]["parts"]], ["Flute", "Grand Piano"])
        self.assertEqual([p["order"] for p in score["notation"]["parts"]], [0, 1])
        self.assertEqual([t["id"] for t in score["tracks"]], ["p1:melody", "p2:melody", "p2:lower"])
        self.assertEqual(len(score["notation"]["staves"]), 3)
        self.assertEqual(score["timeline"]["duration"], 1440)
        replay = self.export_ensemble(data)
        self.assertEqual(self.import_cli(replay), data)
        root = ET.fromstring(replay)
        self.assertEqual(len(root.findall(".//sound")), 1)
        self.assertEqual([p.get("id") for p in root.findall("part")], ["P1", "P2"])
        self.assertEqual(self.part_gates(root[2]), ([(1, 69, 480, 960)], 1440))
        self.assertEqual(self.part_gates(root[3]), ([(1, 55, 480, 960), (1, 60, 0, 480),
                                                       (1, 64, 0, 480), (2, 48, 0, 960)], 1440))
        self.assertEqual(root[3].findall(".//note/staff")[2].text, "2")
        for old, new in [(b'p2:staff', b'p1:staff'), (b'p2:clip', b'p3:clip'),
                         (b'"order":1', b'"order":9')]:
            self.assertIn(old, data)
            self.run_cli(data.replace(old, new, 1), "SDK.")
            self.assertFalse(self.target.exists())
        for old, new in [(b'id="Keys"', b'id="Wind"'), (b'<part id="Keys"', b'<part id="Other"'),
                         (b'<divisions>4', b'<divisions>7'), (b'</part-list>', b'<part-group/></part-list>'),
                         (b'<work>', b'<credit/><work>')]:
            self.assertIn(old, xml)
            self.import_cli(xml.replace(old, new), "SDK.")
        # A second, explicit opening tempo is allowed only if it agrees.
        first, second = xml.split(b'<part id="Keys">')
        marker = b'<part id="Keys">'
        conflict = second.replace(b'</attributes>', b'</attributes><sound tempo="96.5"/>')
        self.assertEqual(self.import_cli(first + marker + conflict), data)
        self.import_cli(first + marker + conflict.replace(b"96.5", b"95"), "SDK.")

    @staticmethod
    def part_gates(part):
        wrapper = ET.Element("score-partwise")
        wrapper.append(part)
        return gates(wrapper)

    def export_ensemble(self, data):
        self.source.write_bytes(data)
        out, err = StringIO(), StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            status = main(["export-musicxml", str(self.source), str(self.target)])
        self.assertEqual(status, 0, err.getvalue())
        xml = self.target.read_bytes()
        self.target.unlink()
        if self.schema is not None:
            from lxml import etree
            self.schema.assertValid(etree.fromstring(xml))
        report = json.loads(out.getvalue())
        self.assertTrue(report["projectionChecked"])
        self.assertEqual(report["parts"], len(ET.fromstring(xml).findall("part")))
        self.assertEqual(report["outputSha256"], sha256(xml).hexdigest())
        return xml

    def test_ensemble_limits_and_references(self):
        # Identical local IDs in each part include tuplets, ties and meter changes.
        base = melody(2, [Note("a", 0, 160, 60), Note("b", 960, 1920, 67)],
                      tuplets=[("melody", 0, 3)], meters=[(0, 3, 4), (1, 4, 4)])
        xml = self.run_cli(base)
        root = ET.fromstring(xml)
        for i in range(2, 10):
            part = ET.fromstring(xml)
            definition = part.find("part-list/score-part")
            definition.set("id", f"P{i}")
            root.find("part-list").append(definition)
            body = part.find("part")
            body.set("id", f"P{i}")
            root.append(body)
            if i == 8:
                data = self.import_cli(ET.tostring(root))
                score = json.loads(data)
                self.assertEqual(len(score["tracks"]), 8)
                self.assertEqual(len(score["notation"]["attributeChanges"]), 8)
                self.assertEqual(self.import_cli(self.export_ensemble(data)), data)
                bad = ET.fromstring(ET.tostring(root))
                bad.findall("part")[-1].remove(bad.findall("part")[-1][-1])
                self.import_cli(ET.tostring(bad), "SDK.")
        self.import_cli(ET.tostring(root), "SDK.")

    def test_independent_piano(self):
        fixture = Path(__file__).resolve().parents[3] / "examples/sdk/musicxml-playback/piano-input.musicxml"
        xml = fixture.read_bytes()
        if self.schema is not None:
            from lxml import etree
            self.schema.assertValid(etree.fromstring(xml))
        data = self.import_cli(xml)
        score = json.loads(data)
        self.assertEqual(score["timeline"]["tempoChanges"], [{"at": 0, "bpm": 96.5}])
        self.assertEqual(score["notation"]["parts"][0]["name"], "Grand Piano")
        self.assertEqual(len(score["notation"]["staves"]), 2)
        self.assertEqual(score["song"]["title"], "両手の練習 & étude")
        exported = self.run_cli(data)
        self.assertEqual(gates(ET.fromstring(exported)), ([
            (1, 55, 480, 960), (1, 60, 0, 480), (1, 64, 0, 480), (2, 48, 0, 960)], 1440))
        self.assertEqual(ET.fromstring(exported).findall(".//note/staff")[2].text, "2")
        self.assertEqual(self.import_cli(exported), data)

    def test_cross_staff_tied_chord(self):
        data = stage_piano_score(2, [Note("c", 1440, 2880, 60), Note("e", 1440, 2880, 64)],
                                 [Note("bass", 0, 1920, 48)], ["c"]).copy_bytes()
        xml = self.run_cli(data)
        self.assertEqual(self.run_cli(self.import_cli(xml)), xml)

    def test_unsupported_import(self):
        xml = self.run_cli(melody(2, [Note("n", 1440, 2400, 60)]))
        for old, new in [(b'<tie type="stop"', b'<tie type="start"'), (b'<duration>480', b'<duration>481'),
                         (b'</note>', b'<lyric><text>la</text></lyric></note>'),
                         (b'</part>', b'</part><part id="P2" />'), (b'<voice>1', b'<voice>3'),
                         (b'tempo="120"', b'tempo="121"'), (b'<score-partwise', b'<!DOCTYPE x><score-partwise')]:
            with self.subTest(old=old):
                self.assertIn(old, xml)
                self.import_cli(xml.replace(old, new, 1), "SDK.")
        self.import_cli(b"PK\x03\x04", "SDK.")
        target = self.source.with_name("reopened.ostf")
        target.write_bytes(b"keep")
        self.import_cli(xml, "CLI.OUTPUT_EXISTS")
        self.assertEqual(target.read_bytes(), b"keep")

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
        self.assertTrue(report["projectionChecked"])
        self.assertEqual((report["operation"], report["reportVersion"], report["musicXmlVersion"]),
                         ("export-musicxml", 1, "4.0"))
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
        back = json.loads(self.import_cli(xml))
        self.assertEqual(back["timeline"], score["timeline"])
        self.assertEqual(back["song"], score["song"])
        self.assertEqual(back["notation"]["staves"], score["notation"]["staves"])
        restored = sorted((v, n["pitch"], n["start"], n["start"] + n["duration"])
                          for v, track in enumerate(back["tracks"], 1) for n in track["clips"][0]["notes"])
        self.assertEqual(restored, expected)
        return xml

    def test_recheck_before_write(self):
        from unittest.mock import patch
        from ostf_sdk._musicxml_export import _export_musicxml
        source = melody(1, [Note("a", 0, 480, 60)])
        output, report = _export_musicxml(source)
        # These are parseable, internally consistent files, with correct hashes,
        # but none describes the requested score.
        for before, after in [(b"<step>C", b"<step>D"), (b">Melody<", b">Changed<"),
                              (b"120", b"121"), (b"</note>", b"<lyric><text>la</text></lyric></note>")]:
            changed = output.replace(before, after, 1) if before != b"120" else output.replace(before, after)
            self.assertNotEqual(output, changed)
            self.import_cli(changed)
            forged = dict(report, outputSha256=sha256(changed).hexdigest())
            with patch("ostf_sdk._musicxml_checked._export_musicxml", return_value=(changed, forged)):
                self.run_cli(source, "SDK.UNSUPPORTED_FORMAT")
            self.assertFalse(self.target.exists())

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

    def check_grouped_reader(self, xml, groups, start, count, beam_sizes):
        if self.schema is not None:
            from lxml import etree
            self.schema.assertValid(etree.fromstring(xml))
        if self.reader is None:
            return
        from fractions import Fraction
        reader = self.reader
        self.assertTrue(reader.loadData(xml.decode("utf-8")))
        self.assertEqual(reader.getPageCount(), 1)
        svg = ET.fromstring(reader.renderToSVG(1))
        self.assertEqual(len(svg.findall(".//*[@class='tuplet']")), 1)
        self.assertEqual(len(svg.findall(".//*[@class='beam']")), len(beam_sizes))
        mei = ET.fromstring(reader.getMEI())
        meters = mei.findall(".//{*}meterSig")
        self.assertTrue(meters)
        for meter in meters:
            self.assertEqual((meter.get("count"), meter.get("unit")), ("+".join(map(str, groups)), "8"))
        tuplet, = mei.findall(".//{*}tuplet")
        self.assertEqual((tuplet.get("num"), tuplet.get("numbase")), (str(count), str(count - 1)))
        notes = tuplet.findall(".//{*}note")
        self.assertEqual(len(notes), count)
        self.assertEqual([len(b.findall("{*}note")) for b in tuplet.findall("{*}beam")], beam_sizes)
        ids = [n.attrib["{http://www.w3.org/XML/1998/namespace}id"] for n in notes]
        self.assertEqual([(tie.get("startid"), tie.get("endid")) for tie in mei.findall(".//{*}tie")],
                         [("#" + left, "#" + right) for left, right in zip(ids, ids[1:])])
        # Compare exact score time. Milliseconds are rounded for triplets.
        for i, key in enumerate(ids):
            times = reader.getTimesForElement(key)
            self.assertEqual(Fraction(*times["qfracOn"][0]) * 480, start + i * (480 // count))
            self.assertEqual(Fraction(*times["qfracDuration"][0]), Fraction(1, count))
            tied = Fraction(*times["qfracTiedDuration"][0])
            self.assertEqual(tied, Fraction(count - 1, count) if i == 0 else -1)

    def test_grouped_beam_fixture(self):
        fixture = Path(__file__).resolve().parents[3] / "examples/sdk/musicxml-playback/grouped-beams.musicxml"
        xml = fixture.read_bytes()
        self.assertEqual(self.run_cli(self.import_cli(xml)), xml)
        self.check_grouped_reader(xml, [3, 2], 720, 5, [2, 3])

    def test_regroup_existing_eighth_beams(self):
        from fractions import Fraction
        from itertools import permutations
        from ostf_sdk import stage_notation_beams
        from ostf_sdk._musicxml_checked import checked_export
        from ostf_sdk._musicxml_import import _import_musicxml

        for options in ([(3, 2), (2, 3)], [(3, 2, 2), (2, 3, 2), (2, 2, 3)]):
            for before, after in permutations(options, 2):
                n = sum(before)
                notes = [Note(f"n{i}", i * 240, (i + 1) * 240, 60) for i in range(n)]
                original = melody(1, notes, meters=[(0, n, 8, list(before))])
                for cut in (False, True):
                    with self.subTest(before=before, after=after, cut=cut):
                        breaks = ["event:n1:0"] if cut else []
                        source = stage_notation_beams(original, breaks).copy_bytes()
                        changed = stage_notation_melody(1, notes, source, meters=[(0, n, 8, list(after))])
                        xml = checked_export(changed.copy_bytes())[0]
                        reopened, _ = _import_musicxml(xml)
                        self.assertEqual(checked_export(reopened)[0], xml)
                        if self.schema is not None:
                            from lxml import etree
                            self.schema.assertValid(etree.fromstring(xml))
                        if self.reader is None:
                            continue
                        self.assertTrue(self.reader.loadData(xml.decode()))
                        mei = ET.fromstring(self.reader.getMEI())
                        groups = []
                        for beam in mei.findall(".//{*}beam"):
                            ticks = []
                            for note in beam.findall(".//{*}note"):
                                key = note.attrib["{http://www.w3.org/XML/1998/namespace}id"]
                                times = self.reader.getTimesForElement(key)
                                ticks.append(Fraction(*times["qfracOn"][0]) * 480)
                            groups.append(ticks)
                        expected, start = [], 0
                        for width in after:
                            group = list(range(start * 240, (start + width) * 240, 240))
                            if cut and not start:
                                group = group[1:]
                            if len(group) > 1:
                                expected.append(group)
                            start += width
                        self.assertEqual(groups, expected)

    def test_grouped_beam_projection_matrix(self):
        from ostf_sdk import stage_notation_beams
        from ostf_sdk._musicxml_export import _export_musicxml
        from ostf_sdk._musicxml_import import _import_musicxml

        def groupings(total):
            if total == 0:
                yield []
            for width in (2, 3):
                if total >= width:
                    for tail in groupings(total - width):
                        yield [width, *tail]

        checked = 0
        for numerator in (5, 6, 7, 9, 12):
            for groups in groupings(numerator):
                start = 0
                for width in groups:
                    if width == 2:
                        for count in (3, 5):
                            raw = melody(1, [Note("held", start, start + 480, 60)],
                                         meters=[(0, numerator, 8, groups)], tuplets=[("melody", start, count)])
                            data = stage_notation_beams(raw, ["event:held:1"]).copy_bytes()
                            xml, _ = _export_musicxml(data)
                            root = ET.fromstring(xml)
                            self.assertEqual(root.findtext(".//beats"), "+".join(map(str, groups)))
                            self.assertEqual(gates(root), ([(1, 60, start, start + 480)], numerator * 240))
                            self.assertEqual(len(root.findall(".//beam[@number='1']")), count - 1)
                            self.check_grouped_reader(xml, groups, start, count, [count - 1])
                            reopened, _ = _import_musicxml(xml)
                            self.assertEqual(_export_musicxml(reopened)[0], xml)
                            checked += 1
                    start += width * 240
        self.assertEqual(checked, 118)

    def test_pickup_rest_does_not_change_note_grouping(self):
        for dotted in (False, True):
            data = melody(2, [Note("e", 720, 1440, 60)], meters=[(0, 6, 8)], pickup_ticks=720, dotted=dotted)
            xml = self.run_cli(data)
            pickup, bar = ET.fromstring(xml).findall("part/measure")
            self.assertIsNotNone(pickup.find("note/dot"))
            self.assertEqual(len(bar.findall("note/pitch")), 1 if dotted else 2)
            self.assertEqual(self.run_cli(self.import_cli(xml)), xml)

    def mixed_pickup(self, ticks, meter, missing):
        from ostf_sdk._musicxml_parts import _join_scores
        from ostf_sdk._musicxml_checked import checked_export
        opts = dict(meters=[(0, *meter)], pickup_ticks=ticks)
        melody = stage_notation_melody(2, [Note("a", ticks, ticks+240, 72)], **opts)
        hands = [[Note("x", ticks-240, ticks, 60), Note("y", ticks, ticks+240, 62)],
                 [Note("b", ticks, ticks+240, 48)]]
        if missing == 1:
            hands.reverse()
        piano = stage_piano_score(2, *hands, [], **opts)
        full = checked_export(_join_scores([melody.copy_bytes(), piano.copy_bytes()]))[0]
        root = ET.fromstring(full)
        opening = root.findall("part")[1][0]
        for item in list(opening):
            if item.tag == "backup" or item.findtext("voice") == str(missing):
                opening.remove(item)
        return full, ET.tostring(root)

    def test_partial_chord_unison_pickup(self):
        from fractions import Fraction
        from ostf_sdk._musicxml_checked import checked_export
        from ostf_sdk._musicxml_import import _import_musicxml
        for ticks in range(240, 1920, 240):
            for short in (60, 64):
                for swap in (False, True):
                    with self.subTest(ticks=ticks, short=short, swap=swap):
                        held = 124 - short
                        chord = [Note("c", ticks - 240, ticks, short),
                                 Note("h", ticks - 240, ticks + 480, held)]
                        other = [Note("b", ticks - 240, ticks + 240, held)]
                        upper, lower = (other, chord) if swap else (chord, other)
                        source = melody(2, upper, lower_voice=lower, allow_chords=True, pickup_ticks=ticks)
                        xml = checked_export(source)[0]
                        if self.schema is not None:
                            from lxml import etree
                            self.schema.assertValid(etree.fromstring(xml))
                        reopened, _ = _import_musicxml(xml)
                        self.assertEqual(checked_export(reopened)[0], xml)
                        for track, expected in zip(json.loads(reopened)["tracks"], (upper, lower), strict=True):
                            self.assertCountEqual([(n["pitch"], n["start"], n["duration"])
                                                   for n in track["clips"][0]["notes"]],
                                                  [(n.pitch, n.start_tick, n.end_tick_exclusive - n.start_tick)
                                                   for n in expected])
                        if self.reader is None:
                            continue
                        self.assertTrue(self.reader.loadData(xml.decode()))
                        mei = ET.fromstring(self.reader.getMEI())
                        rows = []
                        for layer in mei.findall(".//{*}layer"):
                            for note in layer.findall(".//{*}note"):
                                key = note.attrib["{http://www.w3.org/XML/1998/namespace}id"]
                                times = self.reader.getTimesForElement(key)
                                rows.append((int(layer.get("n")), note.get("pname"),
                                             Fraction(*times["qfracOn"][0]) * 480,
                                             Fraction(*times["qfracDuration"][0]) * 480,
                                             Fraction(*times["qfracTiedDuration"][0])))
                        voice = 2 if swap else 1
                        pitch = "e" if held == 64 else "c"
                        self.assertCountEqual(rows, [
                            (voice, "c" if short == 60 else "e", ticks - 240, 240, 0),
                            (voice, pitch, ticks - 240, 240, 1), (voice, pitch, ticks, 480, -1),
                            (3 - voice, pitch, ticks - 240, 240, Fraction(1, 2)),
                            (3 - voice, pitch, ticks, 240, -1)])

    def test_tied_pickup_without_stems(self):
        from fractions import Fraction
        from ostf_sdk._musicxml_checked import checked_export
        from ostf_sdk._musicxml_import import _import_musicxml
        for n, d in [(3, 4), (4, 4), (5, 8), (6, 8), (7, 8), (9, 8), (12, 8)]:
            for ticks in range(240, n * 1920 // d, 240):
                for missing in (1, 2):
                    with self.subTest(meter=(n, d), ticks=ticks, missing=missing):
                        voices = [[Note("a", ticks - 240, ticks + 480, 60)],
                                  [Note("b", ticks, ticks + 240, 48)]]
                        if missing == 1:
                            voices.reverse()
                        source = melody(2, voices[0], lower_voice=voices[1],
                                        meters=[(0, n, d)], pickup_ticks=ticks)
                        full = checked_export(source)[0]
                        root = ET.fromstring(full)
                        opening = root.find("part")[0]
                        for item in list(opening):
                            if item.tag == "backup" or item.findtext("voice") == str(missing):
                                opening.remove(item)
                        for note in root.findall(".//note[stem]"):
                            note.remove(note.find("stem"))
                        compact = ET.tostring(root)
                        score, report = _import_musicxml(compact)
                        self.assertEqual(report["addedStemCount"], 3)
                        self.assertEqual(report["addedPickupRests"], [
                            {"partNumber": 1, "voice": missing, "durationTicks": ticks}])
                        xml = checked_export(score)[0]
                        self.assertEqual(xml, full)
                        if self.schema is not None:
                            from lxml import etree
                            for data in (compact, xml):
                                self.schema.assertValid(etree.fromstring(data))
                        if self.reader is not None:
                            self.assertTrue(self.reader.loadData(xml.decode()))
                            mei = ET.fromstring(self.reader.getMEI())
                            rows = []
                            for note in mei.findall(".//{*}note"):
                                key = note.attrib["{http://www.w3.org/XML/1998/namespace}id"]
                                times = self.reader.getTimesForElement(key)
                                rows.append((note.get("oct"), Fraction(*times["qfracOn"][0]) * 480,
                                             Fraction(*times["qfracDuration"][0]) * 480,
                                             Fraction(*times["qfracTiedDuration"][0])))
                            self.assertCountEqual(rows, [("4", ticks - 240, 240, 1),
                                                         ("4", ticks, 480, -1), ("3", ticks, 240, 0)])

    def test_explicit_stems_and_tie_endpoints(self):
        from ostf_sdk._musicxml_parts import _join_scores
        from ostf_sdk._musicxml_import import _import_musicxml
        source = melody(2, [Note("a", 480, 1200, 60)], lower_voice=[Note("b", 720, 960, 48)],
                        pickup_ticks=720)
        root = ET.fromstring(self.export_ensemble(_join_scores([source, source])))
        for part in root.findall("part"):
            note = part.find(".//note[stem]")
            note.remove(note.find("stem"))
        score, report = _import_musicxml(ET.tostring(root))
        self.assertEqual(report["addedStemCount"], 2)
        self.assertEqual(self.export_ensemble(score), self.export_ensemble(_join_scores([source, source])))
        stem = root.find(".//stem")
        old = stem.text
        stem.text = "down" if old == "up" else "up"
        self.import_cli(ET.tostring(root), "SDK.UNSUPPORTED_FORMAT")
        stem.text = old
        root.find(".//tied").set("type", "stop")
        self.import_cli(ET.tostring(root), "SDK.UNSUPPORTED_FORMAT")

    def test_mixed_pickup_positions(self):
        from fractions import Fraction
        from ostf_sdk._musicxml_checked import checked_export
        from ostf_sdk._musicxml_import import _import_musicxml
        for n, d in [(3, 4), (4, 4), (5, 8), (6, 8), (7, 8), (9, 8), (12, 8)]:
            for ticks in range(240, n * 1920 // d, 240):
                for missing in (1, 2):
                    with self.subTest(meter=(n, d), ticks=ticks, missing=missing):
                        full, compact = self.mixed_pickup(ticks, (n, d), missing)
                        score, report = _import_musicxml(compact)
                        self.assertEqual(report["addedPickupRests"], [
                            {"partNumber": 2, "voice": missing, "durationTicks": ticks}])
                        self.assertEqual(json.loads(score)["timeline"]["barOrigin"], ticks)
                        xml = checked_export(score)[0]
                        self.assertEqual(xml, full)
                        if self.schema is not None:
                            from lxml import etree
                            for data in (compact, xml):
                                self.schema.assertValid(etree.fromstring(data))
                        if self.reader is None:
                            continue
                        self.assertTrue(self.reader.loadData(xml.decode()))
                        mei = ET.fromstring(self.reader.getMEI())
                        positions = []
                        for note in mei.findall(".//{*}note"):
                            key = note.attrib["{http://www.w3.org/XML/1998/namespace}id"]
                            times = self.reader.getTimesForElement(key)
                            self.assertEqual(Fraction(*times["qfracDuration"][0]) * 480, 240)
                            positions.append((note.get("pname"), note.get("oct"),
                                              Fraction(*times["qfracOn"][0]) * 480))
                        self.assertCountEqual(positions, [("c", "4", ticks-240), ("c", "5", ticks),
                                                          ("d", "4", ticks), ("c", "3", ticks)])

    def test_mixed_pickup_rejections(self):
        full, compact = self.mixed_pickup(480, (4, 4), 2)
        root = ET.fromstring(compact)
        for note in root.findall("part")[1][0].findall("note"):
            note.remove(note.find("voice"))
        self.import_cli(ET.tostring(root), "SDK.UNSUPPORTED_FORMAT")
        for index, error in enumerate(["different pickup durations", "different durations"]):
            root = ET.fromstring(full)
            rest = root.findall("part")[index][0].findall("note")[-1]
            rest.find("duration").text = "240"
            rest.find("type").text = "eighth"
            self.import_cli(ET.tostring(root), error)

    def test_silent_pickup_positions(self):
        from fractions import Fraction
        for n, d in [(3, 4), (4, 4), (5, 8), (6, 8), (7, 8), (9, 8), (12, 8)]:
            for ticks in range(240, n * 1920 // d, 240):
                with self.subTest(meter=(n, d), pickup=ticks):
                    data = melody(2, [Note("entry", ticks, ticks + 240, 60)],
                                  meters=[(0, n, d)], pickup_ticks=ticks)
                    xml = self.run_cli(data)
                    root = ET.fromstring(xml)
                    opening = root.find("part/measure")
                    rests = opening.findall("note")
                    self.assertEqual(sum(int(e.findtext("duration")) for e in rests), ticks)
                    self.assertTrue(all(e.find("rest").get("measure") == "no" and e.find("type") is not None
                                        for e in rests))
                    self.assertEqual(self.run_cli(self.import_cli(xml)), xml)
                    if self.reader is not None:
                        self.assertTrue(self.reader.loadData(xml.decode()))
                        mei = ET.fromstring(self.reader.getMEI())
                        key = mei.find(".//{*}note").attrib["{http://www.w3.org/XML/1998/namespace}id"]
                        self.assertEqual(Fraction(*self.reader.getTimesForElement(key)["qfracOn"][0]) * 480, ticks)
                    # Earlier SDK files used one measure rest for the same silent pickup.
                    for item in rests:
                        opening.remove(item)
                    opening.append(ET.fromstring(f'<note><rest measure="yes"/><duration>{ticks}</duration>'
                                                 '<voice>1</voice></note>'))
                    self.assertEqual(self.run_cli(self.import_cli(ET.tostring(root))), xml)
                    if ticks == 240:
                        opening.find("note/rest").set("default-y", "7")
                        self.import_cli(ET.tostring(root), "SDK.UNSUPPORTED_FORMAT")

    def test_grouped_tuplet_beams(self):
        from ostf_sdk import stage_notation_beams, stage_notation_splits
        meters = [(0, 4, 4), (1, 5, 8, [3, 2]), (2, 7, 8, [2, 3, 2])]
        for count in (3, 5):
            piano = stage_piano_score(3, [Note("a", 480, 1680, 60)], [Note("b", 1680, 3360, 48)],
                                      ["a"], dotted=True, meters=meters, pickup_ticks=480,
                                      tuplets=[("melody", 1200, count), ("lower", 2880, count)]).copy_bytes()
            source = stage_notation_beams(piano, ["event:a:2", "event:b:3"]).copy_bytes()
            xml = self.run_cli(source)
            root = ET.fromstring(xml)
            self.assertEqual([m.findtext("attributes/time/beats") for m in root.findall("part/measure")],
                             ["4", "3+2", "2+3+2"])
            self.assertEqual(len(root.findall(".//time-modification")), 2 * count)
            self.assertEqual(len(root.findall(".//beam[@number='1']")), 2 * (count - 1))
            self.assertEqual(len(root.findall(".//beam[@number='2']")), 8 if count == 5 else 0)
            self.assertEqual(self.run_cli(self.import_cli(xml)), xml)
            if self.reader is not None:
                from fractions import Fraction
                self.assertTrue(self.reader.loadData(xml.decode()))
                mei = ET.fromstring(self.reader.getMEI())
                self.assertEqual([e.get("count") for e in mei.findall(".//{*}meterSig")][-2:], ["3+2", "2+3+2"])
                step = 480 // count
                expected = [480, *range(1200, 1680, step), 1680, 2160, *range(2880, 3360, step)]
                notes = mei.findall(".//{*}note")
                self.assertEqual(len(notes), len(expected))
                for index, (note, tick) in enumerate(zip(notes, expected)):
                    times = self.reader.getTimesForElement(note.attrib["{http://www.w3.org/XML/1998/namespace}id"])
                    self.assertEqual(Fraction(*times["qfracOn"][0]) * 480, tick)
                    if index <= count:
                        self.assertEqual(note.get("staff"), "2")
                self.assertEqual(len(ET.fromstring(self.reader.renderToSVG(1)).findall(".//*[@class='beam']")), 2)
            self.import_cli(xml.replace(b">begin</beam>", b">continue</beam>", 1), "beam positions")
            split = stage_notation_splits(source, [("a", 720 + 480 // count)]).copy_bytes()
            self.run_cli(split, "manual tie split ownership")
            self.assertFalse(self.target.exists())

    def test_chord_beam_hooks(self):
        from ostf_sdk import stage_notation_beams
        for start, first, last, hook in [(120, 240, 480, "forward hook"), (0, 240, 360, "backward hook")]:
            data = melody(1, [Note("a", start, first, 60), Note("b", start, first, 64), Note("next", first, last, 62)],
                          dotted=True, allow_chords=True)
            xml = self.run_cli(stage_notation_beams(data).copy_bytes())
            root = ET.fromstring(xml)
            self.assertEqual(root.findtext(".//beam[@number='2']"), hook)
            self.assertEqual(len(root.findall(".//beam[@number='1']")), 2)
            self.assertEqual(self.run_cli(self.import_cli(xml)), xml)
            self.import_cli(xml.replace(b'number="2"', b'number="3"', 1), "beam positions")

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
