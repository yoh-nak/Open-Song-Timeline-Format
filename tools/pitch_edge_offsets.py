# SPDX-License-Identifier: MIT
"""Internal sensitivity study for the 44.1 kHz vocal boundary experiment."""
import argparse
from collections import Counter
import json
from pathlib import Path
import struct

from pitch_edge_study import EDGE, EXAMPLES, RATE, compare, save_replay
from pitch_session import _analyze, _render, _require, _runs, _sha

MOVES = (-220, -1, 1, 220)


def offsets():
    yield 0, 0
    for delta in MOVES:
        yield delta, 0
        yield 0, delta
        yield delta, delta


def classify(end):
    dry, base, trial = end["peak10"]
    old, new = end["peak25"]
    step = end["steps16"]
    _require(0 <= step <= 16 and new <= old and abs(end["deltaDb"]) <= .25, "guard drift")
    if step:
        _require(base > dry >= trial, "invalid correction")
        return "adjusted"
    _require(base == trial and new == old and end["deltaDb"] == 0, "changed bypass")
    return "retained" if base > dry else "within"


def summarize(rows):
    edits = [case for row in rows for case in row["edits"]]
    counts = Counter(classify(end) for case in edits for end in case["edges"])
    return dict(ranges=len(rows), rejected=sum(not row["edits"] for row in rows),
                edits=len(edits), changed=sum(any(e["steps16"] for e in c["edges"]) for c in edits),
                ends={k: counts[k] for k in ("within", "adjusted", "retained")})


def inspect_range(raw, identity, name, a, b, directory):
    _require(0 < a < b < identity["frames"] and b-a > 2*EDGE, "missing context")
    x = list(struct.unpack_from(f"<{b-a+2}h", raw, 44+2*(a-1)))
    info = _analyze(x[1:-1], identity, [[a, b, "mono"]])
    spans = [list(r[:3]) for r in _runs(info)]
    row = dict(name=name, start=a, end=b, spans=spans, edits=[])
    if spans != [[a, b, "voiced"]]:
        return row
    analysis = json.dumps(info, indent=2, allow_nan=False) + "\n"
    digest = _sha(analysis.encode())
    for key, cents in (("up", 200), ("down", -200), ("ramp", None)):
        points = ([[a, cents], [b, cents]] if cents is not None else
                  [[a, -100], [(a+b)//2, 100], [b, 0]])
        edit = dict(format="pitch-curve-v1", analysisSha256=digest, points=points)
        pcm, rendered = _render(x[1:-1], info, digest, edit)
        _require(rendered == spans and len(pcm) == 2*(b-a), "span or length changed")
        base = [x[0], *struct.unpack(f"<{b-a}h", pcm), x[-1]]
        trial, ends = compare(x, base)
        _require(len(trial) == len(x) and trial[:2] == x[:2] and trial[-2:] == x[-2:]
                 and trial[EDGE+1:-EDGE-1] == base[EDGE+1:-EDGE-1], "boundary drift")
        filename = f"{name}-{a}-{b}-{key}"
        sha = save_replay(directory, filename, raw, analysis, edit, a, b, pcm, trial, ends)
        row["edits"].append(dict(key=key, record=filename+".json", sha256=sha, edges=ends))
    return row


def run(takes, directory):
    reference = json.loads((EXAMPLES / "pitch_listen.json").read_bytes())
    rows = []
    for ref in reference["results"]:
        if ref["cents"] != 200:
            continue
        name = ref["file"].split("_")[0]
        identity = dict(sha256=ref["sourceSha256"], sampleRateHz=RATE, frames=ref["inputFrames"])
        with (takes / ref["file"]).open("rb") as f:
            raw = f.read(45 + 2*identity["frames"])
        _require(_sha(raw) == identity["sha256"] and len(raw) == 44 + 2*identity["frames"]
                 and ref["sampleRateHz"] == RATE, "wrong recording")
        a = ref["startFrame"]
        b = a + ref["frameCount"]
        for left, right in offsets():
            row = inspect_range(raw, identity, name, a+left, b+right, directory)
            rows.append(dict(offset=[left, right], **row))
        print(name, summarize(rows[-13:]), flush=True)
    _require(len(rows) == 52, "missing take")
    return dict(format="pitch-edge-offsets/1", summary=summarize(rows), ranges=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    try:
        args.directory.mkdir()
        report = run(args.takes, args.directory)
        with (args.directory / "index.json").open("x", encoding="utf8", newline="\n") as stream:
            json.dump(report, stream, indent=2)
        print(report["summary"])
    except (OSError, ValueError) as exc:
        parser.exit(2, f"pitch offsets: {exc}\n")
