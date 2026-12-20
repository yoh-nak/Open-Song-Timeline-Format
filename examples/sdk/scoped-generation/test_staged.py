# SPDX-License-Identifier: MIT
"""Executable examples for the staged proposal reference API."""
from copy import deepcopy
import json
import unittest

from scoped import encode, sdk
from staged import Arrangement, digest
from test_scoped import changes_fixture, fixture

AI = dict(id="fixture.ai", version="2", model="offline-test")
SETTINGS = dict(seed=7, prompt="Use the fifth", temperature=0)
USE = "project-review"


def inputs(create=False, parts=("melody", "bass")):
    score, old = fixture(list(parts)) if create else changes_fixture(list(parts))
    start = old["start"]
    section = old["section"]
    roles = old["roles"]
    if create:
        score["timeline"]["sections"] = score["timeline"]["sections"][:1]
        score["timeline"]["meterChanges"] = old["meters"] = old["meters"][:1]
        score["harmony"]["chords"] = old["chords"][:1]
        section["duration"] = 7680
        for role, track in zip(("melody", "bass", "rhythm"), score["tracks"]):
            clips = [dict(id=f"{role}-{i}", start=start+i*1920, duration=1920, notes=[]) for i in range(4)]
            track["clips"] = clips
            roles[role]["clips"] = {str(c["start"]): c["id"] for c in clips}
    layout = dict(sections=[section], roles=roles)
    template = dict(id="ensemble-1", layouts=[layout], addSections=create)
    if create:
        template["durations"] = [3840, 720, 1200, 1920]
        split = deepcopy(layout)
        split["sections"] = [dict(section, duration=3840), dict(id="bridge", name="Bridge", start=5760, duration=3840)]
        template["layouts"].append(split)
    source = encode(score)
    q = dict(revision="r17", sha256=digest(source), template=template, key=old["key"], meters=old["meters"],
             groups=old.get("groups", {}), start=start, end=start+section["duration"], parts=list(parts),
             harmony="create" if create else "reuse", replace={}, use=USE)
    return source, q


def select(session, stage, seed=1):
    candidate = session.offer(stage, dict(seed=seed))
    session.choose(candidate["id"])
    return candidate


def arrange(source, context, seed=1):
    session = Arrangement(source, context)
    for stage in ["structure", "harmony", *context["parts"]]:
        select(session, stage, seed)
    return session.preflight(source, context["revision"], USE)


