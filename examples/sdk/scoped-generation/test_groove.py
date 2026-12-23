# SPDX-License-Identifier: MIT
from base64 import b64encode
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
import unittest

from inset_demo import example as inset, held_inputs, infill_inputs, inputs as inset_inputs
from multi_infill import example as multi, material
from staged import MULTI_INFILL
from ensemble_infill import example as ensemble
from groove import subdivision
from groove_demo import example
from scoped import encode, sdk
from staged import INFILL, fit_gap, Arrangement, CAPS, DRUM_GRID, digest
from test_staged import USE, inputs, select


class GrooveTests(unittest.TestCase):
    def test_section_endings(self):
        source, q, session, results = example()
        self.assertEqual(results, example()[-1])
        a, b = [json.loads(r["score"]) for r in results.values()]
        self.assertEqual(a["harmony"], b["harmony"])
        drums = b["tracks"][2]["clips"]
        self.assertEqual([len(c["notes"]) for c in drums], [8,10,8,10])
        self.assertEqual([c["notes"][1]["start"] for c in drums], [288]*4)
        self.assertEqual([n["start"] for n in drums[1]["notes"][-4:]], [1440,1584,1728,1824])
        self.assertEqual([len(c["notes"]) for c in a["tracks"][2]["clips"]], [8]*4)
        for track in b["tracks"][:2]:
            for clip in track["clips"]:
                for note in clip["notes"]:
                    at = clip["start"] + note["start"]
                    self.assertTrue(any(c["start"] <= at and at+note["duration"] <= c["start"]+c["duration"]
                                        for c in b["harmony"]["chords"]))

    def test_reuse_and_groups(self):
        source, q, session, results = example(False)
        score = json.loads(results["groove"]["score"])
        self.assertEqual(score["harmony"], json.loads(source)["harmony"])
        drums = score["tracks"][2]["clips"]
        self.assertEqual([n["start"] for n in drums[0]["notes"]], list(range(0,2400,480)))
        self.assertEqual([drums[1]["start"] + n["start"] for n in drums[1]["notes"]],
                         [4320,4560,4800,5040,*range(5280,6000,120)])
        self.assertEqual(score["tracks"][0]["clips"][2:], json.loads(source)["tracks"][0]["clips"][2:])
        self.assertEqual(drums[2:], json.loads(source)["tracks"][2]["clips"][2:])

    def test_pulses(self):
        for n,d,width,count,expected in [(3,4,480,3,[0,288,480,768,960,1248]),
                                          (6,8,720,2,list(range(0,1440,240)))]:
            steps = subdivision(0, [(i*width,width) for i in range(count)],
                                [dict(at=0,numerator=n,denominator=d)], [], dict(swing=60,fill=True))
            self.assertEqual([x for x,_,_ in steps], expected)

    def test_negotiation(self):
        source,q = inputs(True, ("rhythm",))
        host = dict(revisions=[1], operations=[o for o in CAPS["operations"] if o["operation"] != DRUM_GRID])
        session = Arrangement(source,q,host)
        select(session,"structure")
        select(session,"harmony")
        for invalid in (49,76,60.0,True):
            with self.assertRaises(ValueError):
                session.offer_groove("rhythm",1,swing=invalid)
        with self.assertRaises(sdk.SdkError):
            session.offer_groove("rhythm",1)

    def test_receiver(self):
        for create in (True, False):
            with self.subTest(create=create):
                self.check_receiver(example(create))

    def test_inset(self):
        source, q, session, results = inset()
        self.assertEqual(results, inset()[-1])
        for result in results.values():
            before, after = json.loads(source), json.loads(result["score"])
            self.assertEqual([(c["role"], c["start"], c["end"]) for c in result["changes"]],
                             [("melody",3360,4800), ("rhythm",3360,4800)])
            lead, _, drums = after["tracks"]
            self.assertEqual([n["pitch"] for n in lead["clips"][1]["notes"]], [72,65])
            self.assertEqual(lead["clips"][1]["start"] + lead["clips"][1]["notes"][1]["start"],
                             4320 if result is results["a"] else 4080)
            self.assertEqual(len(drums["clips"][1]["notes"]), 6)
            for i in (0,2):
                clip = after["tracks"][i]["clips"][1]
                self.assertTrue(all(3360 <= clip["start"]+n["start"] and
                                    clip["start"]+n["start"]+n["duration"] <= 4800 for n in clip["notes"]))
                clip["notes"] = before["tracks"][i]["clips"][1]["notes"]
            self.assertEqual(before, after)
        self.check_receiver((source, q, session, results))

    def test_held_edges(self):
        case = inset(held=True)
        source, q, session, results = case
        self.assertEqual(results, inset(held=True)[-1])
        for name, result in results.items():
            before, after = json.loads(source), json.loads(result["score"])
            clip = after["tracks"][0]["clips"][1]
            expected = [(3600,390,72), (4320,240,65) if name == "a" else (4080,480,65)]
            self.assertEqual([(clip["start"]+n["start"], n["duration"], n["pitch"])
                              for n in clip["notes"]], expected)
            for i in (0,2):
                after["tracks"][i]["clips"][1]["notes"] = before["tracks"][i]["clips"][1]["notes"]
            self.assertEqual(after, before)
        self.check_receiver(case, held=True)
        settings = session.candidate(results["b"]["selected"]["melody"])["request"]["input"]["settings"]
        settings["gates"]["3360"][0][0] -= 1
        session.choose(session.offer("melody", settings)["id"])
        with self.assertRaisesRegex(ValueError, "overlaps sustained"):
            session.preflight(source, q["revision"], USE)

    def test_infill(self):
        case = inset(infill=True)
        source, q, session, results = case
        self.assertEqual(results, inset(infill=True)[-1])
        for name, result in results.items():
            before, after = json.loads(source), json.loads(result["score"])
            clip = after["tracks"][0]["clips"][1]
            self.assertEqual(clip["notes"][0], before["tracks"][0]["clips"][1]["notes"][0])
            self.assertEqual([(clip["start"]+n["start"], n["duration"]) for n in clip["notes"][1:]],
                             [(3600,240), (4320,240) if name == "a" else (4200,360)])
            del clip["notes"][1:]
            after["tracks"][2] = before["tracks"][2]
            self.assertEqual(before, after)
        self.check_receiver(case, infill=True)
        item = session.candidate(results["b"]["selected"]["melody"])
        self.assertEqual(item["request"]["operation"], INFILL)
        settings = item["request"]["input"]["settings"]
        provider = dict(id="fixture", version="1")
        offered = session.offer("melody", settings, provider=provider, generate=lambda _: item["payload"])
        session.choose(offered["id"])
        self.assertEqual(session.preflight(source, q["revision"], USE)["score"], results["b"]["score"])
        settings["gates"]["3360"][0][1] += 1
        session.choose(session.offer("melody", settings)["id"])
        with self.assertRaisesRegex(ValueError, "overlaps retained"):
            session.preflight(source, q["revision"], USE)

    def test_two_retained_notes_and_chord_change(self):
        source, q = infill_inputs()
        score = json.loads(source)
        clip = score["tracks"][0]["clips"][1]
        clip["notes"].append(dict(id="anchor2", start=1260, duration=60, pitch=67))
        role = q["template"]["layouts"][0]["roles"]["melody"]
        role["keepNoteIds"].append("anchor2")
        chords = score["harmony"]["chords"]
        chords[-1]["duration"] = 2280
        chords.append(dict(id="g2", label="G", root=dict(step="G", alter=0),
                           intervals=[0,4,7], start=4200, duration=2520))
        source = encode(score)
        q["sha256"] = digest(source)
        session = Arrangement(source,q)
        select(session,"structure")
        select(session,"harmony")
        results = {}
        for name, seed in (("a",1), ("b",2)):
            for part in q["parts"]:
                session.choose(session.offer_groove(part,seed)["id"])
            results[name] = session.preflight(source,q["revision"],USE)
            out = json.loads(results[name]["score"])
            self.assertEqual(out["harmony"], score["harmony"])
            notes = out["tracks"][0]["clips"][1]["notes"]
            self.assertEqual(notes[:2], clip["notes"])
            self.assertEqual([(clip["start"]+n["start"], n["duration"]) for n in notes[2:]],
                             [(3600,240), (4200,180)])
            self.assertIn(notes[2]["pitch"] % 12, (5,9,0))
            self.assertIn(notes[3]["pitch"] % 12, (7,11,2))
        self.check_receiver((source,q,session,results), infill=True)

    def test_bass_infill(self):
        source, q = infill_inputs()
        score = json.loads(source)
        q["parts"] = ["bass"]
        track = score["tracks"][1]
        clip = track["clips"][1]
        clip["notes"] = [dict(id="pedal", start=240, duration=720, pitch=41)]
        q["template"]["layouts"][0]["roles"] = {
            "bass": dict(track=track["id"], clips={"3360":clip["id"]}, keepNoteIds=["pedal"])}
        for length in (720,1440):
            clip["notes"][0]["duration"] = length
            source = encode(score)
            q["sha256"] = digest(source)
            session = Arrangement(source,q)
            select(session,"structure")
            select(session,"harmony")
            if length == 1440:
                with self.assertRaisesRegex(ValueError,"no playable attacks"):
                    session.offer_groove("bass", 1)
                continue
            session.choose(session.offer_groove("bass", 1)["id"])
            out = session.preflight(source,q["revision"],USE)
            notes = json.loads(out["score"])["tracks"][1]["clips"][1]["notes"]
            self.assertEqual(notes[0], clip["notes"][0])
            self.assertEqual(len(notes),2)
            self.assertEqual(clip["start"]+notes[1]["start"],4080)

    def test_multi_infill(self):
        for full in (False, True):
            case = multi(full)
            source, q, session, results = case
            self.assertEqual(results, multi(full)[-1])
            for name, result in results.items():
                score = json.loads(result["score"])
                notes = score["tracks"][0]["clips"][0]["notes"]
                fresh = notes[1:]
                expected = [(4560,180), (4800,420) if name == "a" else (5040,210), (5280,630)]
                if not full:
                    expected = [(1920,1260), (3360,720)] + expected
                self.assertEqual([(1920+n["start"],n["duration"]) for n in fresh], expected)
                self.assertEqual([c["start"] for c in result["changes"]], [4320] if full else [1920,4320])
                del notes[1:]
                self.assertEqual(score, json.loads(source))
                item = session.candidate(result["selected"]["melody"])
                self.assertEqual(item["request"]["operation"], MULTI_INFILL)
            self.check_receiver(case, infill=True)
            settings = item["request"]["input"]["settings"]
            settings["gates"]["4320"][0][0] -= 1
            session.choose(session.offer("melody",settings)["id"])
            with self.assertRaisesRegex(ValueError,"overlaps retained"):
                session.preflight(source,q["revision"],USE)

    def test_ensemble_infill(self):
        case = ensemble()
        source, q, session, results = case
        self.assertEqual(results, ensemble()[-1])
        for name, result in results.items():
            before, after = json.loads(source), json.loads(result["score"])
            self.assertEqual([(c["role"],c["start"]) for c in result["changes"]],
                             [(role,at) for role in ("melody","bass") for at in (1920,4320)])
            for i, (left, right) in enumerate(((4080,4560),(3360,4800))):
                clip = after["tracks"][i]["clips"][0]
                notes = clip["notes"]
                self.assertEqual(notes[:1], before["tracks"][i]["clips"][0]["notes"])
                starts = [clip["start"]+n["start"] for n in notes[1:]]
                self.assertEqual(starts[-2], 4800 if name == "ab" else 5040)
                for at, note in zip(starts,notes[1:],strict=True):
                    self.assertTrue(at+note["duration"] <= left or at >= right)
                del notes[1:]
            self.assertEqual(before,after)
        self.check_receiver(case, infill=True, duet=True)

    def test_part_preflight_is_detached(self):
        source, q, session, results = ensemble()
        def parts(name):
            return {r: results[name]["selected"][r] for r in q["parts"]}
        a, b = parts("ab"), parts("ba")
        for cid in a.values():
            session.choose(cid)
        settings = session.candidate(b["bass"])["request"]["input"]["settings"]
        settings["gates"]["4320"][0] = [0,1]
        bad = session.offer("bass",settings)["id"]
        def check(ids):
            return session.preflight_parts(source,q["revision"],USE,ids)
        self.assertEqual(check(b), results["ba"])
        for invalid in ({"melody":b["melody"]}, dict(b, bass=b["melody"]),
                        dict(b, bass="unknown"), dict(b, bass=bad), dict(b, rhythm=bad)):
            with self.assertRaises(ValueError):
                check(invalid)
            self.assertEqual(session.preflight(source,q["revision"],USE),results["ab"])
        with self.assertRaises(ValueError):
            session.preflight_parts(source,"old",USE,b)
        self.assertEqual(check(a),results["ab"])

    def test_multi_infill_scope(self):
        for invalid in ("legacy", "split"):
            source, q = material()
            host = CAPS
            if invalid == "legacy":
                host = dict(revisions=[1],operations=[o for o in CAPS["operations"]
                                                      if o["operation"] != MULTI_INFILL])
            else:
                q["template"]["layouts"][0]["roles"]["melody"]["clips"]["4320"] = "missing"
            session = Arrangement(source,q,host)
            select(session,"structure")
            select(session,"harmony")
            with self.assertRaises(sdk.SdkError if invalid == "legacy" else ValueError):
                session.offer_groove("melody",1)

    def test_infill_contract(self):
        self.assertEqual(fit_gap(0, 100, [(20,40),(30,80)]), (0,20))
        self.assertEqual(fit_gap(0, 100, [(10,20),(30,40)]), (40,100))
        self.assertEqual(fit_gap(0, 100, [(-10,120)]), (0,0))
        for problem in ("stale", "replace", "legacy"):
            source, q = infill_inputs()
            role = q["template"]["layouts"][0]["roles"]["melody"]
            host = CAPS
            if problem == "replace":
                q["replace"][role["clips"]["3360"]] = ["anchor"]
            elif problem == "stale":
                role["keepNoteIds"] = ["other"]
            else:
                host = dict(revisions=[1], operations=[o for o in CAPS["operations"] if o["operation"] != INFILL])
            session = Arrangement(source, q, host)
            select(session,"structure")
            select(session,"harmony")
            with self.subTest(problem=problem), self.assertRaises(sdk.SdkError if problem=="legacy" else ValueError):
                session.offer_groove("melody", 1)

    def test_no_free_window(self):
        source, q = held_inputs()
        score = json.loads(source)
        left = score["tracks"][0]["clips"][0]
        left["duration"] += 960
        left["notes"][0]["duration"] += 960
        source = encode(score)
        q["sha256"] = digest(source)
        session = Arrangement(source, q)
        select(session, "structure")
        select(session, "harmony")
        with self.assertRaisesRegex(ValueError, "no room"):
            session.offer_groove("melody", 1)

    def test_inset_guards(self):
        for problem in ("permission", "section", "crossing"):
            source, q = inset_inputs()
            if problem == "permission":
                q["replace"] = {}
            elif problem == "section":
                q["template"]["layouts"][0]["sections"][0].update(start=3360, duration=1440)
            else:
                score = json.loads(source)
                score["tracks"][0]["clips"][1]["notes"][0]["start"] -= 1
                source = encode(score)
                q["sha256"] = digest(source)
            session = Arrangement(source, q)
            for stage in ("structure","harmony",*q["parts"]):
                select(session, stage)
            with self.subTest(problem=problem), self.assertRaisesRegex(ValueError, "section scope|unapproved replacement"):
                session.preflight(source, q["revision"], USE)

    def check_receiver(self, case, held=False, infill=False, duet=False):
        source,q,session,results = case
        left, right = results
        choices = {k: v["selected"].copy() for k, v in results.items()}
        records = {cid:session.export_record(cid).decode("ascii") for ids in choices.values() for cid in ids.values()}
        with TemporaryDirectory() as folder:
            command = ["node",Path(__file__).with_name("saved-session.mjs"),Path(folder)/"demo.db"]
            def save(name):
                data = encode(dict(source=b64encode(source).decode(),context=q,selections=choices,records=records))
                return json.loads(subprocess.check_output(command+[name,"save"],input=data))
            saved = save("ok")
            compare = ["compare",USE,left,right]
            diff = json.loads(subprocess.check_output(command+["ok",*compare]))
            self.assertEqual(diff["right"],results[right]["resultSha256"])
            self.assertEqual(diff["left"],results[left]["resultSha256"])
            self.assertTrue(diff["events"])
            self.assertNotEqual(diff["left"], diff["right"])
            applied = json.loads(subprocess.check_output(command+["ok","apply",USE,"1",right,diff["right"]]))
            self.assertEqual(applied["sha256"],diff["right"])
            restored = json.loads(subprocess.check_output(command+["ok","undo",USE,"2"]))
            self.assertEqual(restored["score"],saved["score"])
            role = "bass" if duet else ("melody" if held or infill else "rhythm")
            item = json.loads(records[choices[right][role]])
            request = item["request"]["input"]
            if duet:
                request["settings"]["gates"]["4320"][0] = [0,1]
            elif infill and "4320" in request["settings"]["gates"]:
                request["settings"]["gates"]["4320"][0][0] -= 1
            elif infill:
                request["settings"]["gates"]["3360"][0][1] += 1
            elif held:
                request["settings"]["gates"]["3360"][1][1] += 1
            elif q["start"] > q["template"]["layouts"][0]["sections"][0]["start"]:
                request["windows"][0]["start"] -= 1
            else:
                request["settings"]["drumGrid"]["fill"] = False
            raw = encode(item)
            records[digest(raw)] = raw.decode("ascii")
            choices[right][role] = digest(raw)
            initial = save("broken")
            if duet:
                attempt = subprocess.run(command+["broken","apply",USE,"1",right,diff["right"]], capture_output=True)
                self.assertNotEqual(attempt.returncode,0)
                self.assertIn(b"gate overlaps retained note",attempt.stderr)
                reopened = json.loads(subprocess.check_output(command+["broken","open",USE]))
                self.assertEqual(reopened,initial)
            rejected = subprocess.run(command+["broken",*compare],capture_output=True)
            self.assertNotEqual(rejected.returncode,0)
            self.assertIn(b"AssertionError",rejected.stderr)
            if infill:
                self.assertIn(b"gate overlaps retained note", rejected.stderr)
            elif held:
                self.assertIn(b"gate overlaps sustained note", rejected.stderr)


if __name__ == "__main__":
    unittest.main()
