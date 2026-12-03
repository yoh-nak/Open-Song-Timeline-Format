"""Acceptance checks for the bounded MusicXML tempo reader."""

import unittest
from pathlib import Path

from read_initial_tempo import MAX_BYTES, TempoError, read_initial_tempo


FIXTURE = Path(__file__).with_name("two-endings.musicxml").read_bytes().replace(b"\r\n", b"\n")
MARK = b"<metronome><beat-unit>quarter</beat-unit><beat-unit-dot/><per-minute>90</per-minute></metronome>"
SOUND = b'<sound tempo="135"/>'


class InitialTempoTest(unittest.TestCase):
    def test_printed_mark_explicit_tempo_and_locator(self):
        result = read_initial_tempo(FIXTURE.replace(SOUND, b'<sound tempo="108.125"/>'))
        self.assertEqual(result, {
            "location": {"partId": "P1", "measure": "1", "measureChild": 3},
            "sourceTick": 0,
            "printedMark": {"beatType": "quarter", "dots": 1, "perMinute": "90"},
            "quarterBpmFromPrintedMark": "135",
            "soundQuarterBpm": "108.125",
            "selectedQuarterBpm": "865/8",
            "selectedFrom": "sound",
        })

    def test_sound_without_a_metronome_mark(self):
        result = read_initial_tempo(FIXTURE.replace(MARK, b"<words>Allegro</words>"))
        self.assertIsNone(result["printedMark"])
        self.assertEqual(result["selectedQuarterBpm"], "135")

    def test_exact_dotted_eighth_fallback(self):
        xml = FIXTURE.replace(SOUND, b"").replace(b">quarter</beat-unit>", b">eighth</beat-unit>")
        result = read_initial_tempo(xml.replace(b">90</per-minute>", b">91.125</per-minute>"))
        self.assertEqual(result["selectedQuarterBpm"], "2187/32")
        self.assertEqual(result["selectedFrom"], "metronome")

    def test_bounded_diagnostics(self):
        tempo = b"<direction><direction-type><words>Faster</words></direction-type>" + SOUND + b"</direction>"
        cases = [
            ("input-limit", b" " * (MAX_BYTES + 1)),
            ("invalid-xml", b"<score-partwise"),
            ("unsupported-document", b"\xff"),
            ("unsupported-document", FIXTURE.replace(b"UTF-8", b"ISO-8859-1")),
            ("unsupported-document", FIXTURE.replace(b'version="4.0"', b'version="3.1"')),
            ("unsupported-document", FIXTURE.replace(b"score-partwise", b"score-timewise")),
            ("unsupported-document", FIXTURE.replace(b"<score-partwise", b"<!DOCTYPE score-partwise>\n<score-partwise")),
            ("tempo-absent", FIXTURE.replace(MARK, b"<words>Allegro</words>").replace(SOUND, b"")),
            ("tempo-outside-scope", FIXTURE.replace(b'<measure number="2">', b'<measure number="2">' + tempo, 1)),
            ("tempo-outside-scope", FIXTURE.replace(b'<part id="P2">\n    <measure number="1">', b'<part id="P2"><measure number="1">' + tempo)),
            ("tempo-outside-scope", FIXTURE.replace(b'</voice><type>quarter</type></note>', b'</voice><type>quarter</type></note>' + tempo, 1)),
            ("tempo-outside-scope", FIXTURE.replace(SOUND, b"<offset>1</offset>" + SOUND)),
            ("tempo-outside-scope", FIXTURE.replace(SOUND, b"<voice>1</voice>" + SOUND)),
            ("tempo-outside-scope", FIXTURE.replace(SOUND, b'<sound tempo="135"><offset>1</offset></sound>')),
            ("tempo-outside-scope", FIXTURE.replace(SOUND, b'<sound tempo="135" time-only="2"/>')),
            ("tempo-multiple", FIXTURE.replace(b'<direction placement="below">', tempo + b'<direction placement="below">', 1)),
            ("tempo-multiple", FIXTURE.replace(MARK, MARK + MARK)),
            ("invalid-location", FIXTURE.replace(b'<measure number="1">', b"<measure>", 1)),
            ("unsupported-metronome", FIXTURE.replace(b">90</per-minute>", b">90-96</per-minute>")),
            ("unsupported-metronome", FIXTURE.replace(b"<metronome>", b'<metronome print-object="no">')),
            ("unsupported-metronome", FIXTURE.replace(b"<per-minute>90</per-minute>", b"<beat-unit>half</beat-unit>")),
            ("unsupported-sound-tempo", FIXTURE.replace(SOUND, b'<sound tempo="0"/>')),
            ("unsupported-sound-tempo", FIXTURE.replace(SOUND, b'<sound tempo="1e2"/>')),
        ]
        for index, (code, xml) in enumerate(cases):
            with self.subTest(code=code, case=index):
                with self.assertRaises(TempoError) as failure:
                    read_initial_tempo(xml)
                self.assertEqual(failure.exception.code, code)


if __name__ == "__main__":
    unittest.main()
