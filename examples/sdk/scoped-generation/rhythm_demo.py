# SPDX-License-Identifier: MIT
"""Compare the same motif with full pulses and explicit offbeats at 480 PPQ."""
from pathlib import Path

from motif_demo import PATTERNS, example
from test_staged import USE

# Each non-null pair is [delay from window start, sounding duration] in Source Ticks.
GATES = {
    "melody": {
        "1920": [[0,360], [240,600], None, [0,360]],
        "3840": [[0,360], [240,600], None, [0,240]],
        "5760": [[0,360], [0,180], [0,180], [240,480], None],
        "7680": [[0,360], [120,300], [0,240], [0,480]],
    },
    "bass": {
        "1920": [[0,360], None, [0,300], [240,180]],
        "3840": [[0,360], [240,180], [0,360], [0,360]],
        "5760": [[0,420], None, [0,240], [240,180], [0,300]],
        "7680": [[0,360], None, [0,360], [0,420]],
    },
    "rhythm": {
        "1920": [[0,120], [0,100], [240,60], [0,100]],
        "3840": [[0,120], [0,100], [240,60], [0,100]],
        "5760": [[0,120], [0,100], [240,60], [0,100]],
        "7680": [[0,120], [0,100], [0,60], None],
    },
}


def rhythmic_example():
    source, context, session, results = example()
    for role, pattern in PATTERNS.items():
        settings = dict(seed=1, pattern=pattern, gates=GATES[role])
        if role == "melody":
            settings.update(motif=[0,1,2,1], variation="answer", ending="root")
        item = session.offer(role, settings)
        session.choose(item["id"])
    timed = session.preflight(source, context["revision"], USE)
    return source, context, session, {"straight":results["answer"], "offbeat":timed}


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    directory = parser.parse_args().directory
    directory.mkdir(parents=True, exist_ok=True)
    for name, result in rhythmic_example()[-1].items():
        with (directory / (name+".ostf")).open("xb") as output:
            output.write(result["score"])
        print(name, result["resultSha256"])
