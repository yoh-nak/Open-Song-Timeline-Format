# SPDX-License-Identifier: MIT
"""Write two detached scores for a fixed four-bar example at 480 PPQ."""
import json
from pathlib import Path

from staged import Arrangement
from test_staged import USE, inputs, select

PATTERNS = {"melody": "motif-v1", "bass": "root-approach-v1", "rhythm": "backbeat-v1"}


def example(create=True):
    source, context = inputs(create, tuple(PATTERNS))
    session = Arrangement(source, context)
    select(session, "structure")
    select(session, "harmony")
    results = {}
    for name in ("baseline", "answer"):
        for role, pattern in PATTERNS.items():
            settings = {"seed": 1}
            if name == "answer":
                settings.update(pattern=pattern)
                if role == "melody":
                    settings.update(motif=[0, 1, 2, 1], variation="answer", ending="root")
            item = session.offer(role, settings)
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
        for track in score["tracks"]:
            print(track["id"], [[n.get("pitch", n.get("soundSlotId")) for n in c["notes"]]
                                for c in track["clips"]])
