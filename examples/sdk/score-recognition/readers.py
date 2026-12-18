"""Two fixture-only readers for the fixed 640 x 160 study layout."""
from io import BytesIO
from pypdf import PdfReader
import bridge


def vector(page):
    moves = {tuple(args) for args, op in page.get_contents().operations if op == b"m"}

    def read(x):
        if (x-4, 96) in moves:
            return "rest", None
        for y in range(60, 101, 5):
            if (x+6, y) in moves:
                if (x-19, y-10) in moves:
                    return y, "sharp"
                if (x-18, y-5) in moves:
                    return y, "flat"
                if (x-14, y-11) in moves:
                    return y, "natural"
                return y, "none"
        return None, None
    return read


def raster(page):
    image = page.images[0].image.convert("L")

    def ink(x, y):
        return image.getpixel((2*x, 319-2*y)) < 128

    def read(x):
        for y in range(60, 101, 5):
            if all(ink(x+d, y+h) for d in (-3, 0, 3) for h in (-2, 2)):
                if ink(x-18, y+12):
                    return y, "flat"
                if ink(x-14, y+8):
                    return y, "sharp"
                if ink(x-14, y-8):
                    return y, "natural"
                return y, "none"
        if all(any(ink(x+d, h) for d in range(-4, 5)) for h in (93, 86, 77, 73, 67)):
            return "rest", None
        return None, None
    return read


def recognize(pdf, request, reader):
    if request != bridge.request(pdf, 2):
        raise ValueError("unsupported request")
    read = reader(PdfReader(BytesIO(pdf)).pages[0])
    cells = []
    for i in range(8):
        x = 128 + 64*i
        y, accidental = read(x)
        choices = []
        if y == "rest":
            choices.append(dict(kind="rest"))
        elif y is not None:
            pos = (y-60)//5 + 2
            choices.append(dict(kind="note", step="CDEFGAB"[pos % 7],
                                octave=4 + pos//7, accidental=accidental))
        cells.append(dict(id=f"m{i//4+1}b{i%4+1}", page=1,
                          box=[(x-26)/640, .15, (x+12)/640, .75],
                          confidence=1 if choices else 0, choices=choices))
    return dict(request=request, engine=reader.__name__, version="1", cells=cells)
