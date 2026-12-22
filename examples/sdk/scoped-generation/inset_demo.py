# SPDX-License-Identifier: MIT
"""Replace one 6/8 bar between a 3/4 bar and a 4/4 bar inside a verse."""
import json

from scoped import encode
from staged import Arrangement, digest
from test_scoped import fixture
from test_staged import USE, select


def inputs():
    parts = ["melody", "rhythm"]
    score, old = fixture(parts)
    old["section"]["duration"] = old["chords"][1]["duration"] = 4800
    score["timeline"]["sections"][-1]["start"] = 6720
    lead = score["tracks"][0]["clips"]
    lead[0]["notes"] = [dict(id="before", start=960, duration=480, pitch=71)]
    lead[1]["notes"] = [dict(id="replace-me", start=240, duration=720, pitch=67)]
    roles = {role: old["roles"][role] for role in parts}
    for binding in roles.values():
        del binding["clips"]["1920"]
    layout = dict(sections=[old["section"]], roles=roles)
    source = encode(score)
    q = dict(revision="r18", sha256=digest(source), key=old["key"], meters=old["meters"],
             template=dict(id="verse-inset", layouts=[layout], addSections=False),
             groups={}, start=3360, end=4800, parts=parts, harmony="reuse",
             replace={lead[1]["id"]: ["replace-me"]}, use=USE)
    return source, q


def held_inputs():
    source, q = inputs()
    score = json.loads(source)
    clips = score["tracks"][0]["clips"]
    clips[0]["duration"] += 240
    clips[0]["notes"][0]["duration"] += 240
    clips[-1]["start"] -= 240
    clips[-1]["duration"] += 240
    clips[-1]["notes"][0]["duration"] += 240
    source = encode(score)
    q["sha256"] = digest(source)
    return source, q


def infill_inputs():
    source, q = held_inputs()
    score = json.loads(source)
    clip = score["tracks"][0]["clips"][1]
    clip["notes"] = [dict(id="anchor", start=720, duration=360, pitch=69, velocity=92)]
    q["template"]["layouts"][0]["roles"]["melody"]["keepNoteIds"] = ["anchor"]
    q["replace"] = {}
    source = encode(score)
    q["sha256"] = digest(source)
    return source, q


def example(held=False, infill=False):
    source, q = infill_inputs() if infill else held_inputs() if held else inputs()
    session = Arrangement(source, q)
    select(session, "structure")
    select(session, "harmony")
    results = {}
    for name, seed in (("a", 1), ("b", 2)):
        for role in q["parts"]:
            item = session.offer_groove(role, seed)
            session.choose(item["id"])
        results[name] = session.preflight(source, q["revision"], USE)
    return source, q, session, results


if __name__ == "__main__":
    import sys
    for name, result in example(held=True, infill="--infill" in sys.argv)[-1].items():
        lead, _, drums = json.loads(result["score"])["tracks"]
        print(name, [(n["start"] + lead["clips"][1]["start"], n["duration"], n["pitch"])
                     for n in lead["clips"][1]["notes"]], len(drums["clips"][1]["notes"]))
