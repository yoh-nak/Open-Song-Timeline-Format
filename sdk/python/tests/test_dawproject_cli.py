"""Exercise the installed CLI contract without importing any example code."""
from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from io import BytesIO, StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZIP_DEFLATED, ZipFile

from ostf_sdk.convert_cli import main

SCORE = Path(__file__).resolve().parents[3] / "examples/sdk/singing/voices.ostf"
EXPORT, IMPORT = "export-dawproject", "import-dawproject"


def archive(project, metadata=b"<MetaData><Title>Test</Title></MetaData>"):
    blob = BytesIO()
    with ZipFile(blob, "w", ZIP_DEFLATED) as z:
        z.writestr("metadata.xml", metadata)
        z.writestr("project.xml", project)
    return blob.getvalue()


class DawProject(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.source = Path(directory.name) / "input.ostf"
        self.source.write_bytes(SCORE.read_bytes())
        self.project = self.source.with_suffix(".dawproject")
        self.result = self.source.with_name("result.ostf")

    def cli(self, *args, error=None):
        out, err = StringIO(), StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(list(map(str, args)))
        if error:
            self.assertNotEqual(code, 0)
            self.assertIn(error, err.getvalue())
            self.assertFalse(out.getvalue())
            return
        self.assertEqual(code, 0, err.getvalue())
        return json.loads(out.getvalue())

    def convert(self, op, src, dst):
        data = src.read_bytes()
        preview = self.cli(op, src, "--preview")
        self.assertFalse(preview["written"])
        self.assertFalse(dst.exists())
        saved = self.cli(op, src, dst, "--approve", preview["approval"])
        self.assertEqual(saved, dict(preview, written=True))
        self.assertEqual(saved["sourceSha256"], sha256(data).hexdigest())
        self.assertEqual(saved["outputSha256"], sha256(dst.read_bytes()).hexdigest())
        self.assertEqual(src.read_bytes(), data)
        self.assertTrue(saved["projectionChecked"])
        return saved

    def test_round_trip(self):
        original = json.loads(self.source.read_bytes())
        original["song"]["title"] = "日本語 & <title>"
        notes = original["tracks"][0]["clips"][0]["notes"]
        self.assertEqual(original["ppq"], 960)
        notes[0].update(start=1, duration=959, velocity=1)
        self.source.write_bytes(json.dumps(original).encode())
        self.cli(EXPORT, self.source, "--preview", error="SDK.UNSUPPORTED_FORMAT")
        notes[0].update(start=2, duration=958)
        notes[1]["velocity"] = 127
        self.source.write_bytes(json.dumps(original).encode())
        report = self.convert(EXPORT, self.source, self.project)
        self.assertEqual(report["defaultedVelocityCount"], 22)
        self.assertIn("lyrics", report["notPreserved"])
        self.assertEqual(self.convert(IMPORT, self.project, self.result)["notes"], 24)
        actual = json.loads(self.result.read_bytes())
        self.assertEqual(original["song"]["title"], actual["song"]["title"])
        for a, b in zip(original["tracks"], actual["tracks"], strict=True):
            self.assertEqual(a["name"], b["name"])
            for x, y in zip(a["clips"][0]["notes"], b["clips"][0]["notes"], strict=True):
                for field in ("pitch", "start", "duration", "velocity"):
                    scale = 2 if field in ("start", "duration") else 1
                    self.assertEqual(x.get(field, 100), y[field] * scale)

    def test_approval_and_no_overwrite(self):
        token = self.cli(EXPORT, self.source, "--preview")["approval"]
        self.source.write_bytes(self.source.read_bytes() + b" ")
        self.cli(EXPORT, self.source, self.project, "--approve", token, error="SDK.INVALID_ARGUMENT")
        self.cli(EXPORT, self.source, self.project, error="Usage")
        self.assertFalse(self.project.exists())
        report = self.convert(EXPORT, self.source, self.project)
        self.cli(EXPORT, self.source, self.project, "--approve", report["approval"], error="CLI.OUTPUT_EXISTS")
        self.assertEqual(report["outputSha256"], sha256(self.project.read_bytes()).hexdigest())

    def test_independent_arrangement(self):
        # The order of lanes need not equal the order of tracks in Structure.
        tracks, lanes = [], []
        for i in (1, 2):
            tracks.append(f'<Track name="T{i}" id="t{i}" loaded="true" contentType="notes">'
                          f'<Channel id="c{i}" audioChannels="2" role="regular"/></Track>')
            lanes.insert(0, f'<Lanes timeUnit="beats" track="t{i}"><Clips timeUnit="beats">'
                         '<Clip time="0" duration="4" playStart="0" playStop="4" contentTimeUnit="beats">'
                         f'<Notes timeUnit="beats"><Note channel="0" key="{60+i}" time="0" '
                         'duration="1" vel="1"/></Notes></Clip></Clips></Lanes>')
        xml = ('<Project version="1.0"><Application name="Fixture" version="1"/>'
               '<Transport><Tempo unit="bpm" value="120"/><TimeSignature numerator="4" denominator="4"/>'
               '</Transport><Structure>' + "".join(tracks) + '</Structure><Arrangement><Lanes timeUnit="beats">'
               + "".join(lanes) + '</Lanes></Arrangement></Project>')
        self.project.write_bytes(archive(xml.encode()))
        self.convert(IMPORT, self.project, self.result)
        tracks = json.loads(self.result.read_bytes())["tracks"]
        self.assertEqual([(t["name"], t["clips"][0]["notes"][0]["pitch"]) for t in tracks],
                         [("T1", 61), ("T2", 62)])

    def test_reject_invalid_and_ambiguous(self):
        self.convert(EXPORT, self.source, self.project)
        data = self.project.read_bytes()
        with ZipFile(BytesIO(data)) as z:
            xml = z.read("project.xml")
        bad = [data[:-16], archive(b"<!DOCTYPE Project>" + xml), archive(b"<Project/>"),
               archive(xml, b"<MetaData><Title>A</Title><Title>B</Title></MetaData>")]
        for a, b in [(b'value="96"', b'value="96.000000000000000001"'),
                     (b'numerator="4"', b'numerator="+4"'),
                     (b"channel-2", b"channel-1"), (b'channel="0"', b'channel="1"'),
                     (b'time="0.0"', b'time="0.001"'), (b'playStart="0"', b'playStart="1"'),
                     (b'track="track-1"', b'track="missing"'), (b'<Note ', b'<Note mute="true" ')]:
            self.assertIn(a, xml)
            bad.append(archive(xml.replace(a, b, 1)))
        for data in bad:
            self.project.write_bytes(data)
            self.cli(IMPORT, self.project, self.result, "--approve", "bad", error="SDK.UNSUPPORTED_FORMAT")
            self.assertFalse(self.result.exists())

    def test_size_bound(self):
        self.project.write_bytes(b"x" * ((4 << 20) + 1))
        self.cli(IMPORT, self.project, "--preview", error="SDK.RESOURCE_LIMIT")
