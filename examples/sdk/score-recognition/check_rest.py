"""Reposition the actual CC0 rest without changing its musical beat."""
from io import BytesIO
from PIL import Image
from pypdf import PdfReader, PdfWriter, Transformation
from reportlab.pdfgen.canvas import Canvas
from check_rhythm import HERE, scan, capture, bridge, review


def rest_page(dx=0, mode="rest"):
    source = HERE/"study.pdf"
    page = PdfReader(source).pages[0]
    buf = BytesIO()
    c = Canvas(buf,pagesize=(640,160),invariant=1)
    c.setFillGray(1)
    c.rect(232,46,48,68,stroke=0,fill=1)
    c.setLineWidth(.7)
    for y in range(60,101,10):
        c.line(232,y,280,y)
    if mode == "line":
        c.setLineWidth(3)
        c.line(256,64,256,96)
    c.save()
    page.merge_page(PdfReader(buf).pages[0])
    if mode not in ("blank","line"):
        for offset in ((-10,10) if mode=="two" else (dx,)):
            part = PdfReader(source).pages[0]
            part.cropbox.lower_left = (245,72 if mode=="no-hook" else 54)
            part.cropbox.upper_right = (267,86 if mode=="no-top" else 106)
            page.merge_transformed_page(part,Transformation().translate(offset,0))
    out = BytesIO()
    writer = PdfWriter()
    writer.add_page(page)
    writer.write(out)
    return out.getvalue()


def sources(pdf):
    yield pdf,"electronic-pdf"
    png = scan(pdf)
    yield png,"scan-png"
    buf = BytesIO()
    c = Canvas(buf,pagesize=(640,160),invariant=1)
    c.drawInlineImage(Image.open(BytesIO(png)),0,0,640,160)
    c.save()
    yield buf.getvalue(),"scan-pdf"


def check():
    from ostf_sdk.core import read_core_note_window
    decisions = {"key":"0","m1.measure":"complete","m2.measure":"complete",
                 "m1.voice":"single","m2.voice":"single","m1.beam":"none",
                 "m2.beam":"none","m1.repeat":"none","m2.repeat":"none"}
    for dx,mode in [(-10,"rest"),(8,"rest"),(16,"rest"),(0,"line"),(0,"blank"),
                    (0,"two"),(0,"no-hook"),(0,"no-top")]:
        for source,kind in sources(rest_page(dx,mode)):
            result = capture(source,kind,pairs=True)
            beat = result["cells"][2]
            raw = bridge.dump(result).encode()
            req = result["request"]
            initial,_ = review.review(req,raw)
            fixes = dict(resultSha256=initial["resultSha256"],edits=decisions)
            report,data = review.review(req,raw,fixes)
            if mode == "rest" and dx in (-10,8):
                assert beat["choices"] == [{"kind":"rest"}], (kind,dx,beat)
                assert abs(beat["box"][0]*640-(230+dx)) < 1
                assert report["canStage"] and data
            else:
                assert not beat["choices"] and not data, (kind,mode,beat)
                issue, = report["diagnostics"]
                assert issue["id"]=="m1b3" and issue["code"]=="event.unread"
                assert issue["box"] == beat["box"] and issue["page"] == 1
                assert not report["canStage"] and report["candidate"] is None
                # Reconstruct only from the known original study.
                fixed = dict(fixes,edits={**decisions,"m1b3":{"kind":"rest"}})
                report,data = review.review(req,raw,fixed)
            notes = read_core_note_window(data,0,3840,100000,10000)
            assert len(notes)==7 and notes[1].end_tick==960 and notes[2].start_tick==1440
            assert report["candidate"]["candidateSha256"] == "f7ffeb6a4071fdf4f0a18386170921bb8fa051d0840b0658aacefebb15e0cf8d"
        print(mode,dx,"passed",flush=True)


def preview():
    panel = Image.new("L",(640,320))
    for i,(dx,mode) in enumerate([(-10,"rest"),(8,"rest"),(0,"no-hook"),(0,"line")]):
        source = Image.open(BytesIO(scan(rest_page(dx,mode))))
        panel.paste(source.crop((352,80,672,240)),(320*(i%2),160*(i//2)))
    panel.save(HERE/"rest-preview.png")


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--preview"]:
        preview()
    else:
        check()
