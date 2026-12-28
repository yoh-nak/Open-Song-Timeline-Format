"""OSTF 5.2 authored pitch preview. Run with sdk/python/src on PYTHONPATH."""
import copy
import json
import unittest
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

from ostf_sdk import SdkError
from ostf_sdk._authored_notation import stage_authored_pitch

ROOT = Path(__file__).resolve().parents[3]
FIXTURE = ROOT / "examples/sdk/notation-melody/linked-pitch-52.ostf"


def change(data, pitch=74, *, tick=0, track="track-main", clip="clip-main", note="note-main"):
    return stage_authored_pitch(data, sha256(data).hexdigest(), track, clip, note, tick, pitch).copy_bytes()


class AuthoredPitch(unittest.TestCase):
    def test_release_example(self):
        path = ROOT / "reference/ostf-5.4.0/inherited/OSTF_5.3.0_GitHub_Release.zip"
        if not path.exists():
            self.skipTest("Bootstrap the inherited baseline for the official 5.2 witness")
        with ZipFile(path) as package:
            nested = package.read(next(n for n in package.namelist() if n.endswith("5.2.0_GitHub_Release.zip")))
        with ZipFile(BytesIO(nested)) as package:
            original = package.read("examples/score/20-linked-notation-midi.ostf")
        self.assertEqual(change(change(original), 60), original)

    def test_scoped_pitch(self):
        original = FIXTURE.read_bytes()
        buffer = bytearray(original)
        result = change(buffer)
        expected = original.replace(b'"pitch": 60', b'"pitch": 74', 1)
        expected = expected.replace(b'"step": "C"', b'"step": "D"', 1).replace(b'"octave": 4', b'"octave": 5', 1)
        self.assertEqual(result, expected)
        self.assertEqual(buffer, original)
        self.assertEqual(change(result, 60), original)
        other = change(result, 55, track="track-other", clip="clip-other", note="note-other")
        self.assertEqual(json.loads(other)["tracks"][0], json.loads(result)["tracks"][0])
        self.assertEqual(json.loads(other)["musicalModel"], json.loads(original)["musicalModel"])

    def test_nonzero_clip_with_rest(self):
        doc = json.loads(FIXTURE.read_bytes())
        clip = doc["tracks"][0]["clips"][1]
        clip.update(start=960, duration=2880)
        clip["notes"][0].update(start=960, duration=1920)
        n = doc["notation"]
        event = n["events"][0]
        event["offsetQuarter"]["numerator"] = event["durationQuarter"]["numerator"] = 2
        event["value"]["type"] = "half"
        rest = copy.deepcopy(event)
        del rest["writtenPitch"], rest["musicalObjectId"]
        rest.update(id="rest", kind="rest", offsetQuarter={"numerator": 0, "denominator": 1})
        n["events"].insert(0, rest)
        raw = json.dumps(doc).encode()
        changed = change(raw, tick=1920)
        self.assertEqual(json.loads(changed)["notation"]["events"][0], rest)
        self.assertEqual(change(changed, 60, tick=1920), raw)

    def test_refuse_unsafe(self):
        for case in ("lyrics", "transpose", "tab", "grace", "tie", "wrongOwner", "missing",
                     "ambiguous", "part", "duplicate", "time", "pitch", "version", "relation"):
            with self.subTest(case=case):
                doc = json.loads(FIXTURE.read_bytes())
                model = doc["musicalModel"]
                n = doc["notation"]
                if case == "lyrics":
                    doc["lyrics"]["documents"].append({"id": "lyric"})
                elif case == "transpose":
                    n["staves"][0]["initialAttributes"]["transpose"] = {}
                elif case == "tab":
                    n["staves"][0]["kind"] = "tablature"
                elif case == "grace":
                    n["events"][1]["grace"] = {}
                elif case == "tie":
                    n["spans"] = [{"kind": "tie"}]
                elif case == "wrongOwner":
                    model["objects"][0]["members"][0]["ownerId"] = "clip-other"
                elif case == "missing":
                    del doc["musicalModel"]
                elif case == "ambiguous":
                    n["events"][1]["musicalObjectId"] = "mo-main"
                elif case == "part":
                    n["events"][0]["partId"] = "p1-other"
                elif case == "duplicate":
                    model["objects"].append(copy.deepcopy(model["objects"][0]))
                elif case == "time":
                    n["events"][0]["durationQuarter"]["numerator"] = 3
                elif case == "pitch":
                    n["events"][0]["writtenPitch"]["step"] = "F"
                elif case == "version":
                    doc["version"] = "6.0.0"
                else:
                    model["relations"][0]["status"] = "unresolved"
                data = json.dumps(doc).encode()
                with self.assertRaises(SdkError) as raised:
                    change(data)
                self.assertEqual(raised.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_freshness_and_scope(self):
        data = FIXTURE.read_bytes()
        for kwargs in ({"tick": 1}, {"track": "track-other"}, {"clip": "extra0"},
                       {"note": "note-other"}, {"pitch": 61}):
            with self.assertRaises(SdkError):
                change(data, **kwargs)
        with self.assertRaises(SdkError) as raised:
            stage_authored_pitch(data, "0"*64, "track-main", "clip-main", "note-main", 0, 74)
        self.assertEqual(raised.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
