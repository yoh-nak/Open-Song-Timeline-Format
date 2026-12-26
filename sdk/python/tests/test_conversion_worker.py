"""Shared host fixtures. Run with the source binding or an installed wheel."""
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import struct
import unittest
from unittest.mock import patch
from zipfile import ZipFile
from xml.etree import ElementTree as ET

from ostf_sdk import conversion_worker as worker
from ostf_sdk._note_exchange import from_core

ROOT = Path(__file__).resolve().parents[3] / "examples/sdk/conversion-host"
CASES = json.loads((ROOT / "cases.json").read_bytes())
SOURCE = (ROOT / CASES["source"]).read_bytes()
OUT, BACK, *VOCAL = CASES["routes"]


def frame(req, data=b""):
    head = json.dumps(dict(v=1, **req)).encode()
    return struct.pack(">II", len(head), len(data)) + head + data


def replay(blob):
    output = BytesIO()
    worker.serve(BytesIO(blob), output)
    buf = BytesIO(output.getvalue())
    results = []
    while buf.tell() < len(output.getvalue()):
        status, h, n = struct.unpack(">III", buf.read(12))
        report = json.loads(buf.read(h))
        data = buf.read(n)
        assert report["status"] == worker.STATUS[status] and n == len(data)
        if status > 1:
            assert not data
        results.append((report, data))
    return results


def convert(route, data):
    original = sha256(data).hexdigest()
    (a, first), (b, second) = replay(frame(dict(route, op="preview"), data) +
                                     frame(dict(route, op="acceptLoss"), data))
    assert a["status"] == "lossy" and b == dict(a, status="ok")
    assert first and first == second
    assert a["report"]["sourceSha256"] == original == sha256(data).hexdigest()
    assert a["report"]["outputSha256"] == sha256(second).hexdigest()
    return a, second


def bundle(project):
    buf = BytesIO()
    with ZipFile(buf, "w") as archive:
        archive.writestr("project.xml", project)
        archive.writestr("metadata.xml", b"<MetaData><Title>Example</Title></MetaData>")
    return buf.getvalue()


