# SPDX-License-Identifier: MIT
"""Retain a melody note across the 5/4 to 7/8 boundary under a held D minor."""
import json

from scoped import encode
from staged import Arrangement, digest
from test_staged import inputs, select, USE


def material(full_first=False):
    raw, q = inputs(False, ("melody",))
    score = json.loads(raw)
    clips = score["tracks"][0]["clips"]
    clip = clips[0]
    clip["duration"] = q["end"] - q["start"]
    clip["notes"] = [dict(id="held-d", start=0 if full_first else 2160,
                          duration=2640 if full_first else 480, pitch=62, velocity=84)]
    del clips[1]
    binding = q["template"]["layouts"][0]["roles"]["melody"]
    binding["clips"]["4320"] = clip["id"]
    binding["keepNoteIds"] = ["held-d"]
    source = encode(score)
    q["sha256"] = digest(source)
    return source, q


def example(full_first=False):
    source, q = material(full_first)
    session = Arrangement(source, q)
    select(session, "structure")
    select(session, "harmony")
    results = {}
    for name, seed in (("a", 1), ("b", 2)):
        session.choose(session.offer_groove("melody", seed)["id"])
        results[name] = session.preflight(source, q["revision"], USE)
    return source, q, session, results


if __name__ == "__main__":
    for name, result in example()[-1].items():
        clip = json.loads(result["score"])["tracks"][0]["clips"][0]
        print(name, sorted((clip["start"]+n["start"], n["duration"], n["pitch"]) for n in clip["notes"]))
