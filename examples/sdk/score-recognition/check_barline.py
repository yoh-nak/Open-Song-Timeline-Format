"""CC0 barline study with independent decisions on either side of the line."""
from check_mixed import page, sources, capture, bridge, review, read_core_note_window


def check():
    count = 0
    ids = ("m1b4", "m2b1")
    for rest_first in (False, True):
        events = [dict(kind="note", step="E" if rest_first else "F",
                       octave=5 if rest_first else 4, accidental="none"), dict(kind="rest")]
        pair = dict(kind="mixedEighths", notes=events[::-1] if rest_first else events)
        baseline = None
        for fault in (None, "stacked", "below"):
            pdf = page(rest_first, fault, down=rest_first, boundary=True)
            for source, kind in sources(pdf):
                result = capture(source, kind, mixed=True)
                raw = bridge.dump(result).encode()
                initial, data = review.review(result["request"], raw)
                assert data is None
                cells = result["cells"][3:5]
                context = (rest_first, fault, kind, cells)
                assert tuple(c["id"] for c in cells) == ids
                marks = result["marks"]
                line = marks["m1.measure"]["box"][2]
                assert cells[0]["box"][2] <= line <= cells[1]["box"][0], context
                decisions = dict(review.structure(2))

                def apply(edits):
                    return review.review(result["request"], raw, dict(
                        resultSha256=initial["resultSha256"], edits=edits))

                if fault:
                    assert capture(source, kind, mixed=True) == result
                    assert all(not c["choices"] and c["confidence"] == 0 for c in cells), context
                    decisions.update(dict.fromkeys(ids, pair))
                    for i, cell in enumerate(cells):
                        prefix = f"m{i+1}."
                        pending = {cell["id"], prefix+"voice", prefix+"measure"}
                        partial = {k:v for k,v in decisions.items() if k not in pending}
                        report, data = apply(partial)
                        assert not report["canStage"] and data is None
                        diagnostics = {item["id"]:item for item in report["diagnostics"]}
                        assert diagnostics.keys() == pending, (context, diagnostics)
                        for key, diagnostic in diagnostics.items():
                            assert diagnostic["page"] == 1 and diagnostic["blocking"]
                            expected = marks[key] if key.endswith(".measure") else cell
                            assert diagnostic["box"] == expected["box"], (context, key)
                else:
                    assert all(c["choices"] == [pair] for c in cells), context
                final, data = apply(decisions)
                assert data and final["canStage"], (context, final["diagnostics"])
                notes = read_core_note_window(data, 0, 3840, 100000, 10000)
                for i, key in enumerate(ids):
                    note, = [n for n in notes if n.id == key + (".2" if rest_first else ".1")]
                    tick = 1440 + 480*i + 240*rest_first
                    assert (note.start_tick, note.end_tick) == (tick, tick+240)
                    assert note.pitch == (76 if rest_first else (66,65)[i]), (context, note)
                if baseline is None:
                    baseline = data
                assert data == baseline, context
                count += 1
    assert count == 18
    print("6 clean, 12 corrected, 24 partial reviews blocked across the barline")


if __name__ == "__main__":
    check()
