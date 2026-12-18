# SPDX-License-Identifier: MIT
import json
from hashlib import sha256
from pathlib import Path
import subprocess
import unittest

from scoped import encode, propose, request, sdk

HERE = Path(__file__).resolve().parent


def fixture(parts):
    score = json.loads((HERE.parent / "phrase-two-bars.ostf").read_bytes())
    key = dict(state="tonal", mode="major", tonic=dict(step="C", alter=0))
    score["song"]["key"] = key
    harmony = parts == ["chords"]
    stop = 9600 if harmony else 4800
    sections = [dict(id="intro", name="Intro", start=0, duration=1920),
                dict(id="verse", name="Verse", start=1920, duration=stop-1920),
                dict(id="out", name="Outro", start=stop, duration=1920)]
    meters = score["timeline"]["meterChanges"]
    if not harmony:
        meters.extend([dict(at=1920, numerator=3, denominator=4), dict(at=3360, numerator=6, denominator=8),
                       dict(at=stop, numerator=4, denominator=4)])
    score["timeline"]["sections"] = sections
    chords = score["harmony"]["chords"]
    if harmony:
        chords.pop()
    else:
        chords[1]["duration"] = 2880
    roles = {}
    for role, track in zip(("melody", "bass", "rhythm"), score["tracks"]):
        if harmony:
            track["clips"] = []
            continue
        clips = track["clips"]
        clips[0].update(start=1920, duration=1440)
        clips[1].update(start=3120, duration=1680)
        roles[role] = dict(track=track["id"], clips={"1920": clips[0]["id"], "3360": clips[1]["id"]})
        if role == "rhythm":
            roles[role]["slots"] = ["bd", "sd", "hh"]
        if role == "melody":
            for name, at, pitch in (("left", 1440, 71), ("right", stop, 66)):
                clips.append(dict(id=name, start=at, duration=480,
                                  notes=[dict(id=name+"-n", start=0, duration=480, pitch=pitch)]))
    q = dict(revision="r17", section=sections[1], key=key, meters=meters, chords=chords, roles=roles,
             start=1920, end=stop, parts=parts, seed=1)
    return score, q


def prepare(score, q):
    raw = encode(score)
    q["sha256"] = sha256(raw).hexdigest()
    return raw, request(q)


class Acceptance(unittest.TestCase):
    def test_hosts(self):
        for parts in (["chords"], ["bass"], ["rhythm"], ["melody"], ["melody", "bass"],
                      ["melody", "bass", "rhythm"]):
            with self.subTest(parts=parts):
                score, q = fixture(parts)
                source, wire = prepare(score, q)
                a = propose(source, "r17", wire)
                self.assertEqual(encode(a), encode(propose(source, "r17", wire)))
                b = propose(source, "r17", request(dict(q, seed=2)))
                self.assertNotEqual(a["resultSha256"], b["resultSha256"])
                # Remove only the expected additions, then compare the entire original tree.
                restored = json.loads(a["score"])
                if parts == ["chords"]:
                    added = restored["harmony"]["chords"][1:]
                    self.assertEqual([(c["start"], c["duration"]) for c in added],
                                     [(1920 * i, 1920) for i in range(1, 5)])
                    del restored["harmony"]["chords"][1:]
                else:
                    for role in parts:
                        target = q["roles"][role]
                        track = next(t for t in restored["tracks"] if t["id"] == target["track"])
                        for tick, clip_id in target["clips"].items():
                            clip = next(c for c in track["clips"] if c["id"] == clip_id)
                            self.assertTrue(clip["notes"])
                            for note in clip["notes"]:
                                onset = clip["start"] + note["start"]
                                self.assertTrue(int(tick) <= onset < onset + note["duration"] <= int(tick) + 1440)
                            clip["notes"].clear()
                self.assertEqual(restored, score)
                if "melody" in parts:
                    clips = json.loads(a["score"])["tracks"][0]["clips"]
                    self.assertEqual([clips[0]["notes"][0]["pitch"], clips[1]["notes"][-1]["pitch"]], [72, 65])
                subprocess.run(["node", HERE / "review.mjs"], input=encode(dict(
                    source=source.decode(), revision="r17", input=q, candidates=[a, b])), check=True)

    def test_subrange_and_held_chord(self):
        score, q = fixture(["bass"])
        q["start"] = 3360
        source, wire = prepare(score, q)
        result = json.loads(propose(source, "r17", wire)["score"])
        self.assertEqual(result["harmony"], score["harmony"])
        self.assertEqual(result["tracks"][1]["clips"][0]["notes"], [])
        self.assertEqual(result["tracks"][1]["clips"][1]["notes"][0]["start"], 240)

    def test_odd_meter_outside_selection(self):
        score, q = fixture(["melody"])
        # A following 5/4 section must neither extend the proposal nor be rewritten.
        q["meters"][-1]["numerator"] = 5
        score["timeline"]["sections"][-1]["duration"] = 2400
        source, wire = prepare(score, q)
        result = json.loads(propose(source, "r17", wire)["score"])
        self.assertEqual(result["timeline"], score["timeline"])
        self.assertEqual(result["tracks"][0]["clips"][-1], score["tracks"][0]["clips"][-1])

    def test_rejections(self):
        for case in ("revision", "digest", "short", "partial", "meter", "key", "role", "occupied", "section"):
            score, q = fixture(["melody", "bass", "rhythm"])
            if case == "short":
                q["chords"][1]["duration"] -= 1
            if case == "partial":
                q["end"] -= 1
            if case == "meter":
                q["meters"][1]["numerator"] = 5
            if case == "key":
                q["key"] = dict(q["key"], mode="minor")
            if case == "role":
                q["roles"]["bass"]["track"] = "lead"
            if case == "section":
                q["section"] = score["timeline"]["sections"][0]
            if case == "occupied":
                score["tracks"][1]["clips"][1]["notes"].append(dict(id="taken", start=240, duration=100, pitch=43))
            source, wire = prepare(score, q)
            with self.subTest(case=case), self.assertRaises((ValueError, sdk.SdkError)) as rejected:
                propose(source + (b" " if case == "digest" else b""), "r18" if case == "revision" else "r17", wire)
            if case == "meter":
                self.assertIn("unsupported meter", str(rejected.exception))


if __name__ == "__main__":
    unittest.main()
