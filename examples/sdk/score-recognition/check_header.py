"""In-memory CC0 header variations for registration and negative tests."""
from io import BytesIO
import json
import subprocess

from PIL import Image
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen.canvas import Canvas

from replay import HERE, capture, review, bridge
from header_marks import samples
from layout import locate


def variant(meter, key):
    buf = BytesIO()
    c = Canvas(buf,pagesize=(640,160),invariant=1)
    c.setFillGray(1)
    c.rect(61,46,34,70,stroke=0,fill=1)
    c.setFillGray(0)
    c.setLineWidth(.7)
    for y in range(60,101,10):
        c.line(61,y,95,y)
    c.setFont("Times-Bold",24)
    for ch,y in zip(meter,(81,61)):
        c.drawString(73,y,ch)
    c.setLineWidth(1.3)
    if key == "+1":
        for x in (64,68):
            c.line(x,91,x,109)
        for y in (96,102):
            c.rect(62,y,9,2,stroke=0,fill=1)
    elif key == "-1":
        c.line(64,75,64,94)
        c.bezier(64,81,72,89,72,80,64,75)
    elif key == "damaged":
        c.rect(64,83,4,3,stroke=0,fill=1)
    c.save()
    original = PdfReader(HERE/"study.pdf").pages[0]
    original.merge_page(PdfReader(buf).pages[0])
    writer = PdfWriter()
    writer.add_page(original)
    out = BytesIO()
    writer.write(out)
    return out.getvalue()


def render(pdf, size):
    return subprocess.check_output(["pdftoppm","-singlefile","-gray","-scale-to",str(size),"-"],
                                   input=pdf,timeout=30)


def patterns():
    refs = {"digits":{}, "keys":{}}
    for digit,key in [("3","+1"),("4","-1")]:
        page = render(variant(digit+"4",key),1920)
        ink = samples(page, locate(page,2))
        refs["digits"][digit] = hex(ink["upper"])
        refs["keys"][key] = hex(ink["key"])
    return refs


def check():
    assert patterns() == json.loads((HERE/"header-patterns.json").read_bytes())
    for name, kind in [("study.pdf","electronic-pdf"),("scan.pdf","scan-pdf"),
                       ("study-scan.png","scan-png")]:
        result = capture((HERE/name).read_bytes(),kind)
        raw = bridge.dump(result).encode()
        req = result["request"]
        report, data = review.review(req,raw)
        assert data is None and len(report["diagnostics"]) == 9
        assert report["diagnostics"][0]["code"] == "key.low-confidence"
        assert result["marks"]["meter"]["choices"] == ["4/4"]
        assert result["marks"]["key"]["choices"] == ["0"]
        # Human decisions for the original CC0 study only.
        fixes = dict(resultSha256=report["resultSha256"],edits={
            "key":"0", "m1.measure":"complete", "m2.measure":"complete",
            "m1.voice":"single", "m2.voice":"single", "m1.beam":"none",
            "m2.beam":"none", "m1.repeat":"none", "m2.repeat":"none"})
        corrected, data = review.review(req,raw,fixes)
        assert corrected["canStage"] and data
        assert corrected["candidate"]["candidateSha256"] == "f7ffeb6a4071fdf4f0a18386170921bb8fa051d0840b0658aacefebb15e0cf8d"
        print(name,result["marks"]["meter"]["confidence"],"9 -> 0")
    for digits,sign,meter,key in [("34","+1","3/4","+1"),("44","-1","4/4","-1"),
                                  ("24","damaged",None,None),("4","0",None,"0"),
                                  ("43","0",None,"0")]:
        pdf = variant(digits,sign)
        for size in (1280,1920):
            page = render(pdf,size)
            png = BytesIO()
            Image.open(BytesIO(page)).save(png,format="PNG")
            result = capture(png.getvalue(),"scan-png")
            report, data = review.review(result["request"],bridge.dump(result).encode())
            assert not data and not report["canStage"]
            for name, expected in [("meter",meter),("key",key)]:
                mark = result["marks"][name]
                assert mark["choices"] == ([expected] if expected else []), (digits,size,name,mark)
                if expected != "4/4":
                    issue = next(d for d in report["diagnostics"] if d["id"] == name)
                    reason = "unread" if not expected else "low-confidence" if expected=="0" else "unsupported"
                    assert issue["code"] == name+"."+reason and issue["box"] == mark["box"]
        print(digits,sign,"both scales passed")


if __name__ == "__main__":
    check()
