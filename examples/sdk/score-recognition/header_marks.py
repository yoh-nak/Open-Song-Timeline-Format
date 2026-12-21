"""Measure ink relative to the detected staff. Study engraving only."""
import json
from pathlib import Path


def patch(page, layout, start, columns, top, rows):
    pixels = page.split(b"\n", 3)[3]
    width = layout["width"]
    left = layout["barlines"][0]
    y = layout["lines"][0]
    space = layout["space"]
    mask = 0
    for row in range(rows):
        dy = top + (row + .5)/10
        for column in range(columns):
            mask <<= 1
            if 0 <= round(dy) <= 4 and abs(dy-round(dy)) < .105:
                continue  # ignore horizontal staff ink
            x = left + (start + (column+.5)/10)*space
            v = y + dy*space
            if not (0 <= x < width and 0 <= v < layout["height"]):
                return None
            mask |= pixels[int(v)*width+int(x)] < 155
    return mask


def samples(page, layout):
    return {"upper": patch(page,layout,4.7,18,0,20),
            "lower": patch(page,layout,4.7,18,2,20),
            "key": patch(page,layout,3.8,10,-1.2,46)}


def match(value, references):
    if value is None:
        return None, 0
    scores = []
    for name, reference in references.items():
        pattern = int(reference,16)
        overlap = 2*(value & pattern).bit_count()
        scores.append((overlap/(value.bit_count()+pattern.bit_count()), name))
    scores.sort(reverse=True)
    score, name = scores[0]
    if score < .75 or score - scores[1][0] < .12:
        return None, 0
    return name, round(score,3)


def detect(page, layout):
    refs = json.loads(Path(__file__).with_name("header-patterns.json").read_bytes())
    ink = samples(page,layout)
    upper, a = match(ink["upper"],refs["digits"])
    lower, b = match(ink["lower"],refs["digits"])
    meter = ([upper+"/4"], min(a,b)) if upper and lower == "4" else ([],0)
    key, score = match(ink["key"],refs["keys"])
    # Sparse ink may mean dust or an erased signature. Require confirmation.
    if ink["key"] is not None and ink["key"].bit_count() <= 1:
        signature = (["0"], .65)
    else:
        signature = ([key], score) if key else ([], 0)
    return meter, signature
