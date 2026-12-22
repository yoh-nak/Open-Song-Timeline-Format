"""Replay a CC0 study with authored structural uncertainties and real beat reads."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import subprocess
import sys

from PIL import Image
from staff import bridge, read_page
import review
from header_marks import detect
from rhythm import read_pairs
from mixed import read_mixed
from long_rests import read_long_rests

HERE = Path(__file__).resolve().parent
SOURCES = {"electronic-pdf": "study.pdf", "scan-png": "study-scan.png", "scan-pdf": "scan.pdf"}


def capture(source, kind, *, pairs=False, long_rests=False, mixed=False):
    req = review.request(source, kind, 2, pairs=pairs, long_rests=long_rests, mixed=mixed)
    if kind == "scan-png":
        image = Image.open(BytesIO(source))
        if image.width*image.height > 16_000_000 or image.format != "PNG" or image.n_frames != 1:
            raise ValueError("expected a bounded single PNG")
        image = image.convert("L")
        page = f"P5\n{image.width} {image.height}\n255\n".encode() + image.tobytes()
    else:
        page = subprocess.check_output(["pdftoppm", "-f", "1", "-singlefile", "-gray",
                                        "-scale-to", "1920", "-"], input=source, timeout=15)
    try:
        cells, layout = read_page(page)
    except ValueError:
        # No reliable boundary. The whole page is the honest search area.
        def missing():
            return dict(page=1, box=[0,0,1,1], confidence=0, choices=[])
        cells = [dict(id=f"m{i//4+1}b{i%4+1}", **missing()) for i in range(8)]
        marks = {key:missing() for key,_ in review.structure(2)}
        return dict(request=req, engine="staff-grid", version="0.14", cells=cells, marks=marks)
    width, height = layout["width"], layout["height"]
    left, mid, end = layout["barlines"]
    space = layout["space"]
    y = layout["lines"][0]

    def mark(a, b, options, confidence, top=-1.5, bottom=5.5):
        return dict(page=1, box=[a/width, (y+top*space)/height, min(1,b/width),
                                 (y+bottom*space)/height], choices=options, confidence=confidence)

    meter, key = detect(page, layout)
    marks = {
        "layout": mark(left,end,["single-system"],1),
        "meter": mark(left+4.7*space,left+6.8*space,*meter),
        "key": mark(left+3.6*space,left+4.8*space,*key)
    }
    for bar,a,b in [(1,left,mid),(2,mid,end)]:
        marks[f"m{bar}.measure"] = mark(a,b,[],0)
        marks[f"m{bar}.voice"] = mark(a,b,[],0)
        marks[f"m{bar}.beam"] = mark(a,b,[],0,-1.5,1.5)
        marks[f"m{bar}.repeat"] = mark(b-space,b+space,[],0)
    handled = read_mixed(page, layout, cells, mixed, marks)
    read_pairs(page, layout, cells, marks, pairs or long_rests or mixed, handled)
    if long_rests or mixed:
        read_long_rests(page, layout, cells)
    return dict(request=req, engine="staff-grid", version="0.14", cells=cells, marks=marks)


def example(kind):
    result = capture((HERE / SOURCES[kind]).read_bytes(),kind)
    marks, cells = result["marks"], result["cells"]
    # Deliberate engine hypotheses for exercising review, not classifier output.
    for key, options, confidence in [
        ("layout",["single-system","two-systems"],.52), ("meter",["3/4","4/4"],.61),
        ("key",["0"],.55), ("m1.measure",["complete"],1), ("m1.voice",["single"],1),
        ("m2.voice",["single","split"],.5), ("m1.beam",["joined","none"],.49),
        ("m2.beam",["none"],1), ("m1.repeat",["none"],1), ("m2.repeat",["end"],.67)
    ]:
        marks[key].update(choices=options, confidence=confidence)
    cells[0]["choices"].append(dict(cells[0]["choices"][0], accidental="natural"))
    cells[0]["confidence"] = .59
    result = dict(request=result["request"], engine="study-replay", version="1",
                  cells=cells, marks=marks)
    raw = bridge.dump(result).encode()
    fixes = dict(resultSha256=sha256(raw).hexdigest(),
                 edits={"layout":"single-system","meter":"4/4","key":"0","m1.beam":"none",
                        "m2.repeat":"none","m2.measure":"complete","m2.voice":"single",
                        "m1b1":{"kind":"note","step":"F","octave":4,"accidental":"sharp"}})
    return raw, fixes


if __name__ == "__main__":
    pairs = sys.argv[1:2] == ["--eighth-pairs"]
    long_rests = sys.argv[1:2] == ["--long-rests"]
    mixed = sys.argv[1:2] == ["--mixed-eighths"]
    if pairs or long_rests or mixed:
        del sys.argv[1]
    if len(sys.argv) == 3:
        result = capture(bridge.read(sys.argv[2],16 << 20),sys.argv[1],pairs=pairs,long_rests=long_rests,mixed=mixed)
        print(bridge.dump(result))
        sys.exit(0)
    directory = Path(sys.argv[1])
    directory.mkdir(parents=True, exist_ok=False)
    for kind in SOURCES:
        raw, fixes = example(kind)
        (directory / (kind+".json")).write_bytes(raw)
        (directory / (kind+".fixes.json")).write_bytes(bridge.dump(fixes).encode())
