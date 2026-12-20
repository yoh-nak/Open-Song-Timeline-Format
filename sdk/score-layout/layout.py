"""Locate one horizontal staff in a rendered, bounded P5 page."""
import argparse
import json
from pathlib import Path


def centers(indices, gap=1):
    start = last = None
    for i in indices:
        if last is None or i - last > gap:
            if last is not None:
                yield (start + last + 1) / 2
            start = i
        last = i
    if last is not None:
        yield (start + last + 1) / 2


def locate(page, bars):
    """Return pixel-edge coordinates in the original top-left page frame."""
    if type(bars) is not int or not 1 <= bars <= 16:
        raise ValueError("expected 1 to 16 measures")
    if type(page) is not bytes or len(page) > 16_000_064:
        raise ValueError("invalid page")
    magic, size, depth, pixels = page.split(b"\n", 3)
    width, height = map(int, size.split())
    if (magic != b"P5" or depth != b"255" or not 1 <= width <= 8192
            or not 1 <= height <= 8192 or width * height != len(pixels)
            or len(pixels) > 16_000_000):
        raise ValueError("expected bounded 8-bit P5")
    ink = pixels.translate(bytes(int(i < 155) for i in range(256)))
    lines = list(centers(y for y in range(height)
                         if ink[y*width:(y+1)*width].count(1) > width * .55))
    if len(lines) != 5:
        raise ValueError("expected one five-line staff")
    space = (lines[-1] - lines[0]) / 4
    if not 8 <= space <= 128 or any(abs(y - lines[0] - i*space) > .1*space
                                    for i, y in enumerate(lines)):
        raise ValueError("uneven staff")
    top, bottom = round(lines[0]), round(lines[-1])
    columns = (x for x in range(width)
               if ink[top*width+x:bottom*width+x:width].count(1) >= .96*(bottom-top))
    # Retain the outer edge of a final double bar. Reject close interior rules.
    rules = list(centers(columns))
    if len(rules) >= 2 and rules[-1] - rules[-2] < .7*space:
        del rules[-2]
    if len(rules) != bars + 1 or any(b-a < 5*space for a,b in zip(rules, rules[1:])):
        raise ValueError("measure boundary mismatch")
    for y in lines:
        row = int(y)
        start, stop = int(rules[0]), int(rules[-1])
        if ink[row*width+start:row*width+stop].count(1) < .95*(stop-start):
            raise ValueError("discontinuous staff")
    return dict(width=width, height=height, lines=lines, barlines=rules, space=space)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("page", type=Path)
    parser.add_argument("bars", type=int)
    args = parser.parse_args()
    try:
        with args.page.open("rb") as stream:
            print(json.dumps(locate(stream.read(16_000_065), args.bars)))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
