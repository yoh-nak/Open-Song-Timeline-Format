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


def replay(blob, large=False):
    output = BytesIO()
    worker.serve(BytesIO(blob), output, large=large)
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


def unmarked_mxl(xml):
    buf = BytesIO()
    with ZipFile(buf, "w") as z:
        z.writestr("META-INF/container.xml",
                   '<container><rootfiles><rootfile full-path="score.musicxml" '
                   'media-type="application/vnd.recordare.musicxml+xml"/></rootfiles></container>')
        z.writestr("score.musicxml", xml)
    return buf.getvalue()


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

    def test_identify_json(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_midi_notes as notes
        samples = [(notes.fixture(), "midi-notes@1", "smf@1"),
                   ((ROOT / "midi.json").read_bytes(), "midi-events@1", "smf@1"),
                   ((ROOT / "arrangement.json").read_bytes(), "arrangement@1", worker.DAW)]
        for large in (False, True):
            (caps, _), = replay(frame(dict(op="capabilities")), large=large)
            self.assertCountEqual(caps["identifyJson"]["sources"], [s for _, s, _ in samples])
            (selected, _), = replay(frame(dict(op="capabilities", formatKinds=["midi-notes", "smf"])), large=large)
            self.assertEqual(selected["identifyJson"]["sources"], ["midi-notes@1"])
            for data, src, target in samples:
                (r, body), = replay(frame(dict(op="identifyJson"), data), large=large)
                self.assertEqual((r["status"], r["source"], r["envelopeOnly"], body), ("ok", src, True, b""))
                self.assertEqual(r["sourceSha256"], sha256(data).hexdigest())
                req = dict(source=src, target=target, identifiedSha256=r["sourceSha256"])
                preview = frame(dict(req, op="preview"), data)
                (h, candidate), (result, output) = replay(
                    preview + frame(dict(req, op="acceptLoss"), data), large=large)
                self.assertEqual((h["status"], result["status"], candidate), ("lossy", "ok", output))
                self.assertEqual(output, convert(dict(source=src, target=target), data)[1])
                if src == "midi-notes@1":
                    notes.verify(output)
                self.failure(req, data + b" ", "stale", "IDENTIFIED_INPUT")
                self.failure(dict(req, source="unknown"), data, "invalid", "FORMAT")
                self.failure(dict(req, identifiedSha256=1), data, "invalid", "DIGEST")
                _, (r, body) = replay(preview + frame(dict(op="cancel")), large=large)
                self.assertEqual((r["status"], body), ("cancelled", b""))
                _, (r, body) = replay(preview + frame(dict(req, op="acceptLoss"), data + b" "), large=large)
                self.assertEqual((r["status"], body), ("stale", b""))

    def test_identify_json_guards(self):
        req = dict(op="identifyJson")
        valid = dict(version=1, ppq=960, notes=[])
        for doc, status, code in [
                ([], "invalid", "JSON_MODEL"), ({}, "unsupported", "JSON_MODEL"),
                (dict(valid, version=True), "invalid", "VERSION"),
                (dict(valid, version=2), "unsupported", "VERSION"),
                (dict(valid, ppq=False), "invalid", "PPQ"),
                (dict(valid, notes=None), "invalid", "JSON_MODEL"),
                (dict(valid, tracks=[], format=0), "invalid", "AMBIGUOUS_MODEL"),
                (dict(valid, extra=True), "invalid", "JSON_FIELDS"),
                (dict(version=1, ppq=960, format=2, tracks=[]), "invalid", "FORMAT"),
                (dict(version=1, project=[], title="x", assets={}), "invalid", "JSON_MODEL")]:
            (r, body), = replay(frame(req, json.dumps(doc).encode()))
            self.assertEqual((r["status"], r["error"]["code"], body), (status, code, b""))
        for raw in (b'{', b'{"version":1,"version":1,"ppq":1,"notes":[]}', b'\xff'):
            (r, body), = replay(frame(req, raw))
            self.assertEqual((r["status"], body), ("invalid", b""))
        data = json.dumps(valid).encode()
        (r, _), = replay(frame(req, data))
        self.failure(dict(source=r["source"], target="smf@1", identifiedSha256=r["sourceSha256"]),
                     data, "invalid", "NOTES")
        for large in (False, True):
            (r, _), = replay(frame(req, data.ljust(worker.LIMIT, b" ")), large=large)
            self.assertEqual(r["status"], "ok")
            (r, _), = replay(frame(req, data.ljust(worker.LIMIT + 1, b" ")), large=large)
            self.assertEqual(r["status"], "limit")

    def test_format_kinds(self):
        with patch.object(worker, "available", return_value=False):
            for large in (False, True):
                full, = replay(frame(dict(op="capabilities")), large=large)
                self.assertNotIn("formatKinds", full[0])
                self.assertTrue(any(r["source"] == "midi-notes@1" for r in full[0]["routes"]))
                for kinds in ([], ["future"], ["smf", "midi-events"], ["ostfp", "dawproject", "future"],
                              ["midi-notes", "smf"], ["svp", "ustx", "vsqx", "ostf"]):
                    req = dict(op="capabilities", formatKinds=kinds)
                    (r, payload), = replay(frame(req), large=large)
                    self.assertEqual((r["status"], payload, r["formatKinds"]), ("ok", b"", kinds))
                    expected = [route for route in full[0]["routes"]
                                if all(route[k].split("@")[0] in kinds for k in ("source", "target"))]
                    self.assertEqual(r["routes"], expected)
                self.assertEqual(replay(frame(dict(op="capabilities")), large=large), [full])
        for bad in (None, "smf", [True], [[]], [""], ["*"], ["smf@1"], ["smf", "smf"],
                    ["a" * 65], [str(i) for i in range(129)]):
            (r, _), = replay(frame(dict(op="capabilities", formatKinds=bad)))
            self.assertEqual((r["status"], r["error"]["code"], r["error"]["path"]),
                             ("invalid", "FORMAT_KINDS", "/formatKinds"))

    def test_capabilities(self):
        with patch.object(worker, "available", return_value=False):
            (r, _), = replay(frame(dict(op="capabilities")))
            self.assertEqual(len(r["routes"]), 101)
            self.assertEqual(r["maxBytes"], 4 * 1024**2)
            self.assertNotIn("resourceProfile", r)
            self.assertFalse(any(x["source"] == "arrangement-zip@1" for x in r["routes"]))
            for route in worker.capabilities(True)["routes"]:
                if route["source"] in ("arrangement@1", "arrangement-zip@1"):
                    self.assertIn("renderClips", route["options"])
                    self.assertEqual(route["renderBits"], 24)
            self.assertFalse(r["routes"][2]["codecInstalled"])
            self.failure(VOCAL[0], SOURCE, "unsupported", "CODEC_REQUIRED")

    def test_live_vocal_tracks(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_vocal_lanes as v
        score = json.loads(v.fixture(1))
        for i, tid in enumerate(("alt", "other")):
            note = dict(id="n"+tid, start=0, duration=480, pitch=62+i)
            clip = dict(id="c"+tid, start=0, duration=480, notes=[note])
            score["tracks"].append(dict(id=tid, name=tid, trackType="melodic", clips=[clip]))
        raw = json.dumps(score).encode()
        live = dict(sourceSha256=sha256(raw).hexdigest(), tracks=dict(alt=dict(vocal=True, name="回答")))
        for target in ("svp@113", "vsqx@4", "ustx@0.6"):
            req = v.route(target)
            default, _ = convert(req, raw)
            self.assertEqual(default["report"]["tracks"], 1)
            for part, expected in (("all", ["Choir", "回答"]), ("chorus", ["回答"]), ("lead", ["Choir"])):
                req["options"].update(parts=part, vocalTrackSnapshot=live)
                h, saved = convert(req, raw)
                self.assertEqual(h["report"]["vocalSnapshotExported"], int(part != "lead"))
                self.assertEqual(h["report"]["tracks"], len(expected))
                _, result = convert(dict(source=target, target=worker.CORE), saved)
                self.assertEqual([t["name"] for t in json.loads(result)["tracks"]], expected)
            self.failure(req, raw+b" ", "stale", "VOCAL_SOURCE")
            self.failure(dict(req, trackIds=["choir"]), raw, "invalid", "VOCAL_TRACKS")
            req["options"]["vocalTrackSnapshot"] = dict(live, tracks=dict(alt=dict(vocal=1)))
            self.failure(req, raw, "invalid", "VOCAL_FIELDS")
            req["options"]["vocalTrackSnapshot"] = dict(live, tracks=dict(alt=dict(name="rename")))
            req["options"]["parts"] = "all"
            h, _ = convert(req, raw)
            self.assertEqual(h["report"]["vocalSnapshotExported"], 0)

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

    def test_ustx_host_json_defaults(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_vocal_lanes.py"))
        req = demo["route"]("ustx@0.6")
        data = demo["short_overlap"]()
        _, expected = convert(req, data)
        with patch.object(json, "_default_encoder", json.JSONEncoder(separators=(",", ":"))):
            _, actual = convert(req, data)
        self.assertIn(b'"beat_per_bar": 4', actual)
        self.assertEqual(actual, expected)

    def test_export_extent_routes(self):
        for route in worker.capabilities()["routes"]:
            if route.get("profile") == "voices-v1" or (
                    route.get("scoreProfile") == "score-daw-v1" and route["target"] == worker.DAW):
                self.assertIn("includeEventEnds", route["options"])
        import runpy
        case = runpy.run_path(str(ROOT / "check_vocal_lanes.py"))
        raw = json.loads(case["tail_fixture"]())
        raw["tracks"][0]["clips"][0]["notes"][2]["duration"] = 2**31
        for target in (*worker.arrangement.TARGETS, worker.DAW):
            opts = dict(profile="score-daw-v1") if target == worker.DAW else dict(profile="voices-v1")
            req = dict(source=worker.CORE, target=target, options=opts)
            self.failure(req, json.dumps(raw).encode(), "invalid", "RANGE")

    def test_export_event_ends(self):
        import runpy
        case = runpy.run_path(str(ROOT / "check_vocal_lanes.py"))
        for nominal in (False, True):
            data = case["tail_fixture"](nominal=nominal)
            _, pkg = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="tail")), data)
            for target in (*worker.arrangement.TARGETS, worker.DAW):
                daw = target == worker.DAW
                opts = dict(profile="score-daw-v1") if daw else dict(profile="voices-v1", parts="all")
                route = dict(source=worker.CORE, target=target, options=opts)
                if nominal:
                    self.failure(route, data, "invalid", "RANGE" if daw else "VALUE")
                    opts["includeEventEnds"] = True
                meta, out = convert(route, data)
                self.assertEqual(meta["report"]["scoreExtentTick"], 1680)
                self.assertEqual(meta["report"]["extendedClips" if daw else "notesBeyondClip"], 1)
                codes = {w["code"] for w in meta["warnings"]}
                self.assertIn("EXTENDED_DURATION" if nominal else "DERIVED_DURATION", codes)
                self.assertIn("CLIP_EXTENDED" if daw else "NOTE_BEYOND_CLIP", codes)
                self.assertEqual(convert(dict(route, source="ostfp@2.0.0"), pkg)[1], out)
                if daw:
                    _, raw = convert(dict(source=target, target=worker.CORE,
                                          options=dict(profile="score-daw-v1", ppq=480)), out)
                    clip = json.loads(raw)["tracks"][0]["clips"][0]
                    self.assertEqual((clip["start"], clip["duration"]), (0, 1680))
                    self.assertEqual([(n["start"], n["duration"]) for n in clip["notes"]],
                                     [(0, 480), (480, 480), (960, 720)])
                else:
                    notes = worker.arrangement.decode(target, out)[2][0][1]
                    scale = worker.arrangement.BLICK if target == "svp@113" else 480
                    self.assertEqual([e[:2] for e in notes], [(0, scale), (scale, scale), (2*scale, 3*scale//2)])
                bad = dict(route, options=dict(opts, includeEventEnds=1))
                self.failure(bad, data, "invalid", "OPTION")
                changed = dict(route, options=dict(opts, includeEventEnds=False))
                _, (err, body) = replay(frame(dict(route, op="preview"), data) +
                                        frame(dict(changed, op="acceptLoss"), data))
                self.assertEqual((err["status"], body), ("stale", b""))

    def test_clip_preroll(self):
        import runpy
        case = runpy.run_path(str(ROOT / "check_vocal_lanes.py"))
        for shift in (0, 120):
            score = json.loads(case["pickup_fixture"]())
            clip = score["tracks"][0]["clips"][0]
            clip["start"] += shift
            score["timeline"]["duration"] += shift
            data = json.dumps(score).encode()
            _, pkg = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="pickup")), data)
            expected = [(shift + i*480, 480, 32+i) for i in range(3)]
            for fmt in (*worker.arrangement.TARGETS, worker.DAW):
                req = case["route"](fmt)
                if fmt == worker.DAW:
                    req["options"] = dict(profile="score-daw-v1")
                h, out = convert(req, data)
                _, packed = convert(dict(req, source="ostfp@2.0.0"), pkg)
                self.assertEqual(out, packed)
                if fmt == worker.DAW:
                    self.assertIn(dict(code="CLIP_PREROLL", path="/tracks/0/clips/0/start"), h["warnings"])
                    self.assertIn("original clip starts before preroll expansion", h["report"]["notPreserved"])
                    _, raw = convert(dict(source=fmt, target=worker.CORE,
                                          options=dict(profile="score-daw-v1", ppq=480)), out)
                    c = json.loads(raw)["tracks"][0]["clips"][0]
                    self.assertEqual((c["start"], c["duration"]), (shift, 1440))
                    self.assertEqual([(c["start"]+n["start"], n["duration"], n["pitch"]) for n in c["notes"]], expected)
                else:
                    lanes = worker.arrangement.decode(fmt, out)[2]
                    scale = 705600000//480 if fmt == "svp@113" else 1
                    self.assertEqual([e[:3] for e in lanes[0][1]],
                                     [(t*scale, d*scale, p) for t, d, p in expected])
                for index, field, bad in ((0, "start", -clip["start"]-1), (2, "duration", 481)):
                    broken = json.loads(data)
                    broken["timeline"]["duration"] += 480
                    broken["tracks"][0]["clips"][0]["notes"][index][field] = bad
                    self.failure(req, json.dumps(broken).encode(), "invalid", "RANGE" if fmt == worker.DAW else "VALUE")

    def test_clip_preroll_multiclip(self):
        import runpy
        score = json.loads(runpy.run_path(str(ROOT / "check_vocal_lanes.py"))["pickup_fixture"]())
        clips = score["tracks"][0]["clips"]
        clips[0]["notes"].reverse()
        clips.insert(0, dict(id="first", start=0, duration=240,
                             notes=[dict(id="firstNote", start=0, duration=240, pitch=68, velocity=64)]))
        request = dict(source=worker.CORE, target=worker.DAW, options=dict(profile="score-daw-v1"))
        h, out = convert(request, json.dumps(score).encode())
        self.assertIn(dict(code="CLIP_PREROLL", path="/tracks/0/clips/1/start"), h["warnings"])
        if os.getenv("OSTF_DAWPROJECT_XSD"):
            from lxml import etree
            root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
            with ZipFile(BytesIO(out)) as archive:
                for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                    etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(archive.read(name)))
        _, raw = convert(dict(source=worker.DAW, target=worker.CORE,
                              options=dict(profile="score-daw-v1", ppq=480)), out)
        result = json.loads(raw)["tracks"][0]["clips"]
        self.assertEqual([(c["start"], c["duration"]) for c in result], [(0, 240), (0, 1440)])
        self.assertEqual(sorted((n["pitch"], n["start"]) for n in result[1]["notes"]),
                         [(32, 0), (33, 480), (34, 960)])

    def test_vocal_unassigned_policy(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_vocal_lanes.py"))
        data = demo["shared_fixture"]()
        _, package = convert(dict(source=worker.CORE, target="ostfp@2.0.0",
                                  options=dict(projectId="choir")), data)
        route = demo["shared_route"]
        path = "/tracks/0/clips/0/notes/3"
        for fmt in worker.arrangement.TARGETS:
            _, default = convert(demo["route"](fmt), data)
            h, kept = convert(route(fmt, data, "include"), data)
            self.assertEqual(default, kept)
            for policy in ("include", "exclude"):
                core = route(fmt, data, policy)
                direct, raw = convert(core, data)
                wrapped, output = convert(dict(core, source="ostfp@2.0.0"), package)
                self.assertEqual(raw, output)
                self.assertEqual(direct["report"]["unassignedNotes"], wrapped["report"]["unassignedNotes"])
            self.assertEqual(h["report"]["unassignedNotes"], dict(included=1, excluded=0))
            self.assertEqual(h["report"]["notes"], 5)
            req = route(fmt, data, "exclude")
            h, saved = convert(req, data)
            self.assertIn(dict(code="EXCLUDED_UNASSIGNED", path=path), h["warnings"])
            self.assertEqual(h["report"]["unassignedNotes"], dict(included=0, excluded=1))
            self.assertIn("unassigned notes on shared vocal tracks", h["report"]["notPreserved"])
            lanes = worker.arrangement.decode(fmt, saved)[2]
            self.assertEqual([[e[2:4] for e in line] for _, line in lanes],
                             [[(32, "la"), (33, "la")], [(33, "m"), (34, "m")]])
            for i, part in enumerate(("lead", "chorus")):
                h, single = convert(route(fmt, data, "exclude" if not i else "reject", part), data)
                self.assertEqual(worker.arrangement.decode(fmt, single)[2], lanes[i:i+1])
            self.assertEqual(self.failure(route(fmt, data, "reject"), data,
                                          "unsupported", "UNASSIGNED_VOICE"), path)
            self.failure(req, data+b" ", "stale", "VOCAL_SOURCE")
            for bad in ([], True, None, "ignore"):
                self.failure(route(fmt, data, bad), data, "invalid", "VOCAL_POLICY")

    def test_vocal_source_overlap(self):
        import runpy
        case = runpy.run_path(str(ROOT / "check_vocal_lanes.py"))
        for fmt in ("svp@113", "vsqx@4", "ustx@0.6"):
            req = case["route"](fmt)
            for touching in (True, False):
                data = case["short_overlap"](touching=touching)
                meta, out = convert(req, data)
                _, _, lanes = worker.arrangement.decode(fmt, out)
                self.assertEqual([[n[2] for n in line] for _, line in lanes],
                                 [[32, 33, 34]] if touching else [[32, 34], [33]])
                self.assertEqual(meta["report"]["tracks"], len(lanes))
                self.assertEqual("ROUNDED_OVERLAP" in {w["code"] for w in meta["warnings"]},
                                 not touching and fmt != "svp@113")
                if not touching and fmt != "svp@113":
                    self.assertEqual(lanes[1][1][0][:2], (240, 120))
                    warning = next(w for w in meta["warnings"] if w["code"] == "ROUNDED_OVERLAP")
                    self.assertEqual(warning["path"], "/tracks/0/clips/0/notes/1")
            # A stable sort by target ticks alone would reverse these two lanes.
            score = json.loads(data)
            notes = score["tracks"][0]["clips"][0]["notes"]
            notes[0].update(start=480, duration=240)
            _, out = convert(req, json.dumps(score).encode())
            self.assertEqual([line[0][2] for _, line in worker.arrangement.decode(fmt, out)[2]], [33, 32])
        score = json.loads(case["fixture"](17))
        score["ppq"] = 960
        score["tracks"][0]["clips"][0]["notes"][-1].update(start=479, duration=1)
        self.failure(case["route"]("vsqx@4"), json.dumps(score).encode(), "unsupported", "COLLAPSED_NOTE")
        score["timeline"]["duration"] = score["tracks"][0]["clips"][0]["duration"] = 960
        score["tracks"][0]["clips"][0]["notes"][-1]["duration"] = 241
        self.failure(case["route"]("vsqx@4"), json.dumps(score).encode(), "limit", "LANES")

    def test_vocal_lane_budgets(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_vocal_lanes as case
        case.check()
        routes = worker.capabilities()["routes"]
        for fmt, bound in (("svp@113", 512), ("ustx@0.6", 512), ("vsqx@4", 16)):
            req = case.route(fmt)
            back = dict(source=fmt, target=worker.CORE)
            for r in (req, back):
                matched = [x for x in routes if x["source"] == r["source"] and x["target"] == r["target"]
                           and x.get("profile") in ("voices-v1", "voices-import-v1")]
                self.assertEqual([x["maxLanes"] for x in matched], [16 if fmt == "vsqx@4" else 8192])
            h, encoded = convert(req, case.fixture(bound))
            self.assertIn("SPLIT_POLYPHONY", {w["code"] for w in h["warnings"]})
            _, core = convert(back, encoded)
            _, regenerated = convert(dict(req, trackIds=[f"t{i}" for i in range(bound)]), core)
            decode = worker.arrangement.decode
            self.assertEqual(decode(fmt, encoded), decode(fmt, regenerated))
            self.assertIn("lanes", h["report"])
            if fmt != "vsqx@4":
                self.failure(req, case.fixture(8193), "limit", "NOTES")
                h, payload = convert(req, case.fixture(513))
                self.assertNotIn("lanes", h["report"])
                _, restored = convert(back, payload)
                again, _ = convert(req, restored)
                self.assertEqual(case.expanded(again["report"], json.loads(restored)),
                                 [dict(trackId=f"t{i}", voiceId=f"v{i}", part="chorus", line=1)
                                  for i in range(513)])
                continue
            self.failure(req, case.fixture(bound + 1), "limit", "LANES")
            tempos, meters, lines = decode(fmt, encoded)
            # Supply a well-formed extra lane independently of the guarded writer.
            rows = [(name, [(*note[:4], 64) for note in notes]) for name, notes in lines]
            rows.append(("Overflow", rows[-1][1]))
            too_many = worker.arrangement.encode(fmt, "Lane test", tempos, meters, rows)
            self.failure(back, too_many, "limit", "LANES_OR_NOTES")

    def test_vocal_lane_runs_and_frame_limits(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_vocal_lanes as case
        score = json.loads(case.fixture(513))
        score["tracks"].append(dict(id="b", name="Second", role="chorus", trackType="melodic",
                                    clips=[dict(id="cb", start=0, duration=480, notes=[
                                        dict(id="other", pitch=66, velocity=64, start=0, duration=480)])]))
        req = case.route("svp@113")
        h, _ = convert(req, json.dumps(score).encode())
        rows = case.expanded(h["report"], score)
        self.assertEqual(rows[-2:], [dict(trackId="choir", part="lead", line=513, voiceId=None),
                                     dict(trackId="b", part="chorus", line=1, voiceId=None)])
        caps = worker.capabilities(large=True)["routes"]
        svp = next(x for x in caps if x["source"] == worker.CORE and x["target"] == "svp@113")
        self.assertIn("laneRuns-v1", svp["laneReports"])
        self.assertEqual((svp["maxInputBytes"], svp["maxOutputBytes"]), (4 << 20, 8 << 20))
        back = dict(source="svp@113", target=worker.CORE)
        self.failure(req, case.fixture(8192), "limit", "OUTPUT")
        self.failure(back, bytes((4 << 20) + 1), "limit", "FRAME")
        result, = replay(frame(dict(back, op="preview"), bytes((8 << 20)+1)), large=True)
        self.assertEqual((result[0]["status"], result[1]), ("limit", b""))

    def test_vocal_reordered_voice_registry(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_vocal_lanes as case
        data = case.reversed_score(1100)
        score = json.loads(data)
        _, package = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="choir")), data)
        expected = [dict(trackId=f"t{i}", voiceId=f"v{i}", part="chorus", line=1) for i in range(1100)]
        for fmt in ("ustx@0.6", "svp@113"):
            req = case.route(fmt)
            direct, output = convert(req, data)
            wrapped, other = convert(dict(req, source="ostfp@2.0.0"), package)
            self.assertEqual(output, other)
            self.assertEqual(wrapped["report"]["scoreSha256"], sha256(data).hexdigest())
            for meta in (direct, wrapped):
                report = meta["report"]
                self.assertEqual(report["laneReport"], "laneRefs-v1")
                self.assertNotIn("laneRuns", report)
                self.assertEqual(len(report["laneRefs"]), 4400)
                self.assertEqual(case.expanded(report, score), expected)

        # Long unassigned track IDs and adjacent split lines must survive as well.
        score = json.loads(case.fixture(512))
        score["tracks"][0]["id"] = "声" * 80
        meta, _ = convert(case.route("svp@113"), json.dumps(score).encode())
        self.assertEqual(case.expanded(meta["report"], score),
                         [dict(trackId="声"*80, voiceId=None, part="lead", line=i+1) for i in range(512)])

    def test_vocal_large_package_output(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_vocal_lanes as case
        routes = worker.capabilities(large=True)["routes"]
        for version in ("1.1.0", "1.2.0", "1.4.0", "2.0.0"):
            route = next(r for r in routes if r["source"] == "ostfp@"+version and r["target"] == "svp@113")
            self.assertIn("laneRefs-v1", route["laneReports"])
            self.assertEqual(route["maxOutputBytes"], 8 << 20)
        score = case.fixture(8192)
        _, package = worker.prepare(dict(source=worker.CORE, target="ostfp@2.0.0",
                                         options=dict(projectId="choir")), score)
        req = dict(case.route("svp@113"), source="ostfp@2.0.0")
        self.failure(req, package, "limit", "OUTPUT")
        preview, accepted = replay(frame(dict(req, op="preview"), package) +
                                   frame(dict(req, op="acceptLoss"), package), large=True)
        self.assertEqual(accepted[0], dict(preview[0], status="ok"))
        self.assertEqual(preview[0]["status"], "lossy")
        self.assertGreater(len(accepted[1]), 4 << 20)
        self.assertEqual(accepted[1], preview[1])
        self.assertEqual(accepted[1], worker.prepare(case.route("svp@113"), score, large=True)[1])

    def test_vocal_reuse_lowest_free_lane(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_vocal_lanes as case
        score = json.loads(case.fixture(7))
        notes = score["tracks"][0]["clips"][0]["notes"]
        for note, (start, duration) in zip(notes, [(0, 240), (0, 120), (0, 360),
                                                   (120, 60), (240, 120), (240, 120), (360, 120)]):
            note.update(start=start, duration=duration)
        for fmt in worker.arrangement.TARGETS:
            _, data = convert(case.route(fmt), json.dumps(score).encode())
            _, _, lines = worker.arrangement.decode(fmt, data)
            self.assertEqual([[n[2] for n in events] for _, events in lines],
                             [[32, 36, 38], [33, 35, 37], [34]])

    def test_vocal_part_selection(self):
        for target in worker.arrangement.TARGETS:
            for part, count in (("all", 24), ("lead", 8), ("chorus", 16)):
                route = dict(source=worker.CORE, target=target, options=dict(profile="voices-v1", parts=part))
                meta, payload = convert(route, SOURCE)
                self.assertEqual(meta["report"]["notes"], count)
                self.assertEqual(meta["report"]["primaryTrackId"], "lead")
                lanes = meta["report"]["lanes"]
                self.assertEqual([x["part"] for x in lanes],
                                 [x for x in ("lead", "chorus", "chorus") if part in (x, "all")])
                self.assertEqual(len(worker.arrangement.decode(target, payload)[2]), len(lanes))
        route = dict(source=worker.CORE, target="svp@113",
                     options=dict(profile="voices-v1", parts="lead", primaryTrackId="upper"))
        meta, _ = convert(route, SOURCE)
        self.assertEqual(meta["report"]["lanes"][0]["voiceId"], "v.upper")
        self.failure(dict(route, trackIds=["lower"]), SOURCE, "unsupported", "NO_NOTES")
        route["options"]["primaryTrackId"] = "missing"
        self.failure(route, SOURCE, "invalid", "VALUE")
        route["options"] = dict(profile="voices-v1", parts="duet")
        self.failure(route, SOURCE, "invalid", "VALUE")

    def test_vocal_package_example(self):
        import runpy
        runpy.run_path(str(ROOT / "check_vocal_package.py"))["check"]()

    def test_vocal_package_snapshot(self):
        routes = [r for r in worker.capabilities()["routes"] if r.get("vocalPackageSha256")]
        self.assertEqual({(r["source"], r["target"]) for r in routes},
                         {(s, t) for s in worker.package.VERSIONS for t in worker.arrangement.TARGETS})
        self.assertTrue(all(r["profile"] == "voices-v1" for r in routes))
        _, pkg = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="choir")), SOURCE)
        buf = BytesIO(pkg)
        with ZipFile(buf, "a") as z:
            z.comment = b"other archive, same score"
        changed = buf.getvalue()
        tracks = dict(lead=dict(vocal=True, name="候補"))
        raw = dict(sourceSha256=sha256(SOURCE).hexdigest(), tracks=tracks)
        live = dict(packageSha256=sha256(pkg).hexdigest(), tracks=tracks)
        path = "/options/vocalTrackSnapshot/packageSha256"
        for target in worker.arrangement.TARGETS:
            def route(snapshot):
                return dict(source="ostfp@2.0.0", target=target, options=dict(
                    profile="voices-v1", parts="lead", vocalTrackSnapshot=snapshot))

            legacy, expected = convert(route(raw), changed)
            self.assertNotIn("vocalPackageChecked", legacy["report"])
            for snapshot in (live, dict(live, **raw)):
                req = route(snapshot)
                before = json.dumps(req)
                info, out = convert(req, pkg)
                self.assertEqual(json.dumps(req), before)
                self.assertEqual(out, expected)
                self.assertEqual(info["options"]["vocalTrackSnapshot"], snapshot)
                self.assertTrue(info["report"]["vocalPackageChecked"])
                self.assertEqual(info["report"]["sourceSha256"], live["packageSha256"])
                self.assertEqual(info["report"]["scoreSha256"], raw["sourceSha256"])
                self.assertEqual(self.failure(req, changed, "stale", "VOCAL_PACKAGE_CHANGED"), path)
            self.failure(route(dict(live, sourceSha256="0"*64)), pkg, "stale", "VOCAL_SOURCE")
            self.failure(route(dict(live, other=True)), pkg, "invalid", "VOCAL_SNAPSHOT")
            for bad in (None, "g"*64, "a"*63, "A"*64):
                self.assertEqual(self.failure(route(dict(live, packageSha256=bad)), pkg,
                                              "invalid", "VOCAL_PACKAGE_DIGEST"), path)
            self.failure(dict(route(live), source=worker.CORE), SOURCE, "invalid", "VOCAL_SNAPSHOT")
            _, (err, body) = replay(frame(dict(route(live), op="preview"), pkg) +
                                    frame(dict(route(raw), op="acceptLoss"), pkg))
            self.assertEqual((err["status"], body), ("stale", b""))

    def test_package_part_selection(self):
        _, package = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="test")), SOURCE)
        for target in worker.arrangement.TARGETS:
            route = dict(source="ostfp@2.0.0", target=target, options=dict(profile="voices-v1", parts="chorus"))
            meta, result = convert(route, package)
            self.assertEqual(meta["report"]["notes"], 16)
            self.assertEqual(result, convert(dict(route, source=worker.CORE), SOURCE)[1])
            self.assertEqual([x["voiceId"] for x in meta["report"]["lanes"]], ["v.upper", "v.lower"])
            _, last = replay(frame(dict(route, op="preview"), package) +
                             frame(dict(route, op="acceptLoss", options=dict(profile="voices-v1", parts="lead")), package))
            self.assertEqual(last[0]["status"], "stale")

    def test_shared_note_voice_lyrics(self):
        score = json.loads(SOURCE)
        lyrics = score["lyrics"]
        lyrics["voices"][0]["role"] = "lead"
        lyrics["voices"].insert(0, dict(id="double", name="Double", trackId="lead",
                                         role="backing", documentId="lite.lyrics"))
        lyrics["alignments"].append(dict(id="double1", voiceId="double", noteIds=["lead0"], unitIds=["u1"]))
        lyrics["alignments"].append(dict(id="double2", voiceId="double", noteIds=["lead0"], unitIds=["u2"]))
        clip = score["tracks"][0]["clips"][0]
        clip["vocalPerformances"] = [dict(id="doublePerf", voiceId="double", noteIds=["lead0", "lead1"])]
        lyrics["alignments"][1].pop("voiceId")
        data = json.dumps(score).encode()
        route = dict(source=worker.CORE, target="svp@113", trackIds=["lead"], options=dict(profile="voices-v1"))
        self.failure(route, data, "unsupported", "MULTIPLE_VOICES")
        route["options"]["parts"] = "all"
        for fmt in worker.arrangement.TARGETS:
            route["target"] = fmt
            meta, payload = convert(route, data)
            double, lead = worker.arrangement.decode(fmt, payload)[2]
            self.assertEqual([x["voiceId"] for x in meta["report"]["lanes"]], ["double", "v.lead"])
            self.assertEqual([e[3] for e in double[1]], ["おmi", "お"])
            self.assertEqual(lead[1][0][3], "あ")
            self.assertEqual(len(lead[1]), 7)
            self.assertTrue({"SHARED_NOTE", "JOINED_LYRICS"} <= {x["code"] for x in meta["warnings"]})
            selected = dict(route, options=dict(profile="voices-v1", parts="chorus", voiceIds=["double"]))
            self.assertEqual(worker.arrangement.decode(fmt, convert(selected, data)[1])[2], [double])

    def test_part_selection_omissions(self):
        score = json.loads(SOURCE)
        clip = score["tracks"][0]["clips"][0]
        clip["notes"][0]["pitchRole"] = "fixedTrigger"
        clip["notes"][1]["enabled"] = False
        score["lyrics"]["alignments"][2].pop("voiceId")
        route = dict(source=worker.CORE, target="svp@113", options=dict(profile="voices-v1", parts="lead"))
        meta, payload = convert(route, json.dumps(score).encode())
        self.assertEqual(meta["report"]["notes"], 6)
        self.assertEqual(worker.arrangement.decode("svp@113", payload)[2][0][1][0][3], "mi")
        score["lyrics"]["alignments"][2]["noteIds"].append("lead1")
        self.failure(route, json.dumps(score).encode(), "unsupported", "PARTIAL_ALIGNMENT")
        score["lyrics"]["alignments"][2]["noteIds"].pop()
        score["lyrics"]["voices"].append(dict(id="extra", trackId="lead", role="backing", documentId="lite.lyrics"))
        meta, _ = convert(route, json.dumps(score).encode())
        self.assertIn("UNASSIGNED_VOICE", [x["code"] for x in meta["warnings"]])
        self.assertEqual([x["voiceId"] for x in meta["report"]["lanes"]], ["v.lead", None])
        score["lyrics"]["voices"][0]["documentId"] = "other"
        self.failure(route, json.dumps(score).encode(), "invalid", "LYRIC_DOCUMENT")

    def test_voice_performance_plan(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_vocal_visits as visit
        visit.check()
        source = visit.fixture()
        req = visit.route("ustx@0.6")
        _, expanded = convert(req, source)
        ordinary = dict(req, options=dict(profile="voices-v1", parts="lead", primaryTrackId="lead"))
        _, saved = convert(ordinary, source)
        self.assertEqual(len(worker.arrangement.decode("ustx@0.6", saved)[2][0][1]), 8)
        _, (reply, output) = replay(frame(dict(req, op="preview"), source) +
                                    frame(dict(ordinary, op="acceptLoss"), source))
        self.assertEqual((reply["status"], output), ("stale", b""))
        _, pkg = convert(dict(source=worker.CORE, target="ostfp@2.0.0",
                              options=dict(projectId="visits")), source)
        _, from_package = convert(dict(req, source="ostfp@2.0.0"), pkg)
        self.assertEqual(expanded, from_package)

    def test_voice_performance_boundaries(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_vocal_visits as visit
        req = visit.route("ustx@0.6")
        src = visit.fixture()
        for opts, code in [(dict(performancePlanId="other"), "PLAN_ID"),
                           (dict(compSelections={"solo": "B"}), "PLAN_OPTIONS")]:
            self.failure(dict(req, options=dict(req["options"], **opts)), src, "invalid", code)
        self.failure(dict(req, options=dict(profile="voices-v1", performancePlanId="encore")),
                     src, "invalid", "PLAN_OPTIONS")
        score = json.loads(src)
        second, first = score["performancePlans"][0]["visits"]
        first["parts"] = [dict(trackId="lead", realization="silent")]
        second.pop("sourceSectionIds")
        second["sourceRange"] = dict(start=0, duration=1440)
        info, out = convert(req, json.dumps(score).encode())
        notes = worker.arrangement.decode("ustx@0.6", out)[2][0][1]
        self.assertEqual([n[:3] for n in notes], [(3840, 480, 64), (4320, 240, 67)])
        self.assertIn("VISIT_GATE_TRUNCATED", [x["code"] for x in info["warnings"]])
        score["takeGroups"][0]["visitSelections"][0]["compId"] = None
        self.failure(req, json.dumps(score).encode(), "unsupported", "NO_NOTES")
        score = json.loads(src)
        plan = score["performancePlans"][0]
        plan["visits"] = [dict(id=str(i), ordinal=i, parts=[], sourceSectionIds=["lite.section.1"])
                          for i in range(257)]
        del score["takeGroups"][0]["visitSelections"]
        self.failure(req, json.dumps(score).encode(), "limit", "PLAN_SEGMENTS")
        score = json.loads(src)
        score["performancePlans"][0]["visits"][1]["parts"] = [dict(trackId="lead", realization="open")]
        self.failure(req, json.dumps(score).encode(), "unsupported", "SDK.UNSUPPORTED_FORMAT")
        score = json.loads(src)
        score["performancePlans"][0]["visits"][0]["ordinal"] = 0
        self.failure(req, json.dumps(score).encode(), "invalid", "SDK.INVALID_STRUCTURE")

    def test_legacy_score_daw_selection(self):
        xml = (ROOT.parent / "musicxml-playback/choir-input.musicxml").read_bytes()
        _, pkg = convert(dict(source="musicxml@4.0", target="ostfp@1.2.0"), xml)
        route = dict(source="ostfp@1.2.0", target=worker.DAW)
        self.failure(route, pkg, "unsupported", "SESSION")
        route["options"] = dict(profile="score-daw-v1")
        info, result = convert(route, pkg)
        _, raw = convert(dict(source=route["source"], target="ostf@5.2.0"), pkg)
        self.assertEqual(result, convert(dict(route, source="ostf@5.2.0"), raw)[1])
        self.assertEqual(info["report"]["scoreSha256"], sha256(raw).hexdigest())
        self.assertIn("SCORE_ONLY", {w["code"] for w in info["warnings"]})
        caps, = [r for r in worker.capabilities()["routes"] if r["source"] == route["source"]
                 and r["target"] == route["target"]]
        self.assertEqual(caps["scoreProfile"], "score-daw-v1")
        self.assertFalse(caps["defaultScoreOnly"])
        self.assertIn("compSelections", caps["options"])

    def test_score_comp_silence(self):
        import runpy
        data = runpy.run_path(str(ROOT / "check_vocal_comps.py"))["fixture"]()
        req = dict(source=worker.CORE, trackIds=["lead"], target="smf@1",
                   options=dict(compSelections={"solo": None}))
        self.failure(req, data, "unsupported", "NO_PERFORMANCE")
        req["options"]["allowEmptyPerformance"] = True
        meta, out = convert(req, data)
        self.assertEqual(meta["report"]["notes"], 0)
        self.assertIsNone(meta["report"]["compSelections"][0]["selectedCompId"])
        req.update(target=worker.DAW, options=dict(profile="score-daw-v1", compSelections={"solo": None}))
        meta, out = convert(req, data)
        with ZipFile(BytesIO(out)) as z:
            root = ET.fromstring(z.read("project.xml"))
        self.assertEqual([c.get("enable") for c in root.iter("Clip") if c.find("Notes") is not None], ["false"]*4)
        self.assertIn("INACTIVE_CLIPS_RETAINED", {w["code"] for w in meta["warnings"]})
        bad = json.loads(data)
        bad["tracks"][0]["clips"][-1]["enabled"] = True
        self.failure(req, json.dumps(bad).encode(), "invalid", "TAKE_SAVED_MATERIAL_FLAG")

    def test_score_comp_exports(self):
        import runpy
        comp = runpy.run_path(str(ROOT / "check_vocal_comps.py"))
        comp["check_exports"]()
        data = comp["tail_fixture"]()
        _, pkg = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="take")), data)
        for target in ("smf@0", "smf@1", worker.DAW, *worker.arrangement.TARGETS):
            opts = dict(compSelections={"solo": "B"}, includeEventEnds=True)
            if target == worker.DAW:
                opts["profile"] = "score-daw-v1"
            elif target in worker.arrangement.TARGETS:
                opts.update(profile="voices-v1", parts="lead")
            route = dict(source=worker.CORE, target=target, trackIds=["lead"], options=opts)
            meta, result = convert(route, data)
            self.assertEqual(convert(dict(route, source="ostfp@2.0.0"), pkg)[1], result)
            self.assertIn("COMP_OVERRIDE", {w["code"] for w in meta["warnings"]})
            if target == worker.DAW:
                self.assertEqual(meta["report"]["extendedClips"], 1)
                self.assertIn("INACTIVE_CLIPS_RETAINED", {w["code"] for w in meta["warnings"]})
            elif target in worker.arrangement.TARGETS:
                self.assertEqual(meta["report"]["notesBeyondClip"], 1)
            other = dict(route, options=dict(opts, compSelections={"solo": "A"}))
            _, (err, body) = replay(frame(dict(route, op="preview"), data) +
                                    frame(dict(other, op="acceptLoss"), data))
            self.assertEqual((err["status"], body), ("stale", b""))
            for choice in ({}, {"solo": "unknown"}, {"missing": "A"}):
                self.failure(dict(route, options=dict(opts, compSelections=choice)), data, "invalid", "COMP_SELECTION")
            self.failure(dict(route, trackIds=["upper"]), data, "invalid", "COMP_SELECTION")
            changed = json.loads(data)
            changed["takeGroups"][0]["comps"][1]["noteBoundary"] = "truncate"
            self.failure(route, json.dumps(changed).encode(), "unsupported", "CLIP_TAIL")
            changed = json.loads(data)
            changed["tracks"][0]["clips"][-1]["notes"][-1]["duration"] += 1
            self.failure(route, json.dumps(changed).encode(), "unsupported", "CLIP_TAIL")

    def test_voice_comps(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_vocal_comps as comp
        comp.check()
        src = comp.fixture()
        for fmt in worker.arrangement.TARGETS:
            saved, other = comp.route(fmt, False), comp.route(fmt, True)
            meta, chosen = convert(other, src)
            self.assertIn(dict(code="COMP_OVERRIDE", path="/takeGroups/0/activeCompId"), meta["warnings"])
            _, (reply, output) = replay(frame(dict(saved, op="preview"), src) +
                                        frame(dict(other, op="acceptLoss"), src))
            self.assertEqual((reply["status"], output), ("stale", b""))
            switched = json.loads(src)
            switched["takeGroups"][0]["activeCompId"] = "B"
            clips = switched["tracks"][0]["clips"]
            clips[0]["enabled"], clips[-1]["enabled"] = False, True
            _, current = convert(saved, json.dumps(switched).encode())
            self.assertEqual(worker.arrangement.decode(fmt, current), worker.arrangement.decode(fmt, chosen))
            self.failure(dict(other, options=dict(other["options"], compSelections={"solo": None})),
                         src, "unsupported", "NO_NOTES")

    def test_voice_comp_errors(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_vocal_comps as comp
        src = comp.fixture()
        request = comp.route("svp@113", True)
        for choices in ({}, [], {"solo": "x"}, {"unknown": "A"}, {"solo": 1}):
            self.failure(dict(request, options=dict(request["options"], compSelections=choices)),
                         src, "invalid", "COMP_SELECTION")
        self.failure(dict(request, trackIds=["lower"]), src, "invalid", "COMP_SELECTION")
        for change, code in [
                (lambda g, c: g.update(activeCompId="B"), "TAKE_SAVED_MATERIAL_FLAG"),
                (lambda g, c: g.update(activeCompId="missing"), "TAKE_UNRESOLVED_ACTIVE_COMP"),
                (lambda g, c: c[-3].update(enabled=True), "TAKE_SAVED_MATERIAL_FLAG"),
                (lambda g, c: g["comps"][0]["compRegions"][0].update(durationTicks=1), "TAKE_COMP_MAP_GAP")]:
            score = json.loads(src)
            change(score["takeGroups"][0], score["tracks"][0]["clips"])
            self.failure(request, json.dumps(score).encode(), "invalid", code)

    def test_voice_disabled_clip_lyrics(self):
        import runpy
        case = runpy.run_path(str(ROOT / "check_active_lyrics.py"))
        opts = case["clip_options"]()
        for paired in (True, False):
            data = case["clipped"](paired)
            _, pkg = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="clip")), data)
            for fmt in worker.arrangement.TARGETS:
                req = dict(source=worker.CORE, target=fmt, options=opts)
                h, out = convert(req, data)
                self.assertEqual(h["report"]["disabledClipLyricLinks"], 1)
                self.assertEqual(h["report"]["filteredLyricLinks"], 1)
                self.assertIn(dict(code="LYRIC_LINK_ORDER", path="/lyrics/alignments/0"), h["warnings"])
                events = worker.arrangement.decode(fmt, out)[2][0][1]
                self.assertEqual(len(events), 7)
                self.assertEqual([e[3] for e in events[:2]], ["お" if paired else "-", "あ"])
                _, wrapped = convert(dict(req, source="ostfp@2.0.0"), pkg)
                self.assertEqual(out, wrapped)
                strict = dict(req, options=dict(opts, disabledClipLyrics=False))
                self.failure(strict, data, "unsupported", "PARTIAL_ALIGNMENT")
                _, (reply, output) = replay(frame(dict(req, op="preview"), data) +
                                            frame(dict(strict, op="acceptLoss"), data))
                self.assertEqual((reply["status"], output), ("stale", b""))
        # A hidden clip on another track cannot determine this voice's syllable positions.
        mixed = json.loads(data)
        other = mixed["tracks"][0]["clips"].pop()
        mixed["tracks"].append(dict(id="other", trackType="melodic", name="Other", clips=[other]))
        self.failure(req, json.dumps(mixed).encode(), "unsupported", "PARTIAL_ALIGNMENT")
        for bad in (dict(opts, activeLyrics=False), dict(opts, disabledClipLyrics=1)):
            self.failure(dict(req, options=bad), data, "invalid", "VALUE")
        score = json.loads(data)
        score["tracks"][0]["clips"][-1]["notes"][0]["pitchRole"] = "fixedTrigger"
        self.failure(req, json.dumps(score).encode(), "unsupported", "PARTIAL_ALIGNMENT")

    def test_shared_trigger_parts(self):
        import runpy
        active = runpy.run_path(str(ROOT / "check_active_lyrics.py"))
        score = json.loads(active["trigger"]())
        score["lyrics"]["voices"].append(dict(id="double", name="Double", role="backing",
                                              documentId="lite.lyrics", trackId="lead"))
        clip = score["tracks"][0]["clips"][0]
        clip["vocalPerformances"] = [dict(id="backing", voiceId="double", noteIds=["lead2"])]
        data = json.dumps(score).encode()
        _, package = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="shared")), data)
        for target in worker.arrangement.TARGETS:
            for part, expected in (("lead", "あ"), ("chorus", "mi")):
                opts = dict(profile="voices-v1", parts=part, activeLyrics=True, fixedTriggerLyrics=True)
                route = dict(source=worker.CORE, target=target, trackIds=["lead"], options=opts)
                meta, out = convert(route, data)
                self.assertEqual(convert(dict(route, source="ostfp@2.0.0"), package)[1], out)
                lines = worker.arrangement.decode(target, out)[2]
                words = {event[0]: event[3] for _, events in lines for event in events}
                self.assertEqual(words[min(words)], expected)
                ppq = worker.arrangement.BLICK if target == "svp@113" else 480
                self.assertNotIn(clip["notes"][1]["start"] * ppq // score["ppq"], words)
                self.assertEqual(meta["report"]["notes"], 6 if part == "lead" else 1)

    def test_voice_trigger_lyrics(self):
        import runpy
        active = runpy.run_path(str(ROOT / "check_active_lyrics.py"))
        active["check_triggers"]()
        data = active["trigger"]()
        _, package = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="triggers")), data)
        opts = dict(profile="voices-v1", parts="lead", activeLyrics=True, fixedTriggerLyrics=True)
        for target in worker.arrangement.TARGETS:
            route = dict(source=worker.CORE, target=target, options=opts)
            meta, out = convert(route, data)
            self.assertEqual(meta["report"]["filteredLyricLinks"], 1)
            self.assertEqual(convert(dict(route, source="ostfp@2.0.0"), package)[1], out)
            strict = dict(route, options=dict(opts, fixedTriggerLyrics=False))
            self.failure(strict, data, "unsupported", "PARTIAL_ALIGNMENT")
            _, (err, body) = replay(frame(dict(route, op="preview"), data) +
                                    frame(dict(strict, op="acceptLoss"), data))
            self.assertEqual((err["status"], body), ("stale", b""))
        for invalid in (dict(activeLyrics=False), dict(fixedTriggerLyrics=1)):
            self.failure(dict(route, options=dict(opts, **invalid)), data, "invalid", "VALUE")
        scoped = json.loads(data)
        scoped["lyrics"]["alignments"][0]["voiceId"] = "v.lead"
        self.failure(route, json.dumps(scoped).encode(), "unsupported", "PARTIAL_ALIGNMENT")
        # A muted clip still needs the independent declared-order policy.
        score = json.loads(active["clipped"]())
        del score["lyrics"]["alignments"][0]["voiceId"]
        score["tracks"][0]["clips"][-1]["notes"][0]["pitchRole"] = "fixedTrigger"
        hidden = json.dumps(score).encode()
        self.failure(route, hidden, "unsupported", "PARTIAL_ALIGNMENT")
        meta, out = convert(dict(route, options=dict(opts, disabledClipLyrics=True)), hidden)
        self.assertEqual(meta["report"]["disabledClipLyricLinks"], 1)
        self.assertEqual(meta["report"]["fixedTriggerLyricLinks"], 1)
        self.assertEqual([e[3] for e in worker.arrangement.decode(target, out)[2][0][1][:2]], ["お", "あ"])

    def test_voice_active_lyrics(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_active_lyrics as active
        active.check()
        data = active.fixture()
        strict = dict(source=worker.CORE, target="svp@113", options=dict(profile="voices-v1", parts="lead"))
        self.failure(strict, data, "unsupported", "PARTIAL_ALIGNMENT")
        route = dict(strict, options=dict(strict["options"], activeLyrics=True))
        info, _ = convert(route, data)
        self.assertEqual(info["report"]["filteredLyricLinks"], 1)
        for opts in (dict(profile="voices-v1", activeLyrics=True), dict(strict["options"], activeLyrics=1)):
            self.failure(dict(route, options=opts), data, "invalid", "VALUE")
        _, (reply, output) = replay(frame(dict(route, op="preview"), data) +
                                    frame(dict(strict, op="acceptLoss"), data))
        self.assertEqual((reply["status"], output), ("stale", b""))
        bad = json.loads(data)
        note = bad["tracks"][0]["clips"][0]["notes"][1]
        note.update(enabled=True, pitchRole="fixedTrigger")
        self.failure(route, json.dumps(bad).encode(), "unsupported", "PARTIAL_ALIGNMENT")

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

    def test_mixer_levels_and_pan(self):
        model = (ROOT / "mixer.json").read_bytes()
        route = dict(source="arrangement@1", target=worker.DAW)
        back = dict(source=worker.DAW, target="arrangement@1")
        meta, payload = convert(route, model)
        expected = dict(channels=2, masters=1, decibelVolumes=2, linearPanPoints=2,
                        heldPanPoints=0, mixedPanCurves=0)
        self.assertEqual(meta["report"]["mixer"], expected)
        meta, restored = convert(back, payload)
        self.assertEqual(meta["report"]["mixer"], expected)
        self.assertEqual(json.loads(restored), json.loads(model))
        mixed = model.replace(b'"interpolation":"linear"', b'"interpolation":"hold"', 1)
        meta, payload = convert(route, mixed)
        self.assertIn("MIXED_PAN_INTERPOLATION", [w["code"] for w in meta["warnings"]])
        self.assertEqual(meta["report"]["mixer"]["mixedPanCurves"], 1)
        self.assertEqual(json.loads(convert(back, payload)[1]), json.loads(mixed))

    def test_mixer_rejections(self):
        model = (ROOT / "mixer.json").read_bytes()
        route = dict(source="arrangement@1", target=worker.DAW)
        for change in (model.replace(b'"decibel"', b'"linear"', 1),
                       model.replace(b'"-6"', b'"--6"'), model.replace(b'"0.25"', b'"-0.25"'),
                       model.replace(b'"0.8"', b'"1.2"')):
            self.failure(route, change, "invalid", "VALUE")
        self.failure(route, model.replace(b'"interpolation":"linear"', b'"interpolation":"cubic"'),
                     "unsupported", "INTERPOLATION")
        volume = model.replace(b'"id":"pan",', b'').replace(b'"unit":"decibel"', b'"id":"pan","unit":"decibel"', 1)
        self.failure(route, volume, "unsupported", "INTERPOLATION")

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

    def wave_model(self):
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
        return model, clip, route, buf

    def test_render_clip_source_trim_and_sharing(self):
        import base64
        import copy
        import wave
        model, clip, route, buf = self.wave_model()
        original = bytearray(buf.getvalue())
        original[44:] = struct.pack("<240h", *range(240))
        raw = bytes(original)
        model["assets"]["audio/test.wav"] = base64.b64encode(raw).decode()
        clip[1].update(playStart=".001", enable="false")
        model["project"][2][-1][2][0][2][0][2][0][2].append(copy.deepcopy(clip))
        edit = dict(clip=0, sourceSha256=sha256(raw).hexdigest(), sourceFrames=2)
        route["options"] = dict(renderClips=[edit])
        meta, out = convert(route, json.dumps(model).encode())
        result, = meta["report"]["renderedClips"]
        self.assertEqual(result["paddedFrames"], 238)
        with ZipFile(BytesIO(out)) as z:
            self.assertEqual(z.read("audio/test.wav"), raw)
            first, second = ET.fromstring(z.read("project.xml")).findall(".//Clip")
            self.assertEqual(first.get("enable"), "false")
            self.assertEqual(second.get("playStart"), ".001")
            rendered = z.read(first.find("Audio/File").get("path"))
            self.assertEqual(sha256(rendered).hexdigest(), result["sha256"])
            with wave.open(BytesIO(rendered)) as w:
                self.assertEqual(w.readframes(240), bytes([0, 24, 0, 0, 25, 0]) + bytes(714))
        model["assets"]["audio/test.wav"] = raw
        bundle = worker.archive_model.write_bundle(model, worker.require)
        _, big = worker.prepare(dict(route, source="arrangement-zip@1"), bundle, large=True)
        self.assertEqual(big, out)

    def test_render_stereo_clipping_and_fades(self):
        import base64
        import wave
        model, clip, route, _ = self.wave_model()
        buf = BytesIO()
        with wave.open(buf, "wb") as wav:
            wav.setparams((2, 3, 24000, 0, "NONE", ""))
            wav.writeframes(bytes.fromhex("ffff7f000080") * 240)
        model["assets"]["audio/test.wav"] = base64.b64encode(buf.getvalue()).decode()
        clip[2][0][1]["channels"] = "2"
        clip[1].update(loopStart="0", loopEnd=".01", duration=".04", fadeInTime=".02", fadeOutTime=".02")
        route["options"] = dict(renderClips=[dict(clip=0, gainDb=12, sourceSha256=sha256(buf.getvalue()).hexdigest())])
        meta, out = convert(route, json.dumps(model).encode())
        self.assertIn("PCM_CLIPPED", [w["code"] for w in meta["warnings"]])
        self.assertGreater(meta["report"]["renderedClips"][0]["clippedSamples"], 0)
        with ZipFile(BytesIO(out)) as z:
            node = ET.fromstring(z.read("project.xml")).find(".//Clip")
            self.assertNotIn("loopStart", node.attrib)
            self.assertNotIn("fadeInTime", node.attrib)
            with wave.open(BytesIO(z.read(node.find("Audio/File").get("path")))) as w:
                self.assertEqual(w.readframes(1), bytes(6))
                w.setpos(240)
                self.assertEqual(w.readframes(1), bytes.fromhex("ffff7f000080"))

    def test_render_absolute_frame_rounding(self):
        model, clip, route, buf = self.wave_model()
        # 0.6 to 240.2 frames becomes [1, 240), not a 240-frame window.
        clip[1].update(time=".00005", duration=".0199666666666667")
        route["options"] = dict(renderClips=[dict(clip=0, sourceSha256=sha256(buf.getvalue()).hexdigest())])
        meta, archive = convert(route, json.dumps(model).encode())
        self.assertEqual(meta["report"]["renderedClips"][0]["frames"], 239)
        back = dict(source=worker.DAW, target="arrangement@1", options=dict(normalizeAudio=True))
        meta, _ = convert(back, archive)
        self.assertEqual(meta["report"]["audioWindows"][0]["frameCount"], 239)

    def test_rate_warp_trim_phase_loop_and_delay(self):
        import base64
        import wave
        model, clip, route, buf = self.wave_model()
        raw = buf.getvalue()[:44] + struct.pack("<240h", *range(240))
        model["assets"]["audio/test.wav"] = base64.b64encode(raw).decode()
        clip[1].update(playStart=".001", duration=".03")
        warp = dict(cycleBeats=.02, phase=.25, leadingBeats=.005, markers=[[.5, .25]], loop=True)
        edit = dict(clip=0, sourceSha256=sha256(raw).hexdigest(), sourceFrames=120, warp=warp)
        route["options"] = dict(renderClips=[edit])
        meta, data = convert(route, json.dumps(model).encode())
        report = meta["report"]["renderedClips"][0]
        self.assertEqual((report["leadingFrames"], report["paddedFrames"]), (60, 0))
        with ZipFile(BytesIO(data)) as z:
            with wave.open(BytesIO(z.read("audio/"+report["sha256"]+".wav"))) as w:
                samples = w.readframes(360)
        def value(i):
            return int.from_bytes(samples[3*i:3*i+3], "little", signed=True)
        self.assertEqual([value(i) for i in (59, 60, 61, 120, 240)], [0, 39*256, 39*256+64, 54*256, 24*256])
        warp.update(loop=False, limitBeats=.005)
        meta, _ = convert(route, json.dumps(model).encode())
        self.assertEqual(meta["report"]["renderedClips"][0]["paddedFrames"], 240)

    def test_warp_diagnostics(self):
        model, clip, route, buf = self.wave_model()
        edit = dict(clip=0, sourceSha256=sha256(buf.getvalue()).hexdigest())
        source = json.dumps(model).encode()
        pitch = dict(start=0, end=.6, semitones=7)
        checks = [
            (dict(warp=dict(cycleBeats=1, markers=[[.3,.6],[.8,.5]])), "invalid", "MARKER_ORDER"),
            (dict(warp=dict(phase=1.01)), "invalid", "TIMING"),
            (dict(warp=dict(loop=True, limitBeats=1)), "unsupported", "LOOP_LIMIT"),
            (dict(warp=dict(preservePitch=True)), "invalid", "CYCLE_REQUIRED"),
            (dict(pitchRanges=[pitch, dict(pitch, start=.5, end=1)]), "invalid", "PITCH_RANGE"),
            (dict(pitchRanges=[dict(pitch, semitones=25)]), "invalid", "PITCH_RANGE"),
            (dict(pitchRanges=[dict(pitch, end=.0001)]), "unsupported", "PITCH_GRID"),
            (dict(pitchRanges=[pitch]), "unsupported", "STRETCH_REQUIRED"),
            (dict(warp=dict(cycleBeats=1, preservePitch=True)), "unsupported", "STRETCH_REQUIRED")]
        with patch("ostf_sdk._clip_warp.backend", return_value=None):
            for changes, status, code in checks:
                route["options"] = dict(renderClips=[dict(edit, **changes)])
                self.failure(route, source, status, code)
            for item in worker.capabilities(True)["routes"]:
                if item.get("rateWarp"):
                    self.assertFalse(item["preservePitch"] or item["pitchRanges"])
            clip[1].update(loopStart="0", loopEnd=".01")
            self.failure(route, json.dumps(model).encode(), "unsupported", "DOUBLE_LOOP")

    def test_optional_pitch_and_warp(self):
        from ostf_sdk._clip_warp import backend
        if backend() is None:
            self.skipTest("optional native clip backend")
        model, clip, route, buf = self.wave_model()
        clip[1].update(duration=".045")
        edit = dict(clip=0, sourceSha256=sha256(buf.getvalue()).hexdigest(),
                    pitchRanges=[dict(start=.125, end=.875, semitones=-3)],
                    warp=dict(cycleBeats=.02, loop=True, preservePitch=True, phase=.5))
        route["options"] = dict(renderClips=[edit])
        meta, data = convert(route, json.dumps(model).encode())
        result = meta["report"]["renderedClips"][0]
        self.assertEqual((result["frames"], result["pitchRanges"], result["paddedFrames"]), (540, 1, 0))
        self.assertTrue(result["nativeStretch"] and result["pitchPreserved"])
        self.assertEqual(convert(route, json.dumps(model).encode())[1], data)

    def test_render_clip_boundaries(self):
        model, clip, route, buf = self.wave_model()
        edit = dict(clip=0, sourceSha256=sha256(buf.getvalue()).hexdigest())
        for changes, status, code in [
                (dict(clip=True), "invalid", "CLIP"), (dict(sourceSha256="0"*64), "stale", "ASSET_CHANGED"),
                (dict(sourceFrames=241), "invalid", "AUDIO_RANGE"), (dict(gainDb=25), "invalid", "GAIN"),
                (dict(pitch=1), "unsupported", "EDIT")]:
            route["options"] = dict(renderClips=[dict(edit, **changes)])
            self.failure(route, json.dumps(model).encode(), status, code)
        route["options"] = dict(renderClips=[edit, edit])
        self.failure(route, json.dumps(model).encode(), "invalid", "CLIP")
        route["options"] = dict(renderClips=[edit])
        clip[1]["duration"] = "500"
        self.failure(route, json.dumps(model).encode(), "limit", "RENDER_BYTES")
        clip[1].update(duration=".02", playStart=".00001")
        self.failure(route, json.dumps(model).encode(), "unsupported", "SOURCE_GRID")
        clip[1].update(playStart="0")
        data = json.dumps(model).encode()
        preview = frame(dict(route, op="preview"), data)
        edit["gainDb"] = -3
        for msg, expected in [(frame(dict(route, op="acceptLoss"), data), "stale"),
                              (frame(dict(op="cancel")), "cancelled")]:
            (_, candidate), (response, body) = replay(preview + msg)
            self.assertTrue(candidate)
            self.assertEqual((response["status"], body), (expected, b""))

    def test_audio_loop_windows(self):
        model, clip, route, _ = self.wave_model()
        clip[1].update(time="3.99", duration="0.0235", playStart=".002", loopStart=".001", loopEnd=".006")
        back = dict(source=worker.DAW, target="arrangement@1", options=dict(normalizeAudio=True))
        _, archive = convert(route, json.dumps(model).encode())
        self.failure(back, archive, "unsupported", "AUDIO_LOOP")
        self.failure(dict(back, options=dict(resolveAudioLoops=True)), archive, "unsupported", "OPTION")
        back["options"]["resolveAudioLoops"] = True
        meta, restored = convert(back, archive)
        windows = meta["report"]["audioWindows"]
        self.assertEqual([(w["startBeat"], w["startFrame"], w["frameCount"]) for w in windows],
                         [(3.99, 48, 96), (3.998, 24, 120), (4.006, 24, 120)])
        self.assertEqual(json.loads(restored), model)
        clip[1].update(time="0", duration=".01", playStart=".012")
        _, archive = convert(route, json.dumps(model).encode())
        self.assertEqual([w["frameCount"] for w in convert(back, archive)[0]["report"]["audioWindows"]], [96, 24])
        for kwargs, status, code in [
                (dict(loopEnd=".02"), "invalid", "AUDIO_RANGE"),
                (dict(loopEnd=".00601"), "unsupported", "LOOP_GRID"),
                (dict(loopEnd=".006", duration="3"), "limit", "AUDIO_WINDOWS")]:
            clip[1].update(kwargs)
            _, archive = convert(route, json.dumps(model).encode())
            self.failure(back, archive, status, code)

    def test_embedded_wave(self):
        model, clip, route, buf = self.wave_model()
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

    def test_play_stop_and_shared_audio(self):
        model, clip, route, buf = self.wave_model()
        clip[2][0][1]["id"] = "shared"
        clip[1] = dict(time="3.99", playStart=".001", playStop=".01", contentTimeUnit="seconds")
        clips = model["project"][2][-1][2][0][2][0][2][0]
        clips[2].append(["Clip", dict(time="5", duration=".006", reference="shared",
                                      contentTimeUnit="seconds", playStop=".009"), []])
        _, archive = convert(route, json.dumps(model).encode())
        back = dict(source=worker.DAW, target="arrangement@1")
        self.assertEqual(json.loads(convert(back, archive)[1]), model)
        back["options"] = dict(normalizeAudio=True)
        self.failure(back, archive, "unsupported", "RESOLVE_CLIP_TIMING")
        back["options"]["resolveClipTiming"] = True
        meta, candidate = convert(back, archive)
        report = meta["report"]
        self.assertEqual(report["clipTiming"]["audioReferences"], 1)
        self.assertEqual(report["clipTiming"]["playStops"], 2)
        self.assertEqual([(w["startFrame"], w["frameCount"]) for w in report["audioWindows"]],
                         [(24, 216), (0, 96)])
        with ZipFile(BytesIO(convert(route, candidate)[1])) as z:
            self.assertEqual(z.read("audio/test.wav"), buf.getvalue())
            a, b = ET.fromstring(z.read("project.xml")).findall(".//Clip")
            self.assertEqual(float(a.get("duration")), .016)
            self.assertIsNone(b.get("reference"))
            self.assertIsNone(b.find("Audio").get("id"))
        clip[1]["playStop"] = ".001"
        self.failure(route, json.dumps(model).encode(), "invalid", "PLAY_STOP")

    def test_second_based_audio_stop_at_tempo_change(self):
        model, clip, route, _ = self.wave_model()
        clips = model["project"][2][-1][2][0][2][0][2][0]
        clips[1]["timeUnit"] = "seconds"
        clip[1] = dict(time="1.995", playStop=".01", contentTimeUnit="seconds")
        _, archive = convert(route, json.dumps(model).encode())
        back = dict(source=worker.DAW, target="arrangement@1", options=dict(resolveClipTiming=True, normalizeAudio=True))
        meta, resolved = convert(back, archive)
        window, = meta["report"]["audioWindows"]
        self.assertEqual((window["startBeat"], window["frameCount"]), (3.99, 240))
        with ZipFile(BytesIO(convert(route, resolved)[1])) as z:
            node = ET.fromstring(z.read("project.xml")).find(".//Clip")
            self.assertEqual(float(node.get("duration")), .0175)

    def test_warped_asset(self):
        model, clip, route, buf = self.wave_model()
        clip[1] = dict(time="0", playStart=".005", playStop=".025", contentTimeUnit="beats")
        audio = clip[2][0]
        points = [["Warp", dict(time=t, contentTime=s), []]
                  for t, s in [("0", "0"), (".015", ".0025"), (".03", ".01")]]
        clip[2] = [["Warps", dict(contentTimeUnit="seconds", id="map"), [audio] + points]]
        group = model["project"][2][-1][2][0][2][0][2][0]
        group[2].append(["Clip", dict(time="2", duration=".03", reference="map"), []])
        _, archive = convert(route, json.dumps(model).encode())
        back = dict(source=worker.DAW, target="arrangement@1")
        self.assertEqual(json.loads(convert(back, archive)[1]), model)
        back["options"] = dict(resolveClipTiming=True, normalizeAudio=True, resolveNotes=True)
        meta, candidate = convert(back, archive)
        self.assertEqual(meta["report"]["clipTiming"]["warpClips"], 2)
        windows = meta["report"]["audioWindows"]
        self.assertEqual([(w["startFrame"], w["frameCount"]) for w in windows], [(20, 160), (0, 240)])
        self.assertEqual(windows[0]["warp"]["markers"], [[.5, .25]])
        edit = dict(clip=0, sourceSha256=sha256(buf.getvalue()).hexdigest())
        render = dict(route, options=dict(renderClips=[edit]))
        meta, printed = convert(render, candidate)
        self.assertEqual(meta["report"]["renderedClips"][0]["frames"], 240)
        with ZipFile(BytesIO(printed)) as z:
            self.assertEqual(z.read("audio/test.wav"), buf.getvalue())
            a, b = ET.fromstring(z.read("project.xml")).findall(".//Clip")
            self.assertIsNotNone(a.find("Audio"))
            self.assertIsNotNone(b.find("Warps"))
        edit["warp"] = dict(phase=.5)
        self.failure(render, candidate, "unsupported", "WARP_CONFLICT")
        for value, code in [("0", "WARP_ORDER"), (".02", "WARP_COVERAGE")]:
            points[-1][1]["time"] = value
            self.failure(route, json.dumps(model).encode(), "invalid", code)
        points[-1][1]["time"] = ".03"
        points[-1][1]["contentTime"] = ".011"
        self.failure(route, json.dumps(model).encode(), "invalid", "WARP_RANGE")

    def test_seconds_and_note_stop(self):
        model = json.loads((ROOT / "arrangement.json").read_bytes())
        clips = model["project"][2][-1][2][0][2][0][2][0]
        clips[1]["timeUnit"] = "seconds"
        clip = clips[2][0]
        clip[1] = dict(time="1.5", playStart="0", playStop="2.5", contentTimeUnit="beats")
        clip[2][0][2][0][1].update(time="2", duration="1")
        route = dict(source="arrangement@1", target=worker.DAW)
        _, archive = convert(route, json.dumps(model).encode())
        back = dict(source=worker.DAW, target="arrangement@1", options=dict(resolveClipTiming=True, resolveNotes=True))
        meta, resolved = convert(back, archive)
        self.assertEqual(meta["report"]["clipTiming"]["secondsGroups"], 1)
        with ZipFile(BytesIO(convert(route, resolved)[1])) as z:
            clip = ET.fromstring(z.read("project.xml")).find(".//Clip")
            self.assertEqual((float(clip.get("time")), float(clip.get("duration"))), (3, 2.5))
            self.assertEqual(float(clip.find("Notes/Note").get("duration")), .5)

    def test_loop_partial_gates(self):
        model = json.loads((ROOT / "arrangement.json").read_bytes())
        clip = model["project"][2][-1][2][0][2][0][2][0][2][0]
        clip[1].update(time="4", duration="4", loopStart="1", loopEnd="3")
        note = clip[2][0][2][0]
        note[1].update(time=".5", duration="1.5")
        out = dict(source="arrangement@1", target=worker.DAW)
        back = dict(source=worker.DAW, target="arrangement@1", options=dict(resolveNotes=True))
        for offset, gates in [("0", [(.5, 1.5), (3, 1)]), ("1.5", [(0,.5), (1.5,1), (3.5,.5)]),
                              ("3.5", [(0,.5), (1.5,1), (3.5,.5)])]:
            clip[1]["playStart"] = offset
            _, archive = convert(out, json.dumps(model).encode())
            _, result = convert(back, archive)
            with ZipFile(BytesIO(convert(out, result)[1])) as z:
                xml = ET.fromstring(z.read("project.xml"))
                self.assertEqual([(float(n.get("time")), float(n.get("duration")))
                                  for n in xml.iter("Note")], gates)
        clip[1].update(duration="1000000")
        self.failure(back, convert(out, json.dumps(model).encode())[1], "limit", "EXPANSION")

    def test_trailing_empty_clip(self):
        model = json.loads((ROOT / "arrangement.json").read_bytes())
        group = model["project"][2][-1][2][0][2][0][2][0]
        tail = ["Clip", dict(time="6", duration=".5"), []]
        group[2].append(tail)
        route = dict(source="arrangement@1", target=worker.DAW)
        _, original = convert(route, json.dumps(model).encode())
        back = dict(source=worker.DAW, target="arrangement@1")
        self.assertEqual(json.loads(convert(back, original)[1]), model)
        _, flat = convert(dict(back, options=dict(resolveNotes=True)), original)
        self.assertEqual(json.loads(flat)["project"][2][-1][2][0][2][0][2][0][2][-1], tail)
        tail[1]["playStart"] = "1"
        self.failure(route, json.dumps(model).encode(), "invalid", "VALUE")

    def test_nested_audio_boundaries(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_clip_tree as fixture
        opts = dict(resolveClipTiming=True, normalizeAudio=True)
        back = dict(fixture.IMPORT, options=opts)
        for data in (fixture.faded_audio(), fixture.shared_seconds()):
            _, original = convert(fixture.EXPORT, data)
            _, editable = convert(fixture.IMPORT, original)
            self.assertEqual(json.loads(editable), json.loads(data))
            meta, flat = convert(back, original)
            self.assertIn("FLATTENED_CLIPS", [w["code"] for w in meta["warnings"]])
            self.assertTrue(meta["report"]["clipTiming"]["nestedClips"])
            _, resolved = convert(fixture.EXPORT, flat)
            self.assertEqual(json.loads(convert(back, resolved)[1]), json.loads(flat))
        model = json.loads(fixture.nested())
        parent = model["project"][2][-1][2][0][2][0][2][0][2][0]
        parent[2][0][1]["timeUnit"] = "seconds"
        self.failure(fixture.EXPORT, json.dumps(model).encode(), "unsupported", "NESTED_CLOCK")

    def test_warp_loop_edge_fades(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_clip_tree as fixture
        data, edits = fixture.loop()
        model = json.loads(data)
        clip = model["project"][2][-1][2][0][2][0][2][0][2][0]
        clip[1].update(fadeInTime="3", fadeOutTime=".125", fadeTimeUnit="seconds")
        _, original = convert(fixture.EXPORT, json.dumps(model).encode())
        back = dict(fixture.IMPORT, options=dict(resolveClipTiming=True))
        meta, flat = convert(back, original)
        self.assertEqual(meta["report"]["clipTiming"]["secondsFades"], 1)
        first, last = json.loads(flat)["project"][2][-1][2][0][2][0][2][0][2]
        self.assertEqual(float(first[1]["fadeInTime"]), 2)
        self.assertNotIn("fadeOutTime", first[1])
        self.assertEqual(float(last[1]["fadeOutTime"]), .25)
        self.assertNotIn("fadeInTime", last[1])
        _, printed = worker.prepare(dict(fixture.EXPORT, options=dict(renderClips=edits)), flat)
        self.assertEqual(fixture.decoded(printed)[0][2][:6], bytes(6))

    def test_direct_and_overridden_notes(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_clip_tree as fixture
        model = json.loads(fixture.direct())
        lane = model["project"][2][-1][2][0][2][0]
        lane[2][0][1]["track"] = "b"
        _, original = convert(fixture.EXPORT, json.dumps(model).encode())
        _, editable = convert(fixture.IMPORT, original)
        self.assertEqual(json.loads(editable), model)
        self.failure(dict(fixture.IMPORT, options=dict(resolveNotes=True)), original,
                     "unsupported", "RESOLVE_CLIP_TIMING")
        back = dict(fixture.IMPORT, options=dict(resolveClipTiming=True, resolveNotes=True))
        meta, flat = convert(back, original)
        self.assertEqual(meta["report"]["clipTiming"]["directNotes"], 2)
        self.assertEqual(meta["report"]["clipTiming"]["trackOverrides"], 2)
        _, saved = convert(fixture.EXPORT, flat)
        by_track = fixture.by_track(saved)
        self.assertEqual(by_track["Test"], [(72, 9, .5)])
        self.assertEqual(sorted(n[0] for n in by_track["Response"]), [60]*3 + [67]*3)
        del lane[1]["track"]
        _, unassigned = convert(fixture.EXPORT, json.dumps(model).encode())
        self.failure(back, unassigned, "unsupported", "MISSING_TRACK")

    def test_lane_routing_and_existing_destination(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_clip_tree as fixture
        model = json.loads(fixture.lanes())
        lanes = model["project"][2][-1][2][0][2]
        lanes.append(["Lanes", {"track": "b"}, [["Clips", {}, [
            ["Clip", dict(time="9", duration="1"), [["Notes", {}, [
                ["Note", dict(time="0", duration="1", key="71", channel="0"), []]]]]]]]]])
        route = dict(fixture.IMPORT, options=dict(resolveClipTiming=True, resolveNotes=True))
        _, original = convert(fixture.EXPORT, json.dumps(model).encode())
        meta, flat = convert(route, original)
        self.assertEqual(meta["report"]["clipTiming"]["nestedLanes"], 2)
        self.assertEqual(meta["report"]["clipTiming"]["expandedClips"], 7)
        self.assertEqual(len(json.loads(flat)["project"][2][-1][2][0][2]), 2)
        _, saved = convert(fixture.EXPORT, flat)
        self.assertCountEqual(fixture.by_track(saved)["Response"],
                              [(71, 9, 1), (67, 2, 1), (67, 3.5, 1.5), (67, 6.5, 1.5)])
        pair = lanes[0][2][0][2][0][2][0]
        pair[2][1][1]["track"] = "missing"
        self.failure(fixture.EXPORT, json.dumps(model).encode(), "invalid", "VALUE")
        pair[2][1][1]["track"] = "b"
        pair[2][0][2][0] = ["Clip", dict(time="0", duration="1", reference="pair"), []]
        self.failure(fixture.EXPORT, json.dumps(model).encode(), "invalid", "CLIP_CYCLE")

    def test_volume_print_and_coverage(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_lane_volume as volume
        for unit in ("linear", "decibel"):
            for mode in ("linear", "hold"):
                self.assertLessEqual(volume.check(unit, mode), 1)
        source, edit = volume.fixture("decibel", "linear")
        _, archive = convert(volume.EXPORT, source)
        meta, flat = convert(dict(volume.IMPORT, options=volume.OPTIONS), archive)
        self.assertIn("MATERIALIZED_VOLUME", [w["code"] for w in meta["warnings"]])
        req = dict(volume.EXPORT, options=dict(renderClips=[edit], renderVolumeAutomation=True))
        meta, printed = convert(req, flat)
        self.assertEqual(meta["report"]["renderedClips"][0]["printedVolume"]["unit"], "decibel")
        self.assertLessEqual(volume.verify(printed, "decibel", "linear"), 1)
        self.failure(dict(volume.EXPORT, options=dict(renderVolumeAutomation=True)),
                     flat, "unsupported", "OPTION")
        self.failure(req, source, "unsupported", "RESOLVE_CLIP_TIMING")
        model = json.loads(flat)
        group = model["project"][2][-1][2][0][2][0][2][0]
        group[2].append(group[2][0])
        self.failure(req, json.dumps(model).encode(), "unsupported", "VOLUME_COVERAGE")
        req["options"]["renderClips"].append(dict(edit, clip=1))
        meta, _ = convert(req, json.dumps(model).encode())
        self.assertEqual(len(meta["report"]["renderedClips"]), 2)
        req["options"]["renderClips"][1]["sourceSha256"] = "0"*64
        self.failure(req, json.dumps(model).encode(), "stale", "ASSET_CHANGED")

    def test_matching_volume_overlay_and_safety(self):
        import sys
        from copy import deepcopy
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_lane_volume as volume
        raw, edit = volume.fixture("decibel", "linear")
        model = json.loads(raw)
        groups = model["project"][2][-1][2][0][2][0][2][0][2][0][2][0][2]
        extra = deepcopy(groups[-1])
        # The extra point lies exactly on the same dB ramp.
        extra[2].insert(2, ["RealPoint", dict(time=".125", value="-6", interpolation="linear"), []])
        groups.append(extra)
        request = dict(volume.IMPORT, options=volume.OPTIONS)

        def source():
            return convert(volume.EXPORT, json.dumps(model).encode())[1]

        meta, flat = convert(request, source())
        self.assertEqual(meta["report"]["clipTiming"]["mergedTargets"], 1)
        out = dict(volume.EXPORT, options=dict(renderClips=[edit], renderVolumeAutomation=True))
        self.assertLessEqual(volume.verify(convert(out, flat)[1], "decibel", "linear"), 1)
        extra[2][2][1]["value"] = "-6.000001"
        self.failure(request, source(), "unsupported", "AUTOMATION_CONFLICT")
        groups.pop()
        tracks = model["project"][2][2][2]
        tracks[0][2][0][1]["id"] = "bus"
        tracks.append(["Track", dict(id="other", contentType="audio"),
                       [["Channel", dict(role="regular", destination="bus"), []]]])
        _, flat = convert(request, source())
        self.failure(out, flat, "unsupported", "VOLUME_TRACK")

    def test_volume_units(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_lane_volume as volume
        raw, edit = volume.fixture()
        model = json.loads(raw)
        points = model["project"][2][-1][2][0][2][0][2][0][2][0][2][0][2][-1]
        points[1]["unit"] = "decibel"
        self.failure(volume.EXPORT, json.dumps(model).encode(), "unsupported", "UNIT")
        points[1]["unit"] = "linear"
        points[2][2][1]["value"] = "-2"
        self.failure(volume.EXPORT, json.dumps(model).encode(), "invalid", "VALUE")
        points[2][2][1]["value"] = "17"
        _, archive = convert(volume.EXPORT, json.dumps(model).encode())
        _, flat = convert(dict(volume.IMPORT, options=volume.OPTIONS), archive)
        req = dict(volume.EXPORT, options=dict(renderClips=[edit], renderVolumeAutomation=True))
        self.failure(req, flat, "unsupported", "VOLUME_RANGE")

    def test_matching_automation_overlap(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_lane_pan as pan
        route = dict(pan.IMPORT, options=pan.OPTIONS)
        for mode in ("hold", "linear"):
            model = json.loads(pan.fixture(mode))
            first, second = model["project"][2][-1][2][0][2][0][2][0][2]
            second[1]["time"] = "3"
            _, source = convert(pan.EXPORT, json.dumps(model).encode())
            meta, flat = convert(route, source)
            self.assertEqual(meta["report"]["clipTiming"]["mergedTargets"], 1)
            self.assertIn("MERGED_AUTOMATION", [w["code"] for w in meta["warnings"]])
            _, saved = convert(pan.EXPORT, flat)
            self.assertEqual(pan.points(saved), [p for p in pan.points(pan.check(mode)) if p[0] <= 5])
            second[1]["time"] = "3.25"
            _, source = convert(pan.EXPORT, json.dumps(model).encode())
            self.failure(route, source, "unsupported", "AUTOMATION_CONFLICT")

    def test_daw_drum_mapping(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_daw_drums as case
        case.check()
        _, daw = convert(case.EXPORT, case.fixture())
        settings = dict(ppq=960, drumChannels=[10], drumMapping="gm1")
        direct = dict(case.IMPORT, options=dict(settings, profile="score-daw-v1"))
        _, core = convert(direct, daw)
        for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
            options = dict(profile="production-daw-v1", allowNoteOnly=True)
            meta, package = convert(dict(source=worker.DAW, target=fmt, options={**options, **settings}), daw)
            self.assertEqual(meta["report"]["drumTracks"], 1)
            score = json.loads(ZipFile(BytesIO(package)).read("score.ostf"))
            for field in ("tracks", "soundSlots"):
                self.assertEqual(score[field], json.loads(core)[field])
            h, out = convert(dict(source=fmt, target=worker.DAW, options=options), package)
            self.assertIn("DRUM_SLOT_TO_MIDI", {w["code"] for w in h["warnings"]})
            self.assertEqual(convert(direct, out)[1], core)
        for opts in (dict(drumChannels=[0]), dict(drumChannels=[True]), dict(drumChannels=[10, 10]),
                     dict(drumChannels=[17]), dict(drumMapping="gm1"), dict(drumChannels=[10], drumMapping="auto")):
            self.failure(dict(case.IMPORT, options={**case.IMPORT["options"], **opts}), daw, "invalid", "OPTION")
        unmapped = json.loads(core)
        del unmapped["soundSlots"][0]["midiMapping"]
        self.failure(case.EXPORT, json.dumps(unmapped).encode(), "unsupported", "DRUM_MAPPING")

    def test_score_daw_clocks(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_score_daw as daw
        raw = daw.fixture()
        info, data = convert(daw.EXPORT, raw)
        self.assertTrue(info["report"]["projectionChecked"])
        _, restored = convert(daw.IMPORT, data)
        self.assertEqual(daw.projection(raw), daw.projection(restored))
        _, package = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="test")), raw)
        _, zipped = convert(dict(daw.EXPORT, source="ostfp@2.0.0"), package)
        self.assertEqual(data, zipped)
        score = json.loads(raw)
        clip = score["tracks"][1]["clips"][0]
        clip["enabled"] = False
        clip["notes"][0]["releaseVelocity"] = 0
        info, part = convert(dict(daw.EXPORT, trackIds=["t1"]), json.dumps(score).encode())
        self.assertIn("EXCLUDED_TRACK", {w["code"] for w in info["warnings"]})
        _, restored = convert(daw.IMPORT, part)
        score["tracks"].pop(0)
        self.assertEqual(daw.projection(json.dumps(score)), daw.projection(restored))

    def test_production_daw(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as mix
        mix.check()
        src = mix.fixture()
        meta, daw = convert(mix.EXPORT, src)
        self.assertNotIn("SCORE_ONLY", {issue["code"] for issue in meta["warnings"]})
        self.assertEqual((meta["report"]["assets"], meta["report"]["audioRegions"]), (1, 2))
        meta, back = convert(mix.IMPORT, daw)
        mix.verify(src, back)
        legacy = dict(mix.IMPORT, target="ostfp@1.2.0")
        meta, editable = convert(legacy, daw)
        self.assertIn("LEGACY_PROJECTION", {issue["code"] for issue in meta["warnings"]})
        mix.verify(src, editable)
        with ZipFile(BytesIO(editable)) as z:
            manifest = json.loads(z.read("manifest.json"))
            self.assertEqual(manifest["packageVersion"], "1.2.0")
            self.assertEqual(manifest["score"]["version"], "5.2.0")
            self.assertEqual(manifest["documents"][0]["version"], "0.5.0")
            self.assertEqual(manifest["documents"][0]["sha256"], sha256(z.read("session.json")).hexdigest())
        _, extracted = convert(dict(source="ostfp@1.2.0", target="ostf@5.2.0"), editable)
        self.assertEqual(json.loads(extracted)["version"], "5.2.0")
        self.assertTrue(meta["report"]["staticMixChecked"])
        self.failure(dict(mix.EXPORT, trackIds=["t0"]), src, "unsupported", "OPTION")
        self.failure(dict(mix.IMPORT, options=dict(ppq=1)), daw, "unsupported", "OFF_GRID")
        self.failure(mix.EXPORT, mix.fixture(lambda s: s["audioRegions"][0].update(gainDb=-1)),
                     "unsupported", "REGION_EDIT")
        self.failure(mix.EXPORT, mix.fixture(lambda s: s["audioRegions"][0].update(sourceFrameCount=11999)),
                     "unsupported", "SOURCE_WINDOW")
        self.failure(mix.EXPORT, mix.fixture(lambda s: s["audioRegions"][0].update(channelId="stript0")),
                     "unsupported", "HYBRID_TRACK")
        _, score_only = convert(dict(mix.EXPORT, options=dict(profile="score-daw-v1")), src)
        self.failure(mix.IMPORT, score_only, "unsupported", "NO_AUDIO")
        self.failure(mix.IMPORT, b"broken", "invalid", "CONTENT")

    def test_production_clip_timing(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as mix
        src = mix.fixture(standalone=True)
        _, original = convert(mix.EXPORT, src)

        def change(kind):
            buf = BytesIO()
            with ZipFile(BytesIO(original)) as z, ZipFile(buf, "w") as out:
                for name in z.namelist():
                    data = z.read(name)
                    if name == "project.xml":
                        root = ET.fromstring(data)
                        audio = root.find(".//Clip[Audio]")
                        audio.find("Audio").set("id", "shared")
                        audio.set("playStart", "0")
                        parent = next(g for g in root.iter("Clips") if audio in list(g))
                        if kind == "nested":
                            parent.remove(audio)
                            outer = ET.SubElement(parent, "Clip", time="1", duration="1.5")
                            ET.SubElement(outer, "Clips").append(audio)
                        else:
                            ET.SubElement(parent, "Clip", time="2", duration="1", playStart="0.1",
                                          playStop="0.05" if kind == "bad" else "0.35",
                                          contentTimeUnit="seconds", reference="shared")
                        data = ET.tostring(root, encoding="utf-8")
                    out.writestr(name, data)
            return buf.getvalue()

        opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True)
        for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
            req = dict(source=worker.DAW, target=fmt, options=opts)
            for kind, field, expected in [("nested", "nestedClips", (1440, 960, 0, 12000)),
                                          ("reference", "audioReferences", (1920, 480, 2400, 6000))]:
                data = change(kind)
                h, pack = convert(req, data)
                self.assertEqual(h["report"]["clipTiming"][field], 1)
                self.assertIn("CLIP_TIMING_RESOLVED", {w["code"] for w in h["warnings"]})
                _, out = convert(dict(source=fmt, target=worker.DAW, options=dict(profile=opts["profile"])), pack)
                _, replay = convert(req, out)
                snapshot = h["report"]["audioLayoutSnapshot"]

                def restore(layout):
                    return dict(source=fmt, target=worker.DAW, options=dict(profile=opts["profile"],
                                                                            audioLayoutSnapshot=layout))

                checked, grouped = convert(restore(snapshot), pack)
                self.assertEqual(checked["report"]["restoredAudioLayouts"], 1)
                with ZipFile(BytesIO(grouped)) as z:
                    root = ET.fromstring(z.read("project.xml"))
                    if kind == "nested":
                        outer = root.find(".//Clip[Clips]")
                        self.assertEqual(outer.get("time"), "1")
                        self.assertEqual(outer.find("Clips/Clip").get("time"), "0.5")
                    else:
                        self.assertIsNotNone(root.find(".//Audio[@id='shared']"))
                        self.assertEqual(root.find(".//Clip[@reference='shared']").get("playStop"), "0.35")
                _, recovered = convert(req, grouped)
                self.failure(restore(dict(snapshot, sourceSha256="0"*64)), pack, "stale", "LAYOUT_SOURCE")
                altered = json.loads(json.dumps(snapshot))
                group = next(iter(altered["groups"].values()))
                group[2][0][1]["time"] = "1.0"
                self.failure(restore(altered), pack, "unsupported", "LAYOUT_REPLAY")
                group[1]["track"] = "other"
                self.failure(restore(altered), pack, "unsupported", "LAYOUT_CLIP")
                for raw in (pack, replay, recovered):
                    with ZipFile(BytesIO(raw)) as z, ZipFile(BytesIO(src)) as old:
                        wave, = [n for n in z.namelist() if n.endswith(".wav")]
                        self.assertEqual(z.read(wave), old.read("audio/take.wav"))
                        rows = json.loads(z.read("session.json"))["audioRegions"]
                        self.assertEqual(len(rows), 2 if kind == "nested" else 3)
                        self.assertIn(expected, [(r["startTick"], r["durationTicks"], r["sourceStartFrame"],
                                                  r["sourceFrameCount"]) for r in rows])
        self.failure(req, change("bad"), "invalid", "PLAY_STOP")
        self.failure(dict(req, options=dict(opts, resolveClipTiming=1)), data, "invalid", "OPTION")
        self.failure(dict(req, options=dict(opts, resolveClipTiming=False)), data, "unsupported", "CLIP")

    def test_outgoing_track_curve(self):
        for role in ("Pan", "Volume"):
            for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
                with self.subTest(role=role, fmt=fmt):
                    self.check_outgoing_track_curve(role, fmt)

    def check_outgoing_track_curve(self, role, fmt):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        model = worker.archive_model.unpack(case.track_curve_fixture(pan=role == "Pan", nested=True), worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        first = root.find("Structure/Track[@id='track1']/Channel/" + role)
        mic = root.find("Structure/Track[@id='track3']/Channel/" + role)
        first.attrib, mic.attrib = mic.attrib, first.attrib
        model["project"] = worker.archive_model.tree(root)
        data, _ = worker.archive_model.pack(model, worker.require)
        opts = dict(profile="production-daw-v1", gainAutomation=True)
        req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                                                                      resolveLaneAutomation=True))
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        result, daw = convert(back, pack)
        self.assertEqual(result["report"]["restoredAudioLayouts"], 1)
        with ZipFile(BytesIO(daw)) as z:
            project = ET.fromstring(z.read("project.xml"))
            lane = next(l for l in project.findall("Arrangement/Lanes/Lanes")
                        if l.find(".//Clip[@reference='sharedCurves']") is not None)
            curve = lane.find("Lanes[@id='envelopes']/Lanes[@id='control']/Points")
            self.assertEqual(curve.find("Target").get("parameter"),
                             project.find("Structure/Track/Channel/" + role).get("id"))
        outer = next(n for n in snap["groups"]["strip3"][2] if n[0] == "Lanes")
        target = outer[2][0][2][0][2][0][1]
        self.assertEqual(target["parameter"], role + "@strip1")
        target["parameter"] = role + "@strip2"
        self.failure(back, pack, "unsupported", "LAYOUT_TARGET")
        target["parameter"] = role + "@strip3"
        self.failure(back, pack, "unsupported", "LAYOUT_TARGET")
        target["parameter"] = role + "@strip1"
        inner = snap["groups"]["strip3"][2][0][2][0][2][0][2][0][2][0][1]
        self.assertIn(inner["parameter"], ("Pan", "Volume"))
        inner["parameter"] += "@strip1"
        self.failure(back, pack, "unsupported", "LAYOUT_TARGET")
        _, again = convert(req, daw)
        with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
            self.assertEqual(before.read("session.json"), after.read("session.json"))
            curves = json.loads(after.read("session.json"))["automation"]
            self.assertEqual({c["target"]["parameter"]: c["target"]["channelId"] for c in curves},
                             {"pan": "strip1", "gainDb": "strip3"} if role == "Pan" else
                             {"pan": "strip3", "gainDb": "strip1"})

    def test_note_envelope_legacy_and_budget(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", gainAutomation=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                                                                       resolveLaneAutomation=True))
        h, pack = convert(req, case.track_curve_fixture(routed=True, nested=True))
        snap = h["report"]["audioLayoutSnapshot"]
        # Older snapshots retained only shared WAV groups.
        note = snap.pop("noteEnvelopes")
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        result, daw = convert(back, pack)
        self.assertNotIn("restoredNoteEnvelopes", result["report"])
        _, again = convert(req, daw)
        with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
            self.assertEqual(before.read("session.json"), after.read("session.json"))
        snap["noteEnvelopes"] = {}
        self.failure(back, pack, "invalid", "LAYOUT_SNAPSHOT")
        snap["noteEnvelopes"] = note
        snap["sourceSha256"] = "0" * 64
        self.failure(back, pack, "stale", "LAYOUT_SOURCE")
        note["strip1"][1]["id"] = "x" * 16384
        self.failure(back, pack, "invalid", "LAYOUT_SNAPSHOT")

    def test_mixed_note_envelope_layouts(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", gainAutomation=True)
        for fmt, inherited, mode, nested, last in product(("ostfp@1.2.0", "ostfp@2.0.0"),
                (False, True), ("hold", "linear"), (False, True), (False, True)):
            with self.subTest(fmt=fmt, inherited=inherited, mode=mode, nested=nested, last=last):
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                                                                       resolveLaneAutomation=True))
                data = case.mixed_note_envelope_fixture(inherited=inherited, mode=mode, nested=nested, last=last)
                h, pack = convert(req, data)
                snap = h["report"]["audioLayoutSnapshot"]
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                self.assertEqual(result["report"]["restoredNoteEnvelopes"], 1)
                with ZipFile(BytesIO(data)) as source, ZipFile(BytesIO(daw)) as output:
                    lane = ET.fromstring(output.read("project.xml")).find("Arrangement/Lanes/Lanes")
                    self.assertIsNone(lane.find("Clips"))
                    group = lane.find("Lanes[@id='phraseControls']")
                    self.assertEqual(group.get("timeUnit", "beats"), "seconds" if inherited else "beats")
                    inner = group.find("Lanes[@id='phraseContent']") if nested else group
                    self.assertEqual([n.tag for n in inner], ["Points", "Points", "Clips"] if last else
                                     ["Clips", "Points", "Points"])
                    self.assertEqual(inner.find("Clips").get("timeUnit"), "beats")
                    original = ET.fromstring(source.read("project.xml")).find("Arrangement/Lanes/Lanes")
                    self.assertEqual([n.attrib for n in original.iter("Note")], [n.attrib for n in lane.iter("Note")])
                    self.assertEqual([n.attrib for n in original.iter("RealPoint")],
                                     [n.attrib for n in lane.iter("RealPoint")])
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for z in (source, output):
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    for name in ("session.json", result["report"]["scorePath"]):
                        self.assertEqual(before.read(name), after.read(name))

    def test_mixed_note_envelope_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", gainAutomation=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                                                                      resolveLaneAutomation=True))
        data = case.mixed_note_envelope_fixture()
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        children = snap["noteEnvelopes"]["strip1"][2][0][2]
        self.assertEqual(children[0], ["NoteGroup", {}, []])
        children.append(children[0])
        self.failure(back, pack, "unsupported", "LAYOUT_ENVELOPE")
        children.pop()
        children[0][1]["track"] = "track2"
        self.failure(back, pack, "unsupported", "LAYOUT_ENVELOPE")
        children[0][1].clear()
        children[0][2].append(["Note", {"key": "62"}, []])
        self.failure(back, pack, "unsupported", "LAYOUT_ENVELOPE")

        data = case.split_note_envelope_fixture()
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back["options"]["audioLayoutSnapshot"] = snap
        slots = [n for n in snap["noteEnvelopes"]["strip1"][2][0][2] if n[0] == "NoteGroup"]
        self.assertEqual([n[1]["count"] for n in slots], ["1", "2"])
        slots[0][1], slots[1][1] = slots[1][1], slots[0][1]
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_GROUP")
        slots[0][1]["count"] = "0"
        self.failure(back, pack, "unsupported", "LAYOUT_ENVELOPE")
        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        group = root.find(".//Lanes[@id='phraseControls']")
        clips, second = group.findall("Clips")
        # An empty final interval that overlaps the notes is not regenerated.
        second[-1].set("time", "4")
        model["project"] = worker.archive_model.tree(root)
        changed, _ = worker.archive_model.pack(model, worker.require)
        h, _ = convert(req, changed)
        self.assertIn("LAYOUT_UNAVAILABLE", {w["code"] for w in h["warnings"]})
        self.assertNotIn("audioLayoutSnapshot", h["report"])
        second[-1].set("time", "7")
        second.insert(0, clips[0])
        del clips[0]
        ET.SubElement(clips, "Clip", time="0", duration="0.5")
        model["project"] = worker.archive_model.tree(root)
        ambiguous, _ = worker.archive_model.pack(model, worker.require)
        h, _ = convert(req, ambiguous)
        self.assertIn("LAYOUT_UNAVAILABLE", {w["code"] for w in h["warnings"]})
        self.assertNotIn("audioLayoutSnapshot", h["report"])

    def test_linked_note_layouts(self):
        self.check_linked_note_layouts(0, False)

    def test_placed_note_layouts(self):
        for depth, seconds in ((0, True), (1, False), (1, True), (2, False), (2, True)):
            self.check_linked_note_layouts(depth, seconds)

    def test_mixed_reference_branches(self):
        self.check_branched_note_layouts(True)

    def test_branched_note_layouts(self):
        self.check_branched_note_layouts(False)

    def test_partial_note_visits(self):
        self.check_branched_note_layouts(True, partial=True)

    def test_inline_note_windows(self):
        self.check_branched_note_layouts(True, cursors=True)

    def test_split_branch_note_windows(self):
        self.check_branched_note_layouts(True, cursors=True, separate=True)

    def check_branched_note_layouts(self, mixed, partial=False, cursors=False, separate=False):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        if cursors:
            windows = ("start", "bounded", "derived", "split", "split-derived", "loop", "split-loop")
        elif partial:
            windows = ("trim", "split")
        else:
            windows = (None, "tail", "loop") if mixed else (None, "head", "tail", "loop")
        for fmt, cross, forward, distinct, window, seconds in product(
                ("ostfp@1.2.0", "ostfp@2.0.0"), (False, True), (False, True), (True,) if mixed else (False, True),
                windows, (False, True)):
            with self.subTest(fmt=fmt, cross=cross, forward=forward, distinct=distinct, window=window, seconds=seconds):
                fixture = case.mixed_branch_fixture if mixed else case.branched_note_fixture
                args = dict(forward=forward, cross=cross, depth=2 if seconds else 1, seconds=seconds)
                if cursors:
                    data = case.inline_window_fixture(window=window, **args)
                elif partial:
                    data = case.partial_note_fixture(split=window == "split", **args)
                else:
                    data = fixture(**args, distinct=distinct, mode="loop" if window == "loop" else "trim",
                                   window=window)
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                                                                      resolveNotes=True))
                if separate:
                    req["options"]["splitBranchNoteWindows"] = True
                h, pack = convert(req, data)
                snap = h["report"]["audioLayoutSnapshot"]
                row, = snap["noteReferences"]
                self.assertEqual(len(row["bindings"]), 2 if distinct and not mixed else 1)
                expected = 4 if (window or "").startswith("split") else 2
                if separate:
                    expected = 3 if window.startswith("split") or window == "loop" else 2
                    self.assertIs(row["splitWindows"], True)
                    self.assertEqual(h["report"]["splitBranchNoteWindows"], dict(leaves=2, clips=expected))
                    with ZipFile(BytesIO(pack)) as z:
                        score = json.loads(z.read(next(n for n in z.namelist() if n.endswith(".ostf"))))
                    track = next(t for t in score["tracks"] if any(c.get("name") == "Counter" for c in t["clips"]))
                    start = row["target"][1]
                    group = track["clips"][start:start + expected]
                    bounds = sorted((c["start"], c["duration"], c.get("name", ""), len(c["notes"])) for c in group)
                    if window == "loop":
                        wanted = [(3840, 720, "", 2), (4320, 960, "Counter", 2), (5280, 960, "Counter", 2)]
                    elif window.startswith("split"):
                        length = 360 if window == "split" else 480
                        wanted = [(2880, length, "Counter", 1), (3360, 720, "", 2), (3840, 480, "Counter", 1)]
                    else:
                        wanted = [(2880, 120, "", 1), (2880, 720, "Counter", 2)]
                    self.assertEqual(bounds, wanted)
                self.assertEqual(row["visits"], 7 if window == "loop" and not cursors else expected)
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                self.assertEqual(result["report"]["restoredNoteReferences"], 1 if mixed else 2)
                with ZipFile(BytesIO(data)) as source, ZipFile(BytesIO(daw)) as output:
                    def layout(z):
                        root = ET.fromstring(z.read("project.xml"))
                        lane = next(l for l in root.findall("Arrangement/Lanes/Lanes")
                                    if l.find(".//Clip[@reference]") is not None)
                        outer, = lane.findall("Clips/Clip[Clips]")
                        return (lane.get("track"), worker.archive_model.tree(outer),
                                {n.get("id"): [c.attrib for c in n] for n in root.findall(".//Notes[@id]")})
                    self.assertEqual(layout(source), layout(output))
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for z in (source, output):
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    for name in ("session.json", result["report"]["scorePath"]):
                        self.assertEqual(before.read(name), after.read(name))

    def test_nested_shared_sources(self):
        self.check_nested_shared_sources(False)

    def test_nested_shared_lanes(self):
        self.check_nested_shared_sources(True)

    def test_explicit_owner_note_tracks(self):
        self.check_nested_shared_sources(True, explicit=True)

    def test_routed_note_windows(self):
        self.check_nested_shared_sources(True, routed=True)

    def test_fully_routed_note_windows(self):
        self.check_nested_shared_sources(True, routed=True, fully=True)

    def test_adjacent_routed_note_windows(self):
        self.check_nested_shared_sources(True, routed=True, fully=True, adjacent=True)

    def check_nested_shared_sources(self, lanes, explicit=False, routed=False, fully=False, adjacent=False):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        for fmt, mode, seconds, cross, pair, repeat in product(
                ("ostfp@1.2.0", "ostfp@2.0.0"), ("plain", "trim", "loop"),
                (False, True), (False, True), (False, True), (False, True)):
            with self.subTest(fmt=fmt, mode=mode, seconds=seconds, cross=cross, pair=pair, repeat=repeat):
                fixture = case.lane_source_fixture if lanes else case.nested_source_fixture
                kwargs = {"explicit": explicit} if lanes else {}
                if routed:
                    fixture = case.adjacent_routed_fixture if adjacent else case.routed_note_fixture
                    kwargs = {"group": pair}
                    if not adjacent:
                        kwargs["fully"] = fully
                    pair = True
                else:
                    kwargs["pair"] = pair
                data = fixture(**kwargs, mode=mode, seconds=seconds, cross=cross, forward=repeat,
                               depth=2 if seconds else 1, parent_loop=repeat)
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                           resolveNotes=True, splitInlineNoteWindows=True, splitBranchNoteWindows=True))
                h, pack = convert(req, data)
                snap = h["report"]["audioLayoutSnapshot"]
                owners = [r for r in snap["noteReferences"] if "sourceLeaves" in r]
                expected = {"sharedNotes": 0, "otherNotes": 1} if pair else {"sharedNotes": 0}
                sources = [{"sharedNotes": 0}, {"otherNotes": 0}] if adjacent else [expected]
                self.assertEqual([r["sourceLeaves"] for r in owners], sources)
                offset = (8 if mode == "loop" else 4) if cross and repeat else 0
                for index, owner in enumerate(owners):
                    self.assertEqual(owner["visits"], len(sources[index]) * (4 if repeat else 3))
                    if routed:
                        size = owner["visits"] if fully else (4 if repeat else 3)
                        self.assertEqual(owner["routes"], [["strip2", offset, size]])
                        offset += size
                        self.assertIs(owner["arrangementOrder"], True)
                        self.assertEqual(owner["target"][1] < 0, fully)
                        self.assertEqual(owner.get("gapOffset", 0), index)
                        self.assertNotIn("local and routed note clip order in the intermediate score",
                                         h["report"]["notPreserved"])
                        self.assertEqual(owner["routeOrder"], [1, 0] if cross and repeat else [0, 1])
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                self.assertEqual(result["report"]["restoredNoteReferences"], len(expected))
                with ZipFile(BytesIO(data)) as source, ZipFile(BytesIO(daw)) as output:
                    def layout(z):
                        root = ET.fromstring(z.read("project.xml"))
                        return sorted((lane.get("track"), group.get("timeUnit", "beats"), i,
                                       worker.archive_model.tree(c))
                                      for lane in root.findall("Arrangement/Lanes/Lanes")
                                      for group in lane.findall("Clips") for i, c in enumerate(group)
                                      if c.get("reference") or c.find("Clips") is not None or c.find("Lanes") is not None)
                    self.assertEqual(layout(source), layout(output))
                    if routed:
                        def order(z):
                            xml = ET.fromstring(z.read("project.xml"))
                            return [l.get("track") for l in xml.findall("Arrangement/Lanes/Lanes")]
                        self.assertEqual(order(source), order(output))
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for z in (source, output):
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    for name in ("session.json", result["report"]["scorePath"]):
                        self.assertEqual(before.read(name), after.read(name))

    def test_multiple_note_destinations(self):
        self.check_note_destinations(False)

    def test_note_destination_layouts(self):
        self.check_note_destinations(True)

    def test_nested_note_destination_layouts(self):
        self.check_note_destinations(True, nested=True)

    def test_mixed_depth_note_groups(self):
        self.check_note_destinations(True, nested=True, mixed=True)

    def test_plain_destination_groups(self):
        self.check_note_destinations(False, nested=True)

    def test_single_nested_note_group(self):
        self.check_note_destinations(False, nested=True, single=True)

    def test_standalone_nested_seconds(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        routes = [r for r in worker.capabilities()["routes"] if r.get("nestedNoteSeconds")]
        self.assertEqual(sorted((r["source"], r["target"]) for r in routes),
                         [(worker.DAW, "ostfp@1.2.0"), (worker.DAW, "ostfp@2.0.0")])
        data = case.plain_destination_fixture(destination="seconds")
        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        # Remove the routing source. No reference replay should be necessary.
        del root.find("Structure")[0]
        del root.find("Arrangement/Lanes")[0]
        model["project"] = worker.archive_model.tree(root)
        data = worker.archive_model.pack(model, worker.require)[0]
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveLaneAutomation=True, resolveNotes=True))
        h, pack = convert(req, data)
        self.assertNotIn("LAYOUT_UNAVAILABLE", [w["code"] for w in h["warnings"]])
        snap = h["report"]["audioLayoutSnapshot"]
        self.assertNotIn("noteReferences", snap)
        result, daw = convert(dict(source=req["target"], target=worker.DAW,
                                   options=dict(opts, audioLayoutSnapshot=snap)), pack)
        with ZipFile(BytesIO(pack)) as z:
            clips = json.loads(z.read(result["report"]["scorePath"]))["tracks"][1]["clips"]
            # First gate crosses 120 -> 87.5 BPM at 1.5 seconds.
            self.assertEqual([(c["start"], c["duration"], c["notes"][0]["start"],
                               c["notes"][0]["duration"]) for c in clips],
                             [(0, 4980, 960, 2620), (6380, 4200, 700, 2100)])
        with ZipFile(BytesIO(daw)) as z:
            restored = ET.fromstring(z.read("project.xml"))
            path = "Arrangement/Lanes/Lanes/Lanes[@timeUnit='seconds']"
            self.assertEqual(worker.archive_model.tree(root.find(path)),
                             worker.archive_model.tree(restored.find(path)))

    def test_nested_lane_seconds(self):
        self.check_note_destinations(False, nested=True, second_lane=True)

    def check_note_destinations(self, curves, nested=False, mixed=False, single=False, second_lane=False):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        fixture = case.multi_route_fixture
        destinations = ("populated", "clips", "lane", "absent")
        if curves:
            fixture = case.curve_route_fixture
            opts["gainAutomation"] = True
            destinations = ("pan", "both", "groups", "mixed")
        if nested:
            fixture = case.nested_destination_fixture
            destinations = ("together", "separate")
        if nested and not curves:
            fixture = case.plain_destination_fixture
            destinations = ("single", "explicit") if single else ("first", "last", "siblings")
        if second_lane:
            destinations = ("seconds",)
        if mixed:
            fixture = case.mixed_depth_fixture
            destinations = ("directFirst", "directLast", "outerFirst", "outerLast")
        for fmt, destination, mode, seconds, cross, repeat in product(
                ("ostfp@1.2.0", "ostfp@2.0.0"), destinations,
                ("plain", "trim", "loop"), (False, True), (False, True), (False, True)):
            with self.subTest(fmt=fmt, destination=destination, mode=mode, seconds=seconds,
                              cross=cross, repeat=repeat):
                extra = {"before": repeat} if curves or nested else {}
                if mixed:
                    extra.update(direct_last=destination.endswith("Last"), outer_curves=destination.startswith("outer"))
                elif nested and curves:
                    extra["separate"] = destination == "separate"
                else:
                    extra["destination"] = destination
                data = fixture(**extra, mode=mode, seconds=seconds,
                               group=seconds, depth=2 if seconds else 1, cross=cross,
                               forward=repeat, parent_loop=repeat)
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                           resolveNotes=True, splitInlineNoteWindows=True, splitBranchNoteWindows=True))
                if curves or nested:
                    req["options"]["resolveLaneAutomation"] = True
                h, pack = convert(req, data)
                snap = h["report"]["audioLayoutSnapshot"]
                row, = [r for r in snap["noteReferences"] if "routes" in r]
                size = 4 if repeat else 3
                if second_lane:
                    self.assertNotIn("LAYOUT_UNAVAILABLE", [w["code"] for w in h["warnings"]])
                    tail, = [r for r in snap["noteReferences"] if "tailTicks" in r]
                    self.assertEqual(tail["tailTicks"], [6720, 960])
                offset = (8 if mode == "loop" else 4) if cross and repeat else 0
                grouped = nested or destination in ("groups", "mixed")
                self.assertEqual(row["routes"], [["strip2", offset, size], ["strip3", 2 if grouped and repeat else 0, size]])
                self.assertEqual("routeGroups" in row, grouped and not nested)
                if nested:
                    self.assertIn("strip3", snap["noteEnvelopes"])
                state = {"absent": "absent", "lane": "empty", "pan": "curves", "both": "curves"}.get(destination)
                self.assertEqual(row.get("routeLanes"), {"strip3": state} if state else None)
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                self.assertEqual(result["report"]["restoredNoteReferences"], 2)
                with ZipFile(BytesIO(data)) as source, ZipFile(BytesIO(daw)) as output:
                    def layout(z):
                        lanes = ET.fromstring(z.read("project.xml")).find("Arrangement/Lanes")
                        dest = lanes.find("Lanes[@track='track3']")
                        if second_lane:
                            markers = [(i, c.attrib) for i, c in enumerate(
                                lanes.findall("Lanes[@track='track1']/Clips/Clip"))
                                if not len(c) and not c.get("reference")]
                            self.assertEqual(markers, [(tail["tailIndex"], {"time": "7.0", "duration": "1.0"})])
                            if seconds:
                                lists = lanes.findall("Lanes[@track='track1']/Clips")
                                self.assertEqual([g.get("timeUnit") for g in lists], ["seconds", "beats"])
                                self.assertEqual(len(lists[1]), 1)
                        if curves:
                            xml = ET.fromstring(z.read("project.xml"))
                            channel = xml.find("Structure/Track[@id='track3']/Channel")
                            roles = {node.get("id"): node.tag for node in channel if node.get("id")}
                            for curve in dest.iter("Points"):
                                target = curve.find("Target")
                                role = roles[target.get("parameter")]
                                self.assertEqual(role, "Pan" if curve.get("unit") == "normalized" else "Volume")
                                target.set("parameter", role)
                        return ([l.get("track") for l in lanes],
                                worker.archive_model.tree(lanes.find(".//Clip[Lanes]")),
                                worker.archive_model.tree(dest) if dest is not None and destination != "populated" else None)
                    self.assertEqual(layout(source), layout(output))
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for z in (source, output):
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    for name in ("session.json", result["report"]["scorePath"]):
                        self.assertEqual(before.read(name), after.read(name))

    def test_single_nested_note_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        routes = [r for r in worker.capabilities()["routes"] if r.get("singleNestedNoteGroup")]
        self.assertEqual(sorted((r["source"], r["target"]) for r in routes),
                         [(worker.DAW, "ostfp@1.2.0"), (worker.DAW, "ostfp@2.0.0")])
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveNotes=True, resolveLaneAutomation=True,
                   splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        data = case.plain_destination_fixture(destination="single")
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        slot = snap["noteEnvelopes"]["strip3"][2][0][2][0]
        self.assertEqual(slot[1]["count"], "2")
        self.assertEqual(slot[1]["implicitBeats"], "true")
        slot[1]["sha256"] = "0" * 64
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_GROUP")
        slot[1].clear()
        self.failure(back, pack, "unsupported", "LAYOUT_ENVELOPE")

        # Preserve the host's fallback when the lane carries an unsupported ID.
        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        root.find("Arrangement/Lanes/Lanes[@track='track3']/Lanes").set("id", "localLane")
        model["project"] = worker.archive_model.tree(root)
        candidate, _ = convert(req, worker.archive_model.pack(model, worker.require)[0])
        self.assertIn(dict(code="LAYOUT_UNAVAILABLE", path="/project/Arrangement/Lanes/2"),
                      candidate["warnings"])
        self.assertNotIn("noteEnvelopes", candidate["report"]["audioLayoutSnapshot"])

        # Raw input with a child lane inheriting seconds across the tempo change.
        buf = BytesIO()
        with ZipFile(BytesIO(data)) as source, ZipFile(buf, "w") as out:
            for name in source.namelist():
                raw = source.read(name)
                if name == "project.xml":
                    xml = ET.fromstring(raw)
                    xml.find("Arrangement/Lanes/Lanes[@track='track3']/Lanes").set("timeUnit", "seconds")
                    raw = ET.tostring(xml)
                out.writestr(name, raw)
        header, pack = convert(req, buf.getvalue())
        snap = header["report"]["audioLayoutSnapshot"]
        lane = snap["noteEnvelopes"]["strip3"][2][0]
        self.assertEqual(lane[2][0][1]["inheritedSeconds"], "true")
        back["options"]["audioLayoutSnapshot"] = snap
        lane[1]["timeUnit"] = "beats"
        self.failure(back, pack, "unsupported", "LAYOUT_ENVELOPE")
        lane[1]["timeUnit"] = "seconds"
        lane[2][0][1]["inheritedSeconds"] = "false"
        self.failure(back, pack, "unsupported", "LAYOUT_ENVELOPE")

    def test_plain_destination_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveNotes=True, splitInlineNoteWindows=True,
                   splitBranchNoteWindows=True))
        data = case.plain_destination_fixture()
        self.failure(req, data, "unsupported", "LANE")
        req["options"]["resolveLaneAutomation"] = True
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        children = snap["noteEnvelopes"]["strip3"][2]
        children.reverse()
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_GROUP")
        children.reverse()
        lane = children[0]
        lane[1]["timeUnit"] = "seconds"
        self.failure(back, pack, "unsupported", "LAYOUT_ENVELOPE")
        lane[1]["timeUnit"] = "beats"
        lane[2].append(["Lanes", {}, []])
        self.failure(back, pack, "unsupported", "LAYOUT_ENVELOPE")
        lane[2].pop()
        children.pop()
        # One slot is now legal, but its partition must cover all local clips.
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_GROUP")

    def test_mixed_depth_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", gainAutomation=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                   resolveNotes=True, resolveLaneAutomation=True, splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        h, pack = convert(req, case.mixed_depth_fixture())
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        children = snap["noteEnvelopes"]["strip3"][2]
        direct, child = children
        self.assertEqual(direct[1]["implicitBeats"], "true")
        direct[1]["implicitBeats"] = "false"
        self.failure(back, pack, "unsupported", "LAYOUT_ENVELOPE")
        direct[1]["implicitBeats"] = "true"
        children.reverse()
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_GROUP")
        children.reverse()
        children.append(child[2].pop())
        self.failure(back, pack, "unsupported", "LAYOUT_ENVELOPE")

    def test_nested_destination_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", gainAutomation=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                   resolveNotes=True, resolveLaneAutomation=True, splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        h, pack = convert(req, case.nested_destination_fixture(separate=True))
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        children = snap["noteEnvelopes"]["strip3"][2]
        children.reverse()
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_GROUP")
        children.reverse()
        slot = children[0][2][0]
        self.assertEqual(slot[0], "NoteGroup")
        slot[1]["count"] = "3"
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_GROUP")
        slot[1]["count"] = "1"
        slot[2].append(["Note", {}, []])
        self.failure(back, pack, "unsupported", "LAYOUT_ENVELOPE")

    def test_note_destination_layout_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", gainAutomation=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                   resolveNotes=True, resolveLaneAutomation=True, splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        h, pack = convert(req, case.curve_route_fixture(destination="mixed", before=True))
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        row, = [r for r in snap["noteReferences"] if "routes" in r]
        parts = row["routeGroups"]["strip3"]
        self.assertEqual([p and p[0] for p in parts], ["1", None, None, "1"])
        for bad in (None, {}, {"strip1": parts}, {"strip3": [None] * 3}, {"strip3": [["-1", "", False]]}):
            row["routeGroups"] = bad
            self.failure(back, pack, "invalid", "LAYOUT_NOTE_GROUP")
        row["routeGroups"] = {"strip3": parts[::-1]}
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_GROUP")
        row["routeGroups"] = {"strip3": parts}
        row["routeLanes"] = {"strip3": "curves"}
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_GROUP")
        del row["routeGroups"]
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_CONFLICT")

    def test_empty_note_destination_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                   resolveNotes=True, splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        h, pack = convert(req, case.multi_route_fixture())
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        row, = [r for r in snap["noteReferences"] if "routes" in r]
        for bad in (None, {}, [], {"strip1": "absent"}, {"strip3": "clips"}, {"strip3": False},
                    {"strip3": "other"}, {"strip4": "empty"}):
            row["routeLanes"] = bad
            self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")
        row["routeLanes"] = {"strip2": "absent"}
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_CONFLICT")

        # Both track definitions remain even if neither has an arrangement lane.
        model = worker.archive_model.unpack(case.multi_route_fixture(), worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        lanes = root.find("Arrangement/Lanes")
        lanes.remove(lanes.find("Lanes[@track='track2']"))
        model["project"] = worker.archive_model.tree(root)
        h, pack = convert(req, worker.archive_model.pack(model, worker.require)[0])
        snap = h["report"]["audioLayoutSnapshot"]
        row, = [r for r in snap["noteReferences"] if "routes" in r]
        self.assertEqual(row["routeLanes"], {"strip2": "absent", "strip3": "absent"})
        back["options"]["audioLayoutSnapshot"] = snap
        _, daw = convert(back, pack)
        with ZipFile(BytesIO(daw)) as z:
            result = ET.fromstring(z.read("project.xml"))
            for track in ("track2", "track3"):
                self.assertIsNotNone(result.find(f"Structure/Track[@id='{track}']"))
                self.assertIsNone(result.find(f"Arrangement/Lanes/Lanes[@track='{track}']"))

    def test_local_clip_clocks(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        routes = [r for r in worker.capabilities()["routes"] if r.get("localNoteClipClocks")]
        self.assertEqual(len(routes), 4)
        self.assertTrue(all(r["mixedNoteClipClocks"] for r in routes))
        opts = dict(profile="production-daw-v1")
        clocks = ("beats", "seconds", ("beats", "seconds"), ("seconds", "beats"))
        for fmt, ppq, unit, inherited, curves, count, inline in product(
                ("ostfp@1.2.0", "ostfp@2.0.0"), (480, 960), clocks,
                (False, True), (False, True), (1, 24), (False, True)):
            with self.subTest(fmt=fmt, ppq=ppq, unit=unit, inherited=inherited, curves=curves, count=count, inline=inline):
                data = case.local_clip_clock_fixture(content=unit, inherited=inherited, curves=curves,
                                                     count=count, inline=inline)
                req = dict(source=worker.DAW, target=fmt, options=dict(
                    opts, ppq=ppq, projectId="clock-check", preserveEmptyClips=True, resolveClipTiming=True, resolveNotes=True))
                h, pack = convert(req, data)
                snap = h["report"]["audioLayoutSnapshot"]
                self.assertNotIn("LAYOUT_UNAVAILABLE", [w["code"] for w in h["warnings"]])
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                self.assertEqual(result["report"]["restoredEmptyClips"], 2 * count)
                trees = []
                for item in (data, daw):
                    with ZipFile(BytesIO(item)) as z:
                        lanes = ET.fromstring(z.read("project.xml")).find("Arrangement/Lanes")[:2]
                        for lane in lanes:
                            for node in lane.iter():
                                for attr in ("time", "duration"):
                                    if attr in node.attrib:
                                        node.set(attr, str(round(float(node.get(attr)), 12)))
                        trees.append([worker.archive_model.tree(l) for l in lanes])
                        if os.getenv("OSTF_DAWPROJECT_XSD"):
                            from lxml import etree
                            folder = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(folder/schema))).assertValid(etree.fromstring(z.read(name)))
                self.assertEqual(*trees)
                _, again = convert(req, daw)
                self.assertEqual(pack, again)

    def test_local_clip_tempo_cut(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(
            opts, ppq=960, projectId="tempo-cut", preserveEmptyClips=True, resolveClipTiming=True, resolveNotes=True))
        model = worker.archive_model.unpack(case.local_clip_clock_fixture(content="seconds"), worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        path = "Arrangement/Lanes/Lanes/Clips/Clip"
        # 120 -> 87.5 BPM at 1.5 s. Gate 1.25..2.1 s maps to beats 2.5..3.875.
        clip = root.find(path)
        clip.set("duration", "2.1")
        clip.find("Notes/Note").attrib.update(time="1.25", duration="0.85")
        model["project"] = worker.archive_model.tree(root)
        h, pack = convert(req, worker.archive_model.pack(model, worker.require)[0])
        with ZipFile(BytesIO(pack)) as z:
            score = json.loads(z.read(next(n for n in z.namelist() if n.endswith(".ostf"))))
            note = score["tracks"][0]["clips"][0]["notes"][0]
            self.assertEqual((note["start"], note["duration"]), (2400, 1320))
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        _, daw = convert(back, pack)
        with ZipFile(BytesIO(daw)) as z:
            gate = ET.fromstring(z.read("project.xml")).find(path + "/Notes/Note")
            self.assertEqual((gate.get("time"), gate.get("duration")), ("1.25", "0.85"))
        self.assertEqual(convert(req, daw)[1], pack)

    def test_local_clip_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.local_clip_clock_fixture()
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(
            opts, ppq=960, preserveEmptyClips=True, resolveClipTiming=True, resolveNotes=True))
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        layout = snap["noteMarkers"]["strip1"]["localGroups"]
        for bad in ([2, False, "seconds"], [2, True, "ticks"], [2, True, 0], [0, True, "beats"]):
            layout[0] = bad
            self.failure(back, pack, "invalid", "LAYOUT_NOTE_GROUP")
        for bad in ([], ["beats"], ["beats", "seconds", "beats"], ["beats", "ticks"], ["seconds", 1]):
            layout[0] = [2, True, bad]
            self.failure(back, pack, "invalid", "LAYOUT_NOTE_GROUP")
        layout[0] = [2, True, "beats", True]
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_GROUP")
        layout[:] = [[3, True, "beats"], [2, True]]
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_GROUP")
        del req["options"]["preserveEmptyClips"]
        for inherited in (False, True):
            self.failure(req, case.local_clip_clock_fixture(inline=True, inherited=inherited),
                         "unsupported", "EMPTY_CLOCK")

    def test_local_seconds_tempo_boundary(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.local_curve_fixture(single=True, clock="inherited", gain=True)
        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        path = "Arrangement/Lanes/Lanes/Points/RealPoint"
        # 120 -> 87.5 BPM at beat 3 (1.5 s). The endpoint at 2.7 s is beat 4.75.
        root.findall(path)[1].set("time", "2.7")
        model["project"] = worker.archive_model.tree(root)
        data = worker.archive_model.pack(model, worker.require)[0]
        opts = dict(profile="production-daw-v1", gainAutomation=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0",
                   options=dict(opts, ppq=960, preserveEmptyClips=True, resolveClipTiming=True))
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        _, daw = convert(back, pack)
        with ZipFile(BytesIO(daw)) as z:
            points = ET.fromstring(z.read("project.xml")).findall(path)[:3]
            self.assertEqual([p.get("time") for p in points], ["0.25", "1.5", "2.7"])
            self.assertAlmostEqual(float(points[1].get("value")), 0.125 + 0.75 * 1.25 / 2.45)
        _, again = convert(req, daw)
        with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
            session = before.read("session.json")
            self.assertEqual(session, after.read("session.json"))
            self.assertEqual([p["atTick"] for p in json.loads(session)["automation"][0]["points"]],
                             [480, 2880, 4560])

    def test_local_clock_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0",
                   options=dict(opts, ppq=960, preserveEmptyClips=True, resolveClipTiming=True))
        h, pack = convert(req, case.local_curve_fixture(single=True, clock="inherited"))
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        row = snap["noteMarkers"]["strip1"]
        for bad in (1, False, None, "true"):
            row["localLaneSeconds"] = bad
            self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")
        row["localLaneSeconds"] = True
        row["localGroups"][0][1] = False
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_GROUP")
        row["localGroups"][0][1] = True
        row["localCurves"][0][2] = "samples"
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_CURVE")

    def test_local_note_curves(self):
        self.check_curve_layout(False, "beats")

    def test_local_curve_clocks(self):
        self.check_curve_layout(True, "beats")
        for clock in ("seconds", "inherited"):
            for single in (True, False):
                self.check_curve_layout(single, clock)

    def check_curve_layout(self, single, clock):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        routes = [r for r in worker.capabilities()["routes"] if r.get("localNoteGroups")]
        self.assertEqual(len(routes), 4)
        self.assertTrue(all(r["localNoteCurves"] and r["localNoteCurveClocks"] for r in routes))
        for fmt, ppq, slot, gain, mode in product(("ostfp@1.2.0", "ostfp@2.0.0"), (480, 960),
                                                   range(2 if single else 3), (False, True), ("linear", "hold")):
            with self.subTest(fmt=fmt, ppq=ppq, slot=slot, gain=gain, mode=mode, single=single, clock=clock):
                opts = dict(profile="production-daw-v1", gainAutomation=gain)
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=ppq, preserveEmptyClips=True))
                req["options"]["resolveClipTiming"] = clock != "beats"
                data = case.local_curve_fixture(slot=slot, gain=gain, mode=mode, single=single, clock=clock)
                h, pack = convert(req, data)
                self.assertNotIn("LAYOUT_UNAVAILABLE", [w["code"] for w in h["warnings"]])
                snap = h["report"]["audioLayoutSnapshot"]
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                self.assertEqual(result["report"]["restoredLocalNoteGroups"], 2 if single else 4)
                self.assertEqual(result["report"]["restoredLocalNoteCurves"], 2 * (1 + gain))
                self.assertEqual(result["report"]["restoredEmptyClips"], 6)
                lanes = []
                for item in (data, daw):
                    with ZipFile(BytesIO(item)) as z:
                        root = ET.fromstring(z.read("project.xml"))
                        lanes.append([worker.archive_model.tree(l) for l in root.find("Arrangement/Lanes")[:2]])
                        if os.getenv("OSTF_DAWPROJECT_XSD"):
                            from lxml import etree
                            folder = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(folder/schema))).assertValid(etree.fromstring(z.read(name)))
                self.assertEqual(*lanes)
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    for name in ("session.json", result["report"]["scorePath"]):
                        self.assertEqual(before.read(name), after.read(name))

    def test_local_curve_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, preserveEmptyClips=True))
        h, pack = convert(req, case.local_curve_fixture())
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        row = snap["noteMarkers"]["strip1"]
        for bad in (None, [], [[1]], [[True, "normalized", False]], [[3, "normalized", True]],
                    [[1, "linear", False]], [[1, "normalized", 0]], [[1, "normalized", True]] * 2):
            row["localCurves"] = bad
            self.failure(back, pack, "invalid", "LAYOUT_NOTE_CURVE")
        for bad in ([[1, "decibel", False]], [[0, "normalized", True], [2, "decibel", True]]):
            row["localCurves"] = bad
            self.failure(back, pack, "unsupported", "LAYOUT_NOTE_CURVE")

    def test_local_group_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, preserveEmptyClips=True))
        data = case.local_marker_fixture(grouped=True)
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        row = snap["noteMarkers"]["strip1"]
        for bad in (None, [], [[5, True]], [[True, False], [4, True]], [[-1, False], [6, True]],
                    [[1, 0], [4, True]], [["1", False], [4, True]]):
            row["localGroups"] = bad
            self.failure(back, pack, "invalid", "LAYOUT_NOTE_GROUP")
        for size in (2, 4):
            row["localGroups"] = [[size, False], [2, True]]
            self.failure(back, pack, "unsupported", "LAYOUT_NOTE_GROUP")

    def test_local_groups_without_markers(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        model = worker.archive_model.unpack(case.local_marker_fixture(grouped=True), worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        lane = "Arrangement/Lanes/Lanes[@track='track2']"
        first = root.find(lane + "/Clips")
        first[:] = [c for c in first if len(c)]
        model["project"] = worker.archive_model.tree(root)
        data = worker.archive_model.pack(model, worker.require)[0]
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, preserveEmptyClips=True))
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        self.assertEqual(snap["noteMarkers"]["strip2"], {"localGroups": [[1, False], [1, True]]})
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        result, daw = convert(back, pack)
        self.assertEqual(result["report"]["restoredEmptyClips"], 3)
        self.assertEqual(result["report"]["restoredLocalNoteGroups"], 4)
        with ZipFile(BytesIO(daw)) as output:
            restored = ET.fromstring(output.read("project.xml"))
            self.assertEqual(worker.archive_model.tree(root.find(lane)), worker.archive_model.tree(restored.find(lane)))

    def test_local_note_groups(self):
        self.check_local_markers(True)

    def test_local_note_markers(self):
        self.check_local_markers(False)

    def check_local_markers(self, grouped):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        routes = [r for r in worker.capabilities()["routes"] if r.get("localNoteMarkers")]
        formats = ("ostfp@1.2.0", "ostfp@2.0.0")
        self.assertCountEqual([(r["source"], r["target"]) for r in routes],
                              [(worker.DAW, f) for f in formats] + [(f, worker.DAW) for f in formats])
        for route in routes:
            self.assertTrue(route["localNoteGroups"])
            self.assertEqual("preserveEmptyClips" in route["options"], route["source"] == worker.DAW)

        def markers(z):
            lanes = ET.fromstring(z.read("project.xml")).find("Arrangement/Lanes")
            return [(lane.get("track"), i, c.attrib) for lane in lanes
                    for i, c in enumerate(lane.findall("Clips/Clip")) if not len(c) and not c.get("reference")]

        opts = dict(profile="production-daw-v1")
        for fmt, ppq, count, both, long_names in product(formats, (480, 960), (1, 3, 24),
                                                        (False, True), (False, True)):
            with self.subTest(fmt=fmt, ppq=ppq, count=count, both=both, long_names=long_names):
                data = case.local_marker_fixture(count=count, both=both, long_names=long_names, grouped=grouped)
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=ppq, preserveEmptyClips=True))
                h, pack = convert(req, data)
                self.assertNotIn("LAYOUT_UNAVAILABLE", [w["code"] for w in h["warnings"]])
                snap = h["report"]["audioLayoutSnapshot"]
                self.assertNotIn("noteReferences", snap)
                self.assertEqual(len(snap["noteMarkers"]), 1 + both)
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                self.assertEqual(result["report"]["restoredEmptyClips"], count * (1 + both))
                with ZipFile(BytesIO(data)) as source, ZipFile(BytesIO(daw)) as output:
                    self.assertEqual(markers(source), markers(output))
                    if grouped:
                        self.assertEqual(result["report"]["restoredLocalNoteGroups"], 2 * (1 + both))

                        def layout(z):
                            lanes = ET.fromstring(z.read("project.xml")).find("Arrangement/Lanes")
                            return [[worker.archive_model.tree(g) for g in lane.findall("Clips")]
                                    for lane in lanes[:1 + both]]

                        self.assertEqual(layout(source), layout(output))
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for z in (source, output):
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    for name in ("session.json", result["report"]["scorePath"]):
                        self.assertEqual(before.read(name), after.read(name))

    def test_local_and_routed_markers(self):
        from copy import deepcopy
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.plain_destination_fixture(destination="seconds")
        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        track = deepcopy(root.find("Structure/Track[@id='track2']"))
        track.attrib.update(id="track5", name="local")
        root.find("Structure").insert(3, track)
        lane = deepcopy(root.find("Arrangement/Lanes/Lanes[@track='track2']"))
        lane.set("track", "track5")
        ET.SubElement(lane.find("Clips"), "Clip", time="1.5", duration="0.5", name="local")
        root.find("Arrangement/Lanes").insert(3, lane)
        model["project"] = worker.archive_model.tree(root)
        data = worker.archive_model.pack(model, worker.require)[0]
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   preserveEmptyClips=True, resolveNotes=True, resolveClipTiming=True,
                   resolveLaneAutomation=True, splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        self.assertEqual(list(snap["noteMarkers"]), ["strip4"])
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        result, daw = convert(back, pack)
        self.assertEqual(result["report"]["restoredEmptyClips"], 1)
        self.assertEqual(result["report"]["restoredNoteReferences"], 2)
        with ZipFile(BytesIO(daw)) as z:
            root = ET.fromstring(z.read("project.xml"))
            marker = root.find("Arrangement/Lanes/Lanes/Clips/Clip[@name='local']")
            self.assertEqual(marker.attrib, {"time": "1.5", "duration": "0.5", "name": "local"})
        snap["noteMarkers"]["strip1"] = snap["noteMarkers"].pop("strip4")
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")

    def test_local_marker_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.local_marker_fixture()
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960))
        legacy, original = convert(req, data)
        self.assertNotIn("noteMarkers", legacy["report"].get("audioLayoutSnapshot", {}))
        req["options"]["preserveEmptyClips"] = 1
        self.failure(req, data, "invalid", "OPTION")
        req["options"]["preserveEmptyClips"] = True
        h, pack = convert(req, data)
        self.assertEqual(original, pack)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        rows = snap["noteMarkers"]
        snap["noteMarkers"] = {}
        self.failure(back, pack, "invalid", "LAYOUT_SNAPSHOT")
        for channel in ("missing", "strip3"):
            snap["noteMarkers"] = {channel: rows["strip1"]}
            self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")
        snap["noteMarkers"] = rows
        rows["strip1"]["tailMarkers"][-1][0] = 999
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_POSITION")
        snap["sourceSha256"] = "0" * 64
        self.failure(back, pack, "stale", "LAYOUT_SOURCE")

    def test_routed_note_tail_markers(self):
        self.check_routed_markers(False)

    def test_routed_note_tail_attributes(self):
        self.check_routed_markers(True)

    def test_compact_routed_note_attributes(self):
        routes = [(r["source"], r["target"]) for r in worker.capabilities()["routes"]
                  if r.get("routedNoteTailAttributesZlib")]
        pairs = [(worker.DAW, fmt) for fmt in ("ostfp@1.2.0", "ostfp@2.0.0")]
        self.assertCountEqual(routes, pairs + [(b, a) for a, b in pairs])
        self.check_routed_markers(True, long_names=True)

    def test_repeated_marker_attributes(self):
        routes = [(r["source"], r["target"]) for r in worker.capabilities()["routes"]
                  if r.get("routedNoteTailAttributeIndices")]
        pairs = [(worker.DAW, fmt) for fmt in ("ostfp@1.2.0", "ostfp@2.0.0")]
        self.assertCountEqual(routes, pairs + [(b, a) for a, b in pairs])
        self.check_routed_markers(True, long_names=True, repeated=True)

    def check_routed_markers(self, named, long_names=False, repeated=False):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        capability = "routedNoteTailAttributes" if named else "routedNoteTailMarkers"
        routes = [r for r in worker.capabilities()["routes"] if r.get(capability)]
        self.assertEqual(sorted((r["source"], r["target"]) for r in routes),
                         [(worker.DAW, "ostfp@1.2.0"), (worker.DAW, "ostfp@2.0.0")])
        opts = dict(profile="production-daw-v1")

        def markers(z):
            root = ET.fromstring(z.read("project.xml"))
            lane = root.find("Arrangement/Lanes/Lanes[@track='track1']")
            return [(g.get("timeUnit"), i, c.attrib) for g in lane.findall("Clips")
                    for i, c in enumerate(g) if not len(c) and not c.get("reference")]

        for fmt, dest, mode, sec, cross, repeat in product(
                ("ostfp@1.2.0", "ostfp@2.0.0"), ("seconds", "single"), ("plain", "trim", "loop"),
                (False, True), (False, True), (False, True)):
            with self.subTest(fmt=fmt, dest=dest, mode=mode, sec=sec, cross=cross, repeat=repeat):
                fixture = case.repeated_marker_fixture if repeated else case.routed_markers_fixture
                labels = {} if repeated else dict(named=named, long_names=long_names)
                data = fixture(**labels, destination=dest, mode=mode, seconds=sec, group=sec,
                               depth=1+sec, before=repeat, cross=cross, forward=repeat, parent_loop=repeat)
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                           resolveNotes=True, resolveLaneAutomation=True, splitInlineNoteWindows=True,
                           splitBranchNoteWindows=True))
                h, pack = convert(req, data)
                self.assertNotIn("LAYOUT_UNAVAILABLE", [w["code"] for w in h["warnings"]])
                snap = h["report"]["audioLayoutSnapshot"]
                row, = [r for r in snap["noteReferences"] if "tailMarkers" in r]
                self.assertEqual("tailAttributes" in row, named and not long_names)
                self.assertEqual("tailAttributesZlib" in row, long_names)
                self.assertLessEqual(len(json.dumps(snap, separators=(",", ":")).encode()), 16384)
                self.assertEqual([m[1:] for m in row["tailMarkers"][:3]], [[1200, 480], [6720, 960], [6240, 240]])
                self.assertEqual(row.get("tailAttributeIndices"), list(range(6)) * 4 if repeated else None)
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                with ZipFile(BytesIO(data)) as source, ZipFile(BytesIO(daw)) as output:
                    self.assertEqual(markers(source), markers(output))
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for z in (source, output):
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    for name in ("session.json", result["report"]["scorePath"]):
                        self.assertEqual(before.read(name), after.read(name))

    def test_routed_note_marker_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveLaneAutomation=True, resolveNotes=True,
                   splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        data = case.routed_markers_fixture(destination="single")
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        row, = [r for r in snap["noteReferences"] if "tailMarkers" in r]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        a, b, c = row["tailMarkers"]
        for bad in (None, [], [a], [a, a], [b, a], [a, [2, -1, 1]], [a, [2, 0, False]],
                    [a, [2, 0, 0]], [a, [2, 7680, 1]], [a, [2, 1]]):
            row["tailMarkers"] = bad
            self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")
        for bad in ([a, c], [a, b, [100, 1, 1]]):
            row["tailMarkers"] = bad
            self.failure(back, pack, "unsupported", "LAYOUT_NOTE_POSITION")
        row.update(tailMarkers=[a, b, c], tailIndex=1)
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")

        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        root.find("Arrangement/Lanes/Lanes/Clips/Clip").set("time", "1.2501")
        model["project"] = worker.archive_model.tree(root)
        self.failure(req, worker.archive_model.pack(model, worker.require)[0], "unsupported", "OFF_GRID")
        root.find("Arrangement/Lanes/Lanes/Clips/Clip").attrib.update(time="1.25", name="Marker")
        model["project"] = worker.archive_model.tree(root)
        h, pack = convert(req, worker.archive_model.pack(model, worker.require)[0])
        snap = h["report"]["audioLayoutSnapshot"]
        row, = [r for r in snap["noteReferences"] if "tailAttributes" in r]
        self.assertEqual(row["tailAttributes"], [{"name": "Marker"}, {}, {}])
        back["options"]["audioLayoutSnapshot"] = snap
        for bad in (None, [], [{}, {}, {}], [{"name": "Marker"}], [1, {}, {}], [{"name": 3}, {}, {}],
                    [{"name": "a" * 1025}, {}, {}], [{"name": "a\0b"}, {}, {}],
                    [{"enable": True}, {}, {}], [{"enable": "0"}, {}, {}], [{"reference": "id"}, {}, {}]):
            row["tailAttributes"] = bad
            self.failure(back, pack, "invalid", "LAYOUT_TAIL_ATTRIBUTES")
        row["tailAttributes"] = [{"enable": "false"}, {}, {}]
        del row["tailMarkers"]
        self.failure(back, pack, "invalid", "LAYOUT_TAIL_ATTRIBUTES")

    def test_routed_note_attribute_budget(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveLaneAutomation=True, resolveNotes=True,
                   splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        for dest in ("single", "seconds"):
            data = case.plain_destination_fixture(destination=dest)
            model = worker.archive_model.unpack(data, worker.require)
            _, root = worker.archive_model.pack(model, worker.require)
            group = root.find("Arrangement/Lanes/Lanes/Clips")
            marker = group[2]
            marker.attrib.update(name="歌" * 1024, enable="false")
            for count in (1, 3, 22, 23):
                if count == 23:
                    ET.SubElement(group, "Clip", time="4", duration="0.5", enable="true")
                    for i, child in enumerate(group):
                        if not len(child) and not child.get("reference"):
                            child.set("name", chr(0x4e00 + i) * 1024)
                if count == 22:
                    for _ in range(19):
                        ET.SubElement(group, "Clip", time="2", duration="0.5", name="空" * 1024)
                if count == 3:
                    for at in ("2", "3"):
                        ET.SubElement(group, "Clip", time=at, duration="0.5", name="空" * 1024)
                model["project"] = worker.archive_model.tree(root)
                h, pack = convert(req, worker.archive_model.pack(model, worker.require)[0])
                snap = h["report"]["audioLayoutSnapshot"]
                self.assertLessEqual(len(json.dumps(snap, separators=(",", ":")).encode()), 16384)
                self.assertEqual("LAYOUT_UNAVAILABLE" in [w["code"] for w in h["warnings"]], count == 23)
                result, daw = convert(dict(source=req["target"], target=worker.DAW,
                                      options=dict(opts, audioLayoutSnapshot=snap)), pack)
                self.assertEqual(result["report"]["restoredNoteReferences"], 2)
                with ZipFile(BytesIO(daw)) as z:
                    clips = ET.fromstring(z.read("project.xml")).find("Arrangement/Lanes/Lanes/Clips")
                    empty = [c for c in clips if not len(c) and not c.get("reference")]
                    self.assertEqual(len(empty), count)
                    if count < 23:
                        self.assertEqual(empty[0].attrib, marker.attrib)
                        self.assertTrue(all(c.get("name") == "空" * 1024 for c in empty[1:]))
                    else:
                        self.assertTrue(all("name" not in c.attrib for c in empty))
                        self.assertEqual([c.get("enable") for c in empty], ["false"] + [None] * 21 + ["true"])

    def test_repeated_marker_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveLaneAutomation=True, resolveNotes=True,
                   splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        h, pack = convert(req, case.repeated_marker_fixture(destination="seconds"))
        snap = h["report"]["audioLayoutSnapshot"]
        row, = [r for r in snap["noteReferences"] if "tailAttributeIndices" in r]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        good = row["tailAttributeIndices"]
        for bad in (None, [], good[:-1], good + [0], [0] * 24, [True] + good[1:],
                    [-1] + good[1:], [6] + good[1:], ["0"] + good[1:]):
            row["tailAttributeIndices"] = bad
            self.failure(back, pack, "invalid", "LAYOUT_TAIL_ATTRIBUTES")
        row["tailAttributeIndices"] = good
        del row["tailAttributesZlib"]
        self.failure(back, pack, "invalid", "LAYOUT_TAIL_ATTRIBUTES")

    def test_compact_routed_note_guards(self):
        import sys
        import zlib
        from base64 import b64encode, b64decode
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveLaneAutomation=True, resolveNotes=True,
                   splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        data = case.routed_markers_fixture(destination="seconds", named=True, long_names=True)
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        row, = [r for r in snap["noteReferences"] if "tailAttributesZlib" in r]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        raw = b64decode(row["tailAttributesZlib"])
        def encoded(b):
            return b64encode(b).decode("ascii")
        for bad in (None, "!bad", encoded(raw[:-1]), encoded(raw + raw), encoded(raw + b"x"),
                    encoded(zlib.compress(b"[")), encoded(zlib.compress(b"[{},{}]")),
                    encoded(zlib.compress(b'[{"name":"a","name":"b"},{},{}]')),
                    encoded(zlib.compress(b'[{"time":"0"},{},{}]'))):
            row["tailAttributesZlib"] = bad
            self.failure(back, pack, "invalid", "LAYOUT_TAIL_ATTRIBUTES")
        row["tailAttributesZlib"] = encoded(zlib.compress(b" " * 65537))
        self.failure(back, pack, "limit", "LAYOUT_TAIL_ATTRIBUTES")
        row.update(tailAttributesZlib=encoded(raw), tailAttributes=[{}, {}, {}])
        self.failure(back, pack, "invalid", "LAYOUT_TAIL_ATTRIBUTES")

    def test_routed_note_tail_ticks(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        routes = [r for r in worker.capabilities()["routes"] if r.get("routedNoteTailTicks")]
        self.assertEqual(sorted((r["source"], r["target"]) for r in routes),
                         [(worker.DAW, "ostfp@1.2.0"), (worker.DAW, "ostfp@2.0.0")])
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=480,
                   resolveClipTiming=True, resolveLaneAutomation=True, resolveNotes=True,
                   splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        data = case.plain_destination_fixture(destination="seconds")
        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        group = root.find("Arrangement/Lanes/Lanes/Clips")
        marker = group[2]
        group.remove(marker)
        marker.attrib.update(time="7.25", duration="0.5")
        for index in (0, 1, 2, 3):
            group.insert(index, marker)
            model["project"] = worker.archive_model.tree(root)
            h, pack = convert(req, worker.archive_model.pack(model, worker.require)[0])
            snap = h["report"]["audioLayoutSnapshot"]
            row, = [r for r in snap["noteReferences"] if "tailTicks" in r]
            self.assertEqual((row["tailIndex"], row["tailTicks"]), (index, [3480, 240]))
            back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
            _, daw = convert(back, pack)
            with ZipFile(BytesIO(daw)) as z:
                restored = ET.fromstring(z.read("project.xml")).find("Arrangement/Lanes/Lanes/Clips")
                self.assertEqual([c.attrib for c in restored], [c.attrib for c in group])
            group.remove(marker)
        for bad in (None, [], [False, 1], [-1, 1], [1, 0], [0, 5290], [0, 5291], [1, 1, 1]):
            row["tailTicks"] = bad
            self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")
        row["tailTicks"] = [3480, 240]
        del row["tailIndex"]
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")

    def test_nested_source_tail_position(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                   resolveNotes=True, splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        data = case.nested_source_fixture(pair=True, mode="plain")
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        _, daw = convert(back, pack)
        with ZipFile(BytesIO(data)) as source, ZipFile(BytesIO(daw)) as output:
            def group(z):
                root = ET.fromstring(z.read("project.xml"))
                return [c.attrib for c in root.find("Arrangement/Lanes/Lanes/Clips")]
            self.assertEqual(group(source), group(output))
        row, = [r for r in snap["noteReferences"] if "tailIndex" in r]
        row["tailIndex"] = 200
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_POSITION")

    def test_shared_source_siblings(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        for forward, pair, mode, both, seconds in product(
                (False, True), (False, True), ("plain", "trim", "loop"), (False, True), (False, True)):
            with self.subTest(forward=forward, pair=pair, mode=mode, both=both, seconds=seconds):
                data = case.nested_source_fixture(siblings=True, forward=forward, pair=pair, mode=mode,
                                                  seconds=seconds, parent_loop=seconds, depth=2 if seconds else 1)
                req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                           resolveNotes=True, splitInlineNoteWindows=both, splitBranchNoteWindows=True))
                h, pack = convert(req, data)
                if both:
                    self.assertEqual(h["report"]["splitInlineNoteWindows"], dict(leaves=0, clips=0))
                self.assertEqual(h["report"]["splitBranchNoteWindows"]["leaves"], 4 if pair else 2)
                snap = h["report"]["audioLayoutSnapshot"]
                back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                self.assertEqual(result["report"]["restoredNoteReferences"], 2 if pair else 1)
                with ZipFile(BytesIO(data)) as source, ZipFile(BytesIO(daw)) as output:
                    def children(z):
                        return worker.archive_model.tree(ET.fromstring(z.read("project.xml")).find(".//Clip/Clips"))
                    self.assertEqual(children(source), children(output))
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    for name in ("session.json", result["report"]["scorePath"]):
                        self.assertEqual(before.read(name), after.read(name))

    def test_owner_note_track_remap(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.lane_source_fixture(explicit=True, cross=True, pair=True)
        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        owner = next(l for l in root.findall("Arrangement/Lanes/Lanes") if l.find("Clips/Clip/Lanes") is not None)
        original = owner.get("track")
        for node in root.iter():
            for key in ("id", "track"):
                if node.get(key) == original:
                    node.set(key, "customOwner")
        model["project"] = worker.archive_model.tree(root)
        data = worker.archive_model.pack(model, worker.require)[0]
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                   resolveNotes=True, splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        row, = [r for r in snap["noteReferences"] if "sourceLeaves" in r]
        group = row["branch"][2][0][2][0][2][0]
        self.assertEqual(group[1]["track"], row["target"][0])
        _, daw = convert(back, pack)
        with ZipFile(BytesIO(daw)) as output:
            root = ET.fromstring(output.read("project.xml"))
            lane = next(l for l in root.findall("Arrangement/Lanes/Lanes") if l.find("Clips/Clip/Lanes") is not None)
            self.assertNotEqual(lane.get("track"), "customOwner")
            groups = lane.findall("Clips/Clip/Lanes/Lanes/Clips")
            self.assertEqual([g.get("track") for g in groups], [lane.get("track")] * 2)
        group[1]["track"] = next(r["target"][0] for r in snap["noteReferences"]
                                  if r["target"][0] != row["target"][0])
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_BRANCH")

    def test_nested_lane_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                   resolveNotes=True, splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        data = case.lane_source_fixture(pair=True, cross=True)
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        owner, = [r for r in snap["noteReferences"] if "sourceLeaves" in r]
        lanes = owner["branch"][2][0][2]
        for key, value in (("track", "other"), ("timeUnit", "seconds"), ("id", "extra")):
            lanes[0][1][key] = value
            self.failure(back, pack, "unsupported", "LAYOUT_NOTE_BRANCH")
            del lanes[0][1][key]
        lanes.append(["Lanes", {}, []])
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_BRANCH")
        lanes.pop()
        lanes.reverse()
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_REPLAY")

        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        for lane in root.findall("Arrangement/Lanes/Lanes"):
            if lane.find("Clips/Clip/Audio") is None:
                continue
            root.find(".//Clip/Lanes/Lanes").set("track", lane.get("track"))
            model["project"] = worker.archive_model.tree(root)
            self.failure(req, worker.archive_model.pack(model, worker.require)[0],
                         "unsupported", "LAYOUT_NOTE_BRANCH")

    def test_routed_note_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                   resolveNotes=True, splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        data = case.routed_note_fixture()
        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        parent = root.find(".//Clip/Lanes")
        parent.set("track", parent.find("Lanes[@track]").get("track"))
        model["project"] = worker.archive_model.tree(root)
        h, pack = convert(req, worker.archive_model.pack(model, worker.require)[0])
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        row, = [r for r in snap["noteReferences"] if "routes" in r]
        self.assertEqual(row["target"], ["strip1", -1])
        row["target"][1] = -100
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")
        row["target"][1] = -1
        del row["arrangementOrder"]
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")
        from copy import deepcopy
        model = worker.archive_model.unpack(case.adjacent_routed_fixture(), worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        group = root.find("Arrangement/Lanes/Lanes/Clips")
        third = deepcopy(group[1])
        third.find(".//Notes").set("id", "thirdNotes")
        third.find(".//Note").set("key", "72")
        ref = deepcopy(group.find("Clip[@reference='otherNotes']"))
        ref.set("reference", "thirdNotes")
        group.insert(2, third)
        group.append(ref)
        model["project"] = worker.archive_model.tree(root)
        h, three = convert(req, worker.archive_model.pack(model, worker.require)[0])
        snap = h["report"]["audioLayoutSnapshot"]
        back["options"]["audioLayoutSnapshot"] = snap
        rows = [r for r in snap["noteReferences"] if "routes" in r]
        self.assertEqual([r.get("gapOffset", 0) for r in rows], [0, 1, 2])
        _, out = convert(back, three)
        with ZipFile(BytesIO(out)) as z:
            parents = ET.fromstring(z.read("project.xml")).findall("Arrangement/Lanes/Lanes/Clips/Clip[Lanes]")
            self.assertEqual([c.find(".//Notes").get("id") for c in parents],
                             ["sharedNotes", "otherNotes", "thirdNotes"])
        rows[2]["gapOffset"] = 1
        self.failure(back, three, "invalid", "LAYOUT_NOTE_POSITION")

        h, adjacent = convert(req, case.adjacent_routed_fixture())
        snap = h["report"]["audioLayoutSnapshot"]
        back["options"]["audioLayoutSnapshot"] = snap
        first, second = [r for r in snap["noteReferences"] if "routes" in r]
        self.assertEqual([first["target"], second["target"]], [["strip1", -1], ["strip1", -2]])
        for invalid in (True, "1", 0, -1, 2):
            second["gapOffset"] = invalid
            self.failure(back, adjacent, "invalid", "LAYOUT_NOTE_POSITION")
        second["gapOffset"] = 1
        second["target"][1] = -1
        self.failure(back, adjacent, "invalid", "LAYOUT_NOTE_POSITION")
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        row, = [r for r in snap["noteReferences"] if "routes" in r]
        for route in (["strip1", 0, 1], ["strip2", -1, 1], ["strip2", 2, 4],
                      ["strip2", True, 1], ["strip2", 2, 0], ["missing", 0, 1]):
            row["routes"] = [route]
            self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")
        row["routes"] = [["strip2", 0, 3]]
        for order in ([0, 0], [1], [False, 1]):
            row["routeOrder"] = order
            self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")
        row["routeOrder"] = [0, 1]
        row["routes"][0][1] = 1
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_REPLAY")

    def test_nested_source_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                   resolveNotes=True, splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        data = case.nested_source_fixture(pair=True, cross=True, forward=True, mode="plain")
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        owner, = [r for r in snap["noteReferences"] if "sourceLeaves" in r]
        mapping = owner["sourceLeaves"]
        for index in (-1, 0, 2, True, "1"):
            mapping["otherNotes"] = index
            self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")
        mapping.update(sharedNotes=1, otherNotes=0)
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_REPLAY")
        owner["sourceId"] = "sharedNotes"
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_BRANCH")
        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        root.find(".//Clip[Clips]").set("duration", "0.25")
        model["project"] = worker.archive_model.tree(root)
        self.failure(req, worker.archive_model.pack(model, worker.require)[0], "unsupported", "LAYOUT_NOTE_BRANCH")

    def test_shared_note_loop_sources(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        for fmt, mode, seconds, cross, forward, start in product(
                ("ostfp@1.2.0", "ostfp@2.0.0"), ("plain", "trim", "loop"),
                (False, True), (False, True), (False, True), ("0", "1.5")):
            with self.subTest(fmt=fmt, mode=mode, seconds=seconds, cross=cross, forward=forward, start=start):
                data = case.shared_loop_fixture(mode=mode, seconds=seconds, cross=cross, forward=forward, start=start)
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                           resolveNotes=True, splitInlineNoteWindows=True, splitBranchNoteWindows=True))
                h, pack = convert(req, data)
                self.assertEqual(h["report"]["splitInlineNoteWindows"]["clips"], 2 if start == "0" else 3)
                snap = h["report"]["audioLayoutSnapshot"]
                owner, = [r for r in snap["noteReferences"] if "sourceId" in r]
                self.assertEqual(owner["sourceId"], "sharedNotes")
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                self.assertEqual(result["report"]["restoredNoteReferences"], 1)
                with ZipFile(BytesIO(data)) as source, ZipFile(BytesIO(daw)) as output:
                    def layout(z):
                        root = ET.fromstring(z.read("project.xml"))
                        return sorted((lane.get("track"), group.get("timeUnit", "beats"), i,
                                       worker.archive_model.tree(c))
                                      for lane in root.findall("Arrangement/Lanes/Lanes")
                                      for group in lane.findall("Clips") for i, c in enumerate(group)
                                      if c.get("reference") or c.find("Notes[@id]") is not None)
                    self.assertEqual(layout(source), layout(output))
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for z in (source, output):
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    for name in ("session.json", result["report"]["scorePath"]):
                        self.assertEqual(before.read(name), after.read(name))

    def test_shared_note_loop_guards(self):
        import sys
        from copy import deepcopy
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                   resolveNotes=True, splitInlineNoteWindows=True, splitBranchNoteWindows=True))
        model = worker.archive_model.unpack(case.shared_loop_fixture(forward=True), worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        clips = root.find("Arrangement/Lanes/Lanes/Clips")
        extra = deepcopy(clips[0])
        extra.set("time", "2")
        clips.append(extra)
        model["project"] = worker.archive_model.tree(root)
        data = worker.archive_model.pack(model, worker.require)[0]
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        result, _ = convert(back, pack)
        self.assertEqual(result["report"]["restoredNoteReferences"], 2)
        rows = snap["noteReferences"]
        owner, = [r for r in rows if "sourceId" in r]
        binding = next(r for r in rows if r["bindings"])["bindings"]["sharedNotes"]
        binding[1] += 1
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_CONFLICT")
        binding[1] -= 1
        rows.append(deepcopy(owner))
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_BRANCH")
        rows.pop()
        rows[:] = [owner]
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_CONFLICT")
        clips.find("Clip[Notes]").set("duration", "0.5")
        model["project"] = worker.archive_model.tree(root)
        self.failure(req, worker.archive_model.pack(model, worker.require)[0], "unsupported", "LAYOUT_NOTE_BRANCH")

    def test_later_note_loop_visits(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        phases = (("2.25", "2"), ("2.5", "2"), ("3.25", "2"), ("2.25", "1.125"))
        for fmt, layout, seconds, cross, (start, length) in product(
                ("ostfp@1.2.0", "ostfp@2.0.0"), ("direct", "nested", "shared"),
                (False, True), (False, True), phases):
            with self.subTest(fmt=fmt, layout=layout, seconds=seconds, cross=cross, start=start, length=length):
                flag = "splitBranchNoteWindows" if layout == "shared" else "splitInlineNoteWindows"
                data = case.later_visit_fixture(layout=layout, start=start, length=length, seconds=seconds,
                                                depth=2 if seconds else 1, cross=cross, forward=cross)
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                           resolveNotes=True, **{flag: True}))
                h, pack = convert(req, data)
                count = (3 if length == "2" else 2) + int(layout == "shared")
                self.assertEqual(h["report"][flag]["clips"], count)
                snap = h["report"]["audioLayoutSnapshot"]
                if layout == "direct":
                    picks = snap["noteReferences"][0]["branch"][2][0][2]
                    self.assertEqual([p[1]["visit"] for p in picks], ["1", "0"])
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                with ZipFile(BytesIO(data)) as source, ZipFile(BytesIO(daw)) as output:
                    def child(z):
                        root = ET.fromstring(z.read("project.xml"))
                        return worker.archive_model.tree(root.find(".//Clip[@name='Counter']"))
                    self.assertEqual(child(source), child(output))
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for z in (source, output):
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    for name in ("session.json", result["report"]["scorePath"]):
                        self.assertEqual(before.read(name), after.read(name))

    def test_later_note_loop_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        for layout in ("direct", "nested", "shared"):
            flag = "splitBranchNoteWindows" if layout == "shared" else "splitInlineNoteWindows"
            req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                       resolveClipTiming=True, resolveNotes=True, **{flag: True}))
            # The second pass misses the release by one tick at 960 PPQ.
            data = case.later_visit_fixture(layout=layout, length=str(1079 / 960))
            self.failure(req, data, "unsupported", "LAYOUT_NOTE_BRANCH")
        req["options"].pop(flag)
        h, _ = convert(req, case.later_visit_fixture(layout="shared"))
        self.assertIn("LAYOUT_UNAVAILABLE", {w["code"] for w in h["warnings"]})
        req["options"]["splitInlineNoteWindows"] = True
        h, pack = convert(req, case.later_visit_fixture())
        snap = h["report"]["audioLayoutSnapshot"]
        picks = snap["noteReferences"][0]["branch"][2][0][2]
        picks[0][1]["visit"] = "0"
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_REPLAY")

    def test_standalone_note_windows(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        windows = ("start", "bounded", "derived", "split", "split-derived", "loop", "split-loop")
        for fmt, window, seconds, cross, nested in product(
                ("ostfp@1.2.0", "ostfp@2.0.0"), windows, (False, True), (False, True), (False, True)):
            with self.subTest(fmt=fmt, window=window, seconds=seconds, cross=cross, nested=nested):
                data = case.standalone_note_fixture(nested=nested, window=window, seconds=seconds,
                                                    depth=2 if seconds else 1, cross=cross, forward=cross)
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                           resolveNotes=True, splitInlineNoteWindows=True))
                h, pack = convert(req, data)
                count = 2 if "loop" in window or (nested and window.startswith("split")) else 1
                self.assertEqual(h["report"]["splitInlineNoteWindows"], dict(leaves=1, clips=count))
                snap = h["report"]["audioLayoutSnapshot"]
                row, = snap["noteReferences"]
                self.assertEqual(row["bindings"], {})
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                self.assertEqual(result["report"]["restoredNoteReferences"], 0)
                with ZipFile(BytesIO(data)) as source, ZipFile(BytesIO(daw)) as output:
                    def layout(z):
                        root = ET.fromstring(z.read("project.xml"))
                        return worker.archive_model.tree(next(c for c in root.findall("Arrangement/Lanes/Lanes/Clips/Clip")
                            if c.get("name") == "Counter" or c.find(".//Clip[@name='Counter']") is not None))
                    self.assertEqual(layout(source), layout(output))
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for z in (source, output):
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    for name in ("session.json", result["report"]["scorePath"]):
                        self.assertEqual(before.read(name), after.read(name))

    def test_standalone_and_shared_windows(self):
        import sys
        from copy import deepcopy
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveNotes=True, splitInlineNoteWindows=True))
        model = worker.archive_model.unpack(case.inline_window_fixture(window="loop"), worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        group = next(g for g in root.findall("Arrangement/Lanes/Lanes/Clips") if g.find("Clip/Clips") is not None)
        child = deepcopy(group.find(".//Clip[@name='Counter']"))
        child.set("time", "0")
        child.set("playStart", "0")
        child.set("loopStart", "0")
        child.set("loopEnd", "1")
        child.attrib.pop("playStop")
        for n in child.find("Notes"):
            n.set("time", str(float(n.get("time")) - 2))
        group.insert(0, child)
        model["project"] = worker.archive_model.tree(root)
        data = worker.archive_model.pack(model, worker.require)[0]
        for shared in (False, True):
            req["options"]["splitBranchNoteWindows"] = shared
            h, pack = convert(req, data)
            snap = h["report"]["audioLayoutSnapshot"]
            self.assertEqual(h["report"]["splitInlineNoteWindows"]["clips"], 2)
            self.assertEqual("splitBranchNoteWindows" in h["report"], shared)
            back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
            result, daw = convert(back, pack)
            self.assertEqual(result["report"]["restoredNoteReferences"], 1)
            _, again = convert(req, daw)
            with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                self.assertEqual(before.read("score.ostf"), after.read("score.ostf"))
            local = next(row for row in snap["noteReferences"] if not row["bindings"])
            del local["splitWindows"]
            self.failure(back, pack, "unsupported", "LAYOUT_NOTE_BRANCH")
        req["options"]["splitInlineNoteWindows"] = 1
        self.failure(req, data, "invalid", "OPTION")

    def test_split_branch_window_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveNotes=True, splitBranchNoteWindows=True))
        data = case.inline_window_fixture(window="loop")
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        row, = snap["noteReferences"]
        row["splitWindows"] = 1
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_BRANCH")
        del row["splitWindows"]
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_REPLAY")
        self.failure(req, case.linked_note_fixture(), "unsupported", "LAYOUT_NOTE_BRANCH")
        req["options"]["resolveNotes"] = False
        self.failure(req, data, "unsupported", "OPTION")
        req["options"]["splitBranchNoteWindows"] = 1
        self.failure(req, data, "invalid", "OPTION")

    def test_inline_note_window_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveNotes=True))
        data = case.inline_window_fixture(window="split")
        h, pack = convert(req, data)
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        attrs = snap["noteReferences"][0]["branch"][2][0][2][1][1]
        for key, value in (("playStart", "2.25"), ("playStop", "2.75"), ("playStop", "2.5")):
            with self.subTest(key=key, value=value):
                original = attrs[key]
                attrs[key] = value
                self.failure(back, pack, "unsupported", "LAYOUT_NOTE_REPLAY")
                attrs[key] = original
                model = worker.archive_model.unpack(data, worker.require)
                _, root = worker.archive_model.pack(model, worker.require)
                root.find(".//Clip[@name='Counter']").set(key, value)
                model["project"] = worker.archive_model.tree(root)
                result, _ = convert(req, worker.archive_model.pack(model, worker.require)[0])
                self.assertIn("LAYOUT_UNAVAILABLE", {w["code"] for w in result["warnings"]})
                self.assertNotIn("noteReferences", result["report"].get("audioLayoutSnapshot", {}))

    def test_partial_note_guards(self):
        import sys
        from copy import deepcopy
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveNotes=True))
        h, pack = convert(req, case.partial_note_fixture())
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        picks = snap["noteReferences"][0]["branch"][2][0][2][1][2][0][2]
        self.assertEqual([p[1]["visit"] for p in picks], ["3", "1"])
        picks.append(deepcopy(picks[0]))
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")
        picks.pop()
        picks[0][1]["ordinal"] = "2"
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")
        picks[0][1]["ordinal"] = "0"
        picks[0][1]["offset"] = "NaN"
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_BRANCH")
        picks[0][1]["offset"] = "0.125"
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_REPLAY")
        picks.pop(0)
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_REPLAY")
        for onset, duration in (("0.125", "0.5"), ("0", "0.125")):
            model = worker.archive_model.unpack(case.partial_note_fixture(split=False), worker.require)
            _, root = worker.archive_model.pack(model, worker.require)
            # First case is further shortened at the tail. Second case hides the first event.
            notes = root.find(".//Clip[@name='Counter']/Notes")
            notes[0].attrib.update(time=onset, duration=duration)
            if onset != "0":
                notes[1].set("duration", "0.375")
            model["project"] = worker.archive_model.tree(root)
            h, _ = convert(req, worker.archive_model.pack(model, worker.require)[0])
            self.assertIn("LAYOUT_UNAVAILABLE", {w["code"] for w in h["warnings"]})
            self.assertNotIn("noteReferences", h["report"].get("audioLayoutSnapshot", {}))

    def test_mixed_reference_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveNotes=True))
        h, _ = convert(req, case.mixed_branch_fixture(window="head"))
        self.assertIn("LAYOUT_UNAVAILABLE", {w["code"] for w in h["warnings"]})
        self.assertNotIn("noteReferences", h["report"].get("audioLayoutSnapshot", {}))
        h, pack = convert(req, case.mixed_branch_fixture())
        snap = h["report"]["audioLayoutSnapshot"]
        row, = snap["noteReferences"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        slot = row["branch"][2][0][2][1][2][0]
        self.assertEqual(slot, ["InlineNotes", {"visit": "1"}, []])
        slot[2].append(["Note", {}, []])
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_BRANCH")
        slot[2].clear()
        slot[1]["visit"] = "2"
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")
        slot[1]["visit"] = "0"
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_REPLAY")
        slot[0] = "Notes"
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_BRANCH")

    def test_branched_note_guards(self):
        import sys
        from copy import deepcopy
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveNotes=True))
        h, pack = convert(req, case.branched_note_fixture())
        snap = h["report"]["audioLayoutSnapshot"]
        row, = snap["noteReferences"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        children = row["branch"][2][0][2]
        hidden = deepcopy(children[0])
        hidden[1]["time"] = "9"
        children.append(hidden)
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_BRANCH")
        children.pop()
        children.reverse()
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_REPLAY")
        children.reverse()
        children[0][2].append(["Notes", {}, []])
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_BRANCH")
        children[0][2].clear()
        row["bindings"]["counterNotes"][1] = 1
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_REPLAY")
        del row["bindings"]["counterNotes"]
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_BRANCH")

    def test_uneven_note_branches(self):
        import sys
        from copy import deepcopy
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveNotes=True))
        model = worker.archive_model.unpack(case.branched_note_fixture(), worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        group = root.find(".//Clip/Clips")
        nested = ET.SubElement(group, "Clip", time="0", duration="4")
        inner = ET.SubElement(nested, "Clips", timeUnit="beats")
        inner.append(deepcopy(group[0]))
        model["project"] = worker.archive_model.tree(root)
        h, pack = convert(req, worker.archive_model.pack(model, worker.require)[0])
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        result, daw = convert(back, pack)
        self.assertEqual(result["report"]["restoredNoteReferences"], 3)
        with ZipFile(BytesIO(daw)) as z:
            project = ET.fromstring(z.read("project.xml"))
            self.assertEqual(worker.archive_model.tree(project.find(".//Clip/Clips")),
                             worker.archive_model.tree(group))
        _, again = convert(req, daw)
        with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
            for name in ("session.json", result["report"]["scorePath"]):
                self.assertEqual(before.read(name), after.read(name))
        nested.set("time", "8")
        model["project"] = worker.archive_model.tree(root)
        h, _ = convert(req, worker.archive_model.pack(model, worker.require)[0])
        self.assertIn("LAYOUT_UNAVAILABLE", {w["code"] for w in h["warnings"]})
        self.assertNotIn("noteReferences", h["report"].get("audioLayoutSnapshot", {}))

    def test_parent_note_windows(self):
        for window in ("head", "tail", "loop"):
            for depth, seconds in ((1, False), (2, True)):
                self.check_linked_note_layouts(depth, seconds, window)

    def check_linked_note_layouts(self, depth, seconds, window=None):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        for fmt, forward, cross, mode in product(("ostfp@1.2.0", "ostfp@2.0.0"),
                (False, True), (False, True), ("plain", "trim", "loop")):
            with self.subTest(fmt=fmt, forward=forward, cross=cross, mode=mode, depth=depth,
                              seconds=seconds, window=window):
                data = case.placed_note_fixture(forward=forward, cross=cross, mode=mode,
                                                depth=depth, seconds=seconds, window=window)
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                                                                       resolveNotes=True))
                h, pack = convert(req, data)
                snap = h["report"]["audioLayoutSnapshot"]
                row, = snap["noteReferences"]
                self.assertEqual(row["target"][0], "strip2" if cross else "strip1")
                if window:
                    self.assertEqual(row["leafDuration"], "3")
                    self.assertGreaterEqual(row["visits"], 3 if window == "loop" else 1)
                    if forward and not cross:
                        self.assertEqual(row["source"][1], row["visits"])
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                self.assertEqual(result["report"]["restoredNoteReferences"], 1)
                with ZipFile(BytesIO(data)) as source, ZipFile(BytesIO(daw)) as output:
                    def layout(z):
                        project = ET.fromstring(z.read("project.xml"))
                        key = project.find(".//Notes[@id='sharedNotes']")
                        ref, = project.findall(".//Clip[@reference='sharedNotes']")
                        self.assertEqual(len(ref), 0)
                        parents = {child: node for node in project.iter() for child in node}
                        path = []
                        node = ref
                        while node.tag == "Clip":
                            group = parents[node]
                            path.append((group.get("timeUnit", "beats"), float(node.get("time")),
                                         float(node.get("duration"))))
                            node = parents[group]
                        self.assertEqual(len(path), depth+1)
                        self.assertEqual(path[-1][0], "seconds" if seconds else "beats")
                        self.assertEqual(parents[parents[key]].get("timeUnit", "beats"), path[-1][0])
                        return ([(unit, round(at, 10), round(size, 10)) for unit, at, size in path],
                                [[c.get(k) for k in ("playStart", "loopStart", "loopEnd")]
                                 for c in project.iter("Clip") if c.find("Clips") is not None],
                                [n.attrib for n in key], {k: ref.get(k) for k in
                                ("playStart", "playStop", "loopStart", "loopEnd")})
                    self.assertEqual(layout(source), layout(output))
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for z in (source, output):
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    for name in ("session.json", result["report"]["scorePath"]):
                        self.assertEqual(before.read(name), after.read(name))
                if depth:
                    at = row["parents"][0][0]
                    row["parents"][0][0] = "0"
                    self.failure(back, pack, "unsupported", "LAYOUT_NOTE_REPLAY")
                    row["parents"][0][0] = at
                if window:
                    visits = row["visits"]
                    row["visits"] = 0
                    self.failure(back, pack, "invalid", "LAYOUT_NOTE_PARENT")
                    row["visits"] = visits
                    row["parents"][0][2]["reference"] = "other"
                    self.failure(back, pack, "invalid", "LAYOUT_NOTE_PARENT")
                    continue
                row["cursor"]["playStart"] = "0.25"
                self.failure(back, pack, "unsupported", "LAYOUT_NOTE_REPLAY")
                row["target"] = row["source"]
                self.failure(back, pack, "unsupported", "LAYOUT_NOTE_CONFLICT")

    def test_parent_note_window_guards(self):
        import sys
        from copy import deepcopy
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveNotes=True))
        data = case.placed_note_fixture(depth=1, window="loop")
        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        group = root.find("Arrangement/Lanes/Lanes/Clips")
        neighbor = deepcopy(group[0])
        neighbor.find("Notes").attrib.pop("id")
        neighbor.set("name", "Independent")
        group.insert(2, neighbor)
        model["project"] = worker.archive_model.tree(root)
        h, pack = convert(req, worker.archive_model.pack(model, worker.require)[0])
        snap = h["report"]["audioLayoutSnapshot"]
        row, = snap["noteReferences"]
        count = row["visits"]
        self.assertEqual(count, 3)
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        for wrong in (count-1, count+1):
            row["visits"] = wrong
            self.failure(back, pack, "unsupported", "LAYOUT_NOTE_REPLAY")
        row["visits"] = count
        snap["noteReferences"].append(deepcopy(row))
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_CONFLICT")
        snap["noteReferences"].pop()
        _, daw = convert(back, pack)
        with ZipFile(BytesIO(daw)) as z:
            project = ET.fromstring(z.read("project.xml"))
            self.assertIsNotNone(project.find(".//Clip[@name='Independent']/Notes/Note"))
        _, again = convert(req, daw)
        with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
            self.assertEqual(before.read("session.json"), after.read("session.json"))

    def test_linked_note_guards(self):
        import sys
        from copy import deepcopy
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1")
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960,
                   resolveClipTiming=True, resolveNotes=True))
        trimmed, _ = convert(req, case.shared_note_fixture())
        self.assertNotIn("noteReferences", trimmed["report"].get("audioLayoutSnapshot", {}))
        model = worker.archive_model.unpack(case.linked_note_fixture(), worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        ref = deepcopy(root.find(".//Clip[@reference='sharedNotes']"))
        ref.attrib.update(time="0", duration="2")
        root.findall("Arrangement/Lanes/Lanes/Clips")[1].append(ref)
        model["project"] = worker.archive_model.tree(root)
        h, pack = convert(req, worker.archive_model.pack(model, worker.require)[0])
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        result, daw = convert(back, pack)
        self.assertEqual(result["report"]["restoredNoteReferences"], 2)
        with ZipFile(BytesIO(daw)) as z:
            project = ET.fromstring(z.read("project.xml"))
            self.assertEqual(len(project.findall(".//Clip[@reference='sharedNotes']")), 2)
        refs = snap["noteReferences"]
        refs.append(refs[0])
        self.failure(back, pack, "unsupported", "LAYOUT_NOTE_CONFLICT")
        refs.pop()
        refs[0]["target"][1] = -1
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_POSITION")
        refs[0]["cursor"]["notes"] = []
        self.failure(back, pack, "invalid", "LAYOUT_NOTE_REFERENCE")

    def test_split_note_envelope_layouts(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", gainAutomation=True)
        for fmt, inherited, mode, siblings, last in product(("ostfp@1.2.0", "ostfp@2.0.0"),
                (False, True), ("hold", "linear"), (False, True), (False, True)):
            with self.subTest(fmt=fmt, inherited=inherited, mode=mode, siblings=siblings, last=last):
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                                                                       resolveLaneAutomation=True))
                data = case.split_note_envelope_fixture(inherited=inherited, mode=mode, siblings=siblings, last=last)
                h, pack = convert(req, data)
                snap = h["report"]["audioLayoutSnapshot"]
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                with ZipFile(BytesIO(data)) as source, ZipFile(BytesIO(daw)) as output:
                    def layout(z):
                        lane = ET.fromstring(z.read("project.xml")).find("Arrangement/Lanes/Lanes")
                        return [(g.get("id"), [n.tag for n in g],
                                 [[(c.get("time"), c.get("duration"), [n.attrib for n in c.iter("Note")])
                                   for c in group] for group in g.findall("Clips")],
                                 [p.attrib for p in g.iter("RealPoint")]) for g in lane]
                    self.assertEqual(layout(source), layout(output))
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for z in (source, output):
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    for name in ("session.json", result["report"]["scorePath"]):
                        self.assertEqual(before.read(name), after.read(name))

    def test_note_envelope_layouts(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", gainAutomation=True)
        for fmt, inherited, mode in product(("ostfp@1.2.0", "ostfp@2.0.0"), (False, True), ("hold", "linear")):
            with self.subTest(fmt=fmt, inherited=inherited, mode=mode):
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                                                                       resolveLaneAutomation=True))
                data = case.seconds_automation_fixture(inherited=inherited, mode=mode)
                h, pack = convert(req, data)
                snap = h["report"]["audioLayoutSnapshot"]
                self.assertEqual(snap["groups"], {})
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                self.assertEqual(result["report"]["restoredAudioLayouts"], 0)
                self.assertEqual(result["report"]["restoredNoteEnvelopes"], 1)
                with ZipFile(BytesIO(daw)) as z:
                    lane = ET.fromstring(z.read("project.xml")).find("Arrangement/Lanes/Lanes")
                    self.assertIsNotNone(lane.find("Clips/Clip/Notes/Note"))
                    self.assertEqual(lane.get("timeUnit", "beats"), "beats")
                    self.assertEqual(len(lane.findall("Points")), 2)
                    for curve in lane.findall("Points"):
                        self.assertEqual(curve.get("timeUnit"), "seconds")
                        self.assertEqual([pt.get("time") for pt in curve.findall("RealPoint")], ["0.5", "2.5"])
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    self.assertEqual(before.read("session.json"), after.read("session.json"))
                tree = snap["noteEnvelopes"]["strip1"]
                tree[2][0][2][1][1]["time"] = "0.25"
                self.failure(back, pack, "unsupported", "LAYOUT_AUTOMATION")
                tree[2].append(["Clips", {}, []])
                self.failure(back, pack, "unsupported", "LAYOUT_ENVELOPE")
                snap["noteEnvelopes"] = {"strip3": tree}
                self.failure(back, pack, "invalid", "LAYOUT_CHANNEL")

    def test_track_automation_layouts(self):
        self.check_track_automation_layouts(False)

    def test_nested_track_automation_layouts(self):
        self.check_track_automation_layouts(True)

    def check_track_automation_layouts(self, nested):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", gainAutomation=True)
        for fmt, forward, relative, routed, pan, mode in product(("ostfp@1.2.0", "ostfp@2.0.0"),
                (False, True), (False, True), (False, True), (False, True), ("linear", "hold")):
            with self.subTest(fmt=fmt, forward=forward, relative=relative, routed=routed, pan=pan, mode=mode):
                data = case.track_curve_fixture(forward=forward, relative=relative, routed=routed, pan=pan,
                                                mode=mode, nested=nested)
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                                                                       resolveLaneAutomation=True))
                h, pack = convert(req, data)
                snap = h["report"]["audioLayoutSnapshot"]
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                self.assertEqual(result["report"]["restoredAudioLayouts"], 1)
                with ZipFile(BytesIO(daw)) as z:
                    project = ET.fromstring(z.read("project.xml"))
                    lane = next(l for l in project.findall("Arrangement/Lanes/Lanes")
                                if l.find(".//Clip[@reference='sharedCurves']") is not None)
                    strip = project.find(f"Structure/Track[@id='{lane.get('track')}']/Channel")
                    container = lane
                    if routed:
                        self.assertEqual(result["report"]["restoredNoteEnvelopes"], 1)
                        self.assertEqual(set(snap["noteEnvelopes"]), {"strip1"})
                        container = project.find("Arrangement/Lanes/Lanes")
                        self.assertIsNot(container, lane)
                        self.assertIsNone(lane.find("Points"))
                    if nested:
                        parent = container.find("Lanes[@id='envelopes']")
                        self.assertEqual(parent.get("timeUnit"), "seconds")
                        container = parent.find("Lanes[@id='control']")
                        self.assertNotIn("timeUnit", container.attrib)
                    outer, = container.findall("Points")
                    inner, = lane.findall(".//Lanes[@id='sharedAutomation']/Points")
                    self.assertEqual(outer.find("Target").get("parameter"), strip.find("Pan" if pan else "Volume").get("id"))
                    self.assertEqual(inner.find("Target").get("parameter"), strip.find("Volume" if pan else "Pan").get("id"))
                    self.assertEqual([p.get("time") for p in outer.findall("RealPoint")], ["0", "0.5", "2.5"])
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    self.assertEqual(before.read("session.json"), after.read("session.json"))
                    row = next(r for r in json.loads(before.read("session.json"))["automation"]
                               if r["target"]["parameter"] == ("pan" if pan else "gainDb"))
                    self.assertEqual([p["atTick"] for p in row["points"]],
                                     [0, 960, 2880, 4280] if mode == "linear" else [0, 960, 4280])
                if not routed:
                    group = snap["groups"]["strip3"]
                    if nested:
                        group = next(n for n in group[2] if n[0] == "Lanes")[2][0]
                    curve = next(n for n in group[2] if n[0] == "Points")
                    curve[2][2][1]["time"] = "0.25"
                    self.failure(back, pack, "unsupported", "LAYOUT_AUTOMATION")
                if os.getenv("OSTF_DAWPROJECT_XSD"):
                    from lxml import etree
                    root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                    for source in (data, daw):
                        with ZipFile(BytesIO(source)) as z:
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_shared_automation_layouts(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case

        def layout(source):
            with ZipFile(BytesIO(source)) as z:
                project = ET.fromstring(z.read("project.xml"))
                lane = next(l for l in project.findall("Arrangement/Lanes/Lanes")
                            if l.find(".//Clip[@reference='sharedCurves']") is not None)
                track = lane.attrib.pop("track")
                strip = project.find(f"Structure/Track[@id='{track}']/Channel")
                roles = {strip.find(tag).get("id"): tag for tag in ("Pan", "Volume")}
                for target in lane.iter("Target"):
                    target.set("parameter", roles[target.get("parameter")])
                return worker.archive_model.tree(lane), z.read(lane.find(".//File").get("path"))

        opts = dict(profile="production-daw-v1", gainAutomation=True)
        for fmt, forward, relative, seconds, mode in product(("ostfp@1.2.0", "ostfp@2.0.0"),
                (False, True), (False, True), (False, True), ("linear", "hold")):
            with self.subTest(fmt=fmt, forward=forward, relative=relative, seconds=seconds, mode=mode):
                data = case.mixed_lane_fixture(forward=forward, relative=relative, seconds=seconds, mode=mode)
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                                                                       resolveLaneAutomation=True))
                h, pack = convert(req, data)
                snap = h["report"]["audioLayoutSnapshot"]
                back = dict(source=fmt, target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
                result, daw = convert(back, pack)
                self.assertEqual(result["report"]["restoredAudioLayouts"], 1)
                self.assertEqual(layout(data), layout(daw))
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    self.assertEqual(before.read("session.json"), after.read("session.json"))
                if os.getenv("OSTF_DAWPROJECT_XSD"):
                    from lxml import etree
                    root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                    for source in (data, daw):
                        with ZipFile(BytesIO(source)) as z:
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_trimmed_single_layout_curve(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.mixed_lane_fixture(trim=True, mode="hold")
        for index, role in enumerate(("Pan", "Volume")):
            model = worker.archive_model.unpack(data, worker.require)
            _, root = worker.archive_model.pack(model, worker.require)
            local = root.find(".//Lanes[@id='sharedAutomation']")
            local.remove(local.findall("Points")[1-index])
            model["project"] = worker.archive_model.tree(root)
            source, _ = worker.archive_model.pack(model, worker.require)
            opts = dict(profile="production-daw-v1", gainAutomation=True)
            req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                                                                          resolveLaneAutomation=True))
            h, pack = convert(req, source)
            layout = h["report"]["audioLayoutSnapshot"]
            back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=layout))
            _, daw = convert(back, pack)
            _, again = convert(req, daw)
            with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                original = json.loads(before.read("session.json"))
                restored = json.loads(after.read("session.json"))
                # Static gain without a volume curve passes through linear amplitude.
                if role == "Pan":
                    for left, right in zip(original["channels"], restored["channels"], strict=True):
                        self.assertAlmostEqual(left.pop("gainDb"), right.pop("gainDb"), delta=1e-12)
                self.assertEqual(original, restored)
            target = layout["groups"]["strip3"][2][0][2][0][2][0][2][0][2][0][1]
            self.assertEqual(target["parameter"], role)
            target["parameter"] = "Volume" if role == "Pan" else "Pan"
            self.failure(back, pack, "unsupported", "LAYOUT_TARGET")

    def test_shared_automation_and_warp(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.mixed_lane_fixture(relative=True, seconds=False)
        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        clip = root.find(".//Clip[Audio]")
        audio = clip[0]
        clip.remove(audio)
        clip.attrib.pop("playStart")
        clip.set("contentTimeUnit", "beats")
        warp = ET.SubElement(clip, "Warps", timeUnit="beats", contentTimeUnit="seconds")
        warp.append(audio)
        for at, frame in (("0", "0.125"), ("0.25", "0.25"), ("0.5", "0.625")):
            ET.SubElement(warp, "Warp", time=at, contentTime=frame)
        model["project"] = worker.archive_model.tree(root)
        source, _ = worker.archive_model.pack(model, worker.require)
        opts = dict(profile="production-daw-v1", gainAutomation=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                                                                      splitWarpMarkers=True, resolveLaneAutomation=True))
        h, pack = convert(req, source)
        back = dict(opts, audioLayoutSnapshot=h["report"]["audioLayoutSnapshot"])
        _, daw = convert(dict(source=req["target"], target=worker.DAW, options=back), pack)
        with ZipFile(BytesIO(daw)) as z:
            local = ET.fromstring(z.read("project.xml")).find(".//Lanes[@id='sharedAutomation']")
            self.assertEqual(len(local.findall("Points")), 2)
            self.assertEqual(len(local.findall("Clips/Clip/Warps/Warp")), 3)
        _, again = convert(req, daw)
        with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
            self.assertEqual(before.read("session.json"), after.read("session.json"))
            self.assertEqual([r["sourceFrameCount"] for r in json.loads(after.read("session.json"))["audioRegions"]],
                             [3000, 9000, 3000, 9000])

    def test_shared_automation_layout_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", gainAutomation=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(opts, ppq=960, resolveClipTiming=True,
                                                                      resolveLaneAutomation=True))
        h, pack = convert(req, case.mixed_lane_fixture(relative=True))
        snap = h["report"]["audioLayoutSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(opts, audioLayoutSnapshot=snap))
        lane = snap["groups"]["strip3"]
        curves = lane[2][0][2][0][2][0][2]
        pan, gain = curves[:2]
        self.assertEqual([c[2][0][1]["parameter"] for c in (pan, gain)], ["Pan", "Volume"])
        for attrs, key, value in ((pan[2][2][1], "value", "0.625"), (gain[2][2][1], "value", "-9"),
                                  (pan[2][2][1], "time", "0.5")):
            old = attrs[key]
            attrs[key] = value
            self.failure(back, pack, "unsupported", "LAYOUT_AUTOMATION")
            attrs[key] = old
        for point in pan[2][1:]:
            point[1]["interpolation"] = "hold"
        self.failure(back, pack, "unsupported", "LAYOUT_AUTOMATION")
        pan[2][0][1]["parameter"] = "pan-track1"
        self.failure(back, pack, "unsupported", "LAYOUT_TARGET")

    def test_shared_warp_layouts(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True,
                    splitWarpMarkers=True, resolveLaneAutomation=True)
        for fmt, forward, preserve, mode in product(("ostfp@1.2.0", "ostfp@2.0.0"), (False, True),
                                                    (False, True), ("two", "three", "relative", "trim", "direct")):
            with self.subTest(fmt=fmt, forward=forward, preserve=preserve, mode=mode):
                if mode in ("relative", "trim"):
                    data = case.relative_warp_fixture(forward=forward, trim=mode == "trim")
                else:
                    data = case.shared_warp_fixture(forward=forward, cross=True, markers=mode != "two")
                model = worker.archive_model.unpack(data, worker.require)
                _, root = worker.archive_model.pack(model, worker.require)
                if preserve:
                    root.find(".//Warps/Audio").set("algorithm", "stretch")
                if mode == "direct":
                    root.find(".//Warps").set("id", "sharedMap")
                    root.find(".//Clip[@reference]").attrib.update(reference="sharedMap", duration="0.75")
                model["project"] = worker.archive_model.tree(root)
                source, _ = worker.archive_model.pack(model, worker.require)
                req = dict(source=worker.DAW, target=fmt, options=opts)
                h, pack = convert(req, source)
                back = dict(profile=opts["profile"], audioLayoutSnapshot=h["report"]["audioLayoutSnapshot"])
                result, daw = convert(dict(source=fmt, target=worker.DAW, options=back), pack)
                self.assertEqual(result["report"]["restoredAudioLayouts"], 1)
                def layout(data):
                    with ZipFile(BytesIO(data)) as z:
                        project = ET.fromstring(z.read("project.xml"))
                        lane = next(l for l in project.findall("Arrangement/Lanes/Lanes") if l.find(".//Warps") is not None)
                        lane.attrib.pop("track")
                        return worker.archive_model.tree(lane), z.read(lane.find(".//File").get("path"))
                self.assertEqual(layout(source), layout(daw))
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    self.assertEqual(before.read("session.json"), after.read("session.json"))
                    rows = json.loads(after.read("session.json"))["audioRegions"]
                    self.assertEqual({r["pitchPolicy"] for r in rows}, {"preserve" if preserve else "followRate"})
                if os.getenv("OSTF_DAWPROJECT_XSD"):
                    from lxml import etree
                    root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                    for data in (source, daw):
                        with ZipFile(BytesIO(data)) as z:
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_shared_warp_and_native_layout(self):
        import sys
        from copy import deepcopy
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        model = worker.archive_model.unpack(case.shared_warp_fixture(), worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        source = root.find(".//Clips[@id='sharedAudio']")
        native = ET.SubElement(source, "Clip", time="1.5", duration="0.4",
                               playStart="0.125", contentTimeUnit="seconds")
        native.append(deepcopy(source.find("Clip/Warps/Audio")))
        model["project"] = worker.archive_model.tree(root)
        data, _ = worker.archive_model.pack(model, worker.require)
        opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True, splitWarpMarkers=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=opts)
        h, pack = convert(req, data)
        back = dict(profile=opts["profile"], audioLayoutSnapshot=h["report"]["audioLayoutSnapshot"])
        _, daw = convert(dict(source=req["target"], target=worker.DAW, options=back), pack)
        with ZipFile(BytesIO(daw)) as z:
            lane = ET.fromstring(z.read("project.xml")).find(".//Clips[@id='sharedAudio']")
            self.assertEqual(worker.archive_model.tree(lane), worker.archive_model.tree(source))
        _, again = convert(req, daw)
        with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
            self.assertEqual(before.read("session.json"), after.read("session.json"))
            rows = json.loads(after.read("session.json"))["audioRegions"]
            self.assertEqual([r["playbackMode"] for r in rows], ["fit", "fit", "native"] * 2)
        # At 87.5 BPM, 0.4375 s would be 612.5 ticks at 960 PPQ.
        native.set("duration", "0.4375")
        model["project"] = worker.archive_model.tree(root)
        off_grid, _ = worker.archive_model.pack(model, worker.require)
        self.failure(req, off_grid, "unsupported", "OFF_GRID")

    def test_shared_warp_layout_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True, splitWarpMarkers=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=opts)
        h, pack = convert(req, case.shared_warp_fixture())
        layout = h["report"]["audioLayoutSnapshot"]
        options = dict(profile=opts["profile"], audioLayoutSnapshot=layout, warpSnapshot=h["report"]["warpSnapshot"])
        back = dict(source=req["target"], target=worker.DAW, options=options)
        self.failure(back, pack, "unsupported", "LAYOUT_WARP_CONFLICT")
        del options["warpSnapshot"]
        warp = layout["groups"]["strip3"][2][0][2][0][2][0]
        self.assertEqual(warp[0], "Warps")
        for index, key, value in ((2, "contentTime", "0.4"), (2, "time", "0.2"), (0, "algorithm", "stretch")):
            attrs = warp[2][index][1]
            saved = dict(attrs)
            attrs[key] = value
            self.failure(back, pack, "unsupported", "LAYOUT_REPLAY")
            attrs.clear()
            attrs.update(saved)
        trimmed, pack = convert(req, case.relative_warp_fixture(trim=True))
        options["audioLayoutSnapshot"] = trimmed["report"]["audioLayoutSnapshot"]
        points = options["audioLayoutSnapshot"]["groups"]["strip3"][2][0][2][0][2][0][2]
        points[2][1]["time"] = "0.2"
        self.failure(back, pack, "unsupported", "FRAME_GRID")

    def test_shared_audio_layouts(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True,
                    resolveAudioLoops=True, resolveLaneAutomation=True)
        for fmt, kind, forward, mode in product(("ostfp@1.2.0", "ostfp@2.0.0"), ("Clips", "Lanes"),
                                                (False, True), ("full", "trim", "skip", "reference")):
            with self.subTest(fmt=fmt, kind=kind, forward=forward, mode=mode):
                if mode == "reference":
                    data = case.shared_audio_clock_fixture(kind=kind, forward=forward, reuse=True, stop=True)
                else:
                    data = case.placed_loop_fixture(kind=kind, forward=forward, trim=mode == "trim", skip=mode == "skip")
                req = dict(source=worker.DAW, target=fmt, options=opts)
                h, pack = convert(req, data)
                snapshot = h["report"]["audioLayoutSnapshot"]
                self.assertEqual(snapshot["groups"]["strip3"][0], "Lanes")
                back = dict(profile=opts["profile"], audioLayoutSnapshot=snapshot)
                info, daw = convert(dict(source=fmt, target=worker.DAW, options=back), pack)
                self.assertEqual(info["report"]["restoredAudioLayouts"], 1)
                def layout(source):
                    with ZipFile(BytesIO(source)) as z:
                        tree = ET.fromstring(z.read("project.xml"))
                        group = tree.find(".//" + kind + "[@id='sharedAudio']")
                        lane = next(n for n in tree.findall("Arrangement/Lanes/Lanes") if group in n)
                        self.assertIsNotNone(lane.find(".//Clip[@reference='sharedAudio']"))
                        lane.attrib.pop("track")
                        return worker.archive_model.tree(lane), z.read(lane.find(".//File").get("path"))
                self.assertEqual(layout(data), layout(daw))
                _, again = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(again)) as after:
                    self.assertEqual(before.read("session.json"), after.read("session.json"))
                if os.getenv("OSTF_DAWPROJECT_XSD"):
                    from lxml import etree
                    root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                    for source in (data, daw):
                        with ZipFile(BytesIO(source)) as z:
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_shared_layout_options(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True, resolveAudioLoops=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=opts)
        h, pack = convert(req, case.placed_loop_fixture(trim=True))
        for key, clips, references, loops in ((None, 5, 0, 0), ("audioLoopSnapshot", 2, 0, 2),
                                              ("audioLayoutSnapshot", 1, 1, 1)):
            with self.subTest(key=key):
                back = dict(profile=opts["profile"])
                if key:
                    back[key] = h["report"][key]
                _, daw = convert(dict(source=req["target"], target=worker.DAW, options=back), pack)
                with ZipFile(BytesIO(daw)) as z:
                    tree = ET.fromstring(z.read("project.xml"))
                    self.assertEqual(len(tree.findall(".//Clip[Audio]")), clips)
                    self.assertEqual(len(tree.findall(".//Clip[@reference='sharedAudio']")), references)
                    self.assertEqual(len(tree.findall(".//Clip[@loopStart]")), loops)
                _, replayed = convert(req, daw)
                with ZipFile(BytesIO(pack)) as before, ZipFile(BytesIO(replayed)) as after:
                    self.assertEqual(before.read("session.json"), after.read("session.json"))

    def test_shared_layout_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True, resolveAudioLoops=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=opts)
        h, pack = convert(req, case.placed_loop_fixture(trim=True))
        snapshot = h["report"]["audioLayoutSnapshot"]
        options = dict(profile=opts["profile"], audioLayoutSnapshot=snapshot)
        back = dict(source=req["target"], target=worker.DAW, options=options)
        _, other = convert(req, case.placed_loop_fixture())
        self.failure(back, other, "stale", "LAYOUT_SOURCE")
        options["audioLoopSnapshot"] = h["report"]["audioLoopSnapshot"]
        self.failure(back, pack, "unsupported", "LAYOUT_LOOP_CONFLICT")
        del options["audioLoopSnapshot"]
        lane = snapshot["groups"]["strip3"]
        parent = lane[2][1][2][0][1]
        parent["playStart"] = "0.5"
        self.failure(back, pack, "unsupported", "LAYOUT_REPLAY")
        parent["reference"] = "outside"
        self.failure(back, pack, "unsupported", "LAYOUT_CLIP")
        parent["reference"] = "sharedAudio"
        lane[2][0][1]["track"] = "other"
        self.failure(back, pack, "unsupported", "LAYOUT_CLIP")

    def test_placed_audio_loops(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True, resolveAudioLoops=True,
                    resolveLaneAutomation=True)
        fields = ("startTick", "durationTicks", "sourceStartFrame", "sourceFrameCount", "fadeInTicks", "fadeOutTicks")
        for fmt, kind, forward, cursor in product(("ostfp@1.2.0", "ostfp@2.0.0"), ("Clips", "Lanes"),
                                                  (False, True), ("full", "trim", "skip")):
            with self.subTest(fmt=fmt, kind=kind, forward=forward, cursor=cursor):
                data = case.placed_loop_fixture(kind=kind, forward=forward, trim=cursor=="trim", skip=cursor=="skip")
                req = dict(source=worker.DAW, target=fmt, options=opts)
                h, pack = convert(req, data)
                self.assertEqual(h["report"]["clipTiming"]["placedAudioLoops"], 2)
                snapshot = h["report"]["audioLoopSnapshot"]
                self.assertEqual(sorted(row["playFrame"] for row in snapshot["loops"]),
                                 [3000, {"full": 3000, "trim": 6600, "skip": 4200}[cursor]])
                back = dict(profile=opts["profile"], audioLoopSnapshot=snapshot)
                result, daw = convert(dict(source=fmt, target=worker.DAW, options=back), pack)
                self.assertEqual(result["report"]["restoredAudioLoops"], 2)
                _, again = convert(req, daw)
                _, flat = convert(dict(req, options=dict(opts, resolveAudioLoops=False)), data)
                with ZipFile(BytesIO(data)) as z:
                    wav = z.read(next(n for n in z.namelist() if n.endswith(".wav")))
                with ZipFile(BytesIO(daw)) as z:
                    loops = ET.fromstring(z.read("project.xml")).findall(".//Clip[@loopStart]")
                    self.assertEqual(len(loops), 2)
                    self.assertTrue(all(float(c.get("loopStart")) == .125 and float(c.get("loopEnd")) == .325
                                        for c in loops))
                first = [(960, 384, 3000, 4800, 96, 0), (1344, 384, 3000, 4800, 0, 0)]
                if cursor == "skip":
                    first.extend([(1728, 384, 3000, 4800, 0, 0), (2112, 384, 3000, 4800, 0, 0),
                                  (2496, 144, 3000, 1800, 0, 96)])
                    second = [(4800, 210, 4200, 3600, 0, 48)]
                else:
                    first.append((1728, 72, 3000, 900, 0, 72))
                    second = ([(4800, 70, 6600, 1200, 0, 0), (4870, 140, 3000, 2400, 0, 48)]
                              if cursor == "trim" else [(5280, 280, 3000, 4800, 48, 0), (5560, 140, 3000, 2400, 0, 48)])
                for output in (pack, again, flat):
                    with ZipFile(BytesIO(output)) as z:
                        session = json.loads(z.read("session.json"))
                        asset, = session["assets"]
                        self.assertEqual(z.read(asset["uri"]), wav)
                        self.assertEqual(sorted(tuple(r.get(k, 0) for k in fields) for r in session["audioRegions"]),
                                         first + second)
                if os.getenv("OSTF_DAWPROJECT_XSD"):
                    from lxml import etree
                    root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                    for source in (data, daw):
                        with ZipFile(BytesIO(source)) as z:
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_placed_audio_loop_bounds(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True, resolveAudioLoops=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=opts)
        data = case.placed_loop_fixture(trim=True)
        h, pack = convert(req, data)
        snapshot = h["report"]["audioLoopSnapshot"]
        back = dict(source=req["target"], target=worker.DAW, options=dict(profile=opts["profile"],
                                                                        audioLoopSnapshot=snapshot))
        _, other = convert(req, case.placed_loop_fixture())
        self.failure(back, other, "stale", "LOOP_SOURCE")
        snapshot["loops"][1]["playFrame"] = 6000
        self.failure(back, pack, "unsupported", "LOOP_REPLAY")
        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        root.find(".//Clip[Audio]").set("loopEnd", "0.80001")
        model["project"] = worker.archive_model.tree(root)
        source, _ = worker.archive_model.pack(model, worker.require)
        info, out = convert(req, source)
        self.assertNotIn("audioLoopSnapshot", info["report"])
        self.assertIn("AUDIO_LOOP_SNAPSHOT_UNAVAILABLE", {w["code"] for w in info["warnings"]})
        self.assertEqual(out, convert(dict(req, options=dict(opts, resolveAudioLoops=False)), source)[1])

    def test_placed_loop_tempo_boundary(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        model = worker.archive_model.unpack(case.placed_loop_fixture(), worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        clip = root.find(".//Clip[Audio]")
        clip.attrib.update(time="1.3", duration="0.5")
        model["project"] = worker.archive_model.tree(root)
        data, _ = worker.archive_model.pack(model, worker.require)
        opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True, resolveAudioLoops=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=opts)
        h, pack = convert(req, data)
        back = dict(profile=opts["profile"], audioLoopSnapshot=h["report"]["audioLoopSnapshot"])
        _, restored = convert(dict(source=req["target"], target=worker.DAW, options=back), pack)
        _, again = convert(req, restored)
        for output in (pack, again):
            with ZipFile(BytesIO(output)) as z:
                rows = json.loads(z.read("session.json"))["audioRegions"]
            self.assertEqual([(r["startTick"], r["durationTicks"], r["sourceFrameCount"]) for r in rows[:3]],
                             [(2496, 384, 4800), (2880, 280, 4800), (3160, 140, 2400)])

    def test_partial_placed_loop_snapshot(self):
        import sys
        from copy import deepcopy
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        model = worker.archive_model.unpack(case.placed_loop_fixture(trim=True), worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        group = root.find(".//Clips[@id='sharedAudio']")
        extra = deepcopy(group[0])
        extra.attrib.update(time="1", duration="0.25", loopEnd="0.80001")
        group.append(extra)
        model["project"] = worker.archive_model.tree(root)
        data, _ = worker.archive_model.pack(model, worker.require)
        opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True, resolveAudioLoops=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=opts)
        h, out = convert(req, data)
        report = h["report"]
        self.assertEqual(report["clipTiming"]["placedAudioLoops"], 2)
        self.assertEqual(report["clipTiming"]["unmappedAudioLoops"], 2)
        self.assertIn("AUDIO_LOOP_SNAPSHOT_UNAVAILABLE", {w["code"] for w in h["warnings"]})
        snap = report["audioLoopSnapshot"]
        self.assertEqual([row["firstRegion"] for row in snap["loops"]], [0, 4])
        back = dict(profile=opts["profile"], audioLoopSnapshot=snap)
        result, daw = convert(dict(source=req["target"], target=worker.DAW, options=back), out)
        self.assertEqual(result["report"]["restoredAudioLoops"], 2)
        _, again = convert(req, daw)
        with ZipFile(BytesIO(out)) as before, ZipFile(BytesIO(again)) as after:
            self.assertEqual(json.loads(before.read("session.json"))["audioRegions"],
                             json.loads(after.read("session.json"))["audioRegions"])

    def test_audio_loop_stop_tempo(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True, resolveAudioLoops=True)
        for duration in (True, False):
            model = worker.archive_model.unpack(case.audio_stop_fixture(duration=duration), worker.require)
            _, root = worker.archive_model.pack(model, worker.require)
            clip = root.find(".//Clip[Audio]")
            clip.set("time", "2.6")
            if duration:
                clip.set("duration", "0.8375")
            model["project"] = worker.archive_model.tree(root)
            data, _ = worker.archive_model.pack(model, worker.require)
            _, out = convert(dict(source=worker.DAW, target="ostfp@2.0.0", options=opts), data)
            with ZipFile(BytesIO(out)) as z:
                regions = json.loads(z.read("session.json"))["audioRegions"]
            # At 1.5 s the tempo falls from 120 to 87.5 BPM.
            self.assertEqual([(r["startTick"], r["durationTicks"], r["sourceFrameCount"]) for r in regions[:3]],
                             [(2496, 384, 4800), (2880, 280, 4800), (3160, 140, 2400)])

    def test_audio_loop_stop_bounds(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.audio_stop_fixture()
        req = dict(source=worker.DAW, target="arrangement@1", options=dict(resolveClipTiming=True))
        h, flat = convert(req, data)
        self.assertIn("LOOP_STOP_RESOLVED", {w["code"] for w in h["warnings"]})
        _, root = worker.archive_model.pack(json.loads(flat), worker.require)
        clip = root.find(".//Clip[Audio]")
        self.assertNotIn("playStop", clip.attrib)
        self.assertEqual(float(clip.get("duration")), 1)
        for duration in (True, False):
            with self.assertRaises(worker.Problem) as caught:
                case.audio_stop_fixture(duration=duration, stop="0.1")
            self.assertEqual(caught.exception.code, "PLAY_STOP")

    def test_audio_loop_stops(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True, resolveAudioLoops=True)
        for fmt, seconds, duration in product(("ostfp@1.2.0", "ostfp@2.0.0"), (False, True), (False, True)):
            with self.subTest(fmt=fmt, seconds=seconds, duration=duration):
                data = case.audio_stop_fixture(duration=duration, seconds=seconds)
                archive = dict(source=worker.DAW, target="arrangement@1")
                header, editable = convert(archive, data)
                self.assertNotIn("LOOP_STOP_RESOLVED", {w["code"] for w in header["warnings"]})
                _, original = convert(dict(source="arrangement@1", target=worker.DAW), editable)
                self.assertEqual(worker.archive_model.unpack(original, worker.require), json.loads(editable))
                req = dict(source=worker.DAW, target=fmt, options=opts)
                h, pack = convert(req, data)
                self.assertIn("LOOP_STOP_RESOLVED", {w["code"] for w in h["warnings"]})
                self.assertEqual(h["report"]["clipTiming"]["loopStops"],
                                 [dict(path="project.xml//Clips[3]/Clip[1]", span="duration" if duration else "playStop")])
                back = dict(profile=opts["profile"], audioLoopSnapshot=h["report"]["audioLoopSnapshot"])
                result, daw = convert(dict(source=fmt, target=worker.DAW, options=back), pack)
                self.assertEqual(result["report"]["restoredAudioLoops"], 1)
                _, again = convert(req, daw)
                with ZipFile(BytesIO(data)) as z:
                    wav = z.read(next(n for n in z.namelist() if n.endswith(".wav")))
                for output in (pack, again):
                    with ZipFile(BytesIO(output)) as z:
                        session = json.loads(z.read("session.json"))
                        asset, = session["assets"]
                        self.assertEqual(z.read(asset["uri"]), wav)
                        regions = session["audioRegions"]
                        self.assertEqual(len(regions), 3 if seconds else 4)
                        self.assertEqual([(r["startTick"], r["durationTicks"], r["sourceStartFrame"],
                                           r["sourceFrameCount"]) for r in regions[:3]],
                                         [(480, 384, 2400, 4800), (864, 384, 2400, 4800), (1248, 192, 2400, 2400)])
                if os.getenv("OSTF_DAWPROJECT_XSD"):
                    from lxml import etree
                    root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                    for source in (data, daw):
                        with ZipFile(BytesIO(source)) as z:
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_production_audio_loops(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as mix
        src = mix.fixture(standalone=True)
        _, archive = convert(mix.EXPORT, src)

        def loop(**changes):
            out = BytesIO()
            with ZipFile(BytesIO(archive)) as original, ZipFile(out, "w") as target:
                for name in original.namelist():
                    data = original.read(name)
                    if name == "project.xml":
                        tree = ET.fromstring(data)
                        clip = tree.find(".//Clip[Audio]")
                        clip.attrib.update(loopStart="0.1", loopEnd="0.3", playStart="0.1")
                        clip.attrib.update(changes)
                        tree.find(".//Clip[Notes]").attrib.update(loopStart="0", loopEnd="2")
                        data = ET.tostring(tree, encoding="utf-8")
                    target.writestr(name, data)
            return out.getvalue()

        opts = dict(profile="production-daw-v1", ppq=960, resolveNoteLoops=True, resolveAudioLoops=True)
        for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
            req = dict(source=worker.DAW, target=fmt, options=opts)
            h, pack = convert(req, loop())
            self.assertEqual(h["report"]["expandedAudioLoops"], 1)
            self.assertIn("AUDIO_LOOPS_EXPANDED", {i["code"] for i in h["warnings"]})
            snapshot = h["report"]["noteLoopSnapshot"]
            _, returned = convert(dict(source=fmt, target=worker.DAW,
                                       options=dict(profile=opts["profile"], noteLoopSnapshot=snapshot)), pack)
            audio = h["report"]["audioLoopSnapshot"]
            self.assertEqual(audio, dict(sourceSha256=sha256(pack).hexdigest(), loops=[
                dict(firstRegion=0, count=3, playFrame=2400, startFrame=2400, endFrame=7200)]))
            def outbound(binding):
                return dict(source=fmt, target=worker.DAW,
                            options=dict(profile=opts["profile"], noteLoopSnapshot=snapshot,
                                         audioLoopSnapshot=binding))

            checked, restored = convert(outbound(audio), pack)
            self.assertEqual(checked["report"]["restoredAudioLoops"], 1)
            with ZipFile(BytesIO(restored)) as z:
                clips = ET.fromstring(z.read("project.xml")).findall(".//Clip[Audio]")
                self.assertEqual(len(clips), 2)
                self.assertEqual([float(clips[0].get(k)) for k in (
                    "time", "duration", "playStart", "loopStart", "loopEnd", "fadeInTime", "fadeOutTime")],
                    [0.5, 1, 0.1, 0.1, 0.3, 0.05, 0.1])
            _, repeated = convert(req, restored)
            self.failure(outbound(dict(audio, sourceSha256="0"*64)), pack, "stale", "LOOP_SOURCE")
            self.failure(outbound(dict(audio, loops=audio["loops"]*2)), pack, "invalid", "LOOP_RANGE")
            for change, status, code in [
                    (dict(count=True), "invalid", "LOOP_SNAPSHOT"),
                    (dict(count=4), "unsupported", "LOOP_REGION"),
                    (dict(endFrame=6000), "unsupported", "LOOP_REPLAY"),
                    (dict(playFrame=2401), "unsupported", "LOOP_GRID")]:
                self.failure(outbound(dict(audio, loops=[dict(audio["loops"][0], **change)])), pack, status, code)
            _, replayed = convert(req, returned)
            for raw in (pack, replayed, repeated):
                with ZipFile(BytesIO(raw)) as z, ZipFile(BytesIO(src)) as old:
                    wave, = [k for k in z.namelist() if k.endswith(".wav")]
                    self.assertEqual(z.read(wave), old.read("audio/take.wav"))
                    rows = json.loads(z.read("session.json"))["audioRegions"]
                    self.assertEqual(len(rows), 4)
                    self.assertEqual([(r["startTick"], r["durationTicks"], r["sourceStartFrame"],
                                       r["sourceFrameCount"], r.get("fadeInTicks"), r.get("fadeOutTicks"))
                                      for r in rows[:3]], [(480, 384, 2400, 4800, 48, None),
                                                           (864, 384, 2400, 4800, None, None),
                                                           (1248, 192, 2400, 2400, None, 96)])
        self.failure(dict(req, options=dict(opts, resolveAudioLoops=False)), loop(), "unsupported", "AUDIO_LOOP")
        self.failure(dict(req, options=dict(opts, resolveAudioLoops=1)), loop(), "invalid", "OPTION")
        self.failure(req, loop(loopEnd="0.30001"), "unsupported", "LOOP_GRID")
        self.failure(req, loop(loopEnd="0.301"), "unsupported", "OFF_GRID")
        self.failure(req, loop(loopEnd="0.101"), "limit", "AUDIO_WINDOWS")
        self.failure(req, loop(fadeOutTime="0.25"), "unsupported", "FADE")

    def test_loop_and_comp_tail(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_vocal_comps as case
            import check_daw_note_loops as loops
        req, data = case.loop_tail_fixture()
        meta, archive = convert(req, data)
        self.assertEqual(meta["report"]["extendedClips"], 1)
        self.assertEqual(meta["report"]["noteLoops"], 1)
        back = loops.inbound(worker.CORE)
        h, raw = convert(back, archive)
        self.assertIn("NOTE_LOOPS_EXPANDED", {w["code"] for w in h["warnings"]})
        lead, upper, _ = json.loads(raw)["tracks"]
        active, = [c for c in lead["clips"] if c["enabled"]]
        last = active["notes"][-1]
        self.assertEqual((active["duration"], last["pitch"], last["start"] + last["duration"]),
                         (7680, 64, 7680))
        self.assertEqual([(n["start"], n["duration"], n["pitch"], n["velocity"])
                          for n in upper["clips"][0]["notes"]],
                         [(i * 960, 960, 65, 83) for i in range(8)])
        changed = json.loads(data)
        changed["tracks"][1]["clips"][0]["notes"][-1]["velocity"] = 84
        self.failure(req, json.dumps(changed).encode(), "unsupported", "LOOP_MISMATCH")
        req["options"]["noteLoopTicks"] = {"alt": 960}
        self.failure(req, data, "unsupported", "LOOP_CLIP_TAIL")

    def test_daw_note_loops(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_daw_note_loops as case
        case.check()
        data = case.fixture()
        req = case.export(data)
        _, archive = convert(req, data)
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            back = case.inbound(fmt)
            h, score = convert(back, archive)
            self.assertIn("NOTE_LOOPS_EXPANDED", {w["code"] for w in h["warnings"]})
            case.verify(score, fmt)
            if fmt != worker.CORE:
                back["options"].pop("resolveNoteLoops")
                self.failure(back, archive, "unsupported", "CLIP")
        for field, value in (("pitch", 68), ("velocity", 1), ("duration", 479), ("channel", 2)):
            changed = json.loads(data)
            changed["tracks"][1]["clips"][0]["notes"][-1][field] = value
            raw = json.dumps(changed).encode()
            self.failure(case.export(raw), raw, "unsupported", "LOOP_MISMATCH")
        for period in (False, 0, -1, 4801, 1.5):
            req["options"]["noteLoopTicks"] = {"insert": period}
            self.failure(req, data, "invalid", "LOOP_PERIOD")
        req["options"]["noteLoopTicks"] = {"missing": 960}
        self.failure(req, data, "invalid", "LOOP_TARGET")

    def test_daw_mixed_loop_windows(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_daw_note_loops as case
        raw = json.loads(case.fixture())
        raw["tracks"][0]["clips"].append(dict(id="intro", start=0, duration=2400, notes=[
            dict(id=f"intro{i}", start=t, duration=240, pitch=60 if i else 55, velocity=90)
            for i, t in enumerate((0, 720, 1680))]))
        data = json.dumps(raw).encode()
        req = case.export(data)
        window = dict(startTick=480, periodTicks=960)
        req["options"]["noteLoopTicks"]["intro"] = window
        _, daw = convert(req, data)
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            h, score = convert(case.inbound(fmt), daw)
            snapshot = h["report"]["noteLoopWindowSnapshot"]
            self.assertCountEqual(list(snapshot["noteLoopTicks"].values()), [window, 1920])
            restore = case.export(score, fmt, ("t1", "t2"), None)
            restore["options"]["noteLoopSnapshot"] = snapshot
            info, repeated = convert(restore, score)
            self.assertEqual(info["report"]["noteLoops"], 2)
            again, _ = convert(case.inbound(fmt), repeated)
            self.assertEqual(again["report"]["noteLoopWindowSnapshot"]["noteLoopTicks"], snapshot["noteLoopTicks"])
        window["unknown"] = 1
        self.failure(req, data, "invalid", "LOOP_WINDOW")

    def test_daw_pickup_loop(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        raw = case.fixture(pickup=True)
        route = dict(case.EXPORT, options=dict(profile="production-daw-v1", noteLoopTicks={"c01": 960}))
        inbound = dict(case.IMPORT, options=dict(case.IMPORT["options"], resolveNoteLoops=True))
        first, daw = convert(route, raw)
        self.assertEqual(first["report"]["noteLoops"], 1)
        with ZipFile(BytesIO(raw)) as z:
            wav = z.read("audio/take.wav")
            regions = json.loads(z.read("session.json"))["audioRegions"]
        for _ in range(2):
            with ZipFile(BytesIO(daw)) as z:
                from xml.etree import ElementTree
                loop = ElementTree.fromstring(z.read("project.xml")).find(".//Clip[@loopStart]")
                self.assertEqual((loop.get("loopStart"), loop.get("loopEnd")), ("0.5", "1.5"))
                if os.getenv("OSTF_DAWPROJECT_XSD"):
                    from lxml import etree
                    root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                    for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                        etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))
            meta, package = convert(inbound, daw)
            snap = meta["report"]["noteLoopWindowSnapshot"]
            self.assertNotIn("noteLoopSnapshot", meta["report"])
            with ZipFile(BytesIO(package)) as z:
                session = json.loads(z.read("session.json"))
                self.assertEqual(z.read(session["assets"][0]["uri"]), wav)
                for before, after in zip(regions, session["audioRegions"], strict=True):
                    for key in ("startTick", "durationTicks", "sourceStartFrame", "sourceFrameCount", "mute"):
                        self.assertEqual(before[key], after[key])
                clip = json.loads(z.read("score.ostf"))["tracks"][0]["clips"][1]
                self.assertEqual([(clip["start"]+n["start"], n["pitch"]) for n in clip["notes"]],
                                 [(3360, 55), (4080, 61), (5040, 61), (6000, 61)])
            self.assertEqual(snap["noteLoopTicks"], {clip["id"]: dict(startTick=480, periodTicks=960)})
            req = dict(case.EXPORT, options=dict(profile="production-daw-v1", noteLoopSnapshot=snap))
            _, daw = convert(req, package)
            self.failure(req, package+b" ", "stale", "LOOP_SOURCE")
        for start, period, status, code in [(True, 960, "invalid", "LOOP_WINDOW"),
                                            (-1, 960, "invalid", "LOOP_WINDOW"),
                                            (480, 2881, "invalid", "LOOP_PERIOD"),
                                            (0, 960, "unsupported", "LOOP_MISMATCH")]:
            snap["noteLoopTicks"][clip["id"]] = dict(startTick=start, periodTicks=period)
            self.failure(req, package, status, code)

    def test_daw_loop_snapshot(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_daw_note_loops as case
        raw = case.fixture()
        _, data = convert(case.export(raw), raw)
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            header, score = convert(case.inbound(fmt), data)
            snapshot = header["report"]["noteLoopSnapshot"]
            self.assertEqual(snapshot["sourceSha256"], sha256(score).hexdigest())
            req = case.export(score, fmt, ("t1", "t2"), None)
            opts = req["options"]
            opts["noteLoopSnapshot"] = snapshot
            h, restored = convert(req, score)
            self.assertEqual(h["options"], opts)
            self.assertEqual(h["report"]["noteLoops"], 1)
            self.assertEqual(case.mix.root(restored).find(".//Clip[@loopEnd]").get("loopEnd"), "2.0")
            self.failure(req, score+b" ", "stale", "LOOP_SOURCE")
            opts["noteLoopTicks"] = snapshot["noteLoopTicks"]
            self.failure(req, score, "invalid", "LOOP_SNAPSHOT")
            del opts["noteLoopTicks"]
            opts["noteLoopSnapshot"] = dict(snapshot, noteLoopTicks={"missing": 1})
            self.assertEqual(self.failure(req, score, "invalid", "LOOP_TARGET"),
                             "/options/noteLoopSnapshot/noteLoopTicks")
            _, (stale, body) = replay(frame(dict(req, op="preview",
                                                 options=dict(opts, noteLoopSnapshot=snapshot)), score)
                                      + frame(dict(req, op="acceptLoss"), score))
            self.assertEqual((stale["status"], body), ("stale", b""))

        # A nonzero left edge cannot be reconstructed by a zero-origin tick period.
        model = worker.archive_model.unpack(data, worker.require)
        _, tree = worker.archive_model.pack(model, worker.require)
        tree.find(".//Clip[@loopEnd]").set("loopStart", "0.5")
        model["project"] = worker.archive_model.tree(tree)
        offset, _ = worker.archive_model.pack(model, worker.require)
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            h, _ = convert(case.inbound(fmt), offset)
            self.assertNotIn("noteLoopSnapshot", h["report"])
            window = h["report"]["noteLoopWindowSnapshot"]
            self.assertEqual(list(window["noteLoopTicks"].values()), [dict(startTick=480, periodTicks=1440)])

        # A loop ending beyond the clip still cannot be restored.
        tree.find(".//Clip[@loopEnd]").set("loopEnd", "6.0")
        model["project"] = worker.archive_model.tree(tree)
        displaced, _ = worker.archive_model.pack(model, worker.require)
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            h, _ = convert(case.inbound(fmt), displaced)
            self.assertNotIn("noteLoopSnapshot", h["report"])
            self.assertNotIn("noteLoopWindowSnapshot", h["report"])
            self.assertIn("NOTE_LOOP_SNAPSHOT_UNAVAILABLE", {w["code"] for w in h["warnings"]})

        # Playback begins in the middle of the held note. Keep the audible
        # suffix on pass one and truncate the final pass at the clip end.
        tree.find(".//Clip[@loopEnd]").attrib.update(loopEnd="2.0", playStart="0.75")
        model["project"] = worker.archive_model.tree(tree)
        cursor, _ = worker.archive_model.pack(model, worker.require)
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            req = case.inbound(fmt)
            h, raw = convert(req, cursor)
            snap = h["report"]["noteLoopCursorSnapshot"]
            self.assertEqual(list(snap["noteLoopTicks"].values()),
                             [dict(startTick=480, periodTicks=1440, playTick=720)])
            restore = case.export(raw, fmt, ("t1", "t2"), None)
            restore["options"]["noteLoopSnapshot"] = snap
            _, restored = convert(restore, raw)
            node = case.mix.root(restored).find(".//Clip[@loopEnd]")
            self.assertEqual(node.get("playStart"), "0.75")
            self.assertEqual(len(node.find("Notes")), 1)
            again, _ = convert(req, restored)
            self.assertEqual(again["report"]["noteLoopCursorSnapshot"]["noteLoopTicks"], snap["noteLoopTicks"])
            self.failure(restore, raw+b" ", "stale", "LOOP_SOURCE")
            self.assertNotIn("noteLoopWindowSnapshot", h["report"])
            self.assertNotIn("noteLoopSnapshot", h["report"])
            if fmt != worker.CORE:
                with ZipFile(BytesIO(raw)) as archive:
                    raw = archive.read("score.ostf")
            notes = json.loads(raw)["tracks"][1]["clips"][0]["notes"]
            self.assertEqual([(n["start"], n["duration"]) for n in notes],
                             [(0, 1200), (1200, 1440), (2640, 1440), (4080, 720)])

        tree.find(".//Clip[@loopEnd]").set("duration", "2.25")
        model["project"] = worker.archive_model.tree(tree)
        short, _ = worker.archive_model.pack(model, worker.require)
        h, _ = convert(case.inbound(worker.CORE), short)
        self.assertNotIn("noteLoopCursorSnapshot", h["report"])
        self.assertIn("NOTE_LOOP_SNAPSHOT_UNAVAILABLE", {w["code"] for w in h["warnings"]})

    def test_nested_seconds_parent_bounds(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        src = case.nested_seconds_fixture(score_only=True, routed=True)
        model = worker.archive_model.unpack(src, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        first, second = root.find("Arrangement/Lanes/Lanes/Clips")[:2]
        first.set("duration", "0.75")
        second.set("playStart", "0.5")
        req = dict(source=worker.DAW, target=worker.CORE, options=dict(profile="score-daw-v1", ppq=960))

        def packed():
            model["project"] = worker.archive_model.tree(root)
            return worker.archive_model.pack(model, worker.require)[0]

        _, raw = convert(req, packed())
        # The second parent hides 0.5 beat (480 ticks), but the first
        # 0.25 s of that gap is already silent (350 ticks at 87.5 bpm).
        clips = json.loads(raw)["tracks"][1]["clips"]
        self.assertEqual([(c["start"], c["duration"], c["notes"][0]["duration"]) for c in clips
                          if c.get("name") == "Local phrase"], [(2400, 240, 240), (3840, 920, 590)])
        inner = first.find("Clips/Clip")
        inner.set("playStop", "0.5")
        with self.assertRaises(worker.Problem) as invalid:
            packed()
        self.assertEqual(invalid.exception.code, "PLAY_STOP")
        inner.set("playStop", "1.25")
        del inner.attrib["contentTimeUnit"]
        with self.assertRaises(worker.Problem) as ambiguous:
            packed()
        self.assertEqual(ambiguous.exception.code, "NESTED_CLOCK")

    def test_direct_second_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        source = case.direct_seconds_fixture(shared=True)
        req = dict(source=worker.DAW, target="arrangement@1")
        _, editable = convert(req, source)
        self.assertEqual(json.loads(editable), worker.archive_model.unpack(source, worker.require))
        self.failure(dict(req, options=dict(resolveClipTiming=True)), source, "unsupported", "RESOLVE_NOTES")
        self.failure(dict(req, options=dict(resolveNotes=True)), source, "unsupported", "RESOLVE_CLIP_TIMING")
        model = json.loads(editable)
        _, root = worker.archive_model.pack(model, worker.require)
        lane = root.find("Arrangement/Lanes/Lanes")
        notes = lane.find("Notes")
        lane.remove(notes)
        clip = lane.find("Clips/Clip")
        del clip.attrib["reference"]
        lane.find("Clips").set("timeUnit", "beats")
        clip.set("contentTimeUnit", "beats")
        ET.SubElement(clip, "Lanes").append(notes)
        model["project"] = worker.archive_model.tree(root)
        _, nested = convert(dict(source="arrangement@1", target=worker.DAW), json.dumps(model).encode())
        h, _ = convert(dict(req, options=dict(resolveClipTiming=True, resolveNotes=True)), nested)
        self.assertEqual(h["report"]["clipTiming"]["secondNotes"]["nested"], 1)

    def test_direct_second_notes(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
            from check_score_daw import projection
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            core = fmt == worker.CORE
            profile = "score-daw-v1" if core else "production-daw-v1"
            opts = dict(profile=profile, ppq=960)
            if not core:
                opts.update(resolveClipTiming=True, resolveNotes=True)
            req = dict(source=worker.DAW, target=fmt, options=opts)
            for shared in (False, True):
                source = case.direct_seconds_fixture(score_only=core, shared=shared)
                h, out = convert(req, source)
                counts = h["report"]["secondNotes"]
                self.assertEqual((counts["lanes"], counts["notes"], counts["references"]),
                                 (1, 1 + int(shared), int(shared)))
                self.assertIn("NOTE_SECONDS_RESOLVED", {w["code"] for w in h["warnings"]})
                raw = out
                if not core:
                    with ZipFile(BytesIO(out)) as z:
                        raw = z.read("score.ostf")
                clips = json.loads(raw)["tracks"][0]["clips"]
                gates = sorted((c["start"] + n["start"], n["duration"]) for c in clips for n in c["notes"])
                self.assertEqual(gates, [(2640, 415), (4560, 350)][:1+int(shared)])
                _, daw = convert(dict(source=fmt, target=worker.DAW, options=dict(profile=profile)), out)
                _, again = convert(req, daw)
                if core:
                    self.assertEqual(projection(out), projection(again))
                else:
                    case.verify(out, again)
                if os.getenv("OSTF_DAWPROJECT_XSD"):
                    from lxml import etree
                    root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                    for data in (source, daw):
                        with ZipFile(BytesIO(data)) as z:
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))
    def test_daw_second_notes(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
            from check_score_daw import projection
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            core = fmt == worker.CORE
            profile = "score-daw-v1" if core else "production-daw-v1"
            opts = dict(profile=profile, ppq=960)
            if not core:
                opts.update(resolveClipTiming=True, resolveNotes=True)
            req = dict(source=worker.DAW, target=fmt, options=opts)
            for placement in ("beats", "seconds"):
                for loop in (False, True):
                    source = case.seconds_gate_fixture(score_only=core, placement=placement, loop=loop)
                    h, out = convert(req, source)
                    counts = h["report"]["secondNotes"]
                    self.assertEqual((counts["clips"], counts["notes"], counts["loops"], counts["references"]),
                                     (2, 6 if loop else 2, 2 if loop else 0, 1))
                    self.assertIn("NOTE_SECONDS_RESOLVED", {w["code"] for w in h["warnings"]})
                    raw = out
                    if not core:
                        with ZipFile(BytesIO(out)) as z:
                            raw = z.read("score.ostf")
                    first, second = json.loads(raw)["tracks"][0]["clips"]
                    self.assertEqual((first["start"], first["duration"]), (2160, 1245))
                    self.assertEqual((second["start"], second["duration"]), (4560, 1050))
                    def gates(c):
                        return [(n["start"], n["duration"]) for n in c["notes"]]
                    count = 3 if loop else 1
                    self.assertEqual(gates(first), [(0, 480), (480, 415), (895, 350)][:count])
                    self.assertEqual(gates(second), [(0, 350), (350, 350), (700, 350)][:count])
                    _, daw = convert(dict(source=fmt, target=worker.DAW, options=dict(profile=profile)), out)
                    _, again = convert(req, daw)
                    if core:
                        self.assertEqual(projection(out), projection(again))
                    else:
                        case.verify(out, again)
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for data in (source, daw):
                            with ZipFile(BytesIO(data)) as z:
                                for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                    etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_daw_second_note_inheritance(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        source = case.seconds_gate_fixture(score_only=True, placement="beats")
        model = worker.archive_model.unpack(source, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        group = root.find("Arrangement/Lanes/Lanes/Clips")
        first, second = group[:2]
        del first.find("Notes").attrib["timeUnit"]
        for clip in (first, second):
            del clip.attrib["playStart"]
            del clip.attrib["playStop"]
            clip.set("duration", "1")
        group[:2] = [second, first]
        model["project"] = worker.archive_model.tree(root)
        data, _ = worker.archive_model.pack(model, worker.require)
        req = dict(source=worker.DAW, target=worker.CORE, options=dict(profile="score-daw-v1", ppq=960))
        h, out = convert(req, data)
        self.assertEqual(h["report"]["secondNotes"]["references"], 1)
        self.assertEqual([c["notes"][0]["duration"] for c in json.loads(out)["tracks"][0]["clips"]], [350, 480])
        archive = dict(source=worker.DAW, target="arrangement@1")
        _, editable = convert(archive, data)
        _, restored = convert(dict(source="arrangement@1", target=worker.DAW), editable)
        self.assertEqual(worker.archive_model.unpack(restored, worker.require), model)
        self.failure(dict(archive, options=dict(resolveClipTiming=True)), data, "unsupported", "RESOLVE_NOTES")
        self.failure(dict(archive, options=dict(resolveNotes=True)), data, "unsupported", "RESOLVE_CLIP_TIMING")
        req = dict(source=worker.DAW, target="ostfp@2.0.0",
                   options=dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True))
        self.failure(req, case.seconds_gate_fixture(), "unsupported", "RESOLVE_NOTES")

    def test_daw_second_note_limits(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        source = case.seconds_gate_fixture(score_only=True, placement="beats", loop=True)
        model = worker.archive_model.unpack(source, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        first = root.find(".//Clip[Notes]")
        req = dict(source=worker.DAW, target=worker.CORE, options=dict(profile="score-daw-v1", ppq=960))
        def pack():
            model["project"] = worker.archive_model.tree(root)
            return worker.archive_model.pack(model, worker.require)[0]
        first.set("loopEnd", "0.00001")
        self.failure(req, pack(), "limit", "EXPANSION")
        first.set("loopEnd", "0.25")
        first.set("playStart", "0.125")
        first.set("duration", "0.5")
        _, out = convert(req, pack())
        clip = json.loads(out)["tracks"][0]["clips"][0]
        self.assertEqual([(n["start"], n["duration"]) for n in clip["notes"]], [(0, 240), (240, 240)])
        first.find("Notes").set("timeUnit", "beats")
        with self.assertRaises(worker.Problem) as conflict:
            pack()
        self.assertEqual(conflict.exception.code, "NOTE_SECONDS_CLOCK")

    def test_shared_second_lane_loops(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        src = case.shared_list_fixture(score_only=True, kind="lane")
        model = worker.archive_model.unpack(src, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        parent = root.find(".//Clip[@reference='sharedTop']")
        parent.attrib.update(duration="0.5", playStart="2", loopStart="2", loopEnd="2.25")

        def packed():
            model["project"] = worker.archive_model.tree(root)
            return worker.archive_model.pack(model, worker.require)[0]

        source = packed()
        archive = dict(source=worker.DAW, target="arrangement@1")
        _, editable = convert(archive, source)
        _, restored = convert(dict(source="arrangement@1", target=worker.DAW), editable)
        self.assertEqual(worker.archive_model.unpack(restored, worker.require), model)
        self.failure(dict(archive, options=dict(resolveClipTiming=True)), source, "unsupported", "RESOLVE_NOTES")
        req = dict(source=worker.DAW, target=worker.CORE, options=dict(profile="score-daw-v1", ppq=960))
        h, raw = convert(req, source)
        gates = [(c["start"] + n["start"], n["duration"])
                 for c in json.loads(raw)["tracks"][0]["clips"] for n in c["notes"]]
        self.assertEqual(sorted(gates), [(2640, 415), (6725, 235), (6965, 235)])
        self.assertEqual(h["report"]["secondNotes"]["nested"], 2)
        parent.set("loopEnd", "2.000001")
        self.failure(req, packed(), "limit", "EXPANSION")

    def test_mixed_pan_clocks(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
            common = dict(profile="production-daw-v1", gainAutomation=True)
            back = dict(source=fmt, target=worker.DAW, options=common)
            for local, beat in ((False, False), (True, False), (True, True)):
                for inherited in (False, True):
                    raw = case.mixed_pan_fixture(local=local, inherited=inherited, beat=beat)
                    opts = dict(common, ppq=960, resolveClipTiming=True, resolveLaneAutomation=True)
                    req = dict(source=worker.DAW, target=fmt, options=opts)
                    error = "AUTOMATION_SHAPE" if local else "INTERPOLATION"
                    self.failure(req, raw, "unsupported", error)
                    option = "linearizeLocalPan" if local else "linearizeMixedPan"
                    other = "linearizeMixedPan" if local else "linearizeLocalPan"
                    self.failure(dict(req, options=dict(opts, **{other: True})), raw, "unsupported", error)
                    opts[option] = True
                    h, pack = convert(req, raw)
                    code = "LOCAL_PAN_LINEARIZED" if local else "PAN_LINEARIZED"
                    warning, = [w for w in h["warnings"] if w["code"] == code]
                    self.assertEqual(warning["parameter"], "curvePan")
                    self.assertIn("Points", warning["path"])
                    self.assertEqual(h["report"]["linearizedPanChannels"], [warning["channelId"]])
                    self.assertIn("held segments in mixed pan curves", h["report"]["notPreserved"])
                    _, daw = convert(back, pack)
                    del opts[option]
                    h, again = convert(req, daw)
                    self.assertNotIn("linearizedPanChannels", h["report"])
                    case.verify(pack, again)
                    with ZipFile(BytesIO(pack)) as z, ZipFile(BytesIO(again)) as replayed:
                        rows = json.loads(z.read("session.json"))["automation"]
                        self.assertEqual(rows, json.loads(replayed.read("session.json"))["automation"])
                    pan, = [r for r in rows if r["target"]["parameter"] == "pan"]
                    self.assertEqual(pan["interpolation"], "linear")
                    self.assertEqual(pan["target"]["channelId"], warning["channelId"])
                    if not local:
                        self.assertEqual(pan["points"], [dict(atTick=960, value=-.75), dict(atTick=4280, value=.75)])
                    else:
                        peak = [p["atTick"] for p in pan["points"] if p["value"] == .5]
                        self.assertEqual(peak, [2640, 5520] if beat else [3230, 5850])
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        schema = etree.XMLSchema(etree.parse(str(Path(os.environ["OSTF_DAWPROJECT_XSD"])/"Project.xsd")))
                        for source in (raw, daw):
                            with ZipFile(BytesIO(source)) as z:
                                schema.assertValid(etree.fromstring(z.read("project.xml")))

    def test_mixed_pan_scope(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.mixed_pan_fixture(local=True)
        opts = dict(profile="production-daw-v1", gainAutomation=True, ppq=960, resolveClipTiming=True,
                    linearizeLocalPan=1)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=opts)
        self.failure(req, data, "invalid", "OPTION")
        opts["linearizeLocalPan"] = True
        self.failure(req, data, "unsupported", "RESOLVE_LANE_AUTOMATION")
        opts.update(resolveLaneAutomation=True, linearizeMixedPan=True)
        for local in (False, True):
            raw = case.mixed_pan_fixture(local=local)
            model = worker.archive_model.unpack(raw, worker.require)
            _, root = worker.archive_model.pack(model, worker.require)
            root.find(".//Points[@unit='decibel']/RealPoint").set("interpolation", "hold")
            model["project"] = worker.archive_model.tree(root)
            self.failure(req, worker.archive_model.pack(model, worker.require)[0], "unsupported",
                         "AUTOMATION_SHAPE" if local else "INTERPOLATION")
        for mode in ("hold", "linear"):
            h, _ = convert(req, case.local_seconds_fixture(mode=mode))
            self.assertNotIn("linearizedPanChannels", h["report"])

    def test_local_seconds_passes(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.local_seconds_fixture(mode="hold")
        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        first, repeat = root.find("Arrangement/Lanes/Lanes").findall("Clips")[-1]
        first.set("enable", "false")
        repeat.attrib.update(duration="1.5", playStart="1.125", loopStart="1.125", loopEnd="2.125")
        opts = dict(resolveClipTiming=True, resolveLaneAutomation=True)
        req = dict(source=worker.DAW, target="arrangement@1", options=opts)

        def packed():
            model["project"] = worker.archive_model.tree(root)
            return worker.archive_model.pack(model, worker.require)[0]

        source = packed()
        h, flat = convert(req, source)
        info = h["report"]["clipTiming"]
        self.assertEqual(info["secondsAutomation"]["localWindows"], 4)
        self.assertEqual((info["disabledPanWindows"], info["disabledVolumeWindows"]), (1, 1))
        _, result = worker.archive_model.pack(json.loads(flat), worker.require)
        for curve in result.iter("Points"):
            ticks = [round(float(p.get("time"))*960) for p in curve.findall("RealPoint")]
            self.assertEqual(ticks, [0, 4800, 5120, 5760, 6080, 6240])
        _, editable = convert(dict(source=worker.DAW, target="arrangement@1"), source)
        _, saved = convert(dict(source="arrangement@1", target=worker.DAW), editable)
        self.assertEqual(worker.archive_model.unpack(saved, worker.require), model)
        for point in first.iter("RealPoint"):
            point.set("interpolation", "linear")
        self.failure(req, packed(), "unsupported", "AUTOMATION_JUMP")
        repeat.set("loopEnd", "1.125001")
        self.failure(req, packed(), "limit", "EXPANSION")

    def test_local_seconds_automation(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
            opts = dict(profile="production-daw-v1", gainAutomation=True)
            req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True, resolveLaneAutomation=True))
            back = dict(source=fmt, target=worker.DAW, options=opts)
            for inherited in (False, True):
                for mode in ("hold", "linear"):
                    data = case.local_seconds_fixture(inherited=inherited, mode=mode)
                    h, pack = convert(req, data)
                    counts = h["report"]["clipTiming"]["secondsAutomation"]
                    self.assertEqual(counts, dict(curves=2, points=6, inserted=2 if mode == "linear" else 0,
                                                  localCurves=2, localWindows=4))
                    self.assertIn("AUTOMATION_SECONDS_RESOLVED", {w["code"] for w in h["warnings"]})
                    _, daw = convert(back, pack)
                    _, again = convert(req, daw)
                    case.verify(pack, again)
                    for output in (pack, again):
                        with ZipFile(BytesIO(output)) as z:
                            rows = json.loads(z.read("session.json"))["automation"]
                        curves = {r["target"]["parameter"]: [(p["atTick"], p["value"]) for p in r["points"]]
                                  for r in rows}
                        for key, base, peak, mid in (("pan", -.25, .5, .25), ("gainDb", -6, -12, -10)):
                            expected = [(0, base), (1920, base)]
                            if mode == "linear":
                                expected.append((2880, mid))
                            expected.extend([(3230, peak), (3580, base), (4800, base),
                                             (5850, peak), (6200, base), (6720, base)])
                            self.assertEqual(curves[key], expected)
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        schema = etree.XMLSchema(etree.parse(str(Path(os.environ["OSTF_DAWPROJECT_XSD"])/"Project.xsd")))
                        for source in (data, daw):
                            with ZipFile(BytesIO(source)) as z:
                                schema.assertValid(etree.fromstring(z.read("project.xml")))

    def test_seconds_automation(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
            opts = dict(profile="production-daw-v1", gainAutomation=True)
            req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True))
            back = dict(source=fmt, target=worker.DAW, options=opts)
            for inherited in (False, True):
                for mode in ("hold", "linear"):
                    data = case.seconds_automation_fixture(inherited=inherited, mode=mode)
                    h, pack = convert(req, data)
                    counts = h["report"]["clipTiming"]["secondsAutomation"]
                    self.assertEqual(counts, dict(curves=2, points=4, inserted=2 if mode == "linear" else 0))
                    self.assertIn("AUTOMATION_SECONDS_RESOLVED", {w["code"] for w in h["warnings"]})
                    _, daw = convert(back, pack)
                    _, again = convert(req, daw)
                    case.verify(pack, again)
                    for output in (pack, again):
                        with ZipFile(BytesIO(output)) as z:
                            rows = json.loads(z.read("session.json"))["automation"]
                        curves = {r["target"]["parameter"]: [(p["atTick"], p["value"]) for p in r["points"]]
                                  for r in rows}
                        mid = mode == "linear"
                        self.assertEqual(curves["pan"], [(960, -.75)] + ([(2880, 0)] if mid else []) + [(4280, .75)])
                        self.assertEqual(curves["gainDb"], [(960, -12)] + ([(2880, -6)] if mid else []) + [(4280, 0)])
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        schema = etree.XMLSchema(etree.parse(str(Path(os.environ["OSTF_DAWPROJECT_XSD"])/"Project.xsd")))
                        for source in (data, daw):
                            with ZipFile(BytesIO(source)) as z:
                                schema.assertValid(etree.fromstring(z.read("project.xml")))

    def test_seconds_automation_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.seconds_automation_fixture(inherited=False)
        archive = dict(source=worker.DAW, target="arrangement@1")
        _, editable = convert(archive, data)
        _, saved = convert(dict(source="arrangement@1", target=worker.DAW), editable)
        self.assertEqual(worker.archive_model.unpack(saved, worker.require),
                         worker.archive_model.unpack(data, worker.require))
        h, flat = convert(dict(archive, options=dict(resolveClipTiming=True)), data)
        self.assertEqual(h["report"]["clipTiming"]["secondsAutomation"]["inserted"], 2)
        _, resolved = worker.archive_model.pack(json.loads(flat), worker.require)
        self.assertEqual([c.get("timeUnit") for c in resolved.iter("Points")], ["beats", "beats"])
        opts = dict(profile="production-daw-v1", ppq=960, gainAutomation=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=opts)
        self.failure(req, data, "unsupported", "RESOLVE_CLIP_TIMING")
        opts["resolveClipTiming"] = True
        model = json.loads(editable)
        _, root = worker.archive_model.pack(model, worker.require)
        curve = root.find(".//Points")

        def packed():
            model["project"] = worker.archive_model.tree(root)
            return worker.archive_model.pack(model, worker.require)[0]

        curve[1].set("time", "0.50001")
        self.failure(req, packed(), "unsupported", "OFF_GRID")
        curve[1].set("time", "0.5")
        curve[1].set("interpolation", "hold")
        self.failure(req, packed(), "unsupported", "INTERPOLATION")
        curve[1].set("interpolation", "linear")
        curve[1].set("time", "1.5")
        h, _ = convert(req, packed())
        self.assertEqual(h["report"]["clipTiming"]["secondsAutomation"]["inserted"], 1)
        lane = root.find("Arrangement/Lanes/Lanes")
        lane.remove(curve)
        parent = ET.SubElement(lane.find("Clips"), "Clip", time="1", duration="4")
        ET.SubElement(parent, "Lanes").append(curve)
        self.failure(req, packed(), "unsupported", "LANE_CONTENT")
        opts["resolveLaneAutomation"] = True
        self.failure(req, packed(), "unsupported", "AUTOMATION_SHAPE")

    def test_seconds_automation_routing(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.seconds_automation_fixture(inherited=False)
        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        top = root.find("Arrangement/Lanes")
        lane = top.find("Lanes")
        for curve in lane.findall("Points"):
            lane.remove(curve)
            top.append(curve)
        model["project"] = worker.archive_model.tree(root)
        routed = worker.archive_model.pack(model, worker.require)[0]
        opts = dict(profile="production-daw-v1", ppq=960, gainAutomation=True,
                    resolveClipTiming=True, resolveLaneAutomation=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=opts)
        h, out = convert(req, routed)
        self.assertIn("AUTOMATION_ROUTED", {w["code"] for w in h["warnings"]})
        with ZipFile(BytesIO(out)) as z, ZipFile(BytesIO(convert(req, data)[1])) as other:
            self.assertEqual(json.loads(z.read("session.json"))["automation"],
                             json.loads(other.read("session.json"))["automation"])

    def test_mixed_seconds_containers(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", gainAutomation=True)
        for fmt, forward, relative, seconds, mode in product(("ostfp@1.2.0", "ostfp@2.0.0"),
                (False, True), (False, True), (False, True), ("linear", "hold")):
            with self.subTest(fmt=fmt, forward=forward, relative=relative, seconds=seconds, mode=mode):
                source = case.mixed_lane_fixture(forward=forward, relative=relative, seconds=seconds, mode=mode)
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                                                                       resolveLaneAutomation=True))
                with ZipFile(BytesIO(source)) as z:
                    wav = z.read(next(n for n in z.namelist() if n.endswith(".wav")))
                h, out = convert(req, source)
                self.assertEqual(h["report"].get("splitLaneReferences", 0), int(not relative))
                _, daw = convert(dict(source=fmt, target=worker.DAW, options=opts), out)
                _, again = convert(req, daw)
                with ZipFile(BytesIO(out)) as before, ZipFile(BytesIO(again)) as after:
                    self.assertEqual(json.loads(before.read("session.json"))["automation"],
                                     json.loads(after.read("session.json"))["automation"])
                origin = 5500 if relative else 5280
                expected = ([(1440, 960, 12000), (origin+350, 700, 12000)] if seconds else
                            [(1200, 480, 6000), (origin+240, 480, 8229)])
                for pack in (out, again):
                    with ZipFile(BytesIO(pack)) as z:
                        session = json.loads(z.read("session.json"))
                        asset, = session["assets"]
                        self.assertEqual(z.read(asset["uri"]), wav)
                    regions = session["audioRegions"]
                    self.assertEqual(sorted((r["startTick"], r["durationTicks"], r["sourceFrameCount"])
                                            for r in regions), expected)
                    self.assertEqual({(r["channelId"], r["sourceStartFrame"]) for r in regions}, {("strip3", 3000)})
                    curves = {r["target"]["parameter"]: r for r in session["automation"]}
                    for name, peak in (("pan", .5), ("gainDb", -12)):
                        curve = curves[name]
                        self.assertEqual(curve["target"]["channelId"], "strip3")
                        self.assertEqual(curve["interpolation"], "linear" if mode == "linear" else "step")
                        self.assertEqual([p["atTick"] for p in curve["points"] if p["value"] == peak],
                                         [2400, origin+1050])
                if os.getenv("OSTF_DAWPROJECT_XSD"):
                    from lxml import etree
                    root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                    for data in (source, daw):
                        with ZipFile(BytesIO(data)) as z:
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_mixed_seconds_bounds(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        opts = dict(profile="production-daw-v1", gainAutomation=True, ppq=960, resolveClipTiming=True,
                    resolveLaneAutomation=True)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=opts)
        self.failure(req, case.mixed_lane_fixture(trim=True), "unsupported", "AUTOMATION_JUMP")
        _, out = convert(req, case.mixed_lane_fixture(trim=True, mode="hold"))
        with ZipFile(BytesIO(out)) as z:
            last = json.loads(z.read("session.json"))["audioRegions"][-1]
        self.assertEqual((last["startTick"], last["durationTicks"], last["sourceStartFrame"],
                          last["sourceFrameCount"]), (4800, 630, 4200, 10800))
        data = case.mixed_lane_fixture(relative=True)
        model = worker.archive_model.unpack(data, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        clip = root.find(".//Clips[@id='sharedCurves']/Clip")
        del clip.attrib["duration"]
        model["project"] = worker.archive_model.tree(root)
        _, bounded = convert(req, worker.archive_model.pack(model, worker.require)[0])
        # Input hashes and thus manifest project IDs differ.
        with ZipFile(BytesIO(bounded)) as a, ZipFile(BytesIO(convert(req, data)[1])) as b:
            for name in ("session.json", "score.ostf"):
                self.assertEqual(a.read(name), b.read(name))
        clip.set("playStop", "0")
        model["project"] = worker.archive_model.tree(root)
        self.failure(dict(source="arrangement@1", target=worker.DAW),
                     json.dumps(model).encode(), "invalid", "PLAY_STOP")

    def test_mixed_seconds_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.mixed_lane_fixture(relative=True, forward=True)
        req = dict(source=worker.DAW, target="arrangement@1")
        _, editable = convert(req, data)
        model = json.loads(editable)
        self.assertEqual(model, worker.archive_model.unpack(data, worker.require))
        self.failure(dict(req, options=dict(resolveClipTiming=True)), data, "unsupported", "LANE_CONTENT")
        result, _ = convert(dict(req, options=dict(resolveClipTiming=True, resolveLaneAutomation=True)), data)
        self.assertEqual(result["report"]["clipTiming"]["secondsAutomation"]["localWindows"], 4)
        _, root = worker.archive_model.pack(model, worker.require)
        clip = root.find(".//Clips[@id='sharedCurves']/Clip")
        original = dict(clip.attrib)
        clip.attrib.update(loopStart="0", loopEnd="2")
        model["project"] = worker.archive_model.tree(root)
        looped = worker.archive_model.pack(model, worker.require)[0]
        resolve = dict(req, options=dict(resolveClipTiming=True, resolveLaneAutomation=True))
        self.failure(resolve, looped, "unsupported", "AUTOMATION_JUMP")
        clip.set("loopEnd", "4")
        model["project"] = worker.archive_model.tree(root)
        report, _ = convert(resolve, worker.archive_model.pack(model, worker.require)[0])
        self.assertEqual(report["report"]["clipTiming"]["loopStops"][0]["span"], "duration")
        for changes, code in ((dict(fadeInTime="0.125"), "FADE_CLOCK"),
                              (dict(contentTimeUnit="seconds"), "NESTED_CLOCK")):
            clip.attrib = dict(original, **changes)
            model["project"] = worker.archive_model.tree(root)
            self.failure(dict(source="arrangement@1", target=worker.DAW),
                         json.dumps(model).encode(), "unsupported", code)

    def test_shared_curve_placements(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        for fmt, forward, inherited, mode in product(("ostfp@1.2.0", "ostfp@2.0.0"), (False, True),
                                                     (False, True), ("linear", "hold")):
            with self.subTest(fmt=fmt, forward=forward, inherited=inherited, mode=mode):
                source = case.shared_curve_fixture(forward=forward, inherited=inherited, mode=mode)
                opts = dict(profile="production-daw-v1", gainAutomation=True)
                req = dict(source=worker.DAW, target=fmt, options=dict(opts, ppq=960, resolveClipTiming=True,
                                                                       resolveLaneAutomation=True))
                h, out = convert(req, source)
                self.assertEqual(h["report"]["splitLaneReferences"], 1)
                _, daw = convert(dict(source=fmt, target=worker.DAW, options=opts), out)
                _, again = convert(req, daw)
                case.verify(out, again)
                for pack in (out, again):
                    with ZipFile(BytesIO(pack)) as z:
                        curves = json.loads(z.read("session.json"))["automation"]
                    self.assertEqual(len(curves), 2)
                    for curve in curves:
                        self.assertEqual(curve["interpolation"], "linear" if mode == "linear" else "step")
                        base, peak = {"pan": (-.25, .5), "gainDb": (-6, -12)}[curve["target"]["parameter"]]
                        self.assertEqual([(p["atTick"], p["value"]) for p in curve["points"]],
                                         [(t, peak if t in (2400, 6330) else base)
                                          for t in (0, 960, 2400, 2880, 4280, 5280, 6330, 6680, 7200)])
                if os.getenv("OSTF_DAWPROJECT_XSD"):
                    from lxml import etree
                    root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                    for data in (source, daw):
                        with ZipFile(BytesIO(data)) as z:
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_relative_warp_frame_grid(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        # The trim intersects the two-point line at frame 8333 + 1/3.
        source = case.relative_warp_fixture(trim=True, markers=False)
        opts = dict(profile="production-daw-v1", resolveClipTiming=True, ppq=960)
        self.failure(dict(source=worker.DAW, target="ostfp@2.0.0", options=opts),
                     source, "unsupported", "FRAME_GRID")
        _, editable = convert(dict(source=worker.DAW, target="arrangement@1"), source)
        self.assertEqual(json.loads(editable), worker.archive_model.unpack(source, worker.require))

    def test_relative_warp_passes(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        model = worker.archive_model.unpack(case.relative_warp_fixture(), worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        clip = root.find(".//Clip[Warps]")
        clip.attrib.update(loopStart="0", loopEnd="0.75", duration="0.45")
        model["project"] = worker.archive_model.tree(root)
        with_stop, _ = worker.archive_model.pack(model, worker.require)
        del clip.attrib["playStop"]
        model["project"] = worker.archive_model.tree(root)
        data, _ = worker.archive_model.pack(model, worker.require)
        opts = dict(profile="production-daw-v1", resolveClipTiming=True, splitWarpMarkers=True, ppq=960)
        req = dict(source=worker.DAW, target="ostfp@2.0.0", options=opts)
        h, out = convert(req, data)
        stop_report, stop_out = convert(req, with_stop)
        self.assertIn("LOOP_STOP_RESOLVED", {w["code"] for w in stop_report["warnings"]})
        with ZipFile(BytesIO(out)) as before, ZipFile(BytesIO(stop_out)) as after:
            self.assertEqual(before.read("session.json"), after.read("session.json"))
        self.assertEqual(h["report"]["clipTiming"]["relativeWarpWindows"], 3)
        with ZipFile(BytesIO(out)) as z:
            regions = json.loads(z.read("session.json"))["audioRegions"]
        self.assertEqual([(r["startTick"], r["durationTicks"], r["sourceStartFrame"], r["sourceFrameCount"])
                          for r in regions], [(960, 240, 3000, 6000), (1200, 480, 9000, 6000),
                                              (1680, 144, 3000, 3600), (5500, 240, 3000, 6000),
                                              (5740, 390, 9000, 4875)])

    def test_relative_warp_bounds(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.relative_warp_fixture(trim=True, forward=True)
        req = dict(source=worker.DAW, target="arrangement@1")
        h, editable = convert(req, data)
        model = json.loads(editable)
        self.assertEqual(model, worker.archive_model.unpack(data, worker.require))
        self.assertNotIn("RELATIVE_WARPS_RESOLVED", {w["code"] for w in h["warnings"]})
        export = dict(source="arrangement@1", target=worker.DAW)
        _, restored = convert(export, editable)
        self.assertEqual(worker.archive_model.unpack(restored, worker.require), model)
        report, _ = convert(dict(req, options=dict(resolveClipTiming=True)), data)
        self.assertIn("RELATIVE_WARPS_RESOLVED", {w["code"] for w in report["warnings"]})
        _, root = worker.archive_model.pack(model, worker.require)
        clip = root.find(".//Clip[Warps]")
        clip.set("playStop", "0.8")
        model["project"] = worker.archive_model.tree(root)
        self.failure(export, json.dumps(model).encode(), "invalid", "WARP_COVERAGE")
        clip.set("playStop", "0.75")
        clip.find("Warps/Warp").set("time", "0.25")
        model["project"] = worker.archive_model.tree(root)
        self.failure(export, json.dumps(model).encode(), "invalid", "WARP_ORDER")

    def test_relative_warp_placements(self):
        self._warp_placements(relative=True)

    def test_seconds_warp_placements(self):
        self._warp_placements(relative=False)

    def _warp_placements(self, relative):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        variants = [(c, m, False) for c, m in product((False, True), repeat=2)]
        if relative:
            variants.append((False, True, True))
        for fmt, forward, (cross, markers, trim) in product(("ostfp@1.2.0", "ostfp@2.0.0"), (False, True), variants):
            with self.subTest(fmt=fmt, forward=forward, cross=cross, markers=markers, trim=trim):
                source = (case.relative_warp_fixture(forward=forward, cross=cross, markers=markers, trim=trim)
                          if relative else case.shared_warp_fixture(forward=forward, cross=cross, markers=markers))
                with ZipFile(BytesIO(source)) as z:
                    original = z.read(next(n for n in z.namelist() if n.endswith(".wav")))
                opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True,
                            resolveLaneAutomation=True, splitWarpMarkers=markers)
                req = dict(source=worker.DAW, target=fmt, options=opts)
                h, out = convert(req, source)
                if relative:
                    self.assertEqual(h["report"]["clipTiming"]["relativeWarpWindows"], 2)
                    self.assertIn("RELATIVE_WARPS_RESOLVED", {w["code"] for w in h["warnings"]})
                else:
                    self.assertEqual(h["report"]["splitLaneReferences"], 1)
                options = dict(profile=opts["profile"])
                if markers:
                    options["warpSnapshot"] = h["report"]["warpSnapshot"]
                report, daw = convert(dict(source=fmt, target=worker.DAW, options=options), out)
                if markers:
                    self.assertEqual(report["report"]["restoredWarps"], 1 if trim else 2)
                _, again = convert(req, daw)
                starts = (2640, 6120) if cross else (960, 5280)
                spans = [(0, 240, 3000, 6000), (240, 480, 9000, 6000)] if markers else [(0, 720, 3000, 12000)]
                expected = [(start+d, ticks, frame, count) for start in starts for d, ticks, frame, count in spans]
                if relative:
                    second = 6725 if cross else 5500
                    expected = expected[:len(spans)]
                    if trim:
                        expected.append((4800, 352, 10000, 4400))
                    elif markers:
                        expected.extend([(second, 240, 3000, 6000), (second+240, 432, 9000, 5400)])
                    else:
                        expected.append((second, 672, 3000, 11200))
                for pack in (out, again):
                    with ZipFile(BytesIO(pack)) as z:
                        session = json.loads(z.read("session.json"))
                        asset, = session["assets"]
                        self.assertEqual(z.read(asset["uri"]), original)
                        self.assertEqual(sorted((r["startTick"], r["durationTicks"], r["sourceStartFrame"],
                                                 r["sourceFrameCount"]) for r in session["audioRegions"]), expected)
                if os.getenv("OSTF_DAWPROJECT_XSD"):
                    from lxml import etree
                    root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                    for data in (source, daw):
                        with ZipFile(BytesIO(data)) as z:
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_shared_placement_archive(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        archive = dict(source=worker.DAW, target="arrangement@1")
        for source in (case.shared_warp_fixture(cross=True), case.shared_curve_fixture(forward=True)):
            h, editable = convert(archive, source)
            self.assertNotIn("splitLaneReferences", h["report"]["clipTiming"])
            self.assertEqual(json.loads(editable), worker.archive_model.unpack(source, worker.require))
            _, restored = convert(dict(source="arrangement@1", target=worker.DAW), editable)
            self.assertEqual(worker.archive_model.unpack(restored, worker.require), json.loads(editable))
            req = dict(archive, options=dict(resolveClipTiming=True, resolveLaneAutomation=True))
            resolved, _ = convert(req, source)
            self.assertEqual(resolved["report"]["clipTiming"]["splitLaneReferences"], 1)
            self.assertIn("LANE_REFERENCES_SPLIT", {w["code"] for w in resolved["warnings"]})
        self.failure(dict(archive, options=dict(resolveClipTiming=True)),
                     case.shared_curve_fixture(), "unsupported", "LANE_CONTENT")

    def test_seconds_warp_bounds(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.shared_warp_fixture()
        _, editable = convert(dict(source=worker.DAW, target="arrangement@1"), data)
        model = json.loads(editable)
        _, root = worker.archive_model.pack(model, worker.require)
        clip = root.find(".//Clip[Warps]")
        export = dict(source="arrangement@1", target=worker.DAW)
        del clip.attrib["contentTimeUnit"]
        model["project"] = worker.archive_model.tree(root)
        self.failure(export, json.dumps(model).encode(), "unsupported", "AMBIGUOUS_CLOCK")
        clip.set("contentTimeUnit", "beats")
        del clip.attrib["playStop"]
        model["project"] = worker.archive_model.tree(root)
        self.failure(export, json.dumps(model).encode(), "invalid", "WARP_COVERAGE")

    def test_shared_audio_clocks(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
            from check_score_daw import projection
        opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True, resolveLaneAutomation=True)
        fields = ("startTick", "durationTicks", "sourceStartFrame", "sourceFrameCount", "fadeInTicks", "fadeOutTicks")
        for kind, forward, stop, trim in product(("Clips", "Lanes"), (False, True), (False, True), (False, True)):
            source = case.shared_audio_clock_fixture(kind=kind, forward=forward, stop=stop, trim=trim)
            with ZipFile(BytesIO(source)) as z:
                original = z.read(next(n for n in z.namelist() if n.endswith(".wav")))
            first = (960, 480, 3000, 6000, 96, 96) if stop else (960, 840, 3000, 10500, 96, 96)
            second = (5280, 350, 3000, 6000, 48, 48) if stop else (5280, 420, 3000, 7200, 48, 48)
            if trim:
                second = (4800, 140, 6600, 2400, 0, 48) if stop else (4800, 210, 6600, 3600, 0, 48)
            for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
                req = dict(source=worker.DAW, target=fmt, options=opts)
                h, out = convert(req, source)
                self.assertEqual(h["report"]["splitLaneReferences"], 1)
                self.assertIn("LANE_REFERENCES_SPLIT", {w["code"] for w in h["warnings"]})
                _, daw = convert(dict(case.EXPORT, source=fmt), out)
                _, again = convert(req, daw)
                with ZipFile(BytesIO(out)) as before, ZipFile(BytesIO(again)) as after:
                    self.assertEqual(projection(before.read("score.ostf")), projection(after.read("score.ostf")))
                for pack in (out, again):
                    with ZipFile(BytesIO(pack)) as z:
                        session = json.loads(z.read("session.json"))
                        asset, = session["assets"]
                        self.assertEqual(z.read(asset["uri"]), original)
                        regions = session["audioRegions"]
                        self.assertEqual({r["sourceAssetId"] for r in regions}, {asset["id"]})
                        self.assertEqual(sorted(tuple(r.get(k, 0) for k in fields) for r in regions), [first, second])
                if os.getenv("OSTF_DAWPROJECT_XSD"):
                    from lxml import etree
                    root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                    for data in (source, daw):
                        with ZipFile(BytesIO(data)) as z:
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_shared_audio_source_references(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        for forward in (False, True):
            data = case.shared_audio_clock_fixture(kind="Lanes", forward=forward, reuse=True)
            opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True, resolveLaneAutomation=True)
            for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
                req = dict(source=worker.DAW, target=fmt, options=opts)
                h, out = convert(req, data)
                self.assertEqual(h["report"]["clipTiming"]["audioReferences"], 2)
                _, daw = convert(dict(case.EXPORT, source=fmt), out)
                _, again = convert(req, daw)
                for pack in (out, again):
                    with ZipFile(BytesIO(pack)) as z:
                        session = json.loads(z.read("session.json"))
                        asset, = session["assets"]
                        regions = session["audioRegions"]
                        self.assertEqual({r["sourceAssetId"] for r in regions}, {asset["id"]})
                        fields = ("startTick", "durationTicks", "sourceStartFrame", "sourceFrameCount")
                        self.assertEqual(sorted(tuple(r[k] for k in fields) for r in regions),
                                         [(960, 840, 3000, 10500), (1920, 840, 6000, 10500),
                                          (5280, 420, 3000, 7200), (5760, 420, 6000, 7200)])

    def test_shared_audio_clock_bounds(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.shared_audio_clock_fixture(stop=True)
        archive = dict(source=worker.DAW, target="arrangement@1")
        _, editable = convert(archive, data)
        _, saved = convert(dict(source="arrangement@1", target=worker.DAW), editable)
        self.assertEqual(worker.archive_model.unpack(saved, worker.require), json.loads(editable))
        model = json.loads(editable)
        _, root = worker.archive_model.pack(model, worker.require)
        clip = root.find(".//Clips[@id='sharedAudio']/Clip")
        del clip.attrib["duration"]
        model["project"] = worker.archive_model.tree(root)
        h, flat = convert(dict(archive, options=dict(resolveClipTiming=True)),
                          worker.archive_model.pack(model, worker.require)[0])
        self.assertEqual(h["report"]["clipTiming"]["splitLaneReferences"], 1)
        _, resolved = worker.archive_model.pack(json.loads(flat), worker.require)
        spans = sorted(round(float(c.attrib["duration"])*960) for c in resolved.findall(".//Clip[Audio]"))
        self.assertEqual(spans, [350, 480])
        clip.set("playStop", "0.125")
        model["project"] = worker.archive_model.tree(root)
        self.failure(dict(source="arrangement@1", target=worker.DAW), json.dumps(model).encode(),
                     "invalid", "PLAY_STOP")

    def test_shared_lane_clock_limits(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        src = case.shared_clock_fixture(score_only=True, forward=True)
        model = worker.archive_model.unpack(src, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        lane = root.find("Arrangement/Lanes/Lanes")
        placements = lane.find("Clips")
        ET.SubElement(placements, "Clip", reference="clockSource", time="9", duration="3",
                      contentTimeUnit="seconds")
        model["project"] = worker.archive_model.tree(root)
        src = worker.archive_model.pack(model, worker.require)[0]
        archive = dict(source=worker.DAW, target="arrangement@1")
        h, editable = convert(archive, src)
        self.assertNotIn("LANE_REFERENCES_SPLIT", {w["code"] for w in h["warnings"]})
        _, restored = convert(dict(source="arrangement@1", target=worker.DAW), editable)
        self.assertEqual(worker.archive_model.unpack(restored, worker.require), model)
        h, _ = convert(dict(archive, options=dict(resolveClipTiming=True, resolveNotes=True)), src)
        self.assertEqual(h["report"]["clipTiming"]["splitLaneReferences"], 2)
        req = dict(source=worker.DAW, target=worker.CORE, options=dict(profile="score-daw-v1", ppq=960))
        h, out = convert(req, src)
        clips = json.loads(out)["tracks"][0]["clips"]
        self.assertEqual(sorted((c["start"]+n["start"], n["duration"]) for c in clips for n in c["notes"]),
                         [(2640, 415), (6120, 240), (10565, 350)])
        self.assertEqual(h["report"]["splitLaneReferences"], 2)
        for i in range(181):
            ET.SubElement(placements, "Clip", reference="clockSource", time=str(20+i), duration="1")
            ET.SubElement(lane.find("Notes"), "Note", time=str(5+i), duration=".25", channel="0", key="62")
        model["project"] = worker.archive_model.tree(root)
        self.failure(dict(source="arrangement@1", target=worker.DAW), json.dumps(model).encode(),
                     "limit", "EXPANSION")

    def test_nested_lane_references(self):
        import sys
        from itertools import product
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
            from check_score_daw import projection
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            core = fmt == worker.CORE
            profile = "score-daw-v1" if core else "production-daw-v1"
            opts = dict(profile=profile, ppq=960)
            if not core:
                opts.update(resolveClipTiming=True, resolveNotes=True, resolveLaneAutomation=True)
            req = dict(source=worker.DAW, target=fmt, options=opts)
            for forward, inner, repeat in product((False, True), repeat=3):
                with self.subTest(fmt=fmt, forward=forward, inner=inner, repeat=repeat):
                    source = case.nested_reference_fixture(score_only=core, forward=forward,
                                                           inner_forward=inner, repeat=repeat)
                    h, out = convert(req, source)
                    self.assertEqual(h["report"]["splitLaneReferences"], 2)
                    self.assertIn("LANE_REFERENCES_SPLIT", {w["code"] for w in h["warnings"]})
                    raw = out
                    if not core:
                        with ZipFile(BytesIO(out)) as z:
                            raw = z.read("score.ostf")
                    clips = json.loads(raw)["tracks"][0]["clips"]
                    gates = sorted((c["start"] + n["start"], n["duration"]) for c in clips for n in c["notes"])
                    expected = [(2160, 480), (4560, 350), (7800, 240), (9312, 240)]
                    if repeat:
                        expected.append((11640, 240))
                    self.assertEqual(gates, expected)
                    _, daw = convert(dict(source=fmt, target=worker.DAW, options=dict(profile=profile)), out)
                    _, again = convert(req, daw)
                    if core:
                        self.assertEqual(projection(out), projection(again))
                    else:
                        case.verify(out, again)
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for data in (source, daw):
                            with ZipFile(BytesIO(data)) as z:
                                for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                    etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_nested_lane_reference_limits(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.nested_reference_fixture(forward=True, inner_forward=True)
        archive = dict(source=worker.DAW, target="arrangement@1")
        h, editable = convert(archive, data)
        self.assertNotIn("LANE_REFERENCES_SPLIT", {w["code"] for w in h["warnings"]})
        export = dict(source="arrangement@1", target=worker.DAW)
        _, restored = convert(export, editable)
        model = json.loads(editable)
        self.assertEqual(worker.archive_model.unpack(restored, worker.require), model)
        _, root = worker.archive_model.pack(model, worker.require)
        group = root.find(".//Clips[@id='sharedList']")
        repeated = group.find("Clip[@reference]")
        repeated.set("reference", "sharedList")
        model["project"] = worker.archive_model.tree(root)
        self.failure(export, json.dumps(model).encode(), "invalid", "CLIP_CYCLE")
        repeated.set("reference", "sharedNotes")
        notes = group.find("Clip/Notes")
        for i in range(185):
            ET.SubElement(notes, "Note", time=str(3+i), duration=".25", channel="0", key="64")
            ET.SubElement(group, "Clip", time=str(210+i), duration="0.5", reference="sharedNotes")
        model["project"] = worker.archive_model.tree(root)
        self.failure(export, json.dumps(model).encode(), "limit", "EXPANSION")

    def test_shared_lane_clocks(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
            from check_score_daw import projection
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            core = fmt == worker.CORE
            profile = "score-daw-v1" if core else "production-daw-v1"
            opts = dict(profile=profile, ppq=960)
            if not core:
                opts.update(resolveClipTiming=True, resolveNotes=True, resolveLaneAutomation=True)
            req = dict(source=worker.DAW, target=fmt, options=opts)
            for kind in ("Notes", "Clips", "Lanes"):
                for forward in (False, True):
                    source = case.shared_clock_fixture(score_only=core, kind=kind, forward=forward)
                    h, out = convert(req, source)
                    self.assertEqual(h["report"]["splitLaneReferences"], 1)
                    self.assertIn("LANE_REFERENCES_SPLIT", {w["code"] for w in h["warnings"]})
                    raw = out
                    if not core:
                        with ZipFile(BytesIO(out)) as z:
                            raw = z.read("score.ostf")
                    clips = json.loads(raw)["tracks"][0]["clips"]
                    gates = sorted((c["start"] + n["start"], n["duration"]) for c in clips for n in c["notes"])
                    expected = [(2640, 415), (6120, 240)]
                    self.assertEqual(gates, expected)
                    _, daw = convert(dict(source=fmt, target=worker.DAW, options=dict(profile=profile)), out)
                    _, again = convert(req, daw)
                    if core:
                        self.assertEqual(projection(out), projection(again))
                    else:
                        case.verify(out, again)
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for data in (source, daw):
                            with ZipFile(BytesIO(data)) as z:
                                for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                    etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_lane_clock_inheritance(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
            from check_score_daw import projection
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            core = fmt == worker.CORE
            profile = "score-daw-v1" if core else "production-daw-v1"
            opts = dict(profile=profile, ppq=960)
            if not core:
                opts.update(resolveClipTiming=True, resolveNotes=True)
            req = dict(source=worker.DAW, target=fmt, options=opts)
            for kind in ("seconds", "beats", "lane"):
                for outer in (False, True):
                    source = case.lane_clock_fixture(score_only=core, kind=kind, outer=outer)
                    h, out = convert(req, source)
                    self.assertEqual(h["report"]["secondsLanes"], 2 if outer else 1)
                    self.assertIn("LANE_SECONDS_RESOLVED", {w["code"] for w in h["warnings"]})
                    raw = out
                    if not core:
                        with ZipFile(BytesIO(out)) as z:
                            raw = z.read("score.ostf")
                    clips = json.loads(raw)["tracks"][0]["clips"]
                    gates = sorted((c["start"] + n["start"], n["duration"]) for c in clips for n in c["notes"])
                    expected = [(2640, 415)] if kind == "lane" else [(2160, 480), (4560, 350)]
                    self.assertEqual(gates, expected)
                    _, daw = convert(dict(source=fmt, target=worker.DAW, options=dict(profile=profile)), out)
                    _, again = convert(req, daw)
                    if core:
                        self.assertEqual(projection(out), projection(again))
                    else:
                        case.verify(out, again)
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for data in (source, daw):
                            with ZipFile(BytesIO(data)) as z:
                                for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                    etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_lane_clock_guards(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        data = case.lane_clock_fixture(outer=True)
        archive = dict(source=worker.DAW, target="arrangement@1")
        _, editable = convert(archive, data)
        _, saved = convert(dict(source="arrangement@1", target=worker.DAW), editable)
        self.assertEqual(worker.archive_model.unpack(saved, worker.require),
                         worker.archive_model.unpack(data, worker.require))
        self.failure(dict(archive, options=dict(resolveNotes=True)), data, "unsupported", "RESOLVE_CLIP_TIMING")
        h, _ = convert(dict(archive, options=dict(resolveClipTiming=True, resolveNotes=True)), data)
        self.assertEqual(h["report"]["clipTiming"]["secondsLanes"], 2)
        self.failure(dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(profile="production-daw-v1")),
                     data, "unsupported", "RESOLVE_CLIP_TIMING")

        opts = dict(normalizeAudio=True, resolveClipTiming=True, resolveNotes=True)
        h, _ = convert(dict(archive, options=opts), data)
        self.assertEqual(h["report"]["clipTiming"]["secondsLanes"], 2)
        model = json.loads(editable)
        _, root = worker.archive_model.pack(model, worker.require)
        lane = root.find("Arrangement/Lanes/Lanes")
        group = lane.find("Clips")
        group.set("id", "inherited")
        ref = ET.SubElement(lane, "Clips", timeUnit="beats")
        ET.SubElement(ref, "Clip", reference="inherited", time="8", duration="4")
        model["project"] = worker.archive_model.tree(root)
        _, shared = convert(dict(source="arrangement@1", target=worker.DAW), json.dumps(model).encode())
        _, reopened = convert(archive, shared)
        self.assertEqual(json.loads(reopened), model)
        lane.remove(ref)
        group[0].find("Notes").set("timeUnit", "beats")
        model["project"] = worker.archive_model.tree(root)
        self.failure(dict(source="arrangement@1", target=worker.DAW), json.dumps(model).encode(),
                     "unsupported", "NOTE_SECONDS_CLOCK")

    def test_lane_clock_audio(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        model = worker.archive_model.unpack(case.lane_clock_fixture(outer=True), worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        lane = root.find("Arrangement/Lanes/Lanes[@track='track3']")
        group = lane.find("Clips")
        other = ET.SubElement(lane, "Clips", timeUnit="beats")
        other.extend(group[1:])
        del group[1:]
        del lane.attrib["timeUnit"]
        clip = group[0]
        clip.attrib.update(time="0.25", duration="0.5", fadeInTime="0.025", fadeOutTime="0.05")
        del clip.attrib["contentTimeUnit"]
        del clip.attrib["fadeTimeUnit"]

        def packed():
            model["project"] = worker.archive_model.tree(root)
            return worker.archive_model.pack(model, worker.require)[0]

        implicit = packed()
        group.set("timeUnit", "seconds")
        clip.attrib.update(contentTimeUnit="seconds", fadeTimeUnit="seconds")
        explicit = packed()
        for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
            opts = dict(profile="production-daw-v1", ppq=960, resolveClipTiming=True, resolveNotes=True)
            req = dict(source=worker.DAW, target=fmt, options=opts)
            h, out = convert(req, implicit)
            self.assertEqual(h["report"]["secondsLanes"], 3)
            case.verify(out, convert(req, explicit)[1])

    def test_shared_second_lists(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
            from check_score_daw import projection
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            core = fmt == worker.CORE
            profile = "score-daw-v1" if core else "production-daw-v1"
            opts = dict(profile=profile, ppq=960)
            if not core:
                opts.update(resolveClipTiming=True, resolveNotes=True)
            req = dict(source=worker.DAW, target=fmt, options=opts)
            for kind in ("seconds", "beats", "lane"):
                for forward in (False, True):
                    source = case.shared_list_fixture(score_only=core, kind=kind, forward=forward)
                    h, out = convert(req, source)
                    counts = h["report"]["secondNotes"]
                    self.assertEqual((counts["nested"], counts["notes"]), (1, 2))
                    self.assertEqual(counts.get("sourcePlacements", 0), int(kind != "lane"))
                    self.assertIn("NOTE_SECONDS_RESOLVED", {w["code"] for w in h["warnings"]})
                    raw = out
                    if not core:
                        with ZipFile(BytesIO(out)) as z:
                            raw = z.read("score.ostf")
                    clips = json.loads(raw)["tracks"][0]["clips"]
                    gates = sorted((c["start"] + n["start"], n["duration"]) for c in clips for n in c["notes"])
                    expected = {"seconds": [(2160, 480), (8295, 350)],
                                "beats": [(2160, 480), (8880, 350)],
                                "lane": [(2640, 415), (8645, 350)]}
                    self.assertEqual(gates, expected[kind])
                    _, daw = convert(dict(source=fmt, target=worker.DAW, options=dict(profile=profile)), out)
                    _, again = convert(req, daw)
                    if core:
                        self.assertEqual(projection(out), projection(again))
                    else:
                        case.verify(out, again)
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for data in (source, daw):
                            with ZipFile(BytesIO(data)) as z:
                                for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                    etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_nested_second_gate_windows(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        src = case.nested_gate_fixture(score_only=True, routed=True, loop=True)
        model = worker.archive_model.unpack(src, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        first, second = root.find("Arrangement/Lanes/Lanes/Clips")[:2]
        group = first.find("Clips")
        inner = group.find("Clip")
        inner.find("Notes").attrib.pop("timeUnit")
        req = dict(source=worker.DAW, target=worker.CORE, options=dict(profile="score-daw-v1", ppq=960))

        def packed():
            model["project"] = worker.archive_model.tree(root)
            return worker.archive_model.pack(model, worker.require)[0]

        def gates():
            _, raw = convert(req, packed())
            return sorted((c["start"] + n["start"], n["duration"])
                          for c in json.loads(raw)["tracks"][1]["clips"]
                          if c.get("name") == "Local phrase" for n in c["notes"])

        first.set("duration", "0.75")
        second.set("playStart", "0.5")
        self.assertEqual(gates(), [(2400, 240), (3840, 570), (4410, 350)])
        group.set("timeUnit", "beats")
        inner.set("time", "0.5")
        first.set("duration", "2")
        second.set("playStart", "0")
        self.assertEqual(gates(), [(2400, 720), (4320, 700), (5020, 20)])
        del inner.attrib["duration"]
        self.assertEqual(gates(), [(2400, 830), (3230, 350), (4320, 700), (5020, 350)])
        self.failure(dict(source=worker.DAW, target="arrangement@1", options=dict(resolveClipTiming=True)),
                     packed(), "unsupported", "RESOLVE_NOTES")
        inner.set("loopEnd", "0.500001")
        self.failure(req, packed(), "limit", "EXPANSION")

    def test_nested_second_gates(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
            from check_score_daw import projection
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            core = fmt == worker.CORE
            profile = "score-daw-v1" if core else "production-daw-v1"
            opts = dict(profile=profile, ppq=960)
            if not core:
                opts.update(resolveClipTiming=True, resolveNotes=True)
            req = dict(source=worker.DAW, target=fmt, options=opts)
            for routed in (False, True):
                for derived, loop in ((False, False), (True, False), (False, True), (True, True)):
                    data = case.nested_gate_fixture(score_only=core, routed=routed, derived=derived, loop=loop)
                    h, out = convert(req, data)
                    counts = h["report"]["secondNotes"]
                    self.assertEqual((counts["nested"], counts["notes"]), (2, 4 if loop else 2))
                    self.assertIn("NOTE_SECONDS_RESOLVED", {w["code"] for w in h["warnings"]})
                    raw = out
                    if not core:
                        with ZipFile(BytesIO(out)) as z:
                            raw = z.read("score.ostf")
                    placements = [(i, c) for i, t in enumerate(json.loads(raw)["tracks"])
                                  for c in t["clips"] if c.get("name") == "Local phrase"]
                    self.assertEqual(len(placements), 2)
                    for (i, c), (start, span) in zip(placements, ((2400, 1180), (4190, 1050))):
                        self.assertEqual((i, c["start"], c["duration"]), (int(routed), start, span))
                        first = 830 if start == 2400 else 700
                        gates = [(60, 0, first)]
                        if loop:
                            gates.append((60, first, 350))
                        self.assertEqual([(n["pitch"], n["start"], n["duration"]) for n in c["notes"]], gates)
                    _, daw = convert(dict(source=fmt, target=worker.DAW, options=dict(profile=profile)), out)
                    _, again = convert(req, daw)
                    if core:
                        self.assertEqual(projection(out), projection(again))
                    else:
                        case.verify(out, again)
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for archive in (data, daw):
                            with ZipFile(BytesIO(archive)) as z:
                                for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                    etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_nested_seconds_notes(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
            from check_score_daw import projection
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            core = fmt == worker.CORE
            profile = "score-daw-v1" if core else "production-daw-v1"
            opts = dict(profile=profile, ppq=960)
            if not core:
                opts.update(resolveClipTiming=True, resolveNotes=True)
            req = dict(source=worker.DAW, target=fmt, options=opts)
            for routed in (False, True):
                for derived, loop in ((False, False), (True, False), (False, True), (True, True)):
                    data = case.nested_seconds_fixture(score_only=core, routed=routed, derived=derived, loop=loop)
                    h, out = convert(req, data)
                    counts = h["report"]["nestedSecondsNotes"]
                    self.assertEqual(counts["placements"], 2)
                    self.assertIn("NESTED_NOTE_SECONDS", {w["code"] for w in h["warnings"]})
                    if not loop:
                        self.assertEqual((counts["shortened"], counts["omitted"]), (2, 2))
                    raw = out
                    if not core:
                        with ZipFile(BytesIO(out)) as z:
                            raw = z.read("score.ostf")
                    placements = [(i, c) for i, t in enumerate(json.loads(raw)["tracks"])
                                  for c in t["clips"] if c.get("name") == "Local phrase"]
                    self.assertEqual(len(placements), 2)
                    for (i, c), (start, span) in zip(placements, ((2400, 1180), (4190, 1050))):
                        length = 720 if derived else span
                        self.assertEqual((i, c["start"], c["duration"]), (int(routed), start, length))
                        gates = [(60, t, min(480, length-t)) for t in range(0, length, 480)] if loop else [(60, 0, 720)]
                        self.assertEqual([(n["pitch"], n["start"], n["duration"]) for n in c["notes"]], gates)
                    _, daw = convert(dict(source=fmt, target=worker.DAW, options=dict(profile=profile)), out)
                    _, again = convert(req, daw)
                    if core:
                        self.assertEqual(projection(out), projection(again))
                    else:
                        case.verify(out, again)
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for archive in (data, daw):
                            with ZipFile(BytesIO(archive)) as z:
                                for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                    etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_daw_seconds_note_windows(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
            from check_score_daw import projection
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            core = fmt == worker.CORE
            profile = "score-daw-v1" if core else "production-daw-v1"
            opts = dict(profile=profile, ppq=960)
            if not core:
                opts.update(resolveClipTiming=True, resolveNotes=True)
            req = dict(source=worker.DAW, target=fmt, options=opts)
            for loop in (False, True):
                for derived in (False, True):
                    source = case.seconds_note_fixture(score_only=core, loop=loop, derived=derived)
                    meta, result = convert(req, source)
                    stats = meta["report"]["notePlayStops"]
                    self.assertEqual((stats["secondsPlacements"], stats["derivedDuration"]), (2, int(derived)))
                    self.assertIn("NOTE_SECONDS_PLACEMENT", {w["code"] for w in meta["warnings"]})
                    raw = result
                    if not core:
                        with ZipFile(BytesIO(result)) as z:
                            raw = z.read("score.ostf")
                    first, second = json.loads(raw)["tracks"][0]["clips"]
                    # 0.25 s at 120 bpm + 0.75 s at 87.5 bpm, 960 PPQ.
                    self.assertEqual((first["start"], first["duration"]), (2400, 960 if derived else 1530))
                    self.assertEqual((second["start"], second["duration"]), (4560, 2520))
                    def gates(clip):
                        return [(n["start"], n["duration"]) for n in clip["notes"]]
                    self.assertEqual(gates(first), [(0, 960), (480, 480)] if derived else [(0, 480)])
                    expected = [(0, 720), (0, 480)]
                    export = dict(profile=profile)
                    if loop:
                        expected.extend([(960, 720), (960, 480), (1920, 600), (1920, 480)])
                        export["noteLoopSnapshot"] = meta["report"]["noteLoopCursorSnapshot"]
                    self.assertEqual(gates(second), expected)
                    _, daw = convert(dict(source=fmt, target=worker.DAW, options=export), result)
                    _, again = convert(req, daw)
                    if core:
                        self.assertEqual(projection(result), projection(again))
                    else:
                        case.verify(result, again)
                    if os.getenv("OSTF_DAWPROJECT_XSD"):
                        from lxml import etree
                        root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                        for data in (source, daw):
                            with ZipFile(BytesIO(data)) as z:
                                for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                    etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_daw_seconds_note_edges(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        source = case.seconds_note_fixture(score_only=True)
        model = worker.archive_model.unpack(source, worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        clip = root.find("Arrangement/Lanes/Lanes/Clips/Clip")
        req = dict(source=worker.DAW, target=worker.CORE, options=dict(profile="score-daw-v1", ppq=960))

        def candidate():
            model["project"] = worker.archive_model.tree(root)
            return worker.archive_model.pack(model, worker.require)[0]

        # Started at 2400, before the tempo step at tick 2880. Clip ends
        # just before, exactly at or just after that step.
        for delta in (-1, 0, 1):
            clip.set("duration", str(0.25 + delta/(1920 if delta < 0 else 1400)))
            _, out = convert(req, candidate())
            first = json.loads(out)["tracks"][0]["clips"][0]
            self.assertEqual(first["duration"], 480+delta)
            self.assertEqual(first["notes"][0]["duration"], min(480, 480+delta))
        clip.set("duration", "0.2501")
        self.failure(req, candidate(), "unsupported", "OFF_GRID")
        clip.set("duration", "1")
        del clip.attrib["contentTimeUnit"]
        self.failure(req, candidate(), "unsupported", "AMBIGUOUS_CLOCK")

    def test_daw_shared_note_stops(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        with ZipFile(BytesIO(case.fixture())) as src:
            wav = src.read("audio/take.wav")
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            core = fmt == worker.CORE
            opts = dict(profile="score-daw-v1" if core else "production-daw-v1", ppq=960)
            if not core:
                opts.update(resolveClipTiming=True, resolveNotes=True)
            req = dict(source=worker.DAW, target=fmt, options=opts)
            for nested in (False, True):
                for loop in (False, True):
                    for forward in (False, True):
                        data = case.shared_note_fixture(score_only=core, nested=nested, loop=loop, forward=forward)
                        h, out = convert(req, data)
                        info = h["report"]["notePlayStops"]
                        self.assertEqual((info["references"], info["bounded"], info["looped"]),
                                         (1, 1 if loop else 2, int(loop)))
                        self.assertIn("shared note references", h["report"]["notPreserved"])
                        self.assertIn("NOTE_REFERENCES_RESOLVED", {w["code"] for w in h["warnings"]})
                        if not core:
                            with ZipFile(BytesIO(out)) as z:
                                session = json.loads(z.read("session.json"))
                                self.assertEqual(z.read(session["assets"][0]["uri"]), wav)
                                out = z.read("score.ostf")
                        clips = json.loads(out)["tracks"][0]["clips"]
                        early, late = sorted(clips, key=lambda c: c["start"])
                        self.assertEqual([(c["start"], c["duration"]) for c in (early, late)],
                                         [(0, 2880), (3840, 2880)])
                        def gates(clip):
                            return [(n["pitch"], n["start"], n["duration"]) for n in clip["notes"]]
                        self.assertEqual(gates(early), [(60, 0, 480)])
                        self.assertEqual(gates(late), [(key, t, d) for t in range(0, 2880 if loop else 960, 960)
                                                       for key, d in ((60, 720), (69, 480))])

    def test_daw_shared_note_replay(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        req = dict(case.IMPORT, options=dict(case.IMPORT["options"], resolveNotes=True, resolveClipTiming=True))
        for nested in (False, True):
            for loop in (False, True):
                data = case.shared_note_fixture(nested=nested, loop=loop, forward=True)
                h, package = convert(req, data)
                opts = case.EXPORT["options"].copy()
                if "noteLoopWindowSnapshot" in h["report"]:
                    opts["noteLoopSnapshot"] = h["report"]["noteLoopWindowSnapshot"]
                _, out = convert(dict(case.EXPORT, options=opts), package)
                _, again = convert(req, out)
                case.verify(package, again)
                if os.getenv("OSTF_DAWPROJECT_XSD"):
                    from lxml import etree
                    root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                    for raw in (data, out):
                        with ZipFile(BytesIO(raw)) as z:
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))

    def test_daw_shared_note_budget(self):
        import sys
        from copy import deepcopy
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        model = worker.archive_model.unpack(case.shared_note_fixture(score_only=True), worker.require)
        _, root = worker.archive_model.pack(model, worker.require)
        group = root.find("Arrangement/Lanes/Lanes/Clips")
        notes = group[0].find("Notes")
        notes.extend(deepcopy(notes[0]) for _ in range(254))
        group.extend(deepcopy(group[1]) for _ in range(127))
        model["project"] = worker.archive_model.tree(root)
        data, _ = worker.archive_model.pack(model, worker.require)
        req = dict(source=worker.DAW, target=worker.CORE, options=dict(profile="score-daw-v1", ppq=960))
        self.assertIn("@reference", self.failure(req, data, "limit", "EXPANSION"))

    def test_daw_note_play_stop(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        for fmt in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            core = fmt == worker.CORE
            for loop in (False, True):
                opts = dict(profile="score-daw-v1" if core else "production-daw-v1", ppq=960)
                if not core:
                    opts.update(dict(resolveNoteLoops=True) if loop else dict(resolveClipTiming=True, resolveNotes=True))
                req = dict(source=worker.DAW, target=fmt, options=opts)
                for duration in (True, False):
                    data = case.stop_fixture(loop=loop, duration=duration, score_only=core)
                    h, out = convert(req, data)
                    report = h["report"]
                    self.assertEqual(report["notePlayStops"], dict(
                        bounded=int(not loop), looped=int(loop), shortened=int(not loop),
                        omitted=int(not loop), derivedDuration=int(not duration)))
                    code = "LOOP_STOP_RESOLVED" if loop else "NOTE_STOP_RESOLVED"
                    self.assertIn(code, {w["code"] for w in h["warnings"]})
                    self.assertEqual("noteLoopCursorSnapshot" in report, loop and duration)
                    if not core:
                        with ZipFile(BytesIO(out)) as z, ZipFile(BytesIO(case.fixture())) as src:
                            session = json.loads(z.read("session.json"))
                            self.assertEqual(z.read(session["assets"][0]["uri"]), src.read("audio/take.wav"))
                            out = z.read("score.ostf")
                    clip = json.loads(out)["tracks"][0]["clips"][int(loop)]
                    expected = [(0, 360)] if loop else [(0, 480)]
                    if loop and duration:
                        expected.extend([(840, 480), (1800, 480), (2760, 480)])
                    self.assertEqual([(n["start"], n["duration"]) for n in clip["notes"]], expected)
                    self.assertEqual(clip["duration"], (3360 if loop else 2880) if duration else expected[0][1])

    def test_daw_stop_roundtrip(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        req = dict(case.IMPORT, options=dict(case.IMPORT["options"], resolveNotes=True, resolveClipTiming=True))
        for loop in (False, True):
            for duration in (False, True):
                source = case.stop_fixture(loop=loop, duration=duration)
                h, package = convert(req, source)
                opts = dict(case.EXPORT["options"])
                if "noteLoopCursorSnapshot" in h["report"]:
                    opts["noteLoopSnapshot"] = h["report"]["noteLoopCursorSnapshot"]
                _, restored = convert(dict(case.EXPORT, options=opts), package)
                _, again = convert(req, restored)
                case.verify(package, again)
                if os.getenv("OSTF_DAWPROJECT_XSD"):
                    from lxml import etree
                    root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                    for raw in (source, restored):
                        with ZipFile(BytesIO(raw)) as z:
                            for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                                etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))
        # A later stop cannot extend the clip. Both note gates now intersect the window.
        h, package = convert(req, case.stop_fixture(stop="6.0"))
        self.assertEqual(h["report"]["notePlayStops"]["omitted"], 0)
        with ZipFile(BytesIO(package)) as z:
            clip = json.loads(z.read("score.ostf"))["tracks"][0]["clips"][0]
            self.assertEqual(clip["duration"], 2880)
            self.assertEqual([(n["start"], n["duration"]) for n in clip["notes"]], [(0, 1200), (480, 480)])
        for loop in (False, True):
            for stop in ("0.5", "0.75"):
                bad = BytesIO()
                with ZipFile(BytesIO(case.stop_fixture(loop=loop))) as z, ZipFile(bad, "w") as out:
                    for name in z.namelist():
                        raw = z.read(name)
                        if name == "project.xml":
                            raw = raw.replace(b'playStop="1.25"', f'playStop="{stop}"'.encode())
                        out.writestr(name, raw)
                self.failure(req, bad.getvalue(), "invalid", "PLAY_STOP")

    def test_daw_cursor_tick_edges(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        req = dict(case.IMPORT, options=dict(case.IMPORT["options"], resolveNoteLoops=True))
        ticks = [1, 479, 480, 481, 719, 720, 721, 1199, 1200, 1201, 1439, 1440, 1441, 2399, 2400, 2401]
        for tick in ticks:
            h, package = convert(req, case.cursor_fixture(str(tick / 960)))
            snap = h["report"]["noteLoopCursorSnapshot"]
            self.assertEqual(next(iter(snap["noteLoopTicks"].values()))["playTick"], tick)
            _, daw = convert(dict(case.EXPORT, options=dict(case.EXPORT["options"], noteLoopSnapshot=snap)), package)
            _, second = convert(req, daw)
            case.verify(package, second)
            with ZipFile(BytesIO(package)) as z:
                notes = json.loads(z.read("score.ostf"))["tracks"][0]["clips"][1]["notes"]
            # Independent absolute gate intersections in integer ticks.
            offset = tick if tick < 1440 else 480 + (tick-480) % 960
            expected = [(0, 480-offset, 55)] if offset < 480 else []
            for i in range(6):
                start = 720 + 960*i - offset
                end = min(3360, start + 480)
                if end > max(0, start):
                    expected.append((max(0, start), end-max(0, start), 61))
            self.assertEqual([(n["start"], n["duration"], n["pitch"]) for n in notes], expected, tick)

    def test_daw_cursor_audio(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as case
        inbound = dict(case.IMPORT, options=dict(case.IMPORT["options"], resolveNoteLoops=True))
        for play, ticks in (("0.125", 120), ("0.875", 840), ("1.875", 1800)):
            source = case.cursor_fixture(play)
            h, package = convert(inbound, source)
            snap = h["report"]["noteLoopCursorSnapshot"]
            window, = snap["noteLoopTicks"].values()
            self.assertEqual(window, dict(startTick=480, periodTicks=960, playTick=ticks))
            req = dict(case.EXPORT, options=dict(case.EXPORT["options"], noteLoopSnapshot=snap))
            _, restored = convert(req, package)
            with ZipFile(BytesIO(restored)) as z:
                from xml.etree import ElementTree
                loop = ElementTree.fromstring(z.read("project.xml")).find(".//Clip[@loopEnd]")
                self.assertEqual(loop.get("playStart"), play)
                if os.getenv("OSTF_DAWPROJECT_XSD"):
                    from lxml import etree
                    root = Path(os.environ["OSTF_DAWPROJECT_XSD"])
                    for name, schema in (("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")):
                        etree.XMLSchema(etree.parse(str(root/schema))).assertValid(etree.fromstring(z.read(name)))
            _, second = convert(inbound, restored)
            case.verify(package, second)
            for bad in (True, -1, 2**31, "1"):
                window["playTick"] = bad
                self.failure(req, package, "invalid", "LOOP_CURSOR")
            window["playTick"] = 500
            self.failure(req, package, "unsupported", "LOOP_MISMATCH")

    def test_derived_end_snapshot(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_daw_mix_snapshot as case
        score = json.loads(case.score())
        end = score["timeline"].pop("duration")
        data = json.dumps(score).encode()
        req = case.with_pan(case.request(data))
        meta, out = convert(req, data)
        self.assertEqual(meta["report"]["scoreExtentTick"], end)
        self.assertEqual(meta["report"]["sourceSha256"], sha256(data).hexdigest())
        case.verify_pan(case.verify(out))
        self.failure(req, data + b" ", "stale", "MIX_SOURCE")

    def test_daw_snapshot_pan(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_daw_mix_snapshot as case
        for data, source, ids in case.cases():
            req = case.with_pan(case.request(data, source, ids))
            meta, payload = convert(req, data)
            case.verify_pan(case.verify(payload))
            paths = [w["path"] for w in meta["warnings"] if w["code"] == "PAN_AUTOMATION_REPLACED"]
            expected = [] if source == worker.CORE else [f"/options/mixSnapshot/tracks/{k}/panAutomation" for k in ids]
            self.assertEqual(paths, expected)
            tracks = req["options"]["mixSnapshot"]["tracks"]
            tracks[ids[0]]["panAutomation"] = None
            h, cleared = convert(req, data)
            self.assertEqual(h["report"]["panCurves"], 1)
            root = case.verify(cleared)
            self.assertIsNone(root.find("Structure/Track/Channel/Pan").get("id"))
            self.assertFalse(root.find("Arrangement/Lanes/Lanes").findall("Points"))
            self.assertEqual(len(root.findall("Arrangement/Lanes/Lanes/Points")), 1)
            for value in ({}, False, dict(interpolation="step", points=[]),
                          dict(interpolation="spline", points=[dict(atTick=0, value=.5)])):
                tracks[ids[0]]["panAutomation"] = value
                self.failure(req, data, "invalid", "MIX_PAN")
            for tick, value in ((0, .5), (1, True), (1, 1.01), (7681, 0)):
                tracks[ids[0]]["panAutomation"] = dict(interpolation="linear", points=[
                    dict(atTick=0, value=0), dict(atTick=tick, value=value)])
                self.failure(req, data, "invalid", "PAN_POINT")

    def test_daw_mix_snapshot(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_daw_mix_snapshot as case
            import check_production_daw as prod
        case.check()
        routes = worker.capabilities()["routes"]
        for source in (worker.CORE, "ostf@5.2.0", "ostfp@1.2.0", "ostfp@2.0.0"):
            self.assertTrue(any(r["source"] == source and r["target"] == worker.DAW
                                and "mixSnapshot" in r["options"] for r in routes))
        for data, source, ids in case.cases():
            req = case.request(data, source, ids)
            h, payload = convert(req, data)
            case.verify(payload)
            self.assertIn("MIX_SNAPSHOT", {w["code"] for w in h["warnings"]})
            opts = req["options"]
            snap = opts["mixSnapshot"]

            def changed(**values):
                return dict(req, options=dict(opts, mixSnapshot=dict(snap, **values)))

            self.failure(changed(sourceSha256="0"*64), data, "stale", "MIX_SOURCE")
            floor = changed(master=dict(gainDb=-100))
            floor["options"]["zeroGainAtMinus100Db"] = True
            silent, _ = convert(floor, data)
            self.assertIn(dict(code="ZERO_GAIN_FLOOR", path="/options/mixSnapshot/master/gainDb"),
                          silent["warnings"])
            self.failure(changed(tracks={"unknown": dict(mute=True)}), data, "invalid", "MIX_TARGET")
            self.failure(changed(master=dict(pan=0)), data, "unsupported", "MIX_FIELD")
            for field, value in [("gainDb", True), ("gainDb", 25), ("pan", -2),
                                 ("mute", 1), ("solo", "true"), ("midiChannel", 17)]:
                bad = changed(tracks={ids[0]: {field: value}})
                self.failure(bad, data, "invalid", "MIX_VALUE")
            preview = frame(dict(req, op="preview"), data)
            altered = changed(master=dict(mute=False))
            _, (rejected, body) = replay(preview + frame(dict(altered, op="acceptLoss"), data))
            self.assertEqual((rejected["status"], body), ("stale", b""))
            _, (cancelled, body) = replay(preview + frame(dict(op="cancel")))
            self.assertEqual((cancelled["status"], body), ("cancelled", b""))
        data = case.score()
        self.failure(dict(case.request(data), trackIds=["t1"]), data, "invalid", "MIX_TARGET")
        raw = prod.fixture(standalone=True)
        snap = dict(sourceSha256=sha256(raw).hexdigest(), audioTracks=dict(stripmic=dict(gainDb=-12, mute=True)))
        req = dict(prod.EXPORT, options=dict(profile="production-daw-v1", mixSnapshot=snap))
        h, out = convert(req, raw)
        self.assertEqual(h["report"]["mixSnapshotChannels"], 1)
        strip, = case.root(out).findall("Structure/Track[@contentType='audio']/Channel")
        self.assertEqual(strip.find("Mute").get("value"), "true")
        self.assertAlmostEqual(float(strip.find("Volume").get("value")), 10**(-12/20))
        with ZipFile(BytesIO(out)) as z, ZipFile(BytesIO(raw)) as original:
            asset, = [k for k in z.namelist() if k.endswith(".wav")]
            self.assertEqual(z.read(asset), original.read("audio/take.wav"))

    def test_production_zero_gain(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_daw_silence as case
            import check_daw_routing as routing
        case.check()
        data = case.fixture()
        routes = worker.capabilities()["routes"]
        for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
            inbound = case.route(worker.DAW, fmt)
            outbound = case.route(fmt, worker.DAW)
            for r in (inbound, outbound):
                self.assertTrue(any(t["source"] == r["source"] and t["target"] == r["target"]
                                    and "zeroGainAtMinus100Db" in t["options"] for t in routes))
            missing = dict(inbound, options=dict(profile="production-daw-v1", allowNoteOnly=True, ppq=960))
            self.failure(missing, data, "unsupported", "SILENT_GAIN")
            self.failure(inbound, case.fixture("-0.1"), "invalid", "VALUE")
            h, packed = convert(inbound, data)
            out, back = convert(outbound, packed)
            self.assertEqual(case.gains(back), case.gains(data))
            for info in (h, out):
                self.assertEqual(info["report"]["zeroGainChannels"], 3)
            for r, blob in ((inbound, data), (outbound, packed)):
                self.failure(dict(r, options=dict(r["options"], zeroGainAtMinus100Db=1)),
                             blob, "invalid", "OPTION")
            for value, unit in (("0.00001", "linear"), ("-100", "decibel")):
                finite = case.fixture(value, unit)
                self.failure(inbound, finite, "unsupported", "GAIN_FLOOR_COLLISION")
                _, saved = convert(missing, finite)
                regular = dict(outbound, options=dict(profile="production-daw-v1", allowNoteOnly=True))
                _, normal = convert(regular, saved)
                self.assertEqual([v for v, _ in case.gains(normal)], [1e-5]*3)
            h, near = convert(inbound, case.fixture("0.000011"))
            self.assertNotIn("zeroGainChannels", h["report"])
            _, positive = convert(outbound, near)
            for v, _ in case.gains(positive):
                self.assertAlmostEqual(v, .000011, places=14)

            def silent_buses(session):
                routing.routed(session)
                for row in session["channels"]:
                    if row["kind"] == "bus":
                        row["gainDb"] = -100
            _, routed = convert(case.route("ostfp@2.0.0", worker.DAW), routing.fixture(silent_buses))
            _, package = convert(inbound, routed)
            _, returned = convert(outbound, package)
            with ZipFile(BytesIO(returned)) as z:
                root = ET.fromstring(z.read("project.xml"))
            strips = root.findall("Structure/Track/Channel")
            self.assertEqual({s.get("role") for s in strips if float(s.find("Volume").get("value")) == 0},
                             {"submix", "effect"})
            self.assertEqual(sorted(float(v.get("value")) for v in root.findall(".//Send/Volume")), [-11, -9])

    def test_production_note_mix(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as mix
        src = mix.note_mix()
        self.failure(mix.EXPORT, src, "unsupported", "NO_AUDIO")
        route = mix.with_notes(mix.EXPORT)
        _, daw = convert(route, src)
        self.failure(mix.IMPORT, daw, "unsupported", "NO_AUDIO")
        for req, data in ((route, src), (mix.with_notes(mix.IMPORT), daw)):
            self.failure(dict(req, options=dict(req["options"], allowNoteOnly=1)), data, "invalid", "OPTION")
        for target, out in (("ostfp@1.2.0", mix.LEGACY), ("ostfp@2.0.0", mix.EXPORT)):
            _, package = convert(mix.with_notes(dict(mix.IMPORT, target=target)), daw)
            mix.verify_notes(package)
            self.failure(out, package, "unsupported", "NO_AUDIO")
            _, daw = convert(mix.with_notes(out), package)
        unused = mix.fixture(lambda session: session["audioRegions"].clear())
        self.failure(route, unused, "unsupported", "UNUSED_AUDIO")

    def test_production_audio_only(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as mix
        src = mix.fixture(mix.recordings, audio_only=True)
        info, daw = convert(mix.EXPORT, src)
        self.assertEqual((info["report"]["notes"], info["report"]["tracks"]), (0, 1))
        for target in ("ostfp@1.2.0", "ostfp@2.0.0"):
            _, pkg = convert(dict(mix.IMPORT, target=target), daw)
            mix.verify(src, pkg, audio_only=True)
        score = dict(source=worker.CORE, target=worker.DAW, options=dict(profile="score-daw-v1"))
        with ZipFile(BytesIO(src)) as z:
            self.failure(score, z.read("score.ostf"), "unsupported", "NO_NOTES")
        empty = mix.fixture(lambda session: session["audioRegions"].clear(), audio_only=True)
        self.failure(mix.EXPORT, empty, "unsupported", "NO_AUDIO")
        routes = worker.capabilities()["routes"]
        self.assertEqual({(r["source"], r["target"]) for r in routes if r.get("audioOnly")},
                         {(a, b) for p in ("ostfp@1.2.0", "ostfp@2.0.0")
                          for a, b in ((p, worker.DAW), (worker.DAW, p))})

    def test_production_recording_end(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as mix
        src = mix.fixture(standalone=True, audio_only=True)
        _, daw = convert(mix.EXPORT, src)
        for target, route in (("ostfp@1.2.0", mix.LEGACY), ("ostfp@2.0.0", mix.EXPORT)):
            _, pkg = convert(dict(mix.IMPORT, target=target), daw)
            with ZipFile(BytesIO(pkg)) as z:
                score = json.loads(z.read("score.ostf"))
                self.assertEqual(score["timeline"]["duration"], 4200)
                self.assertEqual([t["name"] for t in score["tracks"]], ["Mic", "Right"])
                session = json.loads(z.read("session.json"))
                self.assertEqual(len(session["assets"]), 1)
                self.assertEqual([r["channelId"] for r in session["audioRegions"]],
                                 [c["id"] for c in session["channels"] if c["kind"] == "track"])
            _, daw = convert(route, pkg)
            with ZipFile(BytesIO(daw)) as z:
                from xml.etree import ElementTree as ET
                root = ET.fromstring(z.read("project.xml"))
                self.assertEqual(len(root.findall(".//Clip")), 2)
                self.assertEqual(len(root.findall(".//Clip/Audio")), 2)

    def test_production_timing(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_timing as timing
        timing.check()
        req = timing.print_request(timing.EXPORT)
        src = timing.source()
        info, daw = convert(timing.EXPORT, src)
        self.assertEqual(info["report"]["editableFitRegions"], 1)
        meta, printed = convert(req, src)
        self.assertIn("REGIONS_PRINTED", {w["code"] for w in meta["warnings"]})
        self.assertEqual(len(meta["report"]["renderedRegions"]), 1)
        with ZipFile(BytesIO(printed)) as z, ZipFile(BytesIO(src)) as orig:
            self.assertIn(orig.read("audio/take.wav"), [z.read(n) for n in z.namelist() if n.endswith(".wav")])
        _, editable = convert(timing.IMPORT, daw)
        timing.verify(src, editable)
        _, flattened = convert(timing.print_request(timing.IMPORT), daw)
        _, plain = convert(timing.IMPORT, printed)
        self.assertEqual(flattened, plain)
        self.failure(dict(req, options=dict(req["options"], renderRegions=1)), src, "invalid", "OPTION")
        caps = worker.capabilities()["routes"]
        self.assertNotIn("renderRegions", next(r for r in caps if r["source"] == worker.CORE
                                             and r["target"] == worker.DAW)["options"])
        short = timing.fixture(lambda s: s["audioRegions"][0].update(sourceFrameCount=6000))
        info, _ = convert(req, short)
        self.assertEqual(info["report"]["renderedRegions"][0]["paddedFrames"], 6000)
        info, _ = convert(req, timing.gain(src, 24))
        self.assertIn("PCM_CLIPPED", {w["code"] for w in info["warnings"]})

    def test_production_muted_prints(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_timing as timing
        src = timing.source()
        for value, render in ((True, False), (1, True), ("yes", True)):
            opts = dict(timing.EXPORT["options"], renderRegions=render, silenceMutedPrints=value)
            self.failure(dict(timing.EXPORT, options=opts), src, "invalid", "OPTION")
        routes = worker.capabilities()["routes"]
        self.assertEqual({(r["source"], r["target"]) for r in routes
                          if "silenceMutedPrints" in r.get("options", [])},
                         {(s, worker.DAW) for s in ("ostfp@1.2.0", "ostfp@2.0.0")})
        request = timing.print_request(timing.EXPORT)
        request["options"]["silenceMutedPrints"] = True
        muted = timing.gain(src, db=0, mute=True)
        info, printed = convert(request, muted)
        preview = frame(dict(request, op="preview"), muted)
        reversible = timing.print_request(timing.EXPORT)
        for decision in (frame(dict(reversible, op="acceptLoss"), muted),
                         frame(dict(request, op="acceptLoss"), src)):
            _, (reply, output) = replay(preview + decision)
            self.assertEqual((reply["status"], output), ("stale", b""))
        self.failure(dict(timing.IMPORT, options=dict(renderRegions=True, silenceMutedPrints=True)),
                     printed, "unsupported", "OPTION")
        self.assertEqual(len(info["report"]["renderedRegions"]), 1)
        self.assertTrue(info["report"]["renderedRegions"][0]["silenced"])
        with ZipFile(BytesIO(printed)) as z, ZipFile(BytesIO(src)) as orig:
            self.assertIn(orig.read("audio/take.wav"), [z.read(n) for n in z.namelist() if n.endswith(".wav")])

    def test_production_warp_points(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_timing as timing
        _, daw = convert(timing.EXPORT, timing.source())
        with ZipFile(BytesIO(daw)) as z:
            members = {name: z.read(name) for name in z.namelist()}
        tree = timing.ET.fromstring(members["project.xml"])
        warp = tree.find(".//Warps")
        warp.insert(2, timing.ET.Element("Warp", time="0.5", contentTime="0.125"))
        members["project.xml"] = timing.ET.tostring(tree)
        buf = BytesIO()
        with ZipFile(buf, "w") as z:
            for name, data in members.items():
                z.writestr(name, data)
        self.failure(timing.IMPORT, buf.getvalue(), "unsupported", "WARP_PRINT_REQUIRED")
        opts = dict(profile="production-daw-v1", ppq=960, splitWarpMarkers=True)
        for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
            inbound = dict(source=worker.DAW, target=fmt, options=opts)
            h, split = convert(inbound, buf.getvalue())
            self.assertIn("WARP_MARKERS_SPLIT", {w["code"] for w in h["warnings"]})
            snapshot = h["report"]["warpSnapshot"]
            self.assertEqual(snapshot, dict(sourceSha256=sha256(split).hexdigest(),
                                            groups=[dict(firstRegion=0, count=2)]))

            def outbound(mapping):
                return dict(source=fmt, target=worker.DAW, options=dict(profile=opts["profile"], warpSnapshot=mapping))

            result, joined = convert(outbound(snapshot), split)
            self.assertEqual(result["report"]["restoredWarps"], 1)
            with ZipFile(BytesIO(joined)) as z:
                restored = ET.fromstring(z.read("project.xml")).find(".//Clip[Warps]")
                self.assertEqual([node.attrib for node in restored.findall("Warps/Warp")],
                                 [node.attrib for node in warp.findall("Warp")])
                self.assertEqual(z.read(restored.find("Warps/Audio/File").get("path")),
                                 members[warp.find("Audio/File").get("path")])
            _, replay = convert(inbound, joined)
            for raw in (split, replay):
                with ZipFile(BytesIO(raw)) as z:
                    rows = json.loads(z.read("session.json"))["audioRegions"]
                    self.assertEqual(len(rows), 3)
                    self.assertEqual([(r["startTick"], r["durationTicks"], r["sourceStartFrame"],
                                       r["sourceFrameCount"], r.get("fadeInTicks"), r.get("fadeOutTicks"))
                                      for r in rows[:2]], [(480, 480, 1000, 2000, 48, None),
                                                           (960, 480, 3000, 4000, None, 96)])
            self.failure(outbound(dict(snapshot, sourceSha256="0"*64)), split, "stale", "WARP_SOURCE")
            self.failure(outbound(dict(snapshot, groups=snapshot["groups"]*2)), split, "invalid", "WARP_RANGE")
            self.failure(outbound(dict(snapshot, groups=[dict(firstRegion=0, count=3)])), split,
                         "unsupported", "WARP_REGION")
        self.failure(timing.print_request(inbound), buf.getvalue(), "invalid", "OPTION")

        def additional_marker(at, seconds):
            expanded = ET.fromstring(members["project.xml"])
            mapping = expanded.find(".//Warps")
            mapping.find("Audio").set("algorithm", "stretch")
            mapping.insert(3, ET.Element("Warp", time=at, contentTime=seconds))
            stream = BytesIO()
            with ZipFile(stream, "w") as z:
                for name, data in members.items():
                    z.writestr(name, ET.tostring(expanded) if name == "project.xml" else data)
            return stream.getvalue()

        self.failure(inbound, additional_marker("0.751", "0.25"), "unsupported", "OFF_GRID")
        self.failure(inbound, additional_marker("0.75", "0.25001"), "unsupported", "FRAME_GRID")
        h, split = convert(inbound, additional_marker("0.75", "0.25"))
        _, joined = convert(outbound(h["report"]["warpSnapshot"]), split)
        with ZipFile(BytesIO(joined)) as z:
            mapping = ET.fromstring(z.read("project.xml")).find(".//Warps")
            self.assertEqual(mapping.find("Audio").get("algorithm"), "stretch")
            self.assertEqual(len(mapping.findall("Warp")), 4)
            self.assertEqual(mapping.findall("Warp")[2].attrib, dict(time="0.75", contentTime="0.25"))

        info, package = convert(timing.print_request(timing.IMPORT), buf.getvalue())
        self.assertEqual(info["report"]["renderedRegions"][0]["frames"], 12000)
        with ZipFile(BytesIO(package)) as z:
            first = json.loads(z.read("session.json"))["audioRegions"][0]
            self.assertEqual(first["playbackMode"], "native")
            self.assertNotIn("fadeInTicks", first)

    def test_production_pitch_policy(self):
        import sys
        from ostf_sdk._clip_warp import backend
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_timing as timing
        src = timing.source("preserve")
        with patch("ostf_sdk._clip_warp.backend", return_value=None):
            _, daw = convert(timing.EXPORT, src)
            _, package = convert(timing.IMPORT, daw)
            timing.verify(src, package)
            self.failure(timing.print_request(timing.EXPORT), src, "unsupported", "STRETCH_REQUIRED")
            self.failure(timing.print_request(timing.IMPORT), daw, "unsupported", "STRETCH_REQUIRED")
        if backend() is not None:
            timing.check("preserve")

    def test_production_routing(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_daw_routing as route
        route.check()
        meta, daw = convert(route.EXPORT, route.fixture(route.routed))
        self.assertEqual(meta["report"]["routing"]["sends"], 2)
        self.assertIn("ROUTING_REQUIRES_HOST_SUPPORT", {w["code"] for w in meta["warnings"]})
        model_info, model = convert(dict(source=worker.DAW, target="arrangement@1"), daw)
        self.assertEqual(model_info["report"]["mixer"]["routing"], meta["report"]["routing"])
        _, from_model = convert(dict(source="arrangement@1", target=worker.DAW), model)
        route.check_daw(from_model)
        caps = {r["target"]: r for r in worker.capabilities()["routes"]
                if r["source"] == worker.DAW and r["target"].startswith("ostfp@")}
        self.assertEqual(caps["ostfp@1.2.0"]["sendTypes"], ["post"])
        self.assertEqual(caps["ostfp@2.0.0"]["sendTypes"], ["pre", "post"])
        for target in ("ostfp@1.2.0", "ostfp@2.0.0"):
            _, package = convert(dict(route.IMPORT, target=target), daw)
            _, exported = convert(route.LEGACY if target == "ostfp@1.2.0" else route.EXPORT, package)
            route.check_daw(exported)

        def pre(session):
            route.routed(session)
            session["channels"][0]["sends"][0].update(preFader=True, enabled=False)

        _, data = convert(route.EXPORT, route.fixture(pre))
        info, package = convert(route.IMPORT, data)
        self.assertEqual(info["report"]["routing"]["preFader"], 1)
        self.assertEqual(info["report"]["routing"]["disabled"], 1)
        with ZipFile(BytesIO(package)) as z:
            send = json.loads(z.read("session.json"))["channels"][0]["sends"][0]
            self.assertTrue(send["preFader"])
            self.assertFalse(send["enabled"])
        self.failure(dict(route.IMPORT, target="ostfp@1.2.0"), data, "unsupported", "LEGACY_SEND")

        def boosted(session):
            route.routed(session)
            session["channels"][2]["sends"][0]["gainDb"] = 1

        _, data = convert(route.EXPORT, route.fixture(boosted))
        self.failure(dict(route.IMPORT, target="ostfp@1.2.0"), data, "unsupported", "LEGACY_SEND")
        _, package = convert(route.IMPORT, data)
        with ZipFile(BytesIO(package)) as z:
            send = json.loads(z.read("session.json"))["channels"][2]["sends"][0]
            self.assertEqual(send["gainDb"], 1)

    def test_production_routing_boundaries(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_daw_routing as route

        def banks(session, count):
            for i in range(count):
                session["channels"].append(dict(id=f"bus{i}", kind="bus", outputChannelId="master",
                    audioChannels=2, gainDb=0, pan=0, mute=False, solo=False, soloSafe=False, deviceIds=[]))
                session["channels"].append(dict(id=f"room{i}", kind="bus", outputChannelId="master",
                    audioChannels=2, gainDb=0, pan=0, mute=False, solo=False, soloSafe=False, deviceIds=[]))
                session["channels"][0].setdefault("sends", []).append(dict(id=f"send{i}",
                    targetChannelId=f"room{i}", gainDb=-6, preFader=False, enabled=True))

        _, data = convert(route.EXPORT, route.fixture(lambda s: banks(s, 8)))
        _, package = convert(dict(route.IMPORT, target="ostfp@1.2.0"), data)
        info, _ = convert(route.LEGACY, package)
        self.assertEqual(info["report"]["routing"]["submixes"], 8)
        self.assertEqual(info["report"]["routing"]["returns"], 8)
        self.failure(route.EXPORT, route.fixture(lambda s: banks(s, 9)), "limit", "BUSES")

        def conflict(session):
            route.routed(session)
            session["channels"][0]["sends"][0]["targetChannelId"] = "band"

        self.failure(route.EXPORT, route.fixture(conflict), "unsupported", "BUS_ROLE")
        _, daw = convert(route.EXPORT, route.fixture(route.routed))
        with ZipFile(BytesIO(daw)) as z:
            members = {key: z.read(key) for key in z.namelist()}

        def changed(before, after):
            out = BytesIO()
            with ZipFile(out, "w") as z:
                for name, content in members.items():
                    if name == "project.xml":
                        self.assertIn(before, content)
                        content = content.replace(before, after, 1)
                    z.writestr(name, content)
            return out.getvalue()

        self.failure(route.IMPORT, changed(b'destination="effect1"', b'destination="master"'),
                     "unsupported", "SEND_TARGET")
        self.failure(route.IMPORT, changed(b'destination="submix1"', b'destination="effect1"'),
                     "unsupported", "OUTPUT")
        self.failure(route.IMPORT, changed(b'type="post"', b'type="unknown"'), "unsupported", "SEND")
        self.failure(route.IMPORT, changed(b'destination="effect1"', b'destination="missing"'),
                     "invalid", "VALUE")

    def test_legacy_production_bindings_and_pan(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_production_daw as mix
        src = mix.fixture(mix.add_pan)
        _, daw = convert(mix.EXPORT, src)
        _, package = convert(dict(mix.IMPORT, target="ostfp@1.2.0"), daw)
        meta, back = convert(mix.LEGACY, package)
        self.assertEqual(meta["report"]["panCurves"], 2)
        self.assertIn("LEGACY_PROJECTION", {w["code"] for w in meta["warnings"]})
        _, final = convert(mix.IMPORT, back)
        mix.verify(src, final)

        def changed(change):
            with ZipFile(BytesIO(package)) as z:
                parts = {name: z.read(name) for name in z.namelist()}
            manifest = json.loads(parts["manifest.json"])
            session = json.loads(parts["session.json"])
            change(manifest, session, parts)
            parts["session.json"] = json.dumps(session).encode()
            manifest["documents"][0]["sha256"] = sha256(parts["session.json"]).hexdigest()
            parts["manifest.json"] = json.dumps(manifest).encode()
            out = BytesIO()
            with ZipFile(out, "w") as z:
                for key, data in parts.items():
                    z.writestr(key, data)
            return out.getvalue()

        tagged = changed(lambda m, s, p: s.update(hostExtensions=[
            dict(namespace="urn:example:mix", version="1.0", data=dict(cueDb=-3))]))
        info, projected = convert(dict(mix.LEGACY, options=dict(omitHostExtensions=True)), tagged)
        self.assertIn("HOST_EXTENSIONS_OMITTED", {w["code"] for w in info["warnings"]})
        self.assertEqual(projected, back)
        self.failure(dict(mix.LEGACY, options=dict(omitHostExtensions=1)), tagged, "invalid", "OPTION")
        for change, status, code in (
            (lambda m, s, p: s["score"].update(sha256="0"*64), "invalid", "BINDING"),
            (lambda m, s, p: m["bindings"].clear(), "invalid", "BINDING"),
            (lambda m, s, p: m["bindings"].append(m["bindings"][0]), "invalid", "BINDING"),
            (lambda m, s, p: p.update({m["assets"][0]["path"]: b"altered"}), "invalid", "DIGEST"),
            (lambda m, s, p: s["audioRegions"][0].update(sourceStartFrame=-1), "invalid", "RANGE"),
            (lambda m, s, p: s["automation"][0]["points"][1].update(atTick=0), "invalid", "PAN_POINT"),
            (lambda m, s, p: s["automation"][0]["target"].update(parameter="gainDb"), "unsupported", "AUTOMATION"),
            (lambda m, s, p: s["automation"].append(s["automation"][0]), "invalid", "DUPLICATE"),
            (lambda m, s, p: s.update(hostExtensions=[{}]), "unsupported", "SESSION_STATE"),
        ):
            with self.subTest(code=code):
                self.failure(mix.LEGACY, changed(change), status, code)

    def test_score_daw_track_limit(self):
        import copy
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_score_daw as daw
        score = json.loads(daw.fixture())
        for i in range(2, 65):
            track = copy.deepcopy(score["tracks"][0])
            track["id"] = f"t{i}"
            track["name"] = f"Part {i+1}"
            for j, clip in enumerate(track["clips"]):
                clip["id"] = f"c{i}_{j}"
                clip["notes"][0]["id"] = f"n{i}_{j}"
            score["tracks"].append(track)
        path = self.failure(daw.EXPORT, json.dumps(score).encode(), "limit", "TRACKS")
        self.assertEqual(path, "/tracks/64")
        score["tracks"].pop()
        raw = json.dumps(score).encode()
        _, data = convert(daw.EXPORT, raw)
        _, back = convert(daw.IMPORT, data)
        self.assertEqual(daw.projection(raw), daw.projection(back))

    def test_score_daw_boundaries(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_score_daw as daw
        score = json.loads(daw.fixture())
        note = score["tracks"][0]["clips"][0]["notes"][0]
        note["start"] = 481
        _, data = convert(daw.EXPORT, json.dumps(score).encode())
        for ppq in (0, 960001, True):
            self.failure(dict(daw.IMPORT, options=dict(daw.IMPORT["options"], ppq=ppq)), data, "invalid", "PPQ")
        self.failure(dict(daw.IMPORT, options=daw.EXPORT["options"]), data, "unsupported", "OFF_GRID")
        note["enabled"] = False
        self.failure(daw.EXPORT, json.dumps(score).encode(), "unsupported", "DISABLED_NOTE")
        note.pop("enabled")
        tempo = score["timeline"]["tempoChanges"][1]
        tempo["interpolation"] = "linear"
        self.failure(daw.EXPORT, json.dumps(score).encode(), "unsupported", "RAMP")
        tempo["at"] = 0
        self.failure(daw.EXPORT, json.dumps(score).encode(), "invalid", "RANGE")

    def test_nested_pan_windows(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_lane_pan as pan
        for mode in ("hold", "linear"):
            data = pan.fixture(mode)
            _, source = convert(pan.EXPORT, data)
            preview, flat = convert(dict(pan.IMPORT, options=pan.OPTIONS), source)
            self.assertIn("MATERIALIZED_PAN", [w["code"] for w in preview["warnings"]])
            report = preview["report"]["clipTiming"]
            self.assertEqual((report["panTargets"], report["panWindows"]), (1, 3))
            _, saved = convert(pan.EXPORT, flat)
            self.assertEqual(pan.points(saved), pan.points(pan.check(mode)))
            self.assertEqual(report["panPoints"], len(pan.points(saved)))
            self.assertEqual(json.loads(convert(pan.IMPORT, saved)[1]), json.loads(flat))
        self.failure(dict(pan.IMPORT, options=dict(resolveLaneAutomation=True)),
                     source, "unsupported", "RESOLVE_CLIP_TIMING")

    def test_note_track_export(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_midi_notes as example
        req = example.REQUEST
        data = example.fixture()
        h, saved = convert(req, data)
        example.verify(saved)
        self.assertEqual(h["report"]["defaultedVelocities"], 1)
        self.assertEqual(h["report"]["endTick"], 1440)
        self.assertIn("DEFAULT_VELOCITY", {w["code"] for w in h["warnings"]})
        model = json.loads(data)
        for field, value, code in [("pitch", True, "RANGE"), ("velocity", 0, "RANGE"),
                                   ("endTick", 2**28, "NOTE_TIME"), ("startTick", -1, "NOTE_TIME"),
                                   ("channel", 17, "RANGE"), ("name", "extra", "NOTE")]:
            altered = dict(model, notes=[dict(model["notes"][0], **{field: value})])
            self.failure(req, json.dumps(altered).encode(), "invalid", code)
        notes = [dict(startTick=0, endTick=0x0fffffff, pitch=127, channel=16, velocity=127, releaseVelocity=127)]
        edge = json.dumps(dict(model, ppq=32767, notes=notes)).encode()
        _, raw = convert(req, edge)
        _, reopened = convert(dict(source="smf@1", target="midi-events@1"), raw)
        self.assertEqual(json.loads(reopened)["tracks"][0][1], dict(tick=0x0fffffff, status=143, data="7f7f"))
        self.failure(req, json.dumps(dict(model, notes=notes*2)).encode(), "unsupported", "NOTE_OVERLAP")
        self.failure(req, json.dumps(dict(model, notes=[])).encode(), "invalid", "NOTES")
        self.failure(req, json.dumps(dict(model, notes=notes*32768)).encode(), "limit", "NOTES")
        self.failure(dict(req, trackIds=["t1"]), data, "unsupported", "OPTION")

    def test_production_mixed_pan_tail(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_routed_automation as example
        source = example.fixture()
        stream = BytesIO()
        with ZipFile(BytesIO(source)) as z, ZipFile(stream, "w") as out:
            for name in z.namelist():
                data = z.read(name)
                if name == "project.xml":
                    root = ET.fromstring(data)
                    pan = root.find("Arrangement/Lanes/Points")
                    ET.SubElement(pan, "RealPoint", time="5", value=".625", interpolation="linear")
                    data = ET.tostring(root)
                out.writestr(name, data)
        raw = stream.getvalue()
        for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
            req, back = example.routes(fmt, False)
            self.failure(req, raw, "unsupported", "INTERPOLATION")
            req["options"]["linearizeMixedPan"] = True
            self.failure(req, raw, "unsupported", "PAN_END")
            req["options"]["extendAutomationTail"] = True
            meta, pack = convert(req, raw)
            self.assertEqual(meta["report"]["automationEndTickExclusive"], 4801)
            self.assertEqual(meta["report"]["linearizedPanChannels"], ["strip1"])
            self.assertTrue({"PAN_LINEARIZED", "AUTOMATION_TAIL_EXTENDED"} <= {w["code"] for w in meta["warnings"]})
            with ZipFile(BytesIO(pack)) as z:
                self.assertEqual(json.loads(z.read("score.ostf"))["timeline"]["duration"], 4801)
                curves = json.loads(z.read("session.json"))["automation"]
                pans = {c["target"]["channelId"]: c for c in curves if c["target"]["parameter"] == "pan"}
                self.assertEqual(pans["strip1"]["interpolation"], "linear")
                self.assertEqual(pans["strip1"]["points"], [dict(atTick=0, value=-.75), dict(atTick=4800, value=.25)])
                self.assertEqual(pans["strip2"]["interpolation"], "step")
            _, saved = convert(back, pack)
            h, replay = convert(req, saved)
            self.assertNotIn("linearizedPanChannels", h["report"])
            self.assertNotIn("automationEndTickExclusive", h["report"])
            with ZipFile(BytesIO(replay)) as z:
                self.assertEqual(json.loads(z.read("score.ostf"))["timeline"]["duration"], 4801)
                self.assertEqual(json.loads(z.read("session.json"))["automation"], curves)
        for name in ("linearizeMixedPan", "extendAutomationTail"):
            self.failure(dict(req, options=dict(req["options"], **{name: 1})), raw, "invalid", "OPTION")

    def test_production_routed_automation(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_routed_automation as example
        for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
            for printing in (False, True):
                req, back = example.routes(fmt, printing)
                data = example.fixture(loop=printing)
                h, pack = convert(req, data)
                self.assertEqual(h["report"]["clipTiming"]["routedEnvelopes"], 3)
                self.assertEqual(h["report"]["panCurves"], 2)
                warnings = {w["code"] for w in h["warnings"]}
                self.assertIn("AUTOMATION_ROUTED", warnings)
                if printing:
                    self.assertIn("AUDIO_LOOP_PRINTED", warnings)
                    self.assertEqual(h["report"]["printedVolumeRegions"], 1)
                    self.assertTrue(h["report"]["renderedRegions"][0]["printedLoop"])
                else:
                    self.assertEqual(h["report"]["gainCurves"], 1)
                _, saved = convert(back, pack)
                example.verify(data, saved, printing)
                self.failure(req, example.fixture(duplicate=True, loop=printing),
                             "unsupported", "AUTOMATION_CONFLICT")
            self.failure(dict(req, options=dict(req["options"], resolveAudioLoops=False)), data,
                         "unsupported", "VOLUME_CLIP")
            disabled = dict(req, options=dict(req["options"], resolveLaneAutomation=False,
                                              renderRegions=False, renderVolumeAutomation=False))
            self.failure(disabled, data, "unsupported", "LANE")

    def test_production_volume_print(self):
        import sys
        import wave
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_lane_volume as volume
        opts = dict(profile="production-daw-v1", ppq=960, **volume.OPTIONS,
                    renderRegions=True, renderVolumeAutomation=True)
        for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
            inbound = dict(source=worker.DAW, target=fmt, options=opts)
            outbound = dict(source=fmt, target=worker.DAW, options=dict(profile=opts["profile"]))
            for unit in ("decibel", "linear"):
                for mode in ("linear", "hold"):
                    fixture, _ = volume.fixture(unit, mode)
                    _, data = convert(volume.EXPORT, fixture)
                    h, pack = convert(inbound, data)
                    self.assertIn("PRINTED_VOLUME", {w["code"] for w in h["warnings"]})
                    self.assertEqual(h["report"]["printedVolumeRegions"], 1)
                    _, saved = convert(outbound, pack)
                    self.assertEqual(volume.verify(saved, unit, mode), 0)
                    with ZipFile(BytesIO(saved)) as z:
                        root = ET.fromstring(z.read("project.xml"))
                        self.assertEqual(len(root.findall(".//Points")), 1)
                        self.assertEqual(root.find(".//Points").get("unit"), "normalized")
            silent = json.loads(fixture)
            def zero_low(node):
                if node[0] == "RealPoint" and node[1]["value"] == ".25":
                    node[1]["value"] = "0"
                for child in node[2]:
                    zero_low(child)

            zero_low(silent["project"])
            _, data = convert(volume.EXPORT, json.dumps(silent).encode())
            _, pack = convert(inbound, data)
            with ZipFile(BytesIO(pack)) as z:
                wav, = [name for name in z.namelist() if name.endswith(".wav")]
                with wave.open(BytesIO(z.read(wav))) as w:
                    self.assertEqual(w.readframes(3000), (4000*256).to_bytes(3, "little") * 3000)
                    self.assertEqual(w.readframes(4000), bytes(12000))
        self.failure(dict(inbound, options=dict(opts, renderRegions=False)), data,
                     "unsupported", "RENDER_REGIONS")
        self.failure(dict(inbound, options=dict(opts, gainAutomation=True)), data, "invalid", "OPTION")
        self.failure(dict(inbound, options=dict(opts, renderVolumeAutomation=1)), data, "invalid", "OPTION")

    def test_production_lane_automation(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_lane_pan as pan
            import check_lane_volume as volume
        basic = dict(profile="production-daw-v1", allowNoteOnly=True, gainAutomation=True)
        opts = dict(basic, **pan.OPTIONS, ppq=960)
        for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
            inbound = dict(source=worker.DAW, target=fmt, options=opts)
            outbound = dict(source=fmt, target=worker.DAW, options=basic)
            for mode in ("hold", "linear"):
                _, data = convert(pan.EXPORT, pan.fixture(mode))
                h, pack = convert(inbound, data)
                self.assertIn("MATERIALIZED_PAN", {w["code"] for w in h["warnings"]})
                self.assertEqual(h["report"]["clipTiming"]["panWindows"], 3)
                _, saved = convert(outbound, pack)
                self.assertEqual(pan.points(saved), pan.points(pan.check(mode)))
            for unit, mode, low in (("decibel", "linear", -12), ("decibel", "hold", -12),
                                    ("linear", "hold", -12.041199826559248)):
                fixture, _ = volume.fixture(unit, mode)
                _, data = convert(volume.EXPORT, fixture)
                h, pack = convert(inbound, data)
                self.assertIn("MATERIALIZED_VOLUME", {w["code"] for w in h["warnings"]})
                result, saved = convert(outbound, pack)
                for meta in (h, result):
                    self.assertEqual((meta["report"]["panCurves"], meta["report"]["gainCurves"]), (1, 1))
                with ZipFile(BytesIO(saved)) as z, ZipFile(BytesIO(data)) as original:
                    root = ET.fromstring(z.read("project.xml"))
                    curve = root.find(".//Points[@unit='decibel']")
                    points = curve.findall("RealPoint")
                    self.assertEqual([float(p.get("time")) for p in points], [0, 3.75, 4, 4.25])
                    self.assertEqual({p.get("interpolation") for p in points}, {mode})
                    self.assertAlmostEqual(float(points[2].get("value")), low, places=10)
                    self.assertEqual(z.read(root.find(".//Audio/File").get("path")),
                                     original.read("audio/test.wav"))
                _, replay = convert(inbound, saved)
                for raw in (pack, replay):
                    with ZipFile(BytesIO(raw)) as z:
                        lanes = json.loads(z.read("session.json"))["automation"]
                        lane, = [r for r in lanes if r["target"]["parameter"] == "gainDb"]
                        self.assertEqual([p["atTick"] for p in lane["points"]], [0, 3600, 3840, 4080])
                        self.assertAlmostEqual(lane["points"][2]["value"], low, places=10)
            self.failure(dict(outbound, options=dict(basic, gainAutomation=False)), pack,
                         "unsupported", "AUTOMATION")
        self.failure(dict(inbound, options=dict(opts, resolveClipTiming=False)), data,
                     "unsupported", "RESOLVE_CLIP_TIMING")
        self.failure(dict(inbound, options=dict(opts, gainAutomation=1)), data, "invalid", "OPTION")
        _, ramp = convert(volume.EXPORT, volume.fixture("linear", "linear")[0])
        self.failure(inbound, ramp, "unsupported", "GAIN_INTERPOLATION")
        silent = json.loads(volume.fixture("linear", "hold")[0])
        def points(node):
            if node[0] == "RealPoint" and node[1]["value"] == ".25":
                yield node[1]
            for child in node[2]:
                yield from points(child)

        low_point, = points(silent["project"])
        low_point["value"] = "0"
        _, silence = convert(volume.EXPORT, json.dumps(silent).encode())
        self.failure(inbound, silence, "unsupported", "GAIN_SILENCE")

    def test_nested_pan_boundaries(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_lane_pan as pan
        route = dict(pan.IMPORT, options=pan.OPTIONS)
        model = json.loads(pan.fixture("hold"))
        lane = model["project"][2][-1][2][0][2][0]
        first, second = lane[2][0][2]
        curve = first[2][0][2][-1]

        def original():
            return convert(pan.EXPORT, json.dumps(model).encode())[1]

        first[1]["enable"] = "false"
        meta, flat = convert(route, original())
        self.assertEqual(meta["report"]["clipTiming"]["disabledPanWindows"], 2)
        self.assertEqual([p[0] for p in pan.points(convert(pan.EXPORT, flat)[1])], [0, 6, 7, 8])
        first[1].pop("enable")
        second[1]["time"] = "4"
        self.failure(route, original(), "unsupported", "AUTOMATION_CONFLICT")
        second[1]["time"] = "6"
        lane[2].append(curve)
        self.failure(route, original(), "unsupported", "AUTOMATION_CONFLICT")
        lane[2].pop()
        curve[2][1][1]["interpolation"] = "linear"
        self.failure(route, original(), "unsupported", "AUTOMATION_SHAPE")
        curve[2][2][1]["interpolation"] = "linear"
        self.failure(route, original(), "unsupported", "AUTOMATION_JUMP")
        curve[2][1][1]["time"] = ".25"
        self.failure(route, original(), "unsupported", "AUTOMATION_SHAPE")
        curve[2][1][1]["time"] = "0"
        for point in curve[2][1:]:
            point[1]["interpolation"] = "hold"
        first[1]["duration"] = "1000000"
        self.failure(route, original(), "limit", "EXPANSION")

    def test_lane_automation_preserved_or_rejected(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_clip_tree as fixture
        model = json.loads(fixture.lanes())
        lane = model["project"][2][-1][2][0][2][0]
        pair = lane[2][0][2][0][2][0]
        pair[2].append(lane[2].pop())
        _, original = convert(fixture.EXPORT, json.dumps(model).encode())
        self.assertEqual(json.loads(convert(fixture.IMPORT, original)[1]), model)
        self.failure(dict(fixture.IMPORT, options=dict(resolveClipTiming=True)), original,
                     "unsupported", "LANE_CONTENT")
        pair[2].pop()
        for _ in range(6):
            pair[2] = [["Lanes", {}, pair[2]]]
        self.failure(fixture.EXPORT, json.dumps(model).encode(), "limit", "CLIP_DEPTH")

    def test_clip_tree(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_clip_tree as fixture
            fixture.check()
        data = fixture.nested()
        route = fixture.EXPORT
        _, original = convert(route, data)
        self.failure(dict(fixture.IMPORT, options=dict(resolveNotes=True)), original,
                     "unsupported", "RESOLVE_CLIP_TIMING")
        back = dict(fixture.IMPORT, options=dict(resolveClipTiming=True))
        model = json.loads(data)
        group = model["project"][2][-1][2][0][2][0][2][0]
        outer = group[2][0]
        outer[1]["enable"] = "false"
        _, original = convert(route, json.dumps(model).encode())
        meta, flat = convert(back, original)
        clips = json.loads(flat)["project"][2][-1][2][0][2][0][2][0][2]
        self.assertEqual([c[1].get("enable") for c in clips], ["false", "false", None])
        outer[1]["duration"] = "100000"
        _, original = convert(route, json.dumps(model).encode())
        self.failure(back, original, "limit", "EXPANSION")
        inner = outer[2][0][2][0]
        inner[1]["reference"] = "sub"
        inner[2] = []
        self.failure(route, json.dumps(model).encode(), "invalid", "CLIP_CYCLE")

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

    def test_notation_project(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_notation_project as projects
        projects.check()
        raw = (projects.FIXTURES / "choir-input.musicxml").read_bytes()
        req = dict(source="musicxml@4.0", target="ostfp@1.2.0")
        self.failure(dict(req, options=dict(projectId="../bad")), raw, "invalid", "PROJECT_ID")
        self.failure(dict(req, trackIds=[]), raw, "unsupported", "OPTION")
        self.failure(dict(req, source="mxl@4.0"), raw, "invalid", "CONTAINER")
        missing = raw.replace(b'<sound tempo="96"/>', b"")
        h, archive = convert(dict(req, options=dict(fallbackBpm=112)), missing)
        self.assertIn("ASSUMED_OPENING_TEMPO", {w["code"] for w in h["warnings"]})
        _, core = convert(dict(source=req["target"], target="ostf@5.2.0"), archive)
        score = json.loads(core)
        self.assertEqual(score["timeline"]["tempoChanges"][0]["bpm"], 112)
        back = dict(source=req["target"], target=req["source"])
        for code in ("PERFORMANCE", "ROUTING"):
            changed = json.loads(core)
            part = changed["tracks"][0]
            if code == "PERFORMANCE":
                part["clips"][0]["notes"][0]["velocity"] = 99
            else:
                part["midi"]["channel"] = 7
            pkg = worker.midi_project.store_legacy(json.dumps(changed).encode(), "take", "Song", worker.LIMIT)
            self.failure(back, pkg, "unsupported", code)

    def test_notation_phrase_selection(self):
        src = "ostfp@1.2.0"
        req = dict(source=src, target="musicxml@4.0", options=dict(lyricSource="phrases"))
        raw = (ROOT.parent / "musicxml-playback/choir-input.musicxml").read_bytes()
        _, original = convert(dict(source="musicxml@4.0", target=src), raw)
        _, data = convert(dict(source=src, target="ostf@5.2.0"), original)
        score = json.loads(data)
        words = score["lyrics"]
        words["phrases"][0]["text"] = "青空"

        def package():
            return worker.midi_project.store_legacy(json.dumps(score).encode(), "test", "Score", worker.LIMIT)

        self.failure(req, package(), "unsupported", "PHRASE_SPLIT_REQUIRED")
        self.failure(dict(req, options=dict(syncLyrics=True)), package(), "unsupported", "LYRIC_BINDING")
        self.failure(dict(req, options=dict(lyricSource="unknown")), package(), "invalid", "LYRIC_SOURCE")
        ids = [u["id"] for u in words["units"][:2]]
        mapping = dict(zip(ids, "空青"))
        req["options"]["phraseUnits"] = mapping
        self.failure(req, package(), "invalid", "PHRASE_TEXT")
        mapping.update(zip(ids, "青空"))
        mapping["unknown"] = "余"
        self.failure(req, package(), "invalid", "PHRASE_UNITS")
        del mapping["unknown"]
        words["units"].reverse()
        for fmt in ("musicxml@4.0", "mxl@4.0"):
            h, output = convert(dict(req, target=fmt), package())
            self.assertEqual(h["report"]["conflictingPhrases"], 1)
            self.assertIn("LYRIC_SOURCE_SELECTED", {item["code"] for item in h["warnings"]})
            _, back = convert(dict(source=fmt, target=worker.CORE), output)
            lines = json.loads(back)["notation"]["lyrics"]
            self.assertEqual([lines[i]["components"][0]["text"] for i in (0, 2)], ["青", "空"])
            self.assertEqual(lines[1], score["notation"]["lyrics"][1])
            _, sung = convert(dict(req, target=fmt, options=dict(lyricSource="units")), package())
            self.assertEqual(sung, convert(dict(source=src, target=fmt), original)[1])
        words["units"][-1]["pronunciation"] = "a"
        self.failure(req, package(), "unsupported", "LYRIC_READING")
        readings = dict(req, options=dict(lyricSource="readings"))
        h, out = convert(readings, package())
        self.assertIn(b">a<", out)
        self.assertEqual(h["report"]["projectedReadings"], 1)
        self.assertIn("READINGS_AS_TEXT", {item["code"] for item in h["warnings"]})
        words["units"][-1]["phonetics"] = []
        self.failure(readings, package(), "unsupported", "LYRIC_READING")

    def test_notation_lyric_sync(self):
        src = "ostfp@1.2.0"
        req = dict(source=src, target="musicxml@4.0", options=dict(syncLyrics=True))
        raw = (ROOT.parent / "musicxml-playback/choir-input.musicxml").read_bytes()
        _, original = convert(dict(source="musicxml@4.0", target=src), raw)
        _, data = convert(dict(source=src, target="ostf@5.2.0"), original)
        score = json.loads(data)
        words = score["lyrics"]

        def package():
            return worker.midi_project.store_legacy(json.dumps(score).encode(), "test", "Score", worker.LIMIT)

        _, plain = convert(dict(req, options={}), original)
        self.assertEqual(convert(req, original)[1], plain)
        self.failure(dict(req, options=dict(syncLyrics=1)), original, "invalid", "OPTION")
        words["units"][0]["text"] = "そ"
        (reply, payload), = replay(frame(dict(req, options={}, op="preview"), package()))
        self.assertEqual((reply["status"], payload), ("unsupported", b""))
        voice = words["voices"][0]
        notes = score["tracks"][0]["clips"][0]["notes"]
        notes.append(dict(id="added", pitch=69, start=960, duration=240, velocity=80))
        words["phrases"].append(dict(id="ph", documentId=voice["documentId"], text="ら"))
        words["units"].append(dict(id="u", phraseId="ph", text="ら"))
        words["alignments"].append(dict(id="link", voiceId=voice["id"], unitIds=["u"], noteIds=["added"]))
        req["options"]["syncNoteSet"] = True
        for fmt in ("musicxml@4.0", "mxl@4.0"):
            h, out = convert(dict(req, target=fmt), package())
            self.assertEqual((h["report"]["changedLyrics"], h["report"]["addedLyrics"]), (1, 1))
            self.assertIn("SYNCED_LYRICS", {w["code"] for w in h["warnings"]})
            _, back = convert(dict(source=fmt, target=worker.CORE), out)
            recovered = json.loads(back)
            before = score["notation"]["lyrics"]
            after = recovered["notation"]["lyrics"]
            self.assertEqual(after[0]["components"][0], dict(kind="text", language="ja", text="そ"))
            self.assertEqual(after[1], before[1])
            extra = next(line for line in after if line["components"][0]["text"] == "ら")
            self.assertEqual(extra["verse"], "1")
            attack = recovered["tracks"][0]["clips"][0]["notes"][-1]
            self.assertEqual(extra["eventId"], "p1:event:" + attack["id"][3:] + ":0")
            self.assertEqual((attack["pitch"], attack["start"]), (69, 960))
        words["units"][0]["pronunciation"] = "so"
        self.failure(req, package(), "unsupported", "LYRIC_READING")
        del words["units"][0]["pronunciation"]
        words["alignments"][-1]["voiceId"] = words["voices"][-1]["id"]
        self.failure(req, package(), "unsupported", "LYRIC_BINDING")
        words["alignments"][-1]["noteIds"] = ["missing"]
        self.failure(req, package(), "unsupported", "LYRIC_TARGET")

    def test_sync_note_set(self):
        src = "ostfp@1.2.0"
        req = dict(source=src, target="musicxml@4.0", options=dict(syncNoteSet=True))
        raw = (ROOT.parent / "musicxml-playback/chord-input.musicxml").read_bytes()
        _, original = convert(dict(source="musicxml@4.0", target=src), raw)
        _, core = convert(dict(source=src, target="ostf@5.2.0"), original)

        def package():
            return worker.midi_project.store_legacy(json.dumps(score).encode(), "test", "Score", worker.LIMIT)

        for insert, remove in ((True, False), (False, True), (True, True)):
            score = json.loads(core)
            notes = score["tracks"][0]["clips"][0]["notes"]
            if remove:
                notes.pop(0)
            if insert:
                notes.append(dict(id="new-attack", start=0, duration=240, pitch=69, velocity=80))
            data = package()
            self.failure(dict(req, options=dict(syncNoteTiming=True)), data, "unsupported", "TIMING_BINDING")
            for fmt in ("musicxml@4.0", "mxl@4.0"):
                h, output = convert(dict(req, target=fmt), data)
                self.assertEqual(h["report"]["insertedNotes"], int(insert))
                self.assertEqual(h["report"]["removedNotes"], int(remove))
                _, back = convert(dict(source=fmt, target=worker.CORE), output)
                restored = json.loads(back)
                actual = restored["tracks"][0]["clips"][0]["notes"]
                def gates(rows):
                    return sorted((n["pitch"], n["start"], n["duration"]) for n in rows)
                self.assertEqual(gates(actual), gates(notes))
                linked = restored["lyrics"]["alignments"][0]["noteIds"]
                self.assertEqual([n["pitch"] for n in actual if n["id"] in linked], [64])
                self.assertEqual(score["lyrics"]["units"], restored["lyrics"]["units"])
        score = json.loads(core)
        notes = score["tracks"][0]["clips"][0]["notes"]
        notes.pop(1)
        self.failure(req, package(), "unsupported", "NOTE_LYRIC")
        notes.append(notes[0])
        self.failure(req, package(), "invalid", "DUPLICATE_ID")
        self.failure(dict(req, options=dict(syncNoteSet=1)), original, "invalid", "OPTION")
        h, out = convert(req, original)
        self.assertEqual(out, convert(dict(req, options={}), original)[1])

    def test_sync_written_timing(self):
        src = "ostfp@1.2.0"
        req = dict(source=src, target="musicxml@4.0", options={"syncNoteTiming": True})
        for name in ("choir", "chord", "dotted", "rests"):
            raw = (ROOT.parent / f"musicxml-playback/{name}-input.musicxml").read_bytes()
            _, original = convert(dict(source="musicxml@4.0", target=src), raw)
            _, data = convert(dict(source=src, target="ostf@5.2.0"), original)
            score = json.loads(data)
            notes = score["tracks"][0]["clips"][0]["notes"]
            at = notes[0]["start"]
            for note in notes:
                if note["start"] == at:
                    note["start"] += 240
                    note["duration"] -= 240

            def package():
                return worker.midi_project.store_legacy(json.dumps(score).encode(), "test", "Score", worker.LIMIT)

            def gates(doc):
                return [[(n["start"], n["duration"], n["pitch"]) for n in t["clips"][0]["notes"]]
                        for t in doc["tracks"]]

            edited = package()
            (r, body), = replay(frame(dict(req, options={}, op="preview"), edited))
            self.assertEqual((r["status"], body), ("unsupported", b""))
            for fmt in ("musicxml@4.0", "mxl@4.0"):
                h, rendered = convert(dict(req, target=fmt), edited)
                self.assertEqual(h["report"]["retimedNotes"], 3 if name == "chord" else 1)
                self.assertIn("SYNCED_NOTE_TIMING", {item["code"] for item in h["warnings"]})
                _, restored = convert(dict(source=fmt, target=worker.CORE), rendered)
                back = json.loads(restored)
                self.assertEqual(gates(score), gates(back))
                self.assertEqual(score["lyrics"], back["lyrics"])
                self.assertEqual(score["timeline"], back["timeline"])
            if name == "chord":
                tail = next(e for e in score["notation"]["events"] if e["id"] == "event:xml1.0:1")
                tail["offsetQuarter"]["numerator"] += 1
                self.failure(req, package(), "unsupported", "TIMING_TIE")
            if name == "choir":
                notes[0]["pitch"] += 1
                both = dict(req, options=dict(syncNoteTiming=True, syncNotePitches=True))
                h, output = convert(both, package())
                self.assertEqual(h["report"]["syncedNotes"], 1)
                _, restored = convert(dict(source=req["target"], target=worker.CORE), output)
                self.assertEqual(gates(score), gates(json.loads(restored)))
                notes[0]["duration"] = 239
                self.failure(both, package(), "unsupported", "TIMING_LAYOUT")
                notes[0]["duration"] = 0
                self.failure(both, package(), "invalid", "TIMING_RANGE")
        self.failure(dict(req, options=dict(syncNoteTiming=1)), original, "invalid", "OPTION")
        h, output = convert(req, original)
        self.assertEqual(h["report"]["retimedNotes"], 0)
        self.assertEqual(output, convert(dict(req, options={}), original)[1])

    def test_sync_written_pitches(self):
        src = "ostfp@1.2.0"
        req = dict(source=src, target="musicxml@4.0", options={"syncNotePitches": True})
        raw = (ROOT.parent / "musicxml-playback/chord-input.musicxml").read_bytes()
        _, original = convert(dict(source="musicxml@4.0", target=src), raw)
        _, data = convert(dict(source=src, target="ostf@5.2.0"), original)
        score = json.loads(data)
        note = score["tracks"][0]["clips"][0]["notes"][0]
        note["pitch"] += 1

        def package():
            return worker.midi_project.store_legacy(json.dumps(score).encode(), "test", "Score", worker.LIMIT)

        edited = package()
        for fmt in ("musicxml@4.0", "mxl@4.0"):
            h, output = convert(dict(req, target=fmt), edited)
            self.assertEqual((h["report"]["syncedNotes"], h["report"]["syncedEvents"]), (1, 3))
            self.assertIn("SYNCED_NOTE_PITCH", {x["code"] for x in h["warnings"]})
            _, back = convert(dict(source=fmt, target=worker.CORE), output)
            self.assertEqual(json.loads(back)["tracks"][0]["clips"][0]["notes"][0]["pitch"], 61)
        (r, body), = replay(frame(dict(req, options={}, op="preview"), edited))
        self.assertEqual((r["status"], body), ("unsupported", b""))
        self.failure(dict(req, options=dict(syncNotePitches=1)), edited, "invalid", "OPTION")
        note["pitch"] = 128
        self.failure(req, package(), "invalid", "PITCH")
        note["pitch"] = 61
        events = score["notation"]["events"]
        first = next(e for e in events if e["kind"] == "note")
        first["writtenPitch"]["octave"] += 1
        self.failure(req, package(), "unsupported", "PITCH_TIE")
        first["id"] = "unbound"
        self.failure(req, package(), "unsupported", "PITCH_BINDING")

    def test_notation_clock_normalization(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_notation_clock as clock
        clock.check()
        req = dict(source="musicxml@4.0", target=worker.CORE)
        raw = clock.fixture()
        matching = raw.replace(b"</direction>", b'<sound tempo="96"/></direction>')
        for fmt, data in ((req["source"], matching), ("mxl@4.0", unmarked_mxl(raw))):
            h, score = convert(dict(req, source=fmt), data)
            self.assertTrue({"TEMPO_UNIT_NORMALIZED", "DIVISIONS_NORMALIZED"} <=
                            {w["code"] for w in h["warnings"]})
            self.assertEqual(h["report"]["normalizedTempoMarks"][0]["dots"], 1)
            self.assertEqual(h["report"]["normalizedDivisions"][0]["measure"], 2)
            for dst in ("ostfp@1.2.0", "ostfp@2.0.0"):
                _, project = convert(dict(source=fmt, target=dst), data)
                _, normalized = convert(dict(source=dst, target=fmt), project)
                _, reopened = convert(dict(source=fmt, target=worker.CORE), normalized)
                self.assertEqual(reopened, score)
        for bad in (matching.replace(b'tempo="96"', b'tempo="95"'),
                    clock.fixture("eighth", "1.000001", False), clock.fixture("whole", "251", False),
                    raw.replace(b"<beat-unit-dot/>", b"<beat-unit-dot/>"*2),
                    raw.replace(b"<beat-unit-dot/>", b'<beat-unit-dot color="red"/>'),
                    raw.replace(b"<divisions>12", b"<divisions>0"),
                    raw.replace(b"<divisions>12", b"<divisions>7"),
                    raw.replace(b"<divisions>12", b"<divisions>12</divisions><divisions>12"),
                    raw.replace(b"<divisions>12", b'<divisions id="extra">12')):
            (r, body), = replay(frame(dict(req, op="preview", options=dict(fallbackBpm=120)), bad))
            self.assertEqual((r["status"], body), ("unsupported", b""))

    def test_notation_mixed_chord_parts(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            from check_notation_keys import signature
            from check_notation_transpose import transpose
        src = (ROOT.parent / "musicxml-playback/choir-input.musicxml").read_bytes()
        first, second = src.split(b'<part id="Low">')
        first = first.replace(b"<time>", signature(0, "major") + b"<time>")
        second = second.replace(b"<time>", signature(2, "major") + b"<time>")
        second = second.replace(b"</attributes>", transpose(-1, -2) + b"</attributes>")
        concert = (b"<harmony><root><root-step>C</root-step></root><kind>major</kind>"
                   b"<bass><bass-step>E</bass-step></bass></harmony>")
        written = concert.replace(b">C<", b">D<").replace(b">E</bass-step>", b">F</bass-step><bass-alter>1</bass-alter>")
        for ref, chord in (("concert", concert), ("written", written)):
            opts = dict(chordReference=ref)
            route = dict(source="musicxml@4.0", target=worker.CORE, options=opts)
            for mark in (b"", concert):
                xml = (first.replace(b"<note>", mark + b"<note>", 1) + b'<part id="Low">'
                       + second.replace(b"<note>", chord + b"<note>", 1))
                _, raw = convert(route, xml)
                self.assertEqual([c["label"] for c in json.loads(raw)["harmony"]["chords"]], ["C/E"])
                _, back = convert(dict(source=worker.CORE, target=route["source"], options=opts), raw)
                self.assertEqual(worker.prepare(route, back)[1], raw)
            self.failure(route, xml.replace(b">C<", b">G<", 1), "unsupported", "SDK.UNSUPPORTED_FORMAT")

    def test_notation_chord_reference(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_notation_harmony as case
        case.check()
        xml = case.fixture()
        route = dict(source="musicxml@4.0", target=worker.CORE)
        path = self.failure(route, xml, "unsupported", "SDK.UNSUPPORTED_FORMAT")
        self.assertEqual(path, "/options/chordReference")
        for value in (None, "automatic", 1, True, []):
            self.failure(dict(route, options=dict(chordReference=value)), xml, "invalid", "CHORD_REFERENCE")
        for reference in ("concert", "written"):
            opts = dict(chordReference=reference)
            for fmt, data in ((route["source"], xml), ("mxl@4.0", unmarked_mxl(xml))):
                req = dict(source=fmt, target=worker.CORE, options=opts)
                meta, core = convert(req, data)
                self.assertIn("CHORD_REFERENCE_" + reference.upper(), {w["code"] for w in meta["warnings"]})
                self.failure(dict(source=worker.CORE, target=fmt), core, "unsupported", "SDK.UNSUPPORTED_FORMAT")
                for dst in ("ostfp@1.2.0", "ostfp@2.0.0"):
                    _, project = convert(dict(req, target=dst), data)
                    h, result = convert(dict(source=dst, target=fmt, options=opts), project)
                    self.assertEqual(h["report"]["chordReference"], reference)
                    self.assertEqual(convert(req, result)[1], core)
        written = dict(route, options=dict(chordReference="written"))
        _, score = worker.prepare(written, xml)
        _, converted = worker.prepare(dict(source=worker.CORE, target=route["source"],
                                           options=dict(chordReference="concert")), score)
        self.assertIn(b"<root-step>B</root-step><root-alter>-1</root-alter>", converted)
        self.assertIn(b"<bass-step>D</bass-step>", converted)
        impossible = xml.replace(b"<root-step>C</root-step>", b"<root-step>C</root-step><root-alter>-2</root-alter>")
        self.failure(written, impossible, "unsupported", "SDK.UNSUPPORTED_FORMAT")

    def test_notation_transpose(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_notation_transpose as case
            from check_notation_keys import signature
            from check_notation_clock import fixture as unkeyed
        case.check()
        xml = case.fixture()
        req = dict(source="musicxml@4.0", target=worker.CORE)
        for fmt, data in ((req["source"], xml), ("mxl@4.0", unmarked_mxl(xml))):
            route = dict(req, source=fmt)
            h, raw = convert(route, data)
            self.assertIn("WRITTEN_TO_SOUNDING", {w["code"] for w in h["warnings"]})
            for dst in ("ostfp@1.2.0", "ostfp@2.0.0"):
                _, project = convert(dict(source=fmt, target=dst), data)
                _, result = convert(dict(source=dst, target=fmt), project)
                self.assertEqual(convert(route, result)[1], raw)
        self.assertEqual(worker.prepare(req, xml.replace(b"-2</chromatic>", b"-2.0</chromatic>"))[1], raw)
        first, second = (ROOT.parent / "musicxml-playback/choir-input.musicxml").read_bytes().split(b'<part id="Low">')
        tr = case.transpose(-1, -2)
        duo = (first.replace(b"<time>", signature(0, "major") + b"<time>") + b'<part id="Low">'
               + second.replace(b"<time>", signature(2, "major") + b"<time>").replace(
                   b"</attributes>", tr + b"</attributes>"))
        h, combined = convert(req, duo)
        self.assertEqual(h["report"]["transpositions"][0]["part"], 2)
        self.assertEqual(json.loads(combined)["tracks"][1]["clips"][0]["notes"][0]["pitch"], 67)
        _, out = convert(dict(source=worker.CORE, target=req["source"]), combined)
        self.assertEqual(convert(req, out)[1], combined)
        for interval, pitch in [((0, 0, -1), 50), ((0, 0, 2), 86), ((4, 7, 0), 69), ((-4, -7, -1), 43)]:
            shifted = unkeyed().replace(b"</attributes>", case.transpose(*interval) + b"</attributes>", 1)
            _, result = worker.prepare(req, shifted)
            self.assertEqual(json.loads(result)["tracks"][0]["clips"][0]["notes"][0]["pitch"], pitch)
            _, back = worker.prepare(dict(source=worker.CORE, target=req["source"]), result)
            self.assertEqual(worker.prepare(req, back)[1], result)
        for bad in (xml.replace(tr, tr * 2), xml.replace(tr, case.transpose(-1, -2, -3)),
                    xml.replace(b"-2</chromatic>", b"-2.5</chromatic>"),
                    xml.replace(b"<octave>4", b"<octave>9").replace(tr, case.transpose(0, 0, 1)),
                    xml.replace(tr, case.transpose(6, -2)),
                    duo.replace(signature(2, "major"), signature(1, "major")),
                    case.keyed().replace(b"</attributes>", tr + b"</attributes>", 1)):
            (meta, body), = replay(frame(dict(req, op="preview"), bad))
            self.assertEqual(meta["status"], "unsupported")
            self.assertFalse(body)

    def test_notation_keys(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_notation_keys as case
        case.check()
        xml = case.fixture()
        sig = case.signature
        for step, alter, midi in (("D", -1, 61), ("C", 1, 61), ("B", -1, 70), ("F", 1, 66)):
            name = f"<step>{step}</step><alter>{alter}</alter>".encode()
            altered = xml.replace(b"<step>D</step>", name, 1)
            _, pitched = worker.prepare(dict(source="musicxml@4.0", target=worker.CORE), altered)
            self.assertEqual(json.loads(pitched)["tracks"][0]["clips"][0]["notes"][0]["pitch"], midi)
            _, replayed = worker.prepare(dict(source=worker.CORE, target="musicxml@4.0"), pitched)
            self.assertIn(name, replayed)
        req = dict(source="musicxml@4.0", target=worker.CORE)
        for fmt, data in ((req["source"], xml), ("mxl@4.0", unmarked_mxl(xml))):
            route = dict(req, source=fmt)
            _, raw = convert(route, data)
            for dst in ("ostfp@1.2.0", "ostfp@2.0.0"):
                _, project = convert(dict(source=fmt, target=dst), data)
                _, result = convert(dict(source=dst, target=fmt), project)
                self.assertEqual(convert(route, result)[1], raw)
        choir = (ROOT.parent / "musicxml-playback/choir-input.musicxml").read_bytes()
        both = choir.replace(b"<time>", sig(-2, "major") + b"<time>")
        _, parts = convert(req, both)
        self.assertEqual([s["initialAttributes"]["key"]["fifths"]
                          for s in json.loads(parts)["notation"]["staves"]], [-2, -2])
        if worker.notation.pdf_version() in ("4.4.9", "4.4.10"):
            pdf = dict(source=worker.CORE, target="score-pdf@1", op="preview")
            (meta, body), = replay(frame(pdf, parts))
            self.assertEqual(meta["status"], "unsupported")
            self.assertFalse(body)
        _, back = convert(dict(source=worker.CORE, target=req["source"]), parts)
        self.assertEqual(convert(req, back)[1], parts)
        for bad in (xml.replace(b"</step>", b"</step><alter>-0.5</alter>"),
                    xml.replace(b"<sign>G", b"<sign>F"),
                    both.replace(sig(-2, "major"), sig(-2, "minor"), 1),
                    xml.replace(sig(2, "major"), b""), xml.replace(b"major</mode>", b"dorian</mode>"),
                    xml.replace(sig(2, "major"), sig(8, "major")), xml.replace(b"<key>", b"<key number='1'>")):
            (meta, body), = replay(frame(dict(req, op="preview"), bad))
            self.assertEqual(meta["status"], "unsupported")
            self.assertFalse(body)
        score = json.loads(raw)
        for field, value in (("at", 1921), ("id", "other")):
            altered = json.loads(raw)
            altered["timeline"]["keyChanges"][0][field] = value
            request = dict(source=worker.CORE, target=req["source"], op="preview")
            (meta, body), = replay(frame(request, json.dumps(altered).encode()))
            self.assertEqual(meta["status"], "unsupported")
            self.assertFalse(body)
        score["song"]["key"]["tonic"]["step"] = "F"
        (meta, body), = replay(frame(request, json.dumps(score).encode()))
        self.assertEqual(meta["status"], "unsupported")
        self.assertFalse(body)

    def test_notation_symbols(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_notation_symbols as case
        case.check()
        xml = case.fixture()
        for fmt, data in (("musicxml@4.0", xml), ("mxl@4.0", unmarked_mxl(xml))):
            route = dict(source=fmt, target=worker.CORE)
            meta, raw = convert(route, data)
            self.assertIn("INFERRED_INTERVALS", {w["code"] for w in meta["warnings"]})
            for dst in ("ostfp@1.2.0", "ostfp@2.0.0"):
                _, project = convert(dict(source=fmt, target=dst), data)
                _, result = convert(dict(source=dst, target=fmt), project)
                self.assertEqual(convert(route, result)[1], raw)
        chord = xml[xml.index(b"<harmony>"):xml.index(b"</harmony>")+10]
        section = b"<direction><direction-type><rehearsal>A</rehearsal></direction-type></direction>"
        for name in ("choir", "rests"):
            src = (ROOT.parent / f"musicxml-playback/{name}-input.musicxml").read_bytes()
            opening = b'<sound tempo="96"/>'
            req = dict(source="musicxml@4.0", target=worker.CORE)
            for mark in (section, chord, chord + section):
                _, before = worker.prepare(req, src.replace(opening, mark + opening, 1))
                _, after = worker.prepare(req, src.replace(opening, opening + mark, 1))
                self.assertEqual(before, after)
                _, back = worker.prepare(dict(source=worker.CORE, target=req["source"]), after)
                self.assertEqual(worker.prepare(req, back)[1], before)
        for bad in (xml.replace(chord, chord * 2), xml.replace(b'text="maj7"', b'text="7"'),
                    xml.replace(b"<rehearsal>", b'<rehearsal color="#112233">'),
                    xml.replace(b"</harmony>", b"<degree/></harmony>"),
                    xml.replace(b"<offset>12</offset></harmony>", b"<offset>48</offset></harmony>")):
            self.assertNotEqual(bad, xml)
            req = dict(source="musicxml@4.0", target=worker.CORE, op="preview")
            (meta, payload), = replay(frame(req, bad))
            self.assertEqual(meta["status"], "unsupported")
            self.assertFalse(payload)
        for key, field, change in (("harmony", "chords", dict(duration=120)),
                                   ("harmony", "chords", dict(intervals=[0, 3, 7])),
                                   ("timeline", "sections", dict(start=480))):
            score = json.loads(raw)
            score[key][field][0].update(change)
            req = dict(source=worker.CORE, target="musicxml@4.0", op="preview")
            (meta, payload), = replay(frame(req, json.dumps(score).encode()))
            self.assertEqual(meta["status"], "unsupported")
            self.assertFalse(payload)

    def test_notation_tempo_steps(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_notation_tempos as case
        case.check()
        xml = case.fixture()
        req = dict(source="musicxml@4.0", target=worker.CORE)
        for fmt, data in ((req["source"], xml), ("mxl@4.0", unmarked_mxl(xml))):
            _, raw = convert(dict(req, source=fmt), data)
            for dst in ("ostfp@1.2.0", "ostfp@2.0.0"):
                _, project = convert(dict(source=fmt, target=dst), data)
                _, result = convert(dict(source=dst, target=fmt), project)
                self.assertEqual(convert(dict(req, source=fmt), result)[1], raw)
        for bad in (xml.replace(b'tempo="80"', b'tempo="81"'),
                    xml.replace(b"<offset>2<", b"<offset>16<"),
                    xml.replace(b"<divisions>12", b"<divisions>7"),
                    xml.replace(case.mark(80), case.mark(80) * 2),
                    xml.replace(case.mark(80), case.mark(80) + case.mark(120, 16)),
                    xml.replace(case.mark(80), case.mark(80).replace(b"<sound", b'<sound pan="10"'))):
            (meta, body), = replay(frame(dict(req, op="preview"), bad))
            self.assertEqual(meta["status"], "unsupported")
            self.assertFalse(body)
        for row in (dict(at=3840, bpm=80), dict(at=1920, bpm=120), dict(at=2400, bpm=True),
                    dict(at=2400, bpm=120, ramp=True), dict(at=2400, bpm=111.0000001)):
            score = json.loads(raw)
            score["timeline"]["tempoChanges"][-1] = row
            request = dict(source=worker.CORE, target=req["source"], op="preview")
            (meta, body), = replay(frame(request, json.dumps(score).encode()))
            self.assertEqual(meta["status"], "unsupported")
            self.assertFalse(body)

    def test_explicit_notation_tempo(self):
        raw = (ROOT.parent / "musicxml-playback/choir-input.musicxml").read_bytes()
        mark = b'<sound tempo="96"/>'
        self.assertEqual(raw.count(mark), 1)
        missing = raw.replace(mark, b"")
        route = dict(source="musicxml@4.0", target=worker.CORE, options=dict(fallbackBpm=120))
        present, score = convert(route, raw)
        self.assertNotIn("assumedOpeningBpm", present["report"])
        self.assertEqual(json.loads(score)["timeline"]["tempoChanges"][0]["bpm"], 96)
        for bpm in [0, 1001, True, None, "120", 120.5]:
            self.failure(dict(route, options=dict(fallbackBpm=bpm)), missing, "invalid", "TEMPO")
        for bad in [b'<sound tempo="bad"/>', b'<sound tempo="0"/>', b'<direction/>']:
            (meta, body), = replay(frame(dict(route, op="preview"), raw.replace(mark, bad)))
            self.assertNotIn(meta["status"], ("ok", "lossy"))
            self.assertFalse(body)
        for fmt, data in (("musicxml@4.0", missing), ("mxl@4.0", unmarked_mxl(missing))):
            req = dict(route, source=fmt)
            (meta, body), = replay(frame(dict(req, op="preview", options={}), data))
            self.assertEqual((meta["status"], body), ("unsupported", b""))
            meta, out = convert(req, data)
            self.assertEqual(meta["report"]["assumedOpeningBpm"], 120)
            self.assertNotIn("absence of an opening tempo", meta["report"]["regenerated"])
            self.assertIn("absence of an opening tempo", meta["report"]["notPreserved"])
            self.assertIn("ASSUMED_OPENING_TEMPO", [w["code"] for w in meta["warnings"]])
            self.assertEqual(json.loads(out)["timeline"]["tempoChanges"][0]["bpm"], 120)
            self.assertEqual(json.loads(out)["notation"], json.loads(score)["notation"])
            if fmt.startswith("mxl"):
                self.assertEqual(meta["report"]["musicXmlSha256"], sha256(missing).hexdigest())
            back = dict(source=worker.CORE, target=fmt)
            _, saved = convert(back, out)
            _, reopened = convert(dict(req, options={}), saved)
            self.assertEqual(json.loads(reopened), json.loads(out))
            self.failure(dict(back, options=req["options"]), out, "unsupported", "OPTION")

    def test_notation(self):
        raw = (ROOT.parent / "musicxml-playback/choir-input.musicxml").read_bytes()
        incoming = dict(source="musicxml@4.0", target=worker.CORE)
        meta, score = convert(incoming, raw)
        self.assertEqual(meta["report"]["voices"], 2)
        for target in ("mxl@4.0", "musicxml@4.0"):
            meta, data = convert(dict(source=worker.CORE, target=target), score)
            self.assertTrue(meta["report"]["projectionChecked"])
            _, again = convert(dict(source=target, target=worker.CORE), data)
            self.assertEqual(json.loads(again)["notation"], json.loads(score)["notation"])
        self.failure(dict(incoming, source="mxl@4.0"), raw, "invalid", "CONTAINER")
        self.failure(incoming, raw[:-20], "invalid", "CONTENT")
        self.failure(dict(incoming, trackIds=["a"]), raw, "unsupported", "OPTION")
        self.failure(incoming, b"x" * 1048577, "limit", "SCORE_SIZE")

    def test_print(self):
        score = (ROOT.parent / "score-pdf/meadow.ostf").read_bytes()
        route = dict(source=worker.CORE, target="score-pdf@1")
        with patch.object(worker.notation, "pdf_version", return_value=None):
            self.failure(route, score, "unsupported", "CODEC_REQUIRED")
        if worker.notation.pdf_version() in ("4.4.9", "4.4.10"):
            h, doc = convert(route, score)
            self.assertTrue(h["report"]["structureChecked"])
            self.assertTrue(doc.startswith(b"%PDF-"))

    def test_smf(self):
        source = json.loads((ROOT / "midi.json").read_bytes())
        for fmt in (1, 0):
            if fmt == 0:
                source["tracks"].pop(0)
                source["format"] = 0
            out = dict(source="midi-events@1", target=f"smf@{fmt}")
            back = dict(source=out["target"], target=out["source"])
            _, raw = convert(out, json.dumps(source).encode())
            self.assertEqual(raw[:14], struct.pack(">4sIHHH", b"MThd", 6, fmt, 1+fmt, 960))
            self.assertIn(bytes.fromhex("8170ff0503e3818200923c5f"), raw)
            _, restored = convert(back, raw)
            self.assertEqual(json.loads(restored), source)
            self.failure(back, raw[:-1], "invalid", "TRUNCATED")
            self.failure(back, raw[:12]+bytes.fromhex("e728")+raw[14:], "unsupported", "PPQ")
            self.failure(out, restored.replace(b"3c5f", b"ff5f"), "invalid", "MIDI_VALUE")

    def test_midi_status(self):
        route = dict(source="smf@0", target="midi-events@1")

        def file(hexdata):
            raw = bytes.fromhex(hexdata + "00ff2f00")
            return struct.pack(">4sIHHH4sI", b"MThd", 6, 0, 1, 480, b"MTrk", len(raw)) + raw

        meta, data = convert(route, file("00903c4081403c0000f00201f7"))
        self.assertEqual(json.loads(data)["tracks"][0][1], dict(tick=192, status=144, data="3c00"))
        self.assertEqual(meta["warnings"][1]["code"], "OPAQUE_SYSEX")
        self.failure(route, file("00903c4000ff0100003c00"), "invalid", "RUNNING_STATUS")
        self.failure(route, file("80808080"), "invalid", "VLQ")
        self.failure(route, file("00ff2f00"), "invalid", "AFTER_END")

    def test_midi_chord_markers(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_midi_chords as midi
        midi.check()
        req = dict(source=worker.CORE, target="smf@1", options=dict(chordMarkerTrack="Harmony"))
        src = midi.fixture()
        _, data = convert(req, src)
        load = dict(source="smf@1", target=worker.CORE, options=req["options"])
        self.failure(load, data.replace(b"Dm7", b"\xffm7"), "invalid", "CHORD_LABEL")
        self.failure(load, data.replace(b"Dm7", b"Dxx"), "unsupported", "CHORD_LABEL")
        self.failure(dict(req, options=dict(chordMarkerTrack="Other")), src, "unsupported", "CHORD_TRACK")
        for field, value, code in [("duration", 120, "CHORD_DURATION"), ("start", 481, "CHORD_ATTACK"),
                                   ("label", "Em7", "CHORD_SPELLING")]:
            score = json.loads(src)
            score["harmony"]["chords"][0][field] = value
            self.failure(req, json.dumps(score).encode(), "unsupported", code)
        score = json.loads(src)
        score["tracks"][0]["clips"][1]["notes"][0]["channel"] = 2
        self.failure(req, json.dumps(score).encode(), "unsupported", "CHORD_CHANNELS")

    def test_multi_channel_chord_markers(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_midi_chords as midi
        midi.check_multi()
        opts = dict(chordMarkerTrack="Harmony", multiChannelChords=True)
        req = dict(source=worker.CORE, target="smf@1", options=opts)
        raw = midi.multi_fixture()
        _, data = convert(req, raw)
        load = dict(source="smf@1", target=worker.CORE, options=opts)
        convert(load, data)
        self.failure(dict(load, options=dict(chordMarkerTrack="Harmony")), data, "unsupported", "CHORD_CHANNELS")
        self.failure(dict(load, options=dict(opts, maxParts=1)), data, "limit", "TRACKS")
        for bad in (dict(multiChannelChords=True), dict(opts, multiChannelChords=1)):
            self.failure(dict(req, options=bad), raw, "invalid", "CHORD_OPTION")
        score = json.loads(raw)
        score["tracks"][0]["clips"][0]["notes"][1]["duration"] -= 1
        self.failure(req, json.dumps(score).encode(), "unsupported", "CHORD_DURATION")
        model = worker.midi.decode(data, 1, worker.require)
        release = next(e for e in model["tracks"][1] if e["status"] == 0x86)
        release["tick"] += 1
        self.failure(load, worker.midi.encode(model, 1, worker.require), "unsupported", "CHORD_DURATION")

    def test_adopted_tab_chords(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_adopted_tab_chords.py"))
        demo["check"]()
        raw = json.loads(demo["fixture"]())
        chord = [e for e in raw["notation"]["events"] if "chordGroup" in e]
        # E4 is also possible on string 3, but C4 already occupies it.
        chord[1]["technical"].update(stringNumber=3, fret=7)
        data = json.dumps(raw).encode()
        for fmt in ("musicxml@4.0", "mxl@4.0", "score-pdf@1"):
            req = dict(source=worker.CORE, target=fmt, options=dict(adoptedPart=demo["choice"](data)))
            path = self.failure(req, data, "unsupported", "TAB_STRING_BUSY")
            self.assertTrue(path.endswith("/technical/stringNumber"))

    @unittest.skipUnless(worker.notation.pdf_version() in ("4.4.9", "4.4.10"), "needs ReportLab")
    def test_paired_chord_pdf_limits(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_adopted_tab_chords.py"))
        raw = json.loads(demo["fixture"]())
        first = next(e for e in raw["notation"]["events"] if "chordGroup" in e)
        first["technical"]["fingerings"] = ["2"]
        source = json.dumps(raw).encode()
        req = dict(source=worker.CORE, target="musicxml@4.0", options=dict(adoptedPart=demo["choice"](source)))
        _, xml = convert(req, source)
        self.assertEqual(ET.fromstring(xml).findtext(".//technical/fingering"), "2")
        meta, _ = convert(dict(req, target="score-pdf@1"), source)
        self.assertEqual(meta["report"]["chordFingerings"], 1)
        first["technical"]["fingerings"] = ["W"*64]
        wide = json.dumps(raw).encode()
        bad = dict(req, target="score-pdf@1", options=dict(adoptedPart=demo["choice"](wide)))
        self.failure(bad, wide, "unsupported", "SDK.UNSUPPORTED_FORMAT")

    def test_paired_chord_readback(self):
        self._paired_tab_readback("check_adopted_tab_chords.py", b"<fret>3")

    def test_paired_tab_readback(self):
        self._paired_tab_readback("check_adopted_tab.py", b"<fret>0")

    def test_paired_tab_voices(self):
        self._paired_tab_readback("check_adopted_tab_voices.py", b"<fret>3", ("melody", "lower"))

    @unittest.skipUnless(worker.notation.pdf_version() in ("4.4.9", "4.4.10"), "needs ReportLab")
    def test_adopted_pdf_voices(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_adopted_tab_voices.py"))

        def request(data, tab=True):
            selection = demo["choice"](data)
            if not tab:
                del selection["tablature"]
            return dict(source=worker.CORE, target="score-pdf@1", options=dict(adoptedPart=selection))

        for moving, columns in ((False, 61), (True, 62)):
            source = demo["fixture"](moving=moving)
            meta, pdf = convert(request(source), source)
            self.assertTrue(pdf.startswith(b"%PDF-"))
            report = meta["report"]
            self.assertEqual((report["voices"], report["onsetColumns"], report["chordCount"]), (2, columns, 1))
            self.assertEqual(report["stringFretEvents"], 78 if moving else 76)
            self.assertFalse(report["notationRebuilt"])
        self.failure(request(source, False), source, "unsupported", "TAB_SETTINGS_REQUIRED")
        score = json.loads(source)
        for e in score["notation"]["events"]:
            e.pop("technical", None)
        plain = json.dumps(score).encode()
        meta, _ = convert(request(plain, False), plain)
        self.assertEqual(meta["report"]["onsetColumns"], 62)
        first = next(e for e in score["notation"]["events"] if e["voiceId"] == "p2:voice")
        first["stem"] = "down"
        wrong = json.dumps(score).encode()
        self.failure(request(wrong, False), wrong, "unsupported", "PRINT_MARK")
        close = demo["fixture"](close=True)
        self.assertEqual(self.failure(request(close), close, "unsupported", "SDK.UNSUPPORTED_FORMAT"),
                         "/notation/measures/0")

    @unittest.skipUnless(worker.notation.pdf_version() in ("4.4.9", "4.4.10"), "needs ReportLab")
    def test_two_voice_pdf_phrasing(self):
        import runpy
        from ostf_sdk import _score_pdf
        from reportlab.pdfgen.canvas import Canvas
        demo = runpy.run_path(str(ROOT / "check_adopted_tab_voices.py"))
        source = demo["fixture"](moving=True, phrasing=True)
        req = dict(source=worker.CORE, target="score-pdf@1", options=dict(adoptedPart=demo["choice"](source)))
        labels = {}
        original = Canvas.drawCentredString

        def capture(canvas, x, y, text, *args, **kwargs):
            if text in ("High", "Low"):
                labels[text] = (x, y)
            return original(canvas, x, y, text, *args, **kwargs)

        with patch.object(Canvas, "drawCentredString", capture), patch.object(
                _score_pdf, "_tie", wraps=_score_pdf._tie) as ties:
            meta, _ = convert(req, source)
        report = meta["report"]
        self.assertEqual((report["pages"], report["lyricEvents"], report["voiceTies"]), (2, 2, 3))
        self.assertEqual(labels["High"][0], labels["Low"][0])
        self.assertEqual(labels["High"][1] - labels["Low"][1], 13)
        # Acceptance reuses the preview with one full tie and two split ties.
        self.assertEqual(ties.call_count, 5)
        for call in ties.call_args_list:
            _, left, right, _, level, direction = call.args
            self.assertLess(left, right)
            self.assertEqual((level, direction), (-4, -1))
        # The lower whole note starts near the left of its bar, even though
        # several intervening upper attacks precede the tied continuation.
        self.assertGreater(ties.call_args_list[2].args[2] - ties.call_args_list[2].args[1], 100)

    @unittest.skipUnless(worker.notation.pdf_version() in ("4.4.9", "4.4.10"), "needs ReportLab")
    def test_pdf_chord_ties(self):
        import runpy
        from ostf_sdk import _score_pdf
        from reportlab.pdfgen.canvas import Canvas
        demo = runpy.run_path(str(ROOT / "check_adopted_tab_voices.py"))
        raw = demo["fixture"](moving=True, phrasing=True, tied_chords=True)
        req = dict(source=worker.CORE, target="score-pdf@1", options=dict(adoptedPart=demo["choice"](raw)))
        labels = []
        draw = Canvas.drawCentredString

        def capture(canvas, x, y, text, *args, **kwargs):
            if text == "Hold":
                labels.append((x, y))
            return draw(canvas, x, y, text, *args, **kwargs)

        with patch.object(Canvas, "drawCentredString", capture), patch.object(
                _score_pdf, "_tie", wraps=_score_pdf._tie) as ties:
            meta, _ = convert(req, raw)
        report = meta["report"]
        self.assertEqual((report["chordTieStarts"], report["chordLyrics"], report["voiceTies"]), (9, 3, 12))
        self.assertEqual(len(labels), 3)
        # One unbroken chord and two split across systems or pages.
        arcs = [call.args for call in ties.call_args_list if call.args[-1] == 1]
        self.assertEqual(len(arcs), 15)
        for i in range(0, len(arcs), 3):
            triad = arcs[i:i+3]
            self.assertEqual({args[4] for args in triad}, {-2, 0, 2})
            self.assertEqual(len({args[1:3] for args in triad}), 1)
            self.assertGreater(triad[0][2], triad[0][1])

    @unittest.skipUnless(worker.notation.pdf_version() in ("4.4.9", "4.4.10"), "needs ReportLab")
    def test_chord_member_labels(self):
        import runpy
        from reportlab.pdfgen.canvas import Canvas
        demo = runpy.run_path(str(ROOT / "check_adopted_tab_voices.py"))
        data = demo["fixture"](moving=True, phrasing=True, tied_chords=True,
                               multiple_words=True, fingering=True)
        options = dict(adoptedPart=demo["choice"](data))
        req = dict(source=worker.CORE, target="score-pdf@1", options=options)
        labels = {}
        draw = Canvas.drawCentredString

        def capture(canvas, x, y, text, *args, **kwargs):
            labels.setdefault(text, []).append((canvas.getPageNumber(), x, y))
            return draw(canvas, x, y, text, *args, **kwargs)

        with patch.object(Canvas, "drawCentredString", capture):
            meta, _ = convert(req, data)
        self.assertEqual(meta["report"]["chordFingerings"], 9)
        self.assertEqual(meta["report"]["chordLyrics"], 9)
        for names in [("G4  4", "E4  2/3", "C4  1"), ("G4  Sol", "E4  Mi", "C4  Do")]:
            self.assertEqual([len(labels[n]) for n in names], [3, 3, 3])
            for top, middle, bottom in zip(*(labels[n] for n in names)):
                self.assertEqual(top[:2], middle[:2])
                self.assertEqual(top[:2], bottom[:2])
                self.assertEqual((top[2]-middle[2], middle[2]-bottom[2]), (13, 13))
        self.assertIn("A3  p", labels)
        # Ordinary notation keeps all pitch labels even without string data.
        plain = json.loads(data)
        for event in plain["notation"]["events"]:
            tech = event.pop("technical", {})
            if "fingerings" in tech:
                event["technical"] = dict(fingerings=tech["fingerings"])
        raw = json.dumps(plain).encode()
        choice = demo["choice"](raw)
        del choice["tablature"]
        report = convert(dict(req, options=dict(adoptedPart=choice)), raw)[0]["report"]
        self.assertEqual((report["chordFingerings"], report["chordLyrics"]), (9, 9))

    @unittest.skipUnless(worker.notation.pdf_version() in ("4.4.9", "4.4.10"), "needs ReportLab")
    def test_adopted_plain_chord_pdf(self):
        from ostf_sdk import CoreNotePlacement, stage_notation_melody
        source = stage_notation_melody(1, [CoreNotePlacement(str(p), 0, 480, p)
                                           for p in (60, 64, 67)], allow_chords=True).copy_bytes()
        selection = dict(partId="part", trackIds=["melody"], revision="1", scoreSha256=sha256(source).hexdigest())
        req = dict(source=worker.CORE, target="score-pdf@1", options=dict(adoptedPart=selection))
        meta, _ = convert(req, source)
        self.assertEqual(meta["report"]["chordCount"], 1)
        self.failure(dict(req, options={}), source, "unsupported", "SDK.UNSUPPORTED_FORMAT")

    def test_reserialized_tab(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_adopted_tab_voices.py"))
        raw = demo["fixture"](moving=True, phrasing=True, tied_chords=True)
        _, xml = convert(dict(source=worker.CORE, target="musicxml@4.0",
                              options=dict(adoptedPart=demo["choice"](raw))), raw)
        pretty = demo["reserialize"](xml)
        for fmt, wrap in (("musicxml@4.0", bytes), ("mxl@4.0", unmarked_mxl)):
            for target in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
                req = dict(source=fmt, target=target)
                if target != worker.CORE:
                    # Default package IDs intentionally depend on the original bytes.
                    req["options"] = dict(projectId="paired-test")
                before, expected = convert(req, wrap(xml))
                meta, result = convert(req, wrap(pretty))
                self.assertEqual(result, expected)
                self.assertNotIn("xmlFormattingChanged", before["report"])
                self.assertTrue(meta["report"]["xmlFormattingChanged"])
                self.assertEqual(meta["report"]["reconstructedXmlSha256"], sha256(xml).hexdigest())
                self.assertEqual(meta["report"]["tablature"], demo["TAB"])
                self.assertIn("XML_FORMATTING_CHANGED", [w["code"] for w in meta["warnings"]])
                self.assertIn("original XML serialization", meta["report"]["notPreserved"])
        # Whitespace in a lyric belongs to the score.
        changed = pretty.replace(b">Hold<", b"> Hold <", 1)
        req = dict(source="musicxml@4.0", target=worker.CORE)
        _, score = convert(req, changed)
        texts = [line["components"][0]["text"] for line in json.loads(score)["notation"]["lyrics"]]
        self.assertIn(" Hold ", texts)
        # Test the alternate independently of the primary-staff parser.
        prefix, suffix = pretty.rsplit(b"<backup>", 1)
        for old, new in [(b"<fret>5", b"<fret>6"), (b"<voice>4", b"<voice>3"),
                         (b"<staff>2", b"<staff>1"), (b"<note>", b'<note print-object="no">'),
                         (b"<note>", b"<!--extension--><note>"), (b"<note>", b"<?app keep?><note>")]:
            altered = suffix.replace(old, new, 1)
            self.assertNotEqual(suffix, altered)
            self.failure(req, prefix+b"<backup>"+altered, "unsupported", "TAB_MISMATCH")

    def test_duration_only_tab(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_adopted_tab_voices.py"))
        data = demo["fixture"](moving=True, phrasing=True, tied_chords=True, multiple_words=True, fingering=True)
        selection = demo["choice"](data)
        selection["tablature"] = dict(openStrings=[66, 61, 57, 52, 47, 42], capoFret=0)
        _, xml = convert(dict(source=worker.CORE, target="musicxml@4.0",
                              options=dict(adoptedPart=selection)), data)
        compact = demo["duration_only"](xml, 2)
        for fmt, wrap in (("musicxml@4.0", bytes), ("mxl@4.0", unmarked_mxl)):
            for target in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
                req = dict(source=fmt, target=target, options={} if target == worker.CORE else dict(projectId="grid"))
                _, expected = convert(req, wrap(xml))
                meta, actual = convert(req, wrap(compact))
                self.assertEqual(expected, actual)
                r = meta["report"]
                self.assertEqual((r["inferredTypeCount"], r["pairedSourceDivisions"], r["defaultVerseCount"]),
                                 (188, 960, 11))
                self.assertEqual(r["tablature"], selection["tablature"])
                self.assertTrue({"INFERRED_NOTE_TYPES", "IMPLICIT_ZERO_CAPO", "TAB_DIVISIONS_NORMALIZED",
                                 "PAIRED_NOTATION_DEFAULTS"} <= {w["code"] for w in meta["warnings"]})
        req = dict(source="musicxml@4.0", target=worker.CORE)
        for new in (b"<duration>961", b"<dot/><duration>960"):
            altered = compact.replace(b"<duration>960", new, 1)
            self.assertNotEqual(altered, compact)
            self.failure(req, altered, "unsupported", "NOTE_VALUE")
        before, after = compact.rsplit(b"<backup>", 1)
        self.failure(req, before+b"<backup>"+after.replace(b">3840<", b">3839<", 1),
                     "unsupported", "TAB_DIVISIONS")

    def test_assigned_parts(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_adopted_tab_voices.py"))
        raw = demo["fixture"](moving=True, phrasing=True)
        for first in (3, None):
            xml = demo["assigned_parts"](raw, (first, 16))
            for fmt, wrap in (("musicxml@4.0", bytes), ("mxl@4.0", unmarked_mxl)):
                for target in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
                    meta, data = convert(dict(source=fmt, target=target), wrap(xml))
                    rows = meta["report"]["pitchedInstruments"]
                    self.assertEqual([r["part"] for r in rows], [1, 2] if first else [2])
                    if target == worker.CORE:
                        score = json.loads(data)
                        self.assertEqual([t.get("midi", {}).get("channel") for t in score["tracks"]],
                                         [first, 16, 16])
                        selected = demo["choice"](data)
                        info, one = convert(dict(source=target, target="musicxml@4.0",
                                                options=dict(adoptedPart=selected)), data)
                        self.assertEqual(info["report"]["pitchedInstrument"]["id"], "P2-instrument")
                        self.assertEqual(ET.fromstring(one).findtext(".//midi-channel"), "16")
                        self.assertNotIn(b"P1-instrument", one)
                    info, result = convert(dict(source=target, target="musicxml@4.0"), data)
                    self.assertEqual(info["report"]["pitchedInstruments"], rows)
                    self.assertEqual(result, xml)
        req = dict(source="musicxml@4.0", target=worker.CORE)
        duplicate = demo["assigned_parts"](raw).replace(b"P2-instrument", b"P1-instrument")
        self.failure(req, duplicate, "invalid", "PITCHED_INSTRUMENT")
        score["tracks"][1]["midi"]["channel"] = 5
        self.failure(dict(source=worker.CORE, target="musicxml@4.0"), json.dumps(score).encode(),
                     "unsupported", "ROUTING")

    def test_pitched_instrument(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_adopted_tab_voices.py"))
        raw = demo["fixture"](moving=True, phrasing=True)
        _, xml = convert(dict(source=worker.CORE, target="musicxml@4.0",
                              options=dict(adoptedPart=demo["choice"](raw))), raw)
        for channel in (1, 10, 16):
            source = demo["pitched"](demo["duration_only"](xml, 2) if channel == 16 else xml, channel)
            binding = dict(id="P1-instrument", name="弦 & Lead", channel=channel)
            for fmt, wrap in (("musicxml@4.0", bytes), ("mxl@4.0", unmarked_mxl)):
                for dst in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
                    meta, result = convert(dict(source=fmt, target=dst), wrap(source))
                    self.assertEqual(meta["report"]["pitchedInstrument"], binding)
                    if dst == worker.CORE:
                        score = json.loads(result)
                        self.assertEqual([t["midi"]["channel"] for t in score["tracks"]], [channel]*2)
                        self.assertEqual(score["notation"]["parts"][0]["instrumentIds"], [binding["id"]])
                    info, plain = convert(dict(source=dst, target=fmt), result)
                    self.assertEqual(info["report"]["pitchedInstrument"], binding)
                    _, again = convert(dict(source=fmt, target=worker.CORE), plain)
                    self.assertEqual(json.loads(again), score)
        req = dict(source="musicxml@4.0", target=worker.CORE)
        for channel in (0, 17):
            self.failure(req, demo["pitched"](xml, channel), "invalid", "MIDI_CHANNEL")
        for bad in (source.replace(b'midi-instrument id="P1', b'midi-instrument id="P2'),
                    source.replace(b"</midi-instrument>", b"<midi-program>1</midi-program></midi-instrument>")):
            self.failure(req, bad, "unsupported", "PITCHED_INSTRUMENT")
        score["tracks"][1]["midi"]["channel"] = 3
        self.failure(dict(source=worker.CORE, target="musicxml@4.0"), json.dumps(score).encode(),
                     "unsupported", "ROUTING")

    def test_duration_only_plain(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_adopted_tab_voices.py"))
        raw = demo["fixture"]()
        selected = demo["choice"](raw)
        del selected["tablature"]
        _, xml = convert(dict(source=worker.CORE, target="musicxml@4.0", options=dict(adoptedPart=selected)), raw)
        req = dict(source="musicxml@4.0", target=worker.CORE)
        _, expected = convert(req, xml)
        meta, result = convert(req, demo["duration_only"](xml, 2))
        self.assertEqual(expected, result)
        self.assertEqual(meta["report"]["inferredTypeCount"], len(ET.fromstring(xml).findall(".//note")))

    def test_tab_held_string(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_adopted_tab_voices.py"))
        demo["check"]()
        source = demo["fixture"]()
        req = dict(source=worker.CORE, target="score-pdf@1", options=dict(adoptedPart=demo["choice"](source)))
        raw = json.loads(source)
        # Upper G4 starts a beat after the lower A3. Both positions are valid
        # independently, but string 4 cannot be reused during that held note.
        upper = [e for e in raw["notation"]["events"] if e["voiceId"] == "p2:voice"]
        upper[3]["technical"].update(stringNumber=4, fret=15)
        data = json.dumps(raw).encode()
        for fmt in ("musicxml@4.0", "mxl@4.0", "score-pdf@1"):
            bad = dict(req, target=fmt, options=dict(adoptedPart=demo["choice"](data)))
            self.assertEqual(self.failure(bad, data, "unsupported", "TAB_STRING_BUSY"),
                             "/notation/events/3/technical/stringNumber")

    def _paired_tab_readback(self, fixture, first_fret, tracks=("melody",)):
        import runpy
        demo = runpy.run_path(str(ROOT / fixture))
        data = demo["fixture"]()
        for fmt in ("musicxml@4.0", "mxl@4.0"):
            _, paired = convert(dict(source=worker.CORE, target=fmt, options=dict(adoptedPart=demo["choice"](data))), data)
            for target in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
                req = dict(source=fmt, target=target)
                meta, result = convert(req, paired)
                self.assertEqual(meta["report"]["tablature"], demo["TAB"])
                self.assertIn("TAB_SETTINGS_IN_REPORT", [w["code"] for w in meta["warnings"]])
                core = result if target == worker.CORE else worker.prepare(dict(
                    source=target, target="ostf@5.2.0" if target == "ostfp@1.2.0" else worker.CORE), result)[1]
                self.assertEqual(len(json.loads(core)["notation"]["voices"]), len(tracks))
                choice = dict(partId="part", trackIds=list(tracks), revision="review",
                              scoreSha256=sha256(core).hexdigest(), tablature=meta["report"]["tablature"])
                _, reopened = convert(dict(source=target, target=fmt, options=dict(adoptedPart=choice)), result)
                self.assertEqual(reopened, paired)
            if fmt == "musicxml@4.0":
                # The first rewind separates primary voices when two are present.
                sections = paired.split(b"<backup>", len(tracks))
                left, right = b"<backup>".join(sections[:-1]), sections[-1]
                for altered in (right.replace(first_fret, b"<fret>1", 1),
                                right.replace(b"<duration>1920", b"<duration>1", 1)):
                    self.assertNotEqual(right, altered)
                    self.failure(dict(source=fmt, target=worker.CORE), left+b"<backup>"+altered,
                                 "unsupported", "TAB_MISMATCH")

    def test_adopted_tab(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_adopted_tab.py"))
        demo["check"]()
        source = demo["fixture"]()
        choice = demo["choice"](source)
        req = dict(source=worker.CORE, target="musicxml@4.0", options=dict(adoptedPart=choice))
        _, xml = convert(req, source)
        self.assertEqual(ET.fromstring(xml).findtext(".//staff-lines"), "6")
        for change, status, code in [
                (dict(capoFret=True), "invalid", "TAB_CAPO"),
                (dict(openStrings=[64]*3), "invalid", "TAB_TUNING"),
                (dict(capoFret=0), "unsupported", "TAB_PITCH")]:
            opts = dict(adoptedPart=dict(choice, tablature=dict(demo["TAB"], **change)))
            self.failure(dict(req, options=opts), source, status, code)
        for count in (4, 12):
            keys = (demo["TAB"]["openStrings"]+[41]*6)[:count]
            opts = dict(adoptedPart=dict(choice, tablature=dict(demo["TAB"], openStrings=keys)))
            _, xml = convert(dict(req, options=opts), source)
            self.assertEqual(len(ET.fromstring(xml).findall(".//staff-tuning")), count)
        raw = json.loads(source)
        event = next(e for e in raw["notation"]["events"] if e["id"].startswith("p2:") and "technical" in e)
        del event["technical"]
        data = json.dumps(raw).encode()
        self.failure(dict(req, options=dict(adoptedPart=demo["choice"](data))), data, "unsupported", "TAB_POSITION")

    def test_track_part_guards(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_adopted_part.py"))
        source, selected = demo["fixture"]()
        self.assertTrue(worker.capabilities()["notationParts"]["trackId"])
        self.assertEqual(demo["inspect_parts"](worker.CORE, selected, track_id="melody")["parts"],
                         [dict(partId="part", trackIds=["melody"])])
        query = dict(op="notationParts", source=worker.CORE)
        extra = json.loads(selected)
        extra["tracks"].append(dict(id="audio", name="Extra", clips=[], trackType="melodic"))
        for data, track, status in ((json.dumps(extra).encode(), "audio", "unsupported"),
                                    (source, "missing", "unsupported"), (source, " ", "invalid"),
                                    (source, ["p2:melody"], "invalid")):
            (r, body), = replay(frame(dict(query, trackId=track), data))
            self.assertEqual((r["status"], r["error"]["code"], body), (status, "PART_TRACKS", b""))
        choice = dict(demo["choice"](source), trackId="p1:melody")
        route = dict(source=worker.CORE, target="musicxml@4.0", options=dict(adoptedPart=choice))
        del choice["trackIds"]
        self.failure(route, source, "unsupported", "PART_TRACKS")
        choice["trackId"] = "p2:melody"
        preview = frame(dict(route, op="preview"), source)
        for change in (dict(trackId="p1:melody"), dict(revision="edit-9")):
            changed = dict(route, op="acceptLoss", options=dict(adoptedPart=dict(choice, **change)))
            (_, candidate), (err, body) = replay(preview + frame(changed, source))
            self.assertTrue(candidate)
            self.assertEqual((err["status"], err["error"]["code"], body), ("stale", "PREVIEW_CHANGED", b""))
        choice["trackIds"] = ["p2:melody"]
        (err, body), = replay(frame(dict(route, op="preview"), source))
        self.assertEqual((err["status"], body), ("invalid", b""))

    def test_part_source(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_adopted_part.py"))
        source, _ = demo["fixture"]()
        self.assertTrue(worker.capabilities()["notationParts"]["sourceSha256"])
        _, package = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="case")), source)
        _, xml = convert(dict(source=worker.CORE, target="musicxml@4.0"), source)
        _, old = convert(dict(source="musicxml@4.0", target="ostfp@1.2.0"), xml)
        for fmt, data in ((worker.CORE, source), ("ostfp@2.0.0", package), ("ostfp@1.2.0", old)):
            catalog = demo["inspect_parts"](fmt, data, track_id="p2:melody")
            choice = dict(catalog["parts"][0], revision="edit-8", scoreSha256=catalog["scoreSha256"])
            route = dict(source=fmt, target="musicxml@4.0", options=dict(adoptedPart=choice))
            _, expected = convert(route, data)
            if fmt == worker.CORE:
                changed = data + b" "
            else:
                buf = BytesIO(data)
                with ZipFile(buf, "a") as archive:
                    archive.comment = b"another snapshot"
                changed = buf.getvalue()
                self.assertEqual(demo["inspect_parts"](fmt, changed)["scoreSha256"], choice["scoreSha256"])
                self.assertEqual(convert(route, changed)[1], expected)
            choice["sourceSha256"] = catalog["sourceSha256"]
            self.assertEqual(convert(route, data)[1], expected)
            self.assertEqual(choice["sourceSha256"], sha256(data).hexdigest())
            for large in (False, True):
                (err, body), = replay(frame(dict(route, op="preview"), changed), large=large)
                self.assertEqual((err["status"], err["error"]["code"], body), ("stale", "PART_SOURCE_CHANGED", b""))
            choice["sourceSha256"] = None
            self.assertEqual(self.failure(route, data, "invalid", "SOURCE_DIGEST"),
                             "/options/adoptedPart/sourceSha256")

    def test_track_part(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_adopted_tab_voices.py"))
        inspect = runpy.run_path(str(ROOT / "check_adopted_part.py"))["inspect_parts"]
        source = demo["fixture"]()
        _, package = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="case")), source)
        _, xml = convert(dict(source=worker.CORE, target="musicxml@4.0"), source)
        _, old = convert(dict(source="musicxml@4.0", target="ostfp@1.2.0"), xml)
        targets = ["musicxml@4.0", "mxl@4.0"]
        if worker.notation.pdf_version() in ("4.4.9", "4.4.10"):
            targets.append("score-pdf@1")
        for fmt, data in ((worker.CORE, source), ("ostfp@2.0.0", package), ("ostfp@1.2.0", old)):
            for track in ("p2:melody", "p2:lower"):
                catalog = inspect(fmt, data, track_id=track)
                choice = dict(demo["choice"](source), scoreSha256=catalog["scoreSha256"],
                              sourceSha256=catalog["sourceSha256"])
                ids = choice.pop("trackIds")
                self.assertEqual(catalog["parts"], [dict(partId=choice["partId"], trackIds=ids)])
                for target in targets:
                    route = dict(source=fmt, target=target)
                    meta, out = convert(dict(route, options=dict(adoptedPart=dict(choice, trackId=track))), data)
                    self.assertEqual(meta["report"]["partTrackIds"], ids)
                    _, expected = worker.prepare(dict(route, options=dict(adoptedPart=dict(choice, trackIds=ids))), data)
                    self.assertEqual(out, expected)

    def test_notation_parts(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_adopted_part.py"))
        source, selected = demo["fixture"]()
        _, package = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="parts")), source)
        _, xml = convert(dict(source=worker.CORE, target="musicxml@4.0"), source)
        _, old = convert(dict(source="musicxml@4.0", target="ostfp@1.2.0"), xml)
        targets = ["musicxml@4.0", "mxl@4.0"]
        if worker.notation.pdf_version() in ("4.4.9", "4.4.10"):
            targets.append("score-pdf@1")
        for fmt, data in ((worker.CORE, source), ("ostfp@2.0.0", package), ("ostfp@1.2.0", old)):
            req = dict(op="notationParts", source=fmt)
            catalog = demo["inspect_parts"](fmt, data)
            self.assertEqual(replay(frame(req, data), large=True), [(catalog, b"")])
            part, = [p for p in catalog["parts"] if p["trackIds"] == ["p2:melody"]]
            choice = dict(part, revision="edit-8", scoreSha256=catalog["scoreSha256"])
            for target in targets:
                route = dict(source=fmt, target=target, options=dict(adoptedPart=choice))
                _, output = convert(route, data)
                self.assertEqual(output, convert(dict(source=worker.CORE, target=target), selected)[1])
        single = demo["inspect_parts"](worker.CORE, selected)
        self.assertEqual(single["parts"], [dict(partId="part", trackIds=["melody"])])
        for large in (True, False):
            (caps, _), = replay(frame(dict(op="capabilities", formatKinds=["ostfp", "musicxml"])), large=large)
            self.assertCountEqual(caps["notationParts"]["sources"], ["ostfp@1.2.0", "ostfp@2.0.0"])

    def test_notation_parts_guards(self):
        import runpy
        source, selected = runpy.run_path(str(ROOT / "check_adopted_part.py"))["fixture"]()
        request = dict(op="notationParts", source=worker.CORE)
        score = json.loads(selected)
        del score["notation"]
        for req, data, status in [
                (dict(request, target="musicxml@4.0"), source, "invalid"),
                (dict(request, source="smf@1"), source, "unsupported"),
                (dict(request, source="ostfp@2.0.0"), b"PK", "invalid"),
                (request, json.dumps(score).encode(), "unsupported"),
                (request, b"{", "invalid"),
                (request, b" " * (worker.LIMIT + 1), "limit")]:
            (r, body), = replay(frame(req, data), large=True)
            self.assertEqual((r["status"], body), (status, b""))
        score = json.loads(source)
        score["tracks"][1]["id"] = "unbound"
        (r, body), = replay(frame(request, json.dumps(score).encode()))
        self.assertIn(r["status"], ("invalid", "unsupported"))
        self.assertFalse(body)

    def test_adopted_part(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_adopted_part.py"))
        demo["check"]()
        source, selected = demo["fixture"]()
        choice = demo["choice"](source)
        req = dict(source=worker.CORE, target="musicxml@4.0", options=dict(adoptedPart=choice))
        _, xml = convert(req, source)
        self.assertEqual(ET.fromstring(xml).findtext("part-list/score-part/part-name"), "Adopted")
        self.failure(req, source + b" ", "stale", "SCORE_CHANGED")
        for change, code in [(dict(trackIds=["p1:melody"]), "PART_TRACKS"),
                             (dict(partId="absent"), "PART_SELECTION")]:
            self.failure(dict(req, options=dict(adoptedPart=dict(choice, **change))), source, "unsupported", code)
        preview = frame(dict(req, op="preview"), source)
        choice["revision"] = "edit-9"
        self.assertEqual(replay(preview + frame(dict(req, op="acceptLoss"), source))[1][0]["status"], "stale")
        self.failure(dict(source="ostfp@1.2.0", target="score-pdf@1"), b"", "unsupported", "ADOPTED_PART_REQUIRED")
        score = json.loads(selected)
        score["notation"]["events"][0]["stem"] = "up"
        for code in ("PRINT_MARK", "WRITTEN_PART_REQUIRED"):
            raw = json.dumps(score).encode()
            bound = dict(choice, scoreSha256=sha256(raw).hexdigest(), partId="part", trackIds=["melody"])
            self.failure(dict(req, target="score-pdf@1", options=dict(adoptedPart=bound)), raw, "unsupported", code)
            score.pop("notation", None)

    @unittest.skipUnless(worker.notation.pdf_version() in ("4.4.9", "4.4.10"), "needs ReportLab")
    def test_adopted_kit_pdf(self):
        import runpy
        from ostf_sdk import _score_pdf as pdf
        demo = runpy.run_path(str(ROOT / "check_notation_drums.py"))
        raw = demo["print_example"]()
        expected = None
        for src in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            _, data = convert(dict(source=demo["XML"], target=src), raw)
            core = data if src == worker.CORE else worker.prepare(
                dict(source=src, target="ostf@5.2.0" if src == "ostfp@1.2.0" else worker.CORE), data)[1]
            score = json.loads(core)
            choice = dict(scoreSha256=sha256(core).hexdigest(), revision="print",
                          trackIds=[score["tracks"][1]["id"]], partId=score["notation"]["parts"][1]["id"])
            req = dict(source=src, target="score-pdf@1", options=dict(adoptedPart=choice))
            with patch.object(pdf, "_note", wraps=pdf._note) as draw:
                meta, output = convert(req, data)
            info = meta["report"]
            self.assertEqual((info["percussionInstruments"], info["crossHeads"], info["chordCount"]), (2, 20, 8))
            self.assertIn("PRINT_NO_ROUTING", [w["code"] for w in meta["warnings"]])
            marks = [(c.args[3], c.kwargs["cross"]) for c in draw.call_args_list]
            self.assertEqual(marks.count((1, False)), 12)  # acceptance reuses the preview
            self.assertEqual(marks.count((9, True)), 20)
            self.assertEqual(len(marks), 32)
            if expected is None:
                expected = output
            self.assertEqual(output, expected)
        # Changing the playback key cannot move the displayed head.
        for key in (1, 128):
            _, core = convert(dict(source=demo["XML"], target=worker.CORE),
                              raw.replace(b">43<", f">{key}<".encode()))
            choice["scoreSha256"] = sha256(core).hexdigest()
            _, output = convert(dict(req, source=worker.CORE), core)
            self.assertEqual(output, expected)
        for bad in (raw.replace(b">G</display-step>", b">F</display-step>").replace(
                    b">5</display-octave>", b">4</display-octave>"),
                    raw.replace(b">5</display-octave>", b">8</display-octave>")):
            _, core = convert(dict(source=demo["XML"], target=worker.CORE), bad)
            choice["scoreSha256"] = sha256(core).hexdigest()
            (meta, body), = replay(frame(dict(req, source=worker.CORE, op="preview"), core))
            self.assertEqual(meta["status"], "unsupported")
            self.assertFalse(body)

    @unittest.skipUnless(worker.notation.pdf_version() in ("4.4.9", "4.4.10"), "needs ReportLab")
    def test_fast_kit_pdf(self):
        import runpy
        from ostf_sdk import _score_pdf as pdf
        demo = runpy.run_path(str(ROOT / "check_notation_drums.py"))
        xml = demo["fast_example"]()
        baseline = None
        for src in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            _, data = convert(dict(source=demo["XML"], target=src), xml)
            core = data if src == worker.CORE else worker.prepare(
                dict(source=src, target="ostf@5.2.0" if src == "ostfp@1.2.0" else worker.CORE), data)[1]
            score = json.loads(core)
            choice = dict(scoreSha256=sha256(core).hexdigest(), revision="print",
                          trackIds=[score["tracks"][1]["id"]], partId=score["notation"]["parts"][1]["id"])
            req = dict(source=src, target="score-pdf@1", options=dict(adoptedPart=choice))
            with patch.object(pdf, "_note", wraps=pdf._note) as heads, patch.object(
                    pdf, "_rest", wraps=pdf._rest) as rests:
                meta, out = convert(req, data)
            info = meta["report"]
            self.assertEqual([info[key] for key in ("pages", "sixteenthEvents", "crossHeads",
                                                   "displacedHeads", "beamGroups")], [2, 144, 64, 16, 16])
            self.assertEqual(len(heads.call_args_list), 112)
            self.assertEqual([c.args[3] for c in rests.call_args_list], ["16th"]*32)
            marks = heads.call_args_list
            for start in (0, 12, 56, 68):
                for i in range(start, start+12, 3):
                    self.assertAlmostEqual(marks[i+1].args[1]-marks[i].args[1], 8)
            if baseline is None:
                baseline = out
            self.assertEqual(out, baseline)
            _, replayed = convert(dict(source=src, target=demo["XML"]), data)
            self.assertEqual(len(ET.fromstring(replayed).findall(".//beam")), 128)

    @unittest.skipUnless(worker.notation.pdf_version() in ("4.4.9", "4.4.10"), "needs ReportLab")
    def test_beamed_kit_chords(self):
        import runpy
        from ostf_sdk import _score_pdf as pdf
        from reportlab.pdfgen.canvas import Canvas
        demo = runpy.run_path(str(ROOT / "check_notation_drums.py"))
        xml = demo["beam_example"]()
        baseline = None
        for src in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            _, data = convert(dict(source=demo["XML"], target=src), xml)
            core = data if src == worker.CORE else worker.prepare(
                dict(source=src, target="ostf@5.2.0" if src == "ostfp@1.2.0" else worker.CORE), data)[1]
            score = json.loads(core)
            choice = dict(scoreSha256=sha256(core).hexdigest(), revision="print",
                          trackIds=[score["tracks"][1]["id"]], partId=score["notation"]["parts"][1]["id"])
            req = dict(source=src, target="score-pdf@1", options=dict(adoptedPart=choice))
            lines = []
            draw = Canvas.line

            def record(canvas, x, y, end, height):
                if canvas._lineWidth == 3 and y == height:
                    lines.append(end-x)
                return draw(canvas, x, y, end, height)

            with patch.object(Canvas, "line", record), patch.object(
                    pdf, "_draw_kit_beam", wraps=pdf._draw_kit_beam) as stems:
                meta, out = convert(req, data)
            info = meta["report"]
            self.assertEqual([info[k] for k in ("beamGroups", "beamHooks", "beamedChords",
                                               "displacedHeads", "crossHeads")], [32, 8, 32, 24, 72])
            self.assertEqual(stems.call_count, 96)
            self.assertEqual(sum(abs(dx+9) < .001 for dx in lines), 8)
            self.assertEqual(sum(dx > 9 for dx in lines), 56)
            if baseline is None:
                baseline = out
            self.assertEqual(out, baseline)
            _, written = convert(dict(req, target=demo["XML"]), data)
            tree = ET.fromstring(written)
            self.assertEqual(len(tree.findall(".//note/chord")), 32)
            self.assertFalse(tree.findall(".//note[chord]/beam"))
            self.assertEqual([b.text for b in tree.findall(".//beam")].count("backward hook"), 8)
        for bad in (xml.replace(b"backward hook", b"forward hook", 1),
                    xml.replace(b' number="2"', b' number="1"', 1)):
            (meta, body), = replay(frame(dict(source=demo["XML"], target=worker.CORE, op="preview"), bad))
            self.assertIn(meta["status"], ("invalid", "unsupported"))
            self.assertFalse(body)

    def test_offbeat_kit_hits(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_notation_drums.py"))
        xml = demo["beam_example"](offbeat=True)
        baseline = None
        for fmt, wrap in ((demo["XML"], bytes), ("mxl@4.0", unmarked_mxl)):
            for dst in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
                _, project = convert(dict(source=fmt, target=dst), wrap(xml))
                _, written = convert(dict(source=dst, target=demo["XML"]), project)
                tree = ET.fromstring(written)
                kit = tree.findall("part")[1]
                self.assertEqual(len(kit.findall("measure/note")), 136)
                self.assertFalse(kit.findall(".//tie"))
                for bar in kit:
                    notes = bar.findall("note")
                    self.assertEqual([n.findtext("duration") for n in notes[:4]], ["120", "120", "240", "120"])
                    self.assertEqual(notes[0].findtext("beam[@number='2']"), "forward hook")
                    self.assertEqual(notes[3].findtext("beam[@number='2']"), "backward hook")
                _, core = convert(dict(source=demo["XML"], target=worker.CORE), written)
                if baseline is None:
                    baseline = project
                self.assertEqual(core, baseline)
        score = json.loads(baseline)
        hits = score["tracks"][1]["clips"][0]["notes"]
        self.assertEqual(len(hits), 136)
        self.assertEqual([(n["start"], n["duration"]) for n in hits[:4]],
                         [(0, 120), (0, 120), (120, 240), (360, 120)])
        self.assertEqual(hits[2]["soundSlotId"], "p2:drum42")
        # The same timing without any beam request must not manufacture beams.
        for note in tree.findall(".//note"):
            for beam in note.findall("beam"):
                note.remove(beam)
        req = dict(source=demo["XML"], target=worker.CORE)
        _, plain = convert(req, ET.tostring(tree))
        self.assertEqual(json.loads(plain)["tracks"], score["tracks"])
        self.assertFalse(json.loads(plain)["notation"]["spans"])
        for bad in (xml.replace(b">240</duration>", b">241</duration>", 1),
                    xml.replace(b"forward hook", b"backward hook", 1)):
            (meta, body), = replay(frame(dict(req, op="preview"), bad))
            self.assertIn(meta["status"], ("invalid", "unsupported"))
            self.assertFalse(body)

    def test_mixed_percussion(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_notation_drums.py"))
        xml = demo["XML"]
        for first in (True, False):
            for assigned in (True, False):
                raw = demo["mixed"](drums_first=first, assigned=assigned)
                for fmt, wrap in ((xml, bytes), ("mxl@4.0", unmarked_mxl)):
                    for target in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
                        meta, result = convert(dict(source=fmt, target=target), wrap(raw))
                        self.assertEqual(meta["report"]["percussionInstruments"], 2)
                        back, output = convert(dict(source=target, target=fmt), result)
                        self.assertEqual(back["report"]["percussionInstruments"], 2)
                        _, replayed = convert(dict(source=fmt, target=worker.CORE), output)
                        if target == worker.CORE:
                            original = json.loads(result)
                        self.assertEqual(json.loads(replayed), original)
                for i, track in enumerate(original["tracks"]):
                    selection = dict(scoreSha256=sha256(replayed).hexdigest(), revision="test",
                                     trackIds=[track["id"]], partId=original["notation"]["parts"][i]["id"])
                    _, one = convert(dict(source=worker.CORE, target=xml, options=dict(adoptedPart=selection)), replayed)
                    part = ET.fromstring(one)
                    self.assertEqual(len(part.findall("part")), 1)
                    if i == int(not first):
                        self.assertEqual([n.text for n in part.findall(".//midi-unpitched")], ["37", "43"])
                        self.assertEqual(part.findtext(".//notehead"), "x")
                        self.assertNotIn(b"Lead-I", one)
                    else:
                        self.assertIsNone(part.find(".//unpitched"))
                        self.assertEqual(part.findtext(".//midi-channel"), "3" if assigned else None)

    def test_separate_percussion_slots(self):
        import runpy
        from copy import deepcopy
        demo = runpy.run_path(str(ROOT / "check_notation_drums.py"))
        tree = ET.fromstring(demo["mixed"]())
        for parent, element in ((tree.find("part-list"), tree.findall("part-list/score-part")[-1]),
                                (tree, tree.findall("part")[-1])):
            other = deepcopy(element)
            for item in other.iter():
                if "id" in item.attrib:
                    item.set("id", item.get("id").replace("P1", "Kit2"))
            parent.append(other)
        req = dict(source=demo["XML"], target=worker.CORE)
        _, core = convert(req, ET.tostring(tree))
        for collision in (b"P1-I36", b"Lead", b"P3"):
            broken = ET.tostring(tree).replace(b"Kit2-I36", collision)
            (meta, body), = replay(frame(dict(req, op="preview"), broken))
            self.assertNotIn(meta["status"], ("ok", "lossy"))
            self.assertFalse(body)
        score = json.loads(core)
        self.assertEqual([s["id"] for s in score["soundSlots"]],
                         ["p2:drum36", "p2:drum42", "p3:drum36", "p3:drum42"])
        reverse = dict(source=worker.CORE, target=demo["XML"])
        report, xml = convert(reverse, core)
        self.assertEqual(report["report"]["percussionInstruments"], 4)
        self.assertEqual(convert(req, xml)[1], core)
        score["tracks"][2]["clips"][0]["notes"][0]["soundSlotId"] = "p2:drum36"
        (meta, body), = replay(frame(dict(reverse, op="preview"), json.dumps(score).encode()))
        self.assertEqual(meta["status"], "unsupported")
        self.assertFalse(body)

    def test_notation_drums(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_notation_drums.py"))
        demo["check"]()
        raw = demo["fixture"]()
        req = dict(source="musicxml@4.0", target=worker.CORE)
        reverse = dict(source=worker.CORE, target="musicxml@4.0")
        _, core = convert(req, raw)
        chord = raw.replace(b"<note><unpitched><display-step>G", b"<note><chord/><unpitched><display-step>G")
        chord = chord.replace(b"</measure>", b"<note><rest/><duration>960</duration>"
                              b"<voice>1</voice><type>half</type></note></measure>")
        _, simultaneous = convert(req, chord)
        _, replayed = convert(reverse, simultaneous)
        self.assertEqual(convert(req, replayed)[1], simultaneous)
        for key in (1, 128):
            _, mapped = convert(req, raw.replace(b">43<", f">{key}<".encode()))
            self.assertEqual(json.loads(mapped)["soundSlots"][1]["midiMapping"]["note"], key-1)
        for old, new in [(b">43<", b">37<"), (b">43<", b">129<"), (b">43<", b">0<"),
                         (b">10<", b">9<"), (b'<instrument id="P1-I36"/>', b""),
                         (b">x<", b">triangle<"), (b"<notehead>", b'<notehead filled="no">')]:
            (result, body), = replay(frame(dict(req, op="preview"), raw.replace(old, new)))
            self.assertEqual(result["status"], "unsupported")
            self.assertFalse(body)
        score = json.loads(core)
        score["tracks"][0]["clips"][0]["notes"][0]["soundSlotId"] = "drum42"
        (result, body), = replay(frame(dict(reverse, op="preview"), json.dumps(score).encode()))
        self.assertEqual(result["status"], "unsupported")
        self.assertFalse(body)

    def test_notation_technical(self):
        import runpy
        demo = runpy.run_path(str(ROOT / "check_notation_technical.py"))
        demo["check"]()
        req = dict(source=demo["XML"], target=worker.CORE)
        raw = demo["fixture"]()
        _, score = convert(req, raw)
        reverse = dict(source=worker.CORE, target=demo["XML"])
        _, xml = convert(reverse, score)
        root = ET.fromstring(xml)
        tied = root.find(".//note[notations]/notations/tied[@type='stop']/..")
        ET.SubElement(ET.SubElement(tied, "technical"), "fingering").text = "3"
        _, continued = convert(req, ET.tostring(root))
        _, again = convert(reverse, continued)
        self.assertIn(b"<fingering>3</fingering>", again)
        for bad in (raw.replace(b"<fret>0</fret>", b""), raw.replace(b"<string>1", b"<string>0"),
                    raw.replace(b"<fret>0", b"<fret>256"), raw.replace(b"<fingering>2", b'<fingering substitution="yes">2'),
                    raw.replace(b"<notations>", b"<notations>unknown"),
                    raw.replace(b"<technical>", b"<technical><harmonic/>")):
            (result, body), = replay(frame(dict(req, op="preview"), bad))
            self.assertIn(result["status"], ("invalid", "unsupported"))
            self.assertFalse(body)
        doc = json.loads(score)
        event = next(e for e in doc["notation"]["events"] if "technical" in e)
        event["technical"]["fret"] = False
        (result, body), = replay(frame(dict(reverse, op="preview"), json.dumps(doc).encode()))
        self.assertEqual(result["status"], "unsupported")
        self.assertFalse(body)

    def test_chord_part_regrouping(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_midi_chords as midi
        score = json.loads(midi.multi_fixture())
        clips = score["tracks"][0]["clips"]
        # Neither channel alone covers both markers.
        del clips[0]["notes"][1]
        del clips[1]["notes"][0]
        clips[1]["midiEvents"] = [dict(id="pedal", start=480, type="controlChange",
                                      channel=7, controller=64, value=90)]
        opts = dict(chordMarkerTrack="Harmony", multiChannelChords=True)
        req = dict(source=worker.CORE, target="smf@1", options=opts)
        _, original = convert(req, json.dumps(score).encode())
        meta, raw = convert(dict(source="smf@1", target=worker.CORE, options=opts), original)
        ids = meta["report"]["chordPartIds"]
        join = dict(opts, chordPartIds=ids)
        self.assertEqual(convert(dict(req, options=join), raw)[1], original)
        for bad in (None, [], ids[:1], ids*2, [ids[0], "unknown"], [ids[0], {}]):
            self.failure(dict(req, options=dict(opts, chordPartIds=bad)), raw, "invalid", "CHORD_PARTS")
        self.failure(dict(req, options=join, trackIds=ids[:1]), raw, "invalid", "CHORD_PARTS")
        split = json.loads(raw)
        split["tracks"][1]["enabled"] = False
        self.failure(dict(req, options=join), json.dumps(split).encode(), "unsupported", "CHORD_PART_DISABLED")
        del split["tracks"][1]["enabled"]
        split["tracks"][1]["clips"][0]["notes"][0]["channel"] = 1
        self.failure(dict(req, options=join), json.dumps(split).encode(), "unsupported", "CHORD_PART_CHANNEL")

    def test_midi_empty_performance(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_midi_tracks as midi
        midi.check_empty()
        midi.check_snapshot()
        data = midi.empty_fixture()
        _, package = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="clock")), data)
        for req in midi.empty_routes():
            opts = dict(req["options"])
            opts.pop("allowEmptyPerformance")
            self.failure(dict(req, options=opts), data, "unsupported", "NO_PERFORMANCE")
            self.failure(dict(req, options=dict(opts, allowEmptyPerformance=1)), data, "invalid", "OPTION")
            info, output = convert(req, data)
            self.assertEqual(convert(dict(req, source="ostfp@2.0.0"), package)[1], output)
            self.assertTrue(info["report"]["emptyPerformance"])
            self.failure(dict(source=req["target"], target=worker.CORE), output, "unsupported", "NO_PERFORMANCE")
            normal, performance = convert(req, midi.fixture())
            self.assertNotIn("emptyPerformance", normal["report"])
            self.assertEqual(convert(dict(req, options=opts), midi.fixture())[1], performance)
        disabled = json.loads(data)
        disabled["tracks"][1]["enabled"] = False
        self.failure(req, json.dumps(disabled).encode(), "unsupported", "NO_PERFORMANCE")

    def test_midi_selected_part(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_midi_tracks as midi
        midi.check()
        req, raw = midi.route(), midi.fixture()
        _, part = convert(req, raw)
        info, restored = convert(dict(source="smf@1", target=worker.CORE), part)
        self.assertIn("DEFAULT_CLOCK", {w["code"] for w in info["warnings"]})
        self.assertEqual(info["report"]["notes"], 2)
        self.assertEqual(json.loads(restored)["timeline"]["duration"], 7680)
        info, ordinary = convert(dict(req, options={}), raw)
        self.assertEqual(info["report"]["smfTracks"], 2)
        self.assertFalse(info["report"]["conductorOmitted"])
        self.assertNotEqual(part, ordinary)
        _, pkg = convert(dict(source=worker.CORE, target="ostfp@2.0.0",
                              options=dict(projectId="song")), raw)
        _, selected = convert(dict(req, source="ostfp@2.0.0"), pkg)
        self.assertEqual(part, selected)
        _, (reply, out) = replay(frame(dict(req, op="preview"), raw) +
                                 frame(dict(req, op="acceptLoss", options={}), raw))
        self.assertEqual((reply["status"], out), ("stale", b""))

    def test_midi_selected_part_errors(self):
        req = dict(source=worker.CORE, target="smf@1", options=dict(trackOnly=True))
        self.failure(req, SOURCE, "invalid", "TRACK_ONLY")
        self.failure(dict(req, trackIds=["lead", "lower"]), SOURCE, "invalid", "TRACK_ONLY")
        req["trackIds"] = ["lead"]
        self.failure(dict(req, target="smf@0"), SOURCE, "unsupported", "OPTION")
        for opts, code in [(dict(trackOnly=1), "TRACK_ONLY"),
                           (dict(trackOnly=True, keepEmptyTracks=True), "OPTION"),
                           (dict(trackOnly=True, meterBytes=[1, 96]), "METER_BYTES"),
                           (dict(meterBytes=[0, 1]), "METER_BYTES"),
                           (dict(meterBytes=[24, True]), "METER_BYTES"),
                           (dict(defaultChannel=17), "RANGE"),
                           (dict(channels={"lower": 2}), "CHANNEL_MAP")]:
            self.failure(dict(req, options=opts), SOURCE, "invalid", code)
        caps = worker.capabilities()["routes"]
        for route in caps:
            if route.get("profile") == "score-midi-v1":
                self.assertEqual("trackOnly" in route["options"], route["target"] == "smf@1")

    def test_direct_midi(self):
        for target in ("smf@0", "smf@1"):
            route = dict(source=worker.CORE, target=target, trackIds=["lead"],
                         options=dict(channels={"lead": 10}, missingVelocity=91))
            h, data = convert(route, SOURCE)
            self.assertEqual(h["report"]["notes"], 8)
            back = dict(source=target, target=worker.CORE, options=dict(drumChannels=[10]))
            _, score = convert(back, data)
            root = json.loads(score)
            track = root["tracks"][0]
            self.assertEqual(track["trackType"], "drum")
            self.assertEqual(track["midi"]["channel"], 10)
            self.assertEqual(track["clips"][0]["notes"][0]["velocity"], 91)
            self.assertEqual(root["soundSlots"][0]["midiMapping"]["note"], 62)
            _, again = convert(dict(source=worker.CORE, target=target), score)
            self.assertEqual(data, again)
        model = json.loads((ROOT / "midi.json").read_bytes())
        _, raw = convert(dict(source="midi-events@1", target="smf@1"), json.dumps(model).encode())
        h, data = convert(dict(source="smf@1", target=worker.CORE), raw)
        self.assertIn("LYRIC_LOSS", {w["code"] for w in h["warnings"]})
        track = json.loads(data)["tracks"][0]
        notes = track["clips"][0]["notes"]
        self.assertEqual([(n["start"], n["duration"], n["releaseVelocity"]) for n in notes], [(240, 480, 33)])
        self.assertEqual([e["type"] for e in track["clips"][0]["midiEvents"]],
                         ["programChange", "controlChange", "pitchBend"])
        self.assertEqual(json.loads(data)["timeline"]["meterChanges"][1]["at"], 3840)

    def test_midi_project(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_midi_project as project
        project.check()
        routes = worker.capabilities()["routes"]
        self.assertEqual({(r["source"], r["target"]) for r in routes if r.get("profile") == "midi-project-v1"},
                         {(s, t) for s in ("smf@0", "smf@1") for t in ("ostfp@1.2.0", "ostfp@2.0.0")})
        req = project.request(0, "ostfp@1.2.0")
        raw = project.fixture()
        for key, value, code in (("projectId", "../x", "PROJECT_ID"), ("title", "", "TITLE"),
                                 ("padToBar", 1, "OPTION")):
            self.failure(dict(req, options={**req["options"], key: value}), raw, "invalid", code)
        self.failure(dict(req, trackIds=[]), raw, "unsupported", "OPTION")
        req["options"]["padToBar"] = False
        h, result = convert(req, raw)
        self.assertEqual(h["report"]["paddedTicks"], 0)
        _, core = convert(dict(source=req["target"], target="ostf@5.2.0"), result)
        self.assertEqual(json.loads(core)["timeline"]["duration"], 30)
        req["options"]["padToBar"] = True
        meter = bytes.fromhex("00ff580401031808")
        uneven = raw[:12] + bytes.fromhex("0001") + raw[14:18] + (len(raw)-22+len(meter)).to_bytes(4, "big") + meter + raw[22:]
        self.failure(req, uneven, "unsupported", "BAR_GRID")

    def test_midi_performance_limits(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_midi_performance as perf
        perf.check()
        req, raw = perf.route(), perf.fixture()
        for key, code in (("maxParts", "TRACKS"), ("maxNotes", "NOTES"), ("maxControls", "CONTROLS")):
            opts = req["options"].copy()
            opts[key] -= 1
            self.failure(dict(req, options=opts), raw, "limit", code)
            opts[key] = True
            self.failure(dict(req, options=opts), raw, "invalid", "OPTION")
        self.failure(req, perf.fixture(ending=""), "invalid", "MISSING_OFF")
        self.failure(req, perf.fixture(ending="0a803c200a803c2101803c22"), "invalid", "ORPHAN_OFF")
        h, out = convert(req, perf.fixture(ending="00803c220a803c20"))
        self.assertEqual(h["report"]["retriggers"], 0)
        self.assertIn("REORDERED_OFF", {w["code"] for w in h["warnings"]})
        self.assertEqual(json.loads(out)["tracks"][0]["clips"][0]["notes"][0]["releaseVelocity"], 34)
        h, out = convert(dict(req, options=dict(overlap="retrigger")), raw)
        self.assertEqual(h["report"]["controls"], 6)
        self.assertEqual(h["report"]["omittedChannelModes"], 0)
        self.assertIn("channelMode", [e["type"] for e in json.loads(out)["tracks"][0]["clips"][0]["midiEvents"]])

    def test_midi_note_pairing(self):
        def midi(body):
            events = bytes.fromhex(body+"00ff2f00")
            return struct.pack(">4sIHHH4sI", b"MThd", 6, 0, 1, 480, b"MTrk", len(events)) + events
        route = dict(source="smf@0", target=worker.CORE)
        self.failure(route, midi("00903c40"), "invalid", "MISSING_OFF")
        self.failure(route, midi("00803c40"), "invalid", "ORPHAN_OFF")
        self.failure(route, midi("00903c4000903c00"), "invalid", "ZERO_GATE")
        raw = midi("00903c4001903c4101903c0001803c08")
        self.failure(route, raw, "unsupported", "OVERLAPPING_PITCH")
        h, data = convert(dict(route, options=dict(overlap="fifo")), raw)
        self.assertIn("AMBIGUOUS_GATE", {w["code"] for w in h["warnings"]})
        self.assertEqual([n["duration"] for n in json.loads(data)["tracks"][0]["clips"][0]["notes"]], [2, 2])

    def test_chordpro(self):
        route = dict(source=worker.CORE, target="chordpro@1")
        score = json.loads(SOURCE)
        score["song"]["title"] = "Title\n{title: injected}"
        score["harmony"]["chords"][0]["label"] = "F#m7"
        score["timeline"]["sections"] = [dict(name="Verse", start=0)]
        h, text = convert(route, json.dumps(score).encode())
        self.assertEqual(text.count(b"{title:"), 1)
        self.assertIn(b"{comment: Verse}\n[F#m7]", text)
        self.assertIn(score["lyrics"]["phrases"][0]["text"].encode(), text)
        self.assertEqual(h["report"]["phrases"], 1)
        self.failure(dict(route, options=dict(documentId="missing")), SOURCE, "unsupported", "SELECT_DOCUMENT")

    def test_midi_running_status(self):
        def event(status, data, **kwargs):
            return dict(tick=0, status=status, data=data, **kwargs)

        line = [event(192, "01"), event(192, "02"), event(193, "03"),
                event(255, "41", meta=1), event(193, "04"), event(240, "f7"),
                event(193, "05"), event(193, "06"), event(255, "", meta=47)]
        model = dict(version=1, format=1, ppq=480, tracks=[line, line])
        raw = worker.midi.encode(model, 1, worker.require)
        small = worker.midi.encode(model, 1, worker.require, running_status=True)
        self.assertEqual(len(raw) - len(small), 4)
        self.assertEqual(worker.midi.decode(small, 1, worker.require), model)
        score = json.loads(SOURCE)
        notes = score["tracks"][0]["clips"][0]["notes"]
        notes.append(dict(notes[0], id="extra", pitch=80))
        data = json.dumps(score).encode()
        for fmt in (0, 1):
            req = dict(source=worker.CORE, target=f"smf@{fmt}", trackIds=["lead"])
            _, full = convert(req, data)
            meta, compact = convert(dict(req, options=dict(runningStatus=True)), data)
            self.assertTrue(meta["report"]["runningStatus"])
            self.assertLess(len(compact), len(full))
            self.assertEqual(worker.midi.decode(compact, fmt, worker.require),
                             worker.midi.decode(full, fmt, worker.require))
            self.assertEqual(convert(dict(req, options=dict(runningStatus=False)), data)[1], full)
            self.failure(dict(req, options=dict(runningStatus=1)), data, "invalid", "OPTION")

    def test_midi_score_extent(self):
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            import check_midi_tracks as m
            m.check_extent()
        raw = json.loads(m.fixture())
        track = raw["tracks"][0]
        track["clips"].append(dict(id="tail", start=8160, duration=480, enabled=False, notes=[]))
        data = json.dumps(raw).encode()
        _, package = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="late")), data)
        route = m.route()
        options = route["options"]
        self.assertNotIn("scoreExtentTick", convert(route, data)[0]["report"])
        options["includeEventEnds"] = True
        meta, out = convert(route, data)
        self.assertIn("EXTENDED_DURATION", {w["code"] for w in meta["warnings"]})
        self.assertEqual(worker.midi.decode(out, 1, worker.require)["tracks"][0][-1]["tick"], 8640)
        self.assertEqual(convert(dict(route, source="ostfp@2.0.0"), package)[1], out)
        options["endTick"] = 8639
        self.failure(route, data, "unsupported", "TRUNCATION")
        options["endTick"] = 9000
        report = convert(route, data)[0]["report"]
        self.assertEqual((report["scoreExtentTick"], report["endTick"]), (8640, 9000))
        changed = dict(route, options=dict(options, includeEventEnds=False))
        _, (err, body) = replay(frame(dict(route, op="preview"), data) +
                                frame(dict(changed, op="acceptLoss"), data))
        self.assertEqual((err["status"], body), ("stale", b""))
        options["includeEventEnds"] = 1
        self.failure(route, data, "invalid", "OPTION")
        del raw["timeline"]["duration"]
        options.clear()
        options["trackOnly"] = True
        track["clips"][-1]["start"] = 0xfffffff - 480
        self.assertEqual(convert(route, json.dumps(raw).encode())[0]["report"]["endTick"], 0xfffffff)
        track["clips"][-1]["start"] += 1
        self.failure(route, json.dumps(raw).encode(), "invalid", "RANGE")

    def test_midi_end_tick(self):
        import runpy
        import sys
        with patch.object(sys, "path", [str(ROOT), *sys.path]):
            runpy.run_path(str(ROOT / "check_midi_tracks.py"))["check_end"]()
        duration = json.loads(SOURCE)["timeline"]["duration"]
        req = dict(source=worker.CORE, target="smf@1")
        _, baseline = convert(req, SOURCE)
        self.assertEqual(convert(dict(req, options=dict(endTick=duration)), SOURCE)[1], baseline)
        for t in (False, 0, -1, 0x10000000, "960", 1.5):
            self.failure(dict(req, options=dict(endTick=t)), SOURCE, "invalid", "END_TICK")
        self.failure(dict(req, options=dict(endTick=duration-1)), SOURCE, "unsupported", "TRUNCATION")
        req["options"] = dict(endTick=0xfffffff)
        _, extended = convert(req, SOURCE)
        tracks = worker.midi.decode(extended, 1, worker.require)["tracks"]
        self.assertTrue(all(t[-1]["tick"] == 0xfffffff for t in tracks))
        _, package = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="live")), SOURCE)
        self.assertEqual(convert(dict(req, source="ostfp@2.0.0"), package)[1], extended)
        preview = frame(dict(req, op="preview"), SOURCE)
        req["options"]["endTick"] -= 1
        self.assertEqual(replay(preview+frame(dict(req, op="acceptLoss"), SOURCE))[1][0]["status"], "stale")

    def test_chordpro_display_snapshot(self):
        rows = [dict(id="new", start=3840, text="次"),
                dict(id="lite.lyric.phrase", start=0, text="今"),
                dict(id="extra", start=0, text="続")]
        snap = dict(sourceSha256=sha256(SOURCE).hexdigest(), documentId="lite.lyrics", phrases=rows)
        req = dict(source=worker.CORE, target="chordpro@1", options=dict(displaySnapshot=snap))
        meta, out = convert(req, SOURCE)
        self.assertIn("[Dm]今 続 ".encode(), out)
        self.assertIn("次 ".encode(), out)
        self.assertNotIn("あお".encode(), out)
        self.assertTrue(meta["report"]["displaySnapshot"])
        self.assertEqual(meta["report"]["phrases"], 3)
        self.assertIn("DISPLAY_REPLACED", {w["code"] for w in meta["warnings"]})
        _, project = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="live")), SOURCE)
        packaged = dict(req, source="ostfp@2.0.0")
        self.failure(packaged, project, "stale", "DISPLAY_SOURCE")
        bound = dict(snap, sourceSha256=sha256(project).hexdigest())
        packaged["options"] = dict(displaySnapshot=bound)
        h, other = convert(packaged, project)
        self.assertEqual(h["options"], packaged["options"])
        self.assertEqual(other, out)
        self.failure(req, SOURCE+b" ", "stale", "DISPLAY_SOURCE")
        self.failure(dict(req, options=dict(displaySnapshot=snap, lyricSource="units")),
                     SOURCE, "unsupported", "DISPLAY_MODE")
        preview = frame(dict(req, op="preview"), SOURCE)
        snap["phrases"] = []
        self.assertEqual(convert(req, SOURCE)[0]["report"]["phrases"], 0)
        self.assertEqual(replay(preview+frame(dict(req, op="acceptLoss"), SOURCE))[1][0]["status"], "stale")
        self.assertEqual(replay(preview+frame(dict(op="cancel")))[1][0]["status"], "cancelled")
        for bad, code in [([rows[0]]*2, "DISPLAY_ID"), ([dict(rows[0], start=True)], "TICK"),
                          ([dict(rows[0], text=" ")], "TEXT")]:
            snap["phrases"] = bad
            self.failure(req, SOURCE, "invalid", code)
        snap["phrases"] = [{}]*513
        self.failure(req, SOURCE, "limit", "DISPLAY_COUNT")
        snap.update(documentId="wrong", phrases=rows)
        self.failure(req, SOURCE, "invalid", "DISPLAY_DOCUMENT")

    def test_chordpro_units(self):
        route = dict(source=worker.CORE, target="chordpro@1",
                     options=dict(documentId="lite.lyrics", lyricSource="units"))
        score = json.loads(SOURCE)
        lyrics = score["lyrics"]
        lyrics["units"][0].update(text="空", pronunciation="そら")
        lyrics["documents"].append(dict(id="other"))
        lyrics["phrases"].append(dict(id="extra", documentId="other", text="excluded"))
        lyrics["units"].append(dict(id="extra-unit", phraseId="extra", text="excluded"))
        score["harmony"]["chords"][1]["start"] = 960
        data = json.dumps(score).encode()
        meta, out = convert(route, data)
        self.assertIn("[Dm]空 [".encode(), out)
        self.assertNotIn(b"excluded", out)
        self.assertEqual(meta["report"]["units"], 8)
        self.assertIn("EXCLUDED_DOCUMENTS", {w["code"] for w in meta["warnings"]})
        _, project = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="test")), SOURCE)
        _, direct = convert(route, SOURCE)
        self.assertEqual(convert(dict(route, source="ostfp@2.0.0"), project)[1], direct)
        route["options"]["lyricSource"] = "readings"
        self.assertIn("[Dm]そら [".encode(), convert(route, data)[1])
        del lyrics["units"][0]["pronunciation"]
        self.failure(route, json.dumps(score).encode(), "unsupported", "MISSING_READING")
        route["options"]["lyricSource"] = "units"
        lyrics["units"][0]["start"] = 960
        lyrics["alignments"] = [x for x in lyrics["alignments"] if "u1" not in x["unitIds"]]
        meta, out = convert(route, json.dumps(score).encode())
        self.assertIn(("[" + score["harmony"]["chords"][1]["label"] + "]空 ").encode(), out)
        self.assertEqual(meta["report"]["unaligned"], 1)
        self.assertTrue(out.rstrip().endswith("お".encode()))
        lyrics["alignments"][0]["unitIds"] = ["missing"]
        self.failure(route, json.dumps(score).encode(), "invalid", "UNIT_REFERENCE")
        self.failure(dict(route, options=dict(lyricSource="unknown")), SOURCE, "unsupported", "LYRIC_SOURCE")

    def test_audio_unavailable(self):
        with patch.object(worker.pcm, "codec", return_value=None):
            self.failure(dict(source="wav@1", target="aiff@1"), b"bad", "unsupported", "CODEC_REQUIRED")

    @unittest.skipUnless(worker.pcm.codec(), "optional SoundFile 0.13.1")
    def test_pcm_and_archive(self):
        import wave
        from base64 import b64decode
        for width in (2, 3):
            buf = BytesIO()
            samples = bytes(range(240)) * (10*width)
            with wave.open(buf, "wb") as wav:
                wav.setparams((1, width, 48000, 0, "NONE", ""))
                wav.writeframes(samples)
            files = {"wav@1": buf.getvalue()}
            for fmt in ("aiff@1", "flac@1"):
                _, files[fmt] = convert(dict(source="wav@1", target=fmt), files["wav@1"])
                name = "media/example."+fmt.split("@")[0]
                project = f"""<Project version="1.0"><Application name="Example" version="1"/>
                    <Structure><Track id="t" contentType="audio"/></Structure><Arrangement>
                    <Lanes track="t" timeUnit="seconds"><Clips>
                    <Clip time="1" duration=".04" playStart=".01">
                    <Audio channels="1" sampleRate="48000" duration=".05"><File path="{name}"/></Audio>
                    </Clip></Clips></Lanes></Arrangement></Project>"""
                archive = BytesIO()
                with ZipFile(archive, "w") as z:
                    z.writestr("project.xml", project)
                    z.writestr(name, files[fmt])
                route = dict(source=worker.DAW, target="arrangement@1", options=dict(normalizeAudio=True))
                preview, candidate = convert(route, archive.getvalue())
                window = preview["report"]["audioWindows"][0]
                self.assertEqual((window["startBeat"], window["startFrame"], window["frameCount"]), (2, 480, 1920))
                raw = b64decode(next(iter(json.loads(candidate)["assets"].values())))
                with wave.open(BytesIO(raw)) as wav:
                    self.assertEqual(wav.readframes(2400), samples)
                _, output = convert(dict(source="arrangement@1", target=worker.DAW), candidate)
                with ZipFile(BytesIO(output)) as z:
                    clip = ET.fromstring(z.read("project.xml")).find(".//Clip")
                    self.assertEqual((clip.get("time"), clip.get("duration"), clip.get("playStart")),
                                     ("2", "0.08", ".01"))
            for src, dst in worker.pcm.PAIRS:
                h, result = convert(dict(source=src, target=dst), files[src])
                self.assertEqual(h["report"]["frames"], 2400)
                self.assertEqual(result, files[dst])
        self.failure(dict(source="flac@1", target="wav@1"), files["aiff@1"], "invalid", "AUDIO_TYPE")

    def test_score_package(self):
        for src, target, data in ((worker.CORE, "ostfp@2.0.0", SOURCE),
                                  ("ostf@5.4.0", "ostfp@1.4.0",
                                   (ROOT.parents[1] / "5.4/02-expanded-song.ostf").read_bytes())):
            out = dict(source=src, target=target, options=dict(projectId="test"))
            back = dict(source=target, target=src)
            _, package = convert(out, data)
            h, score = convert(back, package)
            self.assertEqual(score, data)
            self.assertEqual(h["report"]["scoreSha256"], sha256(data).hexdigest())
            self.failure(dict(back, target="ostf@5.2.0"), package, "unsupported", "ROUTE")
            with ZipFile(BytesIO(package)) as z:
                raw = {k: z.read(k) for k in z.namelist()}
            buf = BytesIO()
            with ZipFile(buf, "w") as z:
                for name, value in raw.items():
                    z.writestr(name, value + (b" " if name == h["report"]["scorePath"] else b""))
            self.failure(back, buf.getvalue(), "invalid", "DIGEST")

    def test_direct_package(self):
        _, package = convert(dict(source=worker.CORE, target="ostfp@2.0.0", options=dict(projectId="test")), SOURCE)
        for target in ("smf@1", "smf@0", "chordpro@1", "svp@113", "ustx@0.6", "vsqx@4"):
            opts = dict(profile="voices-v1") if target in worker.arrangement.TARGETS else {}
            route = dict(source="ostfp@2.0.0", target=target, options=opts)
            h, result = convert(route, package)
            self.assertEqual(result, convert(dict(route, source=worker.CORE), SOURCE)[1])
            self.assertIn("SCORE_ONLY", {w["code"] for w in h["warnings"]})
            first, last = replay(frame(dict(route, op="preview"), package) +
                                 frame(dict(route, op="acceptLoss"), package+b"x"))
            self.assertEqual(last[0]["status"], "stale")

    def test_large_profile(self):
        import runpy
        fixture = runpy.run_path(str(ROOT / "check_large.py"))["fixture"]
        data, digest = fixture()
        route = dict(source=worker.DAW, target="arrangement-zip@1")
        request = frame(dict(route, op="preview"), data)
        self.assertEqual(replay(request)[0][0]["status"], "limit")
        caps = replay(frame(dict(op="capabilities")), large=True)[0][0]
        self.assertEqual(caps["resourceProfile"], "large-media-v1")
        self.assertEqual(caps["maxBytes"], 76*1024**2)
        preview, decision = replay(request+frame(dict(route, op="acceptLoss"), data), large=True)
        self.assertEqual(decision[0]["status"], "ok")
        self.assertEqual(preview[1], decision[1])
        with ZipFile(BytesIO(preview[1])) as z:
            assets = json.loads(z.read("arrangement.json"))["assets"]
            name = "audio/silence0.wav"
            self.assertEqual(assets[name], digest)
            self.assertEqual(sha256(z.read(name)).hexdigest(), digest)
            damaged = BytesIO()
            with ZipFile(damaged, "w") as bad:
                bad.writestr(name, b"modified")
                bad.writestr("arrangement.json", z.read("arrangement.json"))
        reverse = dict(source=route["target"], target=route["source"], op="preview")
        error, = replay(frame(reverse, damaged.getvalue()), large=True)
        self.assertEqual(error[0]["error"]["code"], "DIGEST")
        self.assertEqual(error[1], b"")
        for tail, expected in [(frame(dict(op="cancel")), "cancelled"),
                               (frame(dict(route, op="acceptLoss"), data[:-1]+b"!"), "stale")]:
            _, (info, result) = replay(request+tail, large=True)
            self.assertEqual((info["status"], result), (expected, b""))

    def test_large_policy(self):
        for src, dst, mib in [(worker.CORE, "musicxml@4.0", 4), ("wav@1", "flac@1", 16),
                              (worker.DAW, "arrangement-zip@1", 76), (worker.DAW, worker.CORE, 4)]:
            header = frame(dict(source=src, target=dst, op="preview"))
            blob = header[:4] + struct.pack(">I", mib*1024**2 + 1) + header[8:]
            self.assertEqual(replay(blob, large=True)[0][0]["status"], "limit")
        for size, count in [(16*1024**2+1, 1), (16*1024**2, 5)]:
            from types import SimpleNamespace
            items = [SimpleNamespace(filename=str(i), orig_filename=str(i), file_size=size,
                                     flag_bits=0, compress_type=8) for i in range(count)]
            with self.assertRaises(worker.Problem) as failure:
                worker.archive_model.check_members(SimpleNamespace(infolist=lambda: items), {}, worker.require)
            self.assertEqual(failure.exception.status, "limit")

    def test_voice_import_clocks(self):
        score = json.loads(SOURCE)
        score["timeline"]["meterChanges"].append(dict(at=3840, numerator=3, denominator=4))
        score["timeline"]["tempoChanges"].append(dict(at=3840, bpm=93))
        for fmt in worker.arrangement.TARGETS:
            req = dict(source=worker.CORE, target=fmt, options=dict(profile="voices-v1"))
            _, external = convert(req, json.dumps(score).encode())
            meta, data = convert(dict(source=fmt, target=worker.CORE), external)
            result = json.loads(data)
            self.assertEqual(meta["report"]["notes"], 24)
            self.assertEqual(result["timeline"]["tempoChanges"][1], dict(at=1920, bpm=93))
            self.assertEqual(result["timeline"]["meterChanges"][1], dict(at=1920, numerator=3, denominator=4))
            _, restored = convert(req, data)
            self.assertEqual(worker.arrangement.decode(fmt, restored), worker.arrangement.decode(fmt, external))
            if fmt == "vsqx@4":
                self.assertIn(b"<t>3840</t><v>9300</v>", restored)
                self.assertIn(b"<m>2</m><nu>3</nu>", restored)

    def test_voice_invalid_import(self):
        for fmt in worker.arrangement.TARGETS:
            _, payload = convert(dict(source=worker.CORE, target=fmt, options=dict(profile="voices-v1")), SOURCE)
            route = dict(source=fmt, target=worker.CORE)
            if fmt == "svp@113":
                obj = json.loads(payload[:-1])
                obj["tracks"][0]["mainRef"]["pitchOffset"] = 12
                self.failure(route, json.dumps(obj).encode(), "unsupported", "GROUP")
                obj["tracks"][0]["mainRef"]["pitchOffset"] = 0
                obj["tracks"][0]["mainGroup"]["notes"][0]["duration"] = 1
                self.failure(route, json.dumps(obj).encode(), "unsupported", "OFF_GRID")
            elif fmt == "vsqx@4":
                self.failure(route, payload.replace(b"<preMeasure>1", b"<preMeasure>2"), "unsupported", "CLOCK")
                self.failure(route, payload.replace(b"<dur>480", b"<dur>99999"), "invalid", "PART_BOUNDS")
                self.failure(route, b"<!DOCTYPE x>"+payload, "invalid", "XML")
            else:
                self.failure(route, payload+b"resolution: 480\n", "invalid", "DUPLICATE_KEY")
                self.failure(route, payload.replace(b"wave_parts: []", b"wave_parts: [{}]"), "unsupported", "AUDIO")

    def test_svp_exact_clock(self):
        score = json.loads(SOURCE)
        score["tracks"][0]["clips"][0]["notes"][0]["duration"] -= 1
        _, svp = convert(dict(source=worker.CORE, target="svp@113"), json.dumps(score).encode())
        h, restored = convert(dict(source="svp@113", target=worker.CORE), svp)
        self.assertEqual(h["report"]["ppq"], 960)
        self.assertEqual(json.loads(restored)["tracks"][0]["clips"][0]["notes"][0]["duration"], 959)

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
