"""Original CC0 study. Regeneration only, no external notation fonts or songs."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from PIL import Image
from reportlab.pdfgen.canvas import Canvas

HERE = Path(__file__).resolve().parent
c = Canvas(str(HERE / "study.pdf"), pagesize=(640, 160), invariant=1)
c.setTitle("Eight beats / original CC0 study")
c.setLineWidth(.7)
for y in range(60, 101, 10):
    c.line(24, y, 616, y)
for x in (24, 352, 612, 616):
    c.line(x, 60, x, 100)
c.setLineWidth(2.2)
p = c.beginPath()
p.moveTo(51, 64)
for curve in [(37, 62, 39, 81, 51, 80), (67, 80, 64, 56, 45, 60),
              (25, 65, 38, 85, 48, 95), (58, 106, 47, 126, 44, 107),
              (42, 93, 58, 43, 48, 43), (40, 41, 40, 49, 43, 49)]:
    p.curveTo(*curve)
c.drawPath(p)
c.setFont("Times-Bold", 24)
for y in (61, 81):
    c.drawString(73, y, "4")
for i, (y, sign) in enumerate([(65,"#"), (65,""), (0,""), (65,""),
                               (65,""), (80,"b"), (80,"n"), (70,"")]):
    x = 128 + 64*i
    c.setLineWidth(1.5)
    if not y:
        p = c.beginPath()
        p.moveTo(x-4, 96)
        for dx, dy in [(4, 86), (-2, 79), (4, 72), (-3, 75)]:
            p.lineTo(x+dx, dy)
        p.curveTo(x-10, 74, x-6, 67, x, 64)
        c.setLineWidth(3)
        c.drawPath(p)
        continue
    c.ellipse(x-6, y-4, x+6, y+4, fill=1, stroke=0)
    c.line(x+5.5, y, x+5.5, y+29)
    if sign == "#":
        for dx in (-19, -14):
            c.line(x+dx, y-10, x+dx, y+10)
        for dy in (-4, 3):
            c.rect(x-22, y+dy, 11, 2, stroke=0, fill=1)
    if sign == "b":
        c.line(x-18, y-5, x-18, y+14)
        c.bezier(x-18, y+1, x-9, y+9, x-9, y, x-18, y-5)
    if sign == "n":
        c.line(x-19, y-5, x-19, y+11)
        c.line(x-14, y-11, x-14, y+5)
        for dy in (-5, 3):
            c.line(x-19, y+dy, x-14, y+dy+2)
c.save()
with TemporaryDirectory() as temp:
    base = str(Path(temp) / "scan")
    run(["pdftoppm", "-gray", "-singlefile", "-r", "144", str(HERE / "study.pdf"), base], check=True)
    image = Image.open(base + ".pgm").convert("1", dither=Image.Dither.NONE)
    c = Canvas(str(HERE / "scan.pdf"), pagesize=(640, 160), invariant=1)
    c.setTitle("Eight beats / synthetic scan")
    c.drawInlineImage(image, 0, 0, 640, 160)
    c.save()
