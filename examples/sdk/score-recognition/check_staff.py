"""Re-render real PDF inputs, including a deletion in the source pixels."""
from io import BytesIO
from pathlib import Path
from pypdf import PdfReader
from reportlab.pdfgen.canvas import Canvas
from staff import recognize, bridge

HERE = Path(__file__).resolve().parent


def shifted(miss=False, broken=False):
    image = PdfReader(HERE / "scan.pdf").pages[0].images[0].image.copy()
    if miss:
        # Copy an empty piece of staff over beat 4 before PDF encoding.
        image.paste(image.crop((580, 0, 616, 320)), (622, 0))
    if broken:
        image.paste(image.crop((580, 0, 592, 320)), (698, 0))
    buf = BytesIO()
    c = Canvas(buf, pagesize=(820, 330), invariant=1)
    c.drawInlineImage(image, 164, 56, 560, 140)
    c.save()
    return buf.getvalue()


def read(data):
    return recognize(data, bridge.request(data, 2))


def reject(message, fn, *args):
    try:
        fn(*args)
    except ValueError as exc:
        assert message in str(exc), exc
        return
    raise AssertionError(message)


outputs = []
for pdf in ((HERE/"study.pdf").read_bytes(), (HERE/"scan.pdf").read_bytes(), shifted()):
    result = read(pdf)
    raw = bridge.dump(result).encode()
    report = bridge.preview(pdf, 2, raw, {})
    assert [r.get("pitch") for r in report["rows"]] == [66,66,None,66,65,70,71,67]
    assert [r["event"].get("accidental") for r in report["rows"]] == [
        "sharp","none",None,"none","none","flat","natural","none"]
    outputs.append(bridge.stage(pdf, 2, raw, {}, report))
    print(result["cells"][0]["box"], report["candidateSha256"])
assert len(set(outputs)) == 1
pdf = shifted(miss=True)
result = read(pdf)
assert bridge.validate(pdf, 2, result) == ["m1b4"]
assert result["cells"][2]["choices"] == [{"kind":"rest"}]
raw = bridge.dump(result).encode()
reject("unresolved m1b4", bridge.preview, pdf, 2, raw, {})
fix = {"m1b4":dict(kind="note", step="F", octave=4, accidental="none")}
review = bridge.preview(pdf, 2, raw, fix)
assert bridge.stage(pdf, 2, raw, fix, review) == outputs[0]
reject("boundary mismatch", read, shifted(broken=True))
print("Missing beat blocked, reviewed repair identical, missing barline rejected")
