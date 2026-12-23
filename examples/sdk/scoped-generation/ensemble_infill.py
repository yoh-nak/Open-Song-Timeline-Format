# SPDX-License-Identifier: MIT
"""Compare independent melody and bass takes while preserving notes across two meters."""
import json

from multi_infill import material
from scoped import encode
from staged import Arrangement, digest
from test_staged import USE, select


def session_inputs():
    source, context = material()
    score = json.loads(source)
    context["parts"].append("bass")
    track = score["tracks"][1]
    clip = track["clips"][0]
    clip["duration"] = context["end"] - context["start"]
    clip["notes"] = [dict(id="bass-d", start=1440, duration=1440, pitch=38, velocity=75)]
    del track["clips"][1]
    binding = context["template"]["layouts"][0]["roles"]["bass"]
    binding["clips"]["4320"] = clip["id"]
    binding["keepNoteIds"] = ["bass-d"]
    source = encode(score)
    context["sha256"] = digest(source)
    return source, context


def example():
    source, q = session_inputs()
    session = Arrangement(source, q)
    select(session, "structure")
    select(session, "harmony")
    takes = {role: [session.offer_groove(role, seed)["id"] for seed in (1, 2)]
             for role in q["parts"]}
    results = {}
    for name, melody, bass in (("ab", 0, 1), ("ba", 1, 0)):
        ids = {"melody": takes["melody"][melody], "bass": takes["bass"][bass]}
        results[name] = session.preflight_parts(source, q["revision"], USE, ids)
    return source, q, session, results


if __name__ == "__main__":
    for name, result in example()[-1].items():
        for track in json.loads(result["score"])["tracks"][:2]:
            clip = track["clips"][0]
            print(name, track["id"], sorted((clip["start"]+n["start"], n["duration"], n["pitch"])
                                            for n in clip["notes"]))
