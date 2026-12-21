"""Overlay an original CC0 eighth-note study and exercise the review contract."""
from io import BytesIO
from pathlib import Path
from PIL import Image
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen.canvas import Canvas

from replay import HERE, capture, review, bridge
from check_header import render


def variant(mode="pair", pitch=70, rise=0, spacing=32, extension=0):
    buf = BytesIO()
    c = Canvas(buf, pagesize=(640,160), invariant=1)
    c.setLineWidth(1.5)
    c.ellipse(186+spacing,pitch-4,198+spacing,pitch+4,stroke=0,fill=1)
    start = 95.5 + max(0,-rise) + extension
    finish = start + rise
    c.line(197.5,94,197.5,start)
    if mode != "stem":
        c.line(197.5+spacing,pitch,197.5+spacing,finish)
    def draw_beam(offset):
        c.setLineWidth(4)
        length = .45 if mode == "broken" else 1
        c.line(197.5,start-offset,197.5+spacing*length,start-offset+rise*length)
    draw_beam(0)
    if mode == "double":
        draw_beam(9)
    c.setLineWidth(1.5)
    if mode == "signed":
        c.line(208,64,208,77)
    c.save()
    page = PdfReader(HERE/"study.pdf").pages[0]
    page.merge_page(PdfReader(buf).pages[0])
    writer = PdfWriter()
    writer.add_page(page)
    out = BytesIO()
    writer.write(out)
    return out.getvalue()


def scan(pdf):
    out = BytesIO()
    Image.open(BytesIO(render(pdf,1280))).save(out,format="PNG")
    return out.getvalue()


def run_case(source,kind,expected=(66,67)):
    result = capture(source,kind,pairs=True)
    raw = bridge.dump(result).encode()
    req = result["request"]
    first, data = review.review(req,raw)
    assert not data and first["request"]["profile"] == review.PAIR_PROFILE
    assert len(first["diagnostics"]) == 8
    assert result["marks"]["m1.beam"]["choices"] == ["pair-b2"]
    assert result["marks"]["m1.beam"]["box"] == result["cells"][1]["box"]
    fixes = dict(resultSha256=first["resultSha256"],edits={
        "key":"0","m1.measure":"complete","m2.measure":"complete",
        "m1.voice":"single","m2.voice":"single","m2.beam":"none",
        "m1.repeat":"none","m2.repeat":"none"})
    report,data = review.review(req,raw,fixes)
    assert data and report["canStage"]
    from ostf_sdk.core import read_core_note_window
    notes = read_core_note_window(data,0,3840,100000,10000)
    assert [(n.start_tick,n.end_tick,n.pitch) for n in notes] == [
        (0,480,66),(480,720,expected[0]),(720,960,expected[1]),(1440,1920,66),
        (1920,2400,65),(2400,2880,70),(2880,3360,71),(3360,3840,67)]
    assert [n.id for n in notes[1:3]] == ["m1b2.1","m1b2.2"]
    for bad in ("none","pair-b3"):
        edits = {**fixes["edits"],"m1.beam":bad}
        blocked, empty = review.review(req,raw,dict(fixes,edits=edits))
        assert not empty and blocked["diagnostics"][0]["code"] == "beam.rhythm-conflict"
    pair = result["cells"][1]["choices"][0]
    for wrong in ([],pair["notes"][:1],[pair["notes"][0],{"kind":"rest"}]):
        try:
            review.review(req,raw,dict(fixes,edits={"m1b2":dict(kind="eighthPair",notes=wrong)}))
        except ValueError:
            continue
        raise AssertionError("invalid group accepted")
    legacy = capture(source,kind)
    assert not legacy["cells"][1]["choices"]
    report02, empty = review.review(legacy["request"],bridge.dump(legacy).encode())
    assert not empty and "beam.unsupported" in [d["code"] for d in report02["diagnostics"]]
    print(kind,report["candidate"]["candidateSha256"])
    return data,raw,fixes,report


def check_slopes(reference):
    for rise in (-7.5,-5,5,7.5):
        pdf = variant(rise=rise)
        assert run_case(pdf,"electronic-pdf")[0] == reference
        assert run_case(scan(pdf),"scan-png")[0] == reference
        for mode in ("broken","double","stem","signed"):
            damaged = variant(mode,rise=rise)
            for source,kind in [(damaged,"electronic-pdf"),(scan(damaged),"scan-png")]:
                result = capture(source,kind,pairs=True)
                assert not result["cells"][1]["choices"], (rise,mode,kind)
                report,data = review.review(result["request"],bridge.dump(result).encode())
                assert not data and any(d["id"] == "m1b2" for d in report["diagnostics"])
    print("4 slopes, 8 matching candidates and 32 blocked readings")


if __name__ == "__main__":
    import subprocess
    import sys
    from tempfile import TemporaryDirectory
    pdf = (HERE/"eighths.pdf").read_bytes()
    data,raw,fixes,report = run_case(pdf,"electronic-pdf")
    assert run_case(scan(pdf),"scan-png")[0] == data
    assert run_case(variant(),"electronic-pdf")[0] == data
    changed = capture(variant(pitch=75),"electronic-pdf",pairs=True)
    assert changed["cells"][1]["choices"][0]["notes"][1]["step"] == "A"
    check_slopes(data)
    for mode in ("broken","double","stem","signed"):
        result = capture(variant(mode),"electronic-pdf",pairs=True)
        assert result["cells"][1]["choices"] == [], mode
        blocked,empty = review.review(result["request"],bridge.dump(result).encode())
        assert not empty and any(d["id"]=="m1b2" for d in blocked["diagnostics"])
    with TemporaryDirectory() as folder:
        result,changes,approval = [Path(folder)/s for s in ("raw","changes","approval")]
        result.write_bytes(raw)
        changes.write_bytes(bridge.dump(fixes).encode())
        cmd = [sys.executable,"-B",review.__file__,"--eighth-pairs"]
        args = [HERE/"eighths.pdf","electronic-pdf","2",result,changes]
        approval.write_bytes(subprocess.check_output([*cmd,"correct",*args]))
        assert bridge.parse(approval.read_bytes()) == report
        assert subprocess.check_output([*cmd,"stage",*args,approval]) == data
        assert subprocess.run([*cmd[:3],"stage",*args,approval],capture_output=True).returncode
    print("Core gates, four damaged/unsupported groups and CLI approval passed")
