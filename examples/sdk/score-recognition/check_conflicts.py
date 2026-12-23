"""CC0 mixed eighth conflicts. Recheck the voice and beat independently."""
from check_mixed import page, sources, capture, bridge, review, read_core_note_window


def check():
    count = 0
    for down in (False, True):
        for rest_first in (False, True):
            note = dict(kind="note", step="E" if down else "F",
                        octave=5 if down else 4, accidental="none")
            events = [note, dict(kind="rest")]
            correction = dict(kind="mixedEighths", notes=events[::-1] if rest_first else events)
            for fault in ("stacked", "below", "opposed"):
                for source, kind in sources(page(rest_first, fault, down=down)):
                    result = capture(source, kind, mixed=True)
                    raw = bridge.dump(result).encode()
                    assert bridge.dump(capture(source, kind, mixed=True)).encode() == raw
                    req = result["request"]
                    beat = result["cells"][1]
                    assert beat["choices"] == [] and beat["confidence"] == 0, (fault, kind, beat)
                    initial, data = review.review(req, raw)
                    assert data is None and not initial["canStage"]
                    edits = {**dict(review.structure(2)), "m1b2": correction}
                    for missing, code in (("m1b2","event.unread"), ("m1.voice","voice.unread"),
                                          ("m1.measure","measure.unread")):
                        partial = {k:v for k,v in edits.items() if k != missing}
                        report, data = review.review(req, raw, dict(
                            resultSha256=initial["resultSha256"], edits=partial))
                        diag, = report["diagnostics"]
                        assert data is None and not report["canStage"]
                        assert (diag["id"], diag["code"], diag["page"]) == (missing, code, 1)
                        box = result["marks"][missing]["box"] if missing == "m1.measure" else beat["box"]
                        assert diag["box"] == box and diag["blocking"], (fault, kind, diag, box)
                    fixed, data = review.review(req, raw, dict(
                        resultSha256=initial["resultSha256"], edits=edits))
                    assert fixed["canStage"] and not fixed["diagnostics"]
                    event = next(i for i in fixed["items"] if i["id"] == "m1b2")
                    assert event["corrected"] and event["effective"] == correction
                    notes = read_core_note_window(data, 0, 3840, 100000, 10000)
                    start = 720 if rest_first else 480
                    assert len(notes) == 7 and notes[1].pitch == (76 if down else 66)
                    assert (notes[1].start_tick, notes[1].end_tick) == (start, start+240)
                    count += 1
    assert count == 36
    print(count, "repeatable conflicts, 108 partial reviews blocked, 36 corrected candidates")


def figure(boundary=False):
    """Overlay measured normalized boxes on the original vector study."""
    from io import BytesIO
    import subprocess
    from check_mixed import Canvas, PdfReader, PdfWriter, HERE

    source = page(not boundary, "stacked", down=not boundary, boundary=boundary)
    result = capture(source, "electronic-pdf", mixed=True)
    layer = BytesIO()
    canvas = Canvas(layer, pagesize=(640, 160), invariant=1)
    labels = [("m1.measure", "#24618E", 127), ("m1.voice", "#B43B15", 27)]
    if boundary:
        labels.extend([("m2.measure", "#24618E", 127), ("m2.voice", "#B43B15", 27)])
    for key, color, y in labels:
        left, top, right, bottom = result["marks"][key]["box"]
        canvas.setStrokeColor(color)
        canvas.setFillColor(color)
        canvas.setLineWidth(1.4)
        canvas.rect(640*left, 160*(1-bottom), 640*(right-left), 160*(bottom-top))
        canvas.setFont("Helvetica-Bold", 10)
        label = key if boundary or key == "m1.measure" else "m1b2 / m1.voice"
        canvas.drawCentredString(320*(left+right), y, label)
    canvas.save()
    study = PdfReader(BytesIO(source)).pages[0]
    study.merge_page(PdfReader(layer).pages[0])
    writer = PdfWriter()
    writer.add_page(study)
    output = BytesIO()
    writer.write(output)
    subprocess.run(["pdftoppm", "-singlefile", "-scale-to", "1280", "-png",
                    "-", str(HERE/("barline" if boundary else "mixed-conflict"))], input=output.getvalue(), check=True)


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--barline"]:
        figure(boundary=True)
    elif sys.argv[1:] == ["--figure"]:
        figure()
    else:
        check()
