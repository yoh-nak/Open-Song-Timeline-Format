# SPDX-License-Identifier: MIT
"""Meter-relative timing for the staged arrangement reference host."""
from scoped import end, require


def subdivision(at, spans, meters, sections, groove):
    """Return (offset, width, drum slot) triples, using absolute pulse boundaries."""
    require(isinstance(groove, dict) and set(groove) == {"swing", "fill"}
            and type(groove["swing"]) is int and 50 <= groove["swing"] <= 75
            and type(groove["fill"]) is bool, "invalid groove")
    meter = [m for m in meters if m["at"] <= at][-1]
    n, d = meter["numerator"], meter["denominator"]
    total = sum(width for _, width in spans)
    last = groove["fill"] and any(end(s) == at+total for s in sections)
    steps = []
    for i, (offset, width) in enumerate(spans):
        # Swing only a pair of eighths. Never turn a 6/8 pulse into a duplet.
        if d == 4 and n in (3, 4):
            edges = [0, width*groove["swing"]//100, width]
        else:
            count, remainder = divmod(width*n, total)
            require(not remainder and count in (2, 3), "invalid pulse grouping")
            edges = [j*width//count for j in range(count+1)]
        roll = last and i+1 == len(spans)
        if roll:
            edges = [x for a, b in zip(edges, edges[1:]) for x in (a, (a+b)//2)] + [width]
        for j, (left, right) in enumerate(zip(edges, edges[1:])):
            require(right > left, "resolution too low for groove")
            if roll:
                slot = (1, 1, 2, 1, 1, 0)[j]
            elif j:
                slot = 2
            else:
                slot = i % 2
            steps.append((offset+left, right-left, slot))
    return steps


def plan(role, windows, meters, sections, chords, seed, groove):
    """Expand a recipe once. Retain integer gates for exact downstream replay."""
    gates = {}
    changes = {c["start"] for c in chords}
    starts = {s["start"] for s in sections}
    bar = 0
    for at, _, pulse, spans in windows:
        if at in starts:
            bar = 0
        steps = subdivision(at, pulse, meters, sections, groove if role == "rhythm" else dict(groove, fill=False))
        if role == "rhythm":
            row = [[0, max(1, width//2)] for _, width, _ in steps]
        else:
            offbeats = {offset: steps[i+1][0] for i, (offset, _, _) in enumerate(steps[:-1])}
            row = []
            for j, (offset, width) in enumerate(spans):
                delay = 0
                if j and at+offset not in changes and offset in offbeats and any(k == offset for k, _ in pulse):
                    delta = offbeats[offset]-offset
                    if delta < width and (j+bar+seed+(role == "bass")) % 2 == 0:
                        delay = delta
                duration = max(1, (width-delay)*(7 if role == "melody" else 3)//(8 if role == "melody" else 4))
                row.append([delay, duration])
        gates[str(at)] = row
        bar += 1
    return gates