class StagedTests(unittest.TestCase):
    def test_structure_then_harmony_then_parts(self):
        source, q = inputs(True, ("melody", "bass", "rhythm"))
        out = arrange(source, q)
        self.assertEqual(out, arrange(source, q))
        result = json.loads(out["score"])
        self.assertEqual([s["id"] for s in result["timeline"]["sections"]], ["intro", "verse", "bridge"])
        self.assertEqual([(c["start"], c["duration"]) for c in result["harmony"]["chords"][1:]],
                         [(1920,3840), (5760,720), (6480,1200), (7680,1920)])
        for t in result["tracks"][:2]:
            notes = t["clips"][2]["notes"]
            self.assertEqual([(n["start"], n["duration"]) for n in notes],
                             [(0,480), (480,240), (720,240), (960,480), (1440,480)])
        self.assertEqual(len(result["tracks"][2]["clips"][2]["notes"]), 4)
        self.assertEqual(len(out["changes"]), 14)
        self.assertEqual(digest(source), q["sha256"])

    def test_external_and_local_selection(self):
        source, q = inputs()
        session = Arrangement(source, q)
        with self.assertRaises(ValueError):
            session.offer("bass", SETTINGS)
        select(session, "structure")
        harmony = select(session, "harmony")
        local = select(session, "melody")
        select(session, "bass")
        def external(wire):
            req = json.loads(wire)["input"]
            self.assertEqual(req["parents"]["harmony"], harmony["id"])
            self.assertEqual(req["material"]["chords"], json.loads(source)["harmony"]["chords"])
            return [dict(start=1920, indices=[2,2], velocity=90), dict(start=4320, indices=[2,2,2], velocity=90)]
        ai = session.offer("melody", SETTINGS, provider=AI, generate=external)
        bad = session.offer("melody", SETTINGS, provider=AI, generate=lambda wire: [{"not": "music"}])
        self.assertEqual(set(local), set(ai))
        self.assertNotEqual(local["id"], ai["id"])
        ai["payload"].clear()
        session.choose(ai["id"])
        preview = session.preflight(source, "r17", USE)
        self.assertNotIn(bad["id"], preview["selected"].values())
        result = json.loads(preview["score"])
        self.assertEqual(result["harmony"], json.loads(source)["harmony"])
        self.assertEqual(result["tracks"][0]["clips"][0]["notes"][1]["pitch"], 69)
        replay = Arrangement(source, q)
        for cid in preview["selected"].values():
            record = json.loads(encode(session.candidate(cid)))
            replay.choose(replay.restore(record)["id"])
        self.assertEqual(replay.preflight(source, "r17", USE), preview)
        altered = session.candidate(ai["id"])
        altered["payload"][0]["velocity"] += 1
        with self.assertRaisesRegex(ValueError, "changed candidate"):
            replay.restore(altered)
        denied = session.offer("melody", SETTINGS, provider=dict(AI, allowedUses=["private"]), generate=external)
        session.choose(denied["id"])
        with self.assertRaisesRegex(ValueError, "usage"):
            session.preflight(source, "r17", USE)
        saved = session.candidate(ai["id"])["request"]["input"]
        self.assertEqual(saved["settings"], SETTINGS)
        self.assertEqual(saved["provider"], AI)
        session.choose(bad["id"])
        with self.assertRaises(ValueError):
            session.preflight(source, "r17", USE)

    def test_only_bridge_is_regenerated(self):
        source, q = inputs(True)
        first = arrange(source, q)["score"]
        score = json.loads(first)
        bridge = score["timeline"]["sections"][-1]
        q.update(start=bridge["start"], revision="r18", sha256=digest(first), harmony="reuse", parts=["melody"])
        q["template"]["layouts"] = [dict(sections=[bridge], roles=q["template"]["layouts"][0]["roles"])]
        with self.assertRaises(ValueError):
            arrange(first, q, 2)
        clips = score["tracks"][0]["clips"]
        q["replace"] = {c["id"]: [n["id"] for n in c["notes"]] for c in clips[2:]}
        updated = json.loads(arrange(first, q, 2)["score"])
        for i in (2, 3):
            self.assertNotEqual(updated["tracks"][0]["clips"][i]["notes"], clips[i]["notes"])
            updated["tracks"][0]["clips"][i]["notes"] = clips[i]["notes"]
        self.assertEqual(updated, score)

    def test_no_unapproved_material_or_replacement(self):
        source, q = inputs()
        session = Arrangement(source, q)
        forged = deepcopy(q["template"]["layouts"][0])
        forged["roles"]["melody"]["track"] = "drums"
        bad = session.offer("structure", SETTINGS, provider=AI, generate=lambda wire: forged)
        session.choose(bad["id"])
        select(session, "harmony")
        with self.assertRaisesRegex(ValueError, "unapproved material"):
            session.offer("melody", SETTINGS, provider=AI, generate=lambda wire: self.fail("unexpected callback"))
        score = json.loads(source)
        clip = score["tracks"][0]["clips"][0]
        clip["notes"].append(dict(id="authored", start=0, duration=120, pitch=65))
        score["song"]["title"] = "authored"
        source = encode(score)
        q.update(sha256=digest(source), replace={clip["id"]: ["authored"]})
        with self.assertRaisesRegex(ValueError, "ambiguous note"):
            arrange(source, q)

    def test_stale_or_restricted(self):
        source, q = inputs(True)
        session = Arrangement(source, q)
        for stage in ("structure","harmony","melody","bass"):
            item = select(session, stage)
        for args in [(source+b" ", "r17", USE), (source, "r18", USE), (source, "r17", "export")]:
            with self.assertRaises(ValueError):
                session.preflight(*args)
        select(session, "structure", 2)
        with self.assertRaises(ValueError):
            session.preflight(source, "r17", USE)
        select(session, "harmony")
        with self.assertRaises(ValueError):
            session.choose(item["id"])

    def test_external_structure_and_harmony(self):
        source, q = inputs(True, ("bass",))
        q["template"]["durations"] = [4080, 3600]
        session = Arrangement(source, q)
        def structure(wire):
            return json.loads(wire)["input"]["context"]["template"]["layouts"][1]
        def harmony(wire):
            req = json.loads(wire)["input"]
            self.assertEqual(req["upstream"]["structure"]["sections"][1]["id"], "bridge")
            return [dict(id="held", start=1920, duration=4080, label="C",
                         root=dict(step="C", alter=0), intervals=[0, 4, 7]),
                    dict(id="next", start=6000, duration=3600, label="Dm",
                         root=dict(step="D", alter=0), intervals=[0, 3, 7])]
        for stage, generate in (("structure", structure), ("harmony", harmony)):
            session.choose(session.offer(stage, SETTINGS, provider=AI, generate=generate)["id"])
        select(session, "bass")
        score = json.loads(session.preflight(source, "r17", USE)["score"])
        notes = score["tracks"][1]["clips"][2]["notes"]
        self.assertEqual([(n["start"], n["duration"], n["pitch"]) for n in notes[:2]],
                         [(0, 240, 36), (240, 240, 45)])

    def test_no_rewrite_of_existing_chords(self):
        source, q = inputs()
        session = Arrangement(source, q)
        select(session, "structure")
        edited = deepcopy(json.loads(source)["harmony"]["chords"][1:])
        edited[0]["label"] = "wrong"
        bad = session.offer("harmony", SETTINGS, provider=AI, generate=lambda wire: edited)
        select(session, "harmony")
        select(session, "melody")
        select(session, "bass")
        session.choose(bad["id"])
        for role in q["parts"]:
            session.choose(session.offer(role, SETTINGS, provider=AI, generate=lambda wire: [])["id"])
        with self.assertRaisesRegex(ValueError, "authored chords"):
            session.preflight(source, "r17", USE)


if __name__ == "__main__":
    unittest.main()
