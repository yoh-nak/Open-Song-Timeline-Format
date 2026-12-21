"""Original downward-stem variations. Coordinates use PDF points."""
from io import BytesIO

from check_rhythm import HERE, Canvas, PdfReader, PdfWriter, scan, run_case, capture, review, bridge


def downward(rise=0, mode="pair", second=90, spacing=32, extension=0):
    buf = BytesIO()
    c = Canvas(buf,pagesize=(640,160),invariant=1)
    c.setFillGray(1)
    c.rect(178,48,59,66,fill=1,stroke=0)
    c.setFillGray(0)
    c.setLineWidth(.7)
    for y in range(60,101,10):
        c.line(178,y,237,y)
    bottom = 64.5 - max(0,rise) - extension
    c.setLineWidth(1.5)
    for x,y,tip in [(192,95,bottom),(192+spacing,second,bottom+rise)]:
        c.ellipse(x-6,y-4,x+6,y+4,stroke=0,fill=1)
        if mode != "stem" or x == 192:
            c.line(x-5.5,y,x-5.5,tip)
    if mode == "signed":
        c.line(208,84,208,98)
    c.setLineWidth(4)
    length = .45 if mode == "broken" else 1
    c.line(186.5,bottom,186.5+spacing*length,bottom+rise*length)
    if mode == "double":
        c.line(186.5,bottom+9,186.5+spacing,bottom+9+rise)
    c.save()
    page = PdfReader(HERE/"study.pdf").pages[0]
    page.merge_page(PdfReader(buf).pages[0])
    writer = PdfWriter()
    writer.add_page(page)
    out = BytesIO()
    writer.write(out)
    return out.getvalue()


def check():
    outputs = set()
    for rise in (0,5,-5,7.5,-7.5):
        pdf = downward(rise)
        outputs.add(run_case(pdf,"electronic-pdf",(76,74))[0])
        outputs.add(run_case(scan(pdf),"scan-png",(76,74))[0])
        for mode in ("broken","double","stem","signed"):
            damaged = downward(rise,mode)
            for source,kind in [(damaged,"electronic-pdf"),(scan(damaged),"scan-png")]:
                result = capture(source,kind,pairs=True)
                assert not result["cells"][1]["choices"], (rise,mode,kind)
                report,data = review.review(result["request"],bridge.dump(result).encode())
                assert not data and any(d["id"] == "m1b2" for d in report["diagnostics"])
    assert len(outputs) == 1
    assert run_case(downward(second=85),"electronic-pdf",(76,72))[0] not in outputs
    print("Downward stems: 10 matching candidates, changed second pitch and 40 blocked readings")


if __name__ == "__main__":
    check()
