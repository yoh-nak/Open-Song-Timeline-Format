"""Read the study family after detecting the staff in a Poppler rendering."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "sdk/score-layout"), str(ROOT / "sdk/score-recognition")]
import bridge
from layout import locate


def recognize(pdf, request):
    if request != bridge.request(pdf, 2):
        raise ValueError("expected study request")
    page = subprocess.run(["pdftoppm", "-f", "1", "-singlefile", "-gray",
                           "-scale-to", "1920", "-"], input=pdf, stdout=subprocess.PIPE,
                          check=True, timeout=15).stdout
    cells, _ = read_page(page)
    result = dict(request=request, engine="staff-grid", version="0.1", cells=cells)
    bridge.validate(pdf, 2, result)
    return result


def first_head(ink):
    """Locate a filled head and attached stem within the beat search window."""
    candidates = []
    for step in range(9):
        y = step / 2
        hits = []
        for j in range(-14, 15):
            x = j / 10
            if not all(ink(x+dx, y+dy) for dx in (-.2, 0, .2) for dy in (-.26, .26)):
                continue
            if any(all(any(ink(x+side*.55+offset, y+side*height)
                           for offset in (-.09, 0, .09))
                       for height in (.55, .8, 1.2, 1.55)) for side in (-1, 1)):
                hits.append(j)
        if hits:
            if any(b-a > 2 for a,b in zip(hits,hits[1:])):
                return (0, None)
            candidates.append(((hits[0]+hits[-1])/20, step))
    if not candidates:
        return None
    if len(candidates) != 1:
        return (0, None)
    shift, step = candidates[0]
    if abs(shift) > 1.2:
        return (0, None)
    return (0 if abs(shift) <= .1 else shift), step


def quarter_rest(ink):
    """Fit one horizontal offset to the zigzag and hook, away from staff ink."""
    # (height above bottom rule, horizontal center) in staff spaces.
    profile = ((3.45,-.27),(3.25,-.12),(2.75,.27),(2.55,.38),
               (2.30,.11),(1.75,-.08),(.75,-.43),(.55,-.23))
    # Exclude the outer columns where the preceding eighth stem can land.
    offsets = []
    for height, center in profile:
        hits = [x for x in range(-33,34) if ink(x/20,height)]
        if not 5 <= len(hits) <= 14 or hits[-1]-hits[0]+1 != len(hits):
            return None
        offsets.append((hits[0]+hits[-1])/40-center)
    shift = sum(offsets)/len(offsets)
    if abs(shift) > 1.2 or any(abs(value-shift) > .15 for value in offsets):
        return None
    # The hook widens just below the lower bend.
    if not all(ink(shift+x,1.55) for x in (-.4,-.2,0,.1)):
        return None
    return 0 if abs(shift) <= .1 else shift


def read_page(page):
    layout = locate(page, 2)
    width, height = layout["width"], layout["height"]
    left, middle, right = layout["barlines"]
    unit = layout["space"]
    bottom = layout["lines"][-1]
    # Only the study's uniform four-beat engraving and initial clef gutter.
    if abs((middle-left)/unit - 32.8) > 1 or abs((right-middle)/unit - 26.4) > 1:
        raise ValueError("unsupported measure geometry")
    pixels = page.split(b"\n", 3)[3]
    cells = []
    layout["beatGrid"] = []
    layout["beatCenters"] = []
    for i in range(8):
        origin = middle + (i-3.5)*(right-middle)*64/264
        layout["beatGrid"].append(origin)

        def sample(dx, dy):
            col, row = int(origin+dx*unit), int(bottom-dy*unit)
            return 0 <= col < width and 0 <= row < height and pixels[row*width+col] < 155

        head = first_head(sample)
        rest = quarter_rest(sample) if head is None else None
        if head is not None:
            origin += head[0]*unit
        elif rest is not None:
            origin += rest*unit
        layout["beatCenters"].append(origin)
        box = [(origin-2.6*unit)/width, (bottom-5.6*unit)/height,
               (origin+1.2*unit)/width, (bottom+1.5*unit)/height]
        if min(box) < 0 or max(box) > 1:
            raise ValueError("clipped staff")

        def ink(dx, dy):
            x = int(origin + dx*unit)
            y = int(bottom - dy*unit)
            return pixels[y*width+x] < 155

        choices = []
        if head is not None and head[1] is not None:
            step = head[1]
            h = step/2
            # Probe the vertical strokes away from staff lines.
            def stroke(x, y):
                return any(ink(x+d, h+y) for d in (-.07, 0, .07))
            sign = "none"
            if stroke(-1.8, 1.23):
                sign = "flat"
            elif stroke(-1.4, .76):
                sign = "sharp"
            elif stroke(-1.4, -.76):
                sign = "natural"
            choices.append(dict(kind="note", step="EFGABCDEF"[step],
                                octave=4 + (step+2)//7, accidental=sign))
        # Competing heads must not fall through to the rest template.
        if rest is not None:
            choices.append(dict(kind="rest"))
        cells.append(dict(id=f"m{i//4+1}b{i%4+1}", page=1, box=box,
                          choices=choices, confidence=int(len(choices) == 1)))
    return cells, layout


if __name__ == "__main__":
    source = Path(sys.argv[1]).read_bytes()
    print(bridge.dump(recognize(source, bridge.request(source, 2))))
