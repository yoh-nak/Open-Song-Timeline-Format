"""CC0 study variations with independently displaced onsets."""
from io import BytesIO
from pypdf import PdfReader, PdfWriter, Transformation
from reportlab.pdfgen.canvas import Canvas
from check_rhythm import HERE, variant, scan, run_case, capture, bridge, review
from check_downward import downward


def move(source, delta, duplicate=False):
    # Redraw the staff beneath the moved group without moving the barlines.
    page = PdfReader(BytesIO(source)).pages[0]
    overlay = BytesIO()
    c = Canvas(overlay,pagesize=(640,160),invariant=1)
    c.setFillGray(1)
    c.rect(167,44,77,73,stroke=0,fill=1)
    c.setLineWidth(.7)
    for y in range(60,101,10):
        c.line(167,y,244,y)
    c.save()
    page.merge_page(PdfReader(overlay).pages[0])
    for offset in ([delta,-delta] if duplicate else [delta]):
        group = PdfReader(BytesIO(source)).pages[0]
        group.cropbox.lower_left = (183,45)
        group.cropbox.upper_right = (233,116)
        page.merge_transformed_page(group,Transformation().translate(offset,0))
    out = BytesIO()
    writer = PdfWriter()
    writer.add_page(page)
    writer.write(out)
    return out.getvalue()


def check():
    for make,pitches in [(variant,(66,67)),(downward,(76,74))]:
        original = make(rise=5)
        baseline = run_case(original,"electronic-pdf",pitches)[0]
        for shift in (-10,8):
            pdf = move(original,shift)
            for source,kind in [(pdf,"electronic-pdf"),(scan(pdf),"scan-png")]:
                data, raw, _, _ = run_case(source,kind,pitches)
                assert data == baseline
                box = bridge.parse(raw)["cells"][1]["box"]
                assert abs(box[0]*640-(166+shift)) <= 1
                assert abs(box[2]*640-(232+shift)) <= 1
    original = (HERE/"study.pdf").read_bytes()
    for shift,duplicate in [(-10,False),(8,False),(9,True),(16,False)]:
        pdf = move(original,shift,duplicate)
        for source,kind in [(pdf,"electronic-pdf"),(scan(pdf),"scan-png")]:
            result = capture(source,kind,pairs=True)
            beat = result["cells"][1]
            if duplicate or shift == 16:
                assert beat["choices"] == []
                report,data = review.review(result["request"],bridge.dump(result).encode())
                assert not data and any(d["id"]=="m1b2" for d in report["diagnostics"])
            else:
                assert beat["choices"] == [dict(kind="note",step="F",octave=4,accidental="none")]
                assert abs(beat["box"][0]*640-(166+shift)) <= 1
    print("8 pair matches, 4 shifted quarters, 4 ambiguous or out-of-range beats blocked")


if __name__ == "__main__":
    check()
