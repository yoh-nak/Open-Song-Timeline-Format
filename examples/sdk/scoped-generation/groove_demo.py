# SPDX-License-Identifier: MIT
"""Write two detached scores for a fixed four-bar example at 480 PPQ."""
import json
from pathlib import Path

from staged import Arrangement
from test_staged import USE, inputs, select


def example(create=True):
    source, context = inputs(create, ("melody", "bass", "rhythm"))
    session = Arrangement(source, context)
    select(session, "structure")
    select(session, "harmony")
    results = {}
    for name, swing, fill in (("straight", 50, False), ("groove", 60, True)):
        for role in context["parts"]:
            item = session.offer_groove(role, 1, swing=swing, fill=fill)
            session.choose(item["id"])
        results[name] = session.preflight(source, context["revision"], USE)
    return source, context, session, results


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    directory = parser.parse_args().directory
    directory.mkdir(parents=True, exist_ok=True)
    for name, result in example()[-1].items():
        with (directory / (name+".ostf")).open("xb") as out:
            out.write(result["score"])
        score = json.loads(result["score"])
        print(name, result["resultSha256"])
        print("Drum attacks per bar", [len(c["notes"]) for c in score["tracks"][2]["clips"]])