class Worker(unittest.TestCase):
    def failure(self, req, data, status, code):
        (r, body), = replay(frame(dict(req, op="preview"), data))
        self.assertEqual((r["status"], r["error"]["code"], body), (status, code, b""))
        self.assertTrue(r["error"]["path"])
        return r["error"]["path"]

    def test_capabilities(self):
        with patch.object(worker, "available", return_value=False):
            (r, _), = replay(frame(dict(op="capabilities")))
            self.assertEqual(len(r["routes"]), 19)
            self.assertFalse(r["routes"][2]["codecInstalled"])
            self.failure(VOCAL[0], SOURCE, "unsupported", "CODEC_REQUIRED")

    def test_arranged_voices(self):
        score = json.loads(SOURCE)
        score["timeline"]["meterChanges"].append(dict(at=3840, numerator=3, denominator=4))
        score["timeline"]["tempoChanges"].append(dict(at=3840, bpm=93))
        for target in worker.arrangement.TARGETS:
            route = dict(source=worker.CORE, target=target, options=dict(profile="voices-v1", voiceIds=["v.lead"]))
            h, data = convert(route, json.dumps(score).encode())
            tempos, meters, lanes = worker.arrangement.decode(target, data)
            self.assertEqual(tempos[-1], (4 * (705600000 if target == "svp@113" else 480), 93))
            self.assertEqual(meters[-1], (1, 3, 4))
            self.assertEqual((len(lanes), h["report"]["notes"]), (1, 8))
            if target == "svp@113":
                self.assertTrue(data.endswith(b"\0"))
            if os.environ.get("OSTF_RUN_VOCAL_WORKER") == "1":
                from tempfile import TemporaryDirectory
                from libresvip.extension.manager import get_svs_plugin_by_value
                ext = target.split("@")[0]
                with TemporaryDirectory() as tmp:
                    path = Path(tmp) / ("export." + ext)
                    path.write_bytes(data)
                    reopened = get_svs_plugin_by_value(ext).load(path, {})
                    # LibreSVIP 2.9.3 shifts SVP meter and SVP/USTX tempo into its lead-in.
                    offset = int(ext == "svp")
                    self.assertEqual([(m.bar_index, m.numerator, m.denominator)
                                      for m in reopened.time_signature_list], [(0, 4, 4), (1+offset, 3, 4)], target)
                    if ext == "vsqx":
                        # Known reader discrepancy. The file itself is checked above.
                        self.assertIn("METER_READER_RISK", [w["code"] for w in h["warnings"]])
                        self.assertEqual(reopened.song_tempo_list[1].position, 2400)
                    else:
                        self.assertEqual([(t.position, t.bpm) for t in reopened.song_tempo_list],
                                         [(0, tempos[0][1]), (3840, 93)], target)
                    self.assertEqual(len(reopened.track_list[0].note_list), 8)

    def test_voice_boundary(self):
        score = json.loads(SOURCE)
        route = dict(source=worker.CORE, target="ustx@0.6", options=dict(profile="voices-v1"))
        notes = score["tracks"][0]["clips"][0]["notes"]
        notes[1]["start"] = 0
        h, _ = convert(route, json.dumps(score).encode())
        self.assertEqual(h["report"]["tracks"], 4)
        notes[0]["start"], notes[0]["duration"] = 1, 1
        self.failure(route, json.dumps(score).encode(), "unsupported", "COLLAPSED_NOTE")
        score["timeline"]["meterChanges"].append(dict(at=1, numerator=3, denominator=4))
        self.failure(route, json.dumps(score).encode(), "unsupported", "MID_BAR")
        self.failure(dict(route, options=dict(profile="voices-v1", voiceIds=["missing"])), SOURCE, "invalid", "VALUE")

    def test_editable_archive(self):
        route = dict(source="arrangement@1", target=worker.DAW)
        back = dict(source=worker.DAW, target="arrangement@1")
        model = (ROOT / "arrangement.json").read_bytes()
        h, payload = convert(route, model)
        self.assertEqual((h["report"]["tracks"], h["report"]["notes"]), (1, 1))
        _, restored = convert(back, payload)
        self.assertEqual(json.loads(restored), json.loads(model))
        changed = restored.replace(b'"key":"60"', b'"key":"61"')
        self.assertNotEqual(restored, changed)
        _, updated = convert(route, changed)
        with ZipFile(BytesIO(updated)) as z:
            self.assertEqual(ET.fromstring(z.read("project.xml")).find(".//Note").get("key"), "61")
        self.failure(route, changed.replace(b'"key":"61"', b'"key":"128"'), "invalid", "VALUE")
        self.failure(route, changed.replace(b'"hold"', b'"linear"'), "unsupported", "INTERPOLATION")
        self.failure(route, changed.replace(b'"track":"a"', b'"track":"b"'), "invalid", "VALUE")

    def test_embedded_wave(self):
        import base64
        import wave
        buf = BytesIO()
        with wave.open(buf, "wb") as wav:
            wav.setparams((1, 2, 24000, 0, "NONE", ""))
            wav.writeframes(bytes(480))
        model = json.loads((ROOT / "arrangement.json").read_bytes())
        model["assets"]["audio/test.wav"] = base64.b64encode(buf.getvalue()).decode()
        clip = model["project"][2][-1][2][0][2][0][2][0][2][0]
        clip[1] = dict(time="0", duration="0.02", contentTimeUnit="seconds", playStart="0")
        clip[2] = [["Audio", dict(channels="1", sampleRate="24000", duration="0.01"),
                    [["File", dict(path="audio/test.wav"), []]]]]
        model["project"][2][2][2][0][1]["contentType"] = "audio"
        route = dict(source="arrangement@1", target=worker.DAW)
        _, archive = convert(route, json.dumps(model).encode())
        with ZipFile(BytesIO(archive)) as z:
            self.assertEqual(z.read("audio/test.wav"), buf.getvalue())
        _, restored = convert(dict(source=worker.DAW, target="arrangement@1"), archive)
        self.assertEqual(json.loads(restored), model)
        self.failure(route, restored.replace(b"24000", b"44100"), "invalid", "VALUE")
        self.failure(route, restored.replace(b"audio/test", b"../outside"), "invalid", "VALUE")
        self.failure(route, restored.replace(b"UklG", b"AAAA"), "invalid", "VALUE")

    def test_split_voices_and_versions(self):
        score = json.loads(SOURCE)
        first, second = score["tracks"][:2]
        first["clips"].extend(second["clips"])
        second["clips"] = []
        score["lyrics"]["voices"][1]["trackId"] = first["id"]
        for source in worker.arrangement.SOURCES:
            score["version"] = source.split("@")[1]  # synthetic projection input, no edition conversion
            for target in worker.arrangement.TARGETS:
                route = dict(source=source, target=target, options=dict(profile="voices-v1"),
                             trackIds=[first["id"]])
                h, _ = convert(route, json.dumps(score).encode())
                self.assertEqual((h["report"]["tracks"], h["report"]["notes"]), (2, 16))

    def test_resolve_notes(self):
        route = dict(source="arrangement@1", target=worker.DAW)
        back = dict(source=worker.DAW, target="arrangement@1", options=dict(resolveNotes=True))
        model = json.loads((ROOT / "arrangement.json").read_bytes())
        clips = model["project"][2][-1][2][0][2][0][2][0]
        clip = clips[2][0]
        clip[1]["playStart"] = "1"
        notes = clip[2][0]
        notes[1]["id"] = "shared"
        notes[2][0][1]["time"] = "1"
        clips[2].append(["Clip", dict(reference="shared", time="6", duration="2"), []])

        def project():
            _, data = convert(route, json.dumps(model).encode())
            _, resolved = convert(back, data)
            _, archive = convert(route, resolved)
            with ZipFile(BytesIO(archive)) as z:
                return ET.fromstring(z.read("project.xml"))

        root = project()
        self.assertEqual([float(c.get("time")) + float(n.get("time"))
                          for c in root.iter("Clip") for n in c.iter("Note")], [2, 4, 7])
        clips[2].pop()
        clips[1]["timeUnit"] = "seconds"
        clip[1] = dict(time="2", duration="2", contentTimeUnit="beats")
        root = project()
        self.assertEqual(root.find(".//Clip").get("time"), "4")
        self.assertEqual(root.find(".//Clip").get("duration"), "3")
        self.assertEqual(root.find(".//Note").get("time"), "1")

    def test_round_trip(self):
        a, project = convert(OUT, SOURCE)
        b, core = convert(BACK, project)
        if os.getenv("OSTF_DAWPROJECT_XSD"):
            from lxml import etree
            root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
            with ZipFile(BytesIO(project)) as archive:
                for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                    etree.XMLSchema(etree.parse(str(root / schema))).assertValid(etree.fromstring(archive.read(name)))
        for r, expect in zip((a, b), CASES["expected"][:2]):
            for key in ("tracks", "notes"):
                self.assertEqual(r["report"][key], expect[key])
        self.assertEqual(a["report"]["defaultedVelocityCount"], 24)
        self.assertEqual(b["report"]["durationTicks"], 3840)
        self.assertEqual(a["report"]["outputSha256"], b["report"]["sourceSha256"])
        x, y = json.loads(SOURCE), json.loads(core)
        self.assertEqual((x["ppq"], y["ppq"]), (CASES["sourcePpq"], CASES["outputPpq"]))
        for left, right in zip(x["tracks"], y["tracks"], strict=True):
            for i, j in zip(left["clips"][0]["notes"], right["clips"][0]["notes"], strict=True):
                self.assertEqual((i["start"], i["duration"], i["pitch"], 92),
                                 (j["start"]*2, j["duration"]*2, j["pitch"], j["velocity"]))

    def test_boundary_and_selection(self):
        for velocity in (1, 127):
            route = dict(OUT, trackIds=["upper"], options=dict(missingVelocity=velocity))
            a, data = convert(route, SOURCE)
            self.assertEqual(a["report"]["notes"], 8)
            self.assertEqual(worker.daw.read_daw(data)["tracks"][0]["notes"][0]["velocity"], velocity)
        self.failure(dict(OUT, trackIds=["missing"]), SOURCE, "invalid", "TRACK_ID")
        self.failure(dict(OUT, options=dict(missingVelocity=128)), SOURCE, "invalid", "VELOCITY")
        self.failure(dict(OUT, options=dict(keepAudio=True)), SOURCE, "unsupported", "OPTION")
        self.failure(dict(OUT, target="svp@999"), SOURCE, "unsupported", "ROUTE")

    def test_one_tick_and_shared_voice(self):
        score = json.loads(SOURCE)
        note = score["tracks"][0]["clips"][0]["notes"][0]
        note.update(start=2, duration=958)
        _, payload = convert(OUT, json.dumps(score).encode())
        actual = worker.daw.read_daw(payload)["tracks"][0]["notes"][0]
        self.assertEqual((actual["start"], actual["end"]), (1, 480))
        score["lyrics"]["voices"][1]["trackId"] = "lead"
        self.failure(VOCAL[0], json.dumps(score).encode(), "unsupported", "VOICE_MAPPING")

    def test_clock_and_notes(self):
        for pointer, value, status, code in CASES["mutations"]:
            score = obj = json.loads(SOURCE)
            *steps, last = pointer[1:].split("/")
            for part in steps:
                obj = obj[int(part)] if isinstance(obj, list) else obj[part]
            if isinstance(obj, list):
                self.assertEqual(int(last), len(obj))
                obj.append(value)
            else:
                obj[last] = value
            path = self.failure(OUT, json.dumps(score).encode(), status, code)
            self.assertTrue(pointer.startswith(path))

    def test_content_and_limits(self):
        self.failure(OUT, b"{", "invalid", "SDK.INVALID_JSON")
        self.failure(BACK, b"PK", "invalid", "CONTENT")
        self.failure(BACK, bundle(b"<Project>"), "invalid", "CONTENT")
        for channel, status, code in [(17, "invalid", "NOTE"), (2, "unsupported", "CHANNEL")]:
            xml = f'<Project version="1.0"><Structure/><Arrangement><Note channel="{channel}"/></Arrangement></Project>'
            self.failure(BACK, bundle(xml.encode()), status, code)
        for feature in ("TempoAutomation", "TimeSignatureAutomation", "Audio", "Pan", "Points"):
            xml = f'<Project version="1.0"><Structure/><Arrangement><{feature}/></Arrangement></Project>'
            self.failure(BACK, bundle(xml.encode()), "unsupported", "FEATURE")
        for prefix in (struct.pack(">II", 65537, 0), struct.pack(">II", 2, 4194305)):
            self.assertEqual(replay(prefix)[0][0]["status"], "limit")
        self.assertEqual(replay(frame(dict(op="preview"), SOURCE)[:-1])[0][0]["status"], "invalid")

    def test_decision_and_error(self):
        preview = frame(dict(OUT, op="preview"), SOURCE)
        self.assertEqual(len(replay(preview)), 1)
        self.assertEqual(replay(preview + frame(dict(op="cancel")))[1][0]["status"], "cancelled")
        for request, data in [(OUT, SOURCE+b" "), (dict(OUT, trackIds=["lead"]), SOURCE),
                              (dict(OUT, options={}), SOURCE), (BACK, SOURCE)]:
            self.assertEqual(replay(preview + frame(dict(request, op="acceptLoss"), data))[1][0]["status"], "stale")
        with patch.object(worker.daw, "prepare", side_effect=OSError):
            self.failure(OUT, SOURCE, "failed", "ENGINE")

    @unittest.skipUnless(os.getenv("OSTF_RUN_VOCAL_WORKER") == "1", "optional pinned environment")
    def test_installed_codecs(self):
        source = from_core(SOURCE, True)
        for route, expect in zip(VOCAL, CASES["expected"][2:], strict=True):
            with self.subTest(target=route["target"]):
                a, payload = convert(route, SOURCE)
                self.assertIn("PRONUNCIATION_LOSS", [w["code"] for w in a["warnings"]])
                for key in ("tracks", "notes"):
                    self.assertEqual(a["report"][key], expect[key])
                restored, _ = worker.vocal.prepare(payload, worker.VOCALS[route["target"]], ".ostf")
                actual = from_core(restored, True)
                self.assertEqual([t["notes"][0]["pitch"] for t in actual["tracks"]], expect["firstPitches"])
                expected = dict(source, tracks=[t for t, n in zip(source["tracks"], json.loads(SOURCE)["tracks"])
                                                if n["id"] in route["trackIds"]])
                self.assertEqual(worker.vocal._projection(actual), worker.vocal._projection(expected))
                # Independently inspect native clocks and lyric text, without the importing codec.
                if route["target"] == "svp@100":
                    doc = json.loads(payload.rstrip(b"\0"))
                    self.assertEqual(doc["version"], 100)
                    raw = [[(n["onset"], n["duration"], n["pitch"], n["lyrics"])
                            for n in t["mainGroup"]["notes"]] for t in doc["tracks"]]
                    scale = 705600000 // 480
                elif route["target"] == "vsqx@4":
                    doc = ET.fromstring(payload)
                    self.assertEqual(doc.findtext("{*}masterTrack/{*}resolution"), "480")
                    self.assertEqual(doc.findtext("{*}masterTrack/{*}preMeasure"), "1")
                    raw = []
                    for part in doc.findall("{*}vsTrack/{*}vsPart"):
                        self.assertEqual(part.findtext("{*}t"), "1920")
                        raw.append([(int(n.findtext("{*}t")), int(n.findtext("{*}dur")),
                                     int(n.findtext("{*}n")), n.findtext("{*}y"))
                                    for n in part.findall("{*}note")])
                    scale = 1
                else:
                    import yaml
                    doc = yaml.safe_load(payload)
                    self.assertEqual((doc["ustx_version"], doc["resolution"]), ("0.6", 480))
                    raw = [[(p["position"] + n["position"], n["duration"], n["tone"], n["lyric"])
                            for n in p["notes"]] for p in doc["voice_parts"]]
                    scale = 1
                self.assertEqual(raw, [[(n["start"]*scale, (n["end"]-n["start"])*scale, n["pitch"], n["lyric"])
                                        for n in t["notes"]] for t in expected["tracks"]])


if __name__ == "__main__":
    unittest.main()
