# SPDX-License-Identifier: MIT
from base64 import b64encode
import json
from pathlib import Path
import subprocess
import unittest

from scoped import encode
from staged import Arrangement, digest
from test_staged import AI, SETTINGS, USE, arrange, inputs, select


class ReceiverTests(unittest.TestCase):
    def compare(self, source, context, external=False, restructure=False):
        session = Arrangement(source, context)
        select(session, "structure")
        select(session, "harmony")
        for role in context["parts"]:
            if role != "melody":
                select(session, role)
        records, options = {}, []
        for seed in (1, 2):
            if restructure and seed == 2:
                select(session, "structure", seed)
                select(session, "harmony", seed)
            if external and seed == 2:
                def generate(wire):
                    windows = json.loads(wire)["input"]["windows"]
                    return [dict(start=w["start"], velocity=95, indices=[2]*len(w["spans"])) for w in windows]
                item = session.offer("melody", dict(SETTINGS, temperature=0.25),
                                     provider=dict(AI, allowedUses=[USE]), generate=generate)
                session.choose(item["id"])
            else:
                select(session, "melody", seed)
            result = session.preflight(source, context["revision"], USE)
            options.append(dict(ids=result["selected"], hash=result["resultSha256"]))
            for cid in result["selected"].values():
                records[cid] = session.export_record(cid).decode("ascii")
                self.assertEqual(digest(records[cid].encode()), cid)
        # Unselected records must not be parsed or sent to preflight.
        records["0"*64] = "not JSON"
        transfer = dict(source=b64encode(source).decode(), context=context, records=records, options=options, restructure=restructure)
        check = Path(__file__).with_name("check-staged-review.mjs")
        output = subprocess.check_output(["node", check], input=encode(transfer))
        receipt = json.loads(output)
        self.assertEqual(receipt["hash"], options[1]["hash"])
        self.assertEqual(receipt["first"]["before"]["start"], context["start"])
        self.assertEqual(receipt["first"]["before"]["velocity"], 81)
        self.assertEqual(receipt["first"]["after"]["velocity"], 95 if external else 82)
        return receipt["notes"], receipt["changed"]

    def test_new_structure_and_three_parts(self):
        source, q = inputs(True, ("melody", "bass", "rhythm"))
        q["template"]["layouts"][1]["sections"][1]["name"] = "間奏 🎹"
        self.assertEqual(self.compare(source, q), (50, 17))

    def test_change_structure_and_progression(self):
        source, q = inputs(True, ("melody",))
        self.assertEqual(self.compare(source, q, restructure=True), (17, 17))

    def test_existing_chords_and_external_part(self):
        source, q = inputs()
        self.assertEqual(self.compare(source, q, external=True), (10, 5))

    def test_bridge_only(self):
        source, q = inputs(True)
        original = arrange(source, q)["score"]
        score = json.loads(original)
        bridge = score["timeline"]["sections"][-1]
        q.update(start=bridge["start"], revision="r18", sha256=digest(original),
                 harmony="reuse", parts=["melody"])
        q["template"]["layouts"] = [dict(sections=[bridge], roles=q["template"]["layouts"][0]["roles"])]
        q["replace"] = {c["id"]: [n["id"] for n in c["notes"]] for c in score["tracks"][0]["clips"][2:]}
        self.assertEqual(self.compare(original, q), (9, 9))


if __name__ == "__main__":
    unittest.main()
