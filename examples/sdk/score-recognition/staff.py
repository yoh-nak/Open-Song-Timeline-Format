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
    for i in range(8):
        origin = middle + (i-3.5)*(right-middle)*64/264
        box = [(origin-2.6*unit)/width, (bottom-5.6*unit)/height,
               (origin+1.2*unit)/width, (bottom+1.5*unit)/height]
        if min(box) < 0 or max(box) > 1:
            raise ValueError("clipped staff")

        def ink(dx, dy):
            x = int(origin + dx*unit)
            y = int(bottom - dy*unit)
            return pixels[y*width+x] < 155

        choices = []
        for step in range(9):
            h = step/2
            if not all(ink(dx, h+dy) for dx in (-.27, 0, .27) for dy in (-.19, .19)):
                continue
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
        if not choices and all(any(ink(d/10, y) for d in range(-5, 6))
                               for y in (3.3, 2.6, 1.7, 1.3, .7)):
            choices.append(dict(kind="rest"))
        cells.append(dict(id=f"m{i//4+1}b{i%4+1}", page=1, box=box,
                          choices=choices, confidence=int(len(choices) == 1)))
    return cells, layout


if __name__ == "__main__":
    source = Path(sys.argv[1]).read_bytes()
    print(bridge.dump(recognize(source, bridge.request(source, 2))))
