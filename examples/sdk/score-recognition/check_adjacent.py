"""CC0 study: distinguish shifted rests from two adjacent conflicted beats."""
from check_mixed import page, sources, capture, bridge, review, read_core_note_window


def check():
    clean = blocked = 0
    for down in (False, True):
        for rest_first in (False, True):
            events = [dict(kind="note", step="E" if down else "F",
                           octave=5 if down else 4, accidental="none"), dict(kind="rest")]
            pair = dict(kind="mixedEighths", notes=events[::-1] if rest_first else events)
            expected = None
            for fault, offset in ((None, -2), (None, 2), ("stacked", 7), ("below", 8)):
                params = {"gap": offset} if fault else {"dy": offset}
                pdf = page(rest_first, fault, down=down, repeat=True, **params)
                for source, kind in sources(pdf):
                    result = capture(source, kind, mixed=True)
                    raw = bridge.dump(result).encode()
                    req = result["request"]
                    initial, data = review.review(req, raw)
                    assert data is None
                    edits = dict(review.structure(2))

                    def apply():
                        return review.review(req, raw, dict(
                            resultSha256=initial["resultSha256"], edits=edits))

                    a, b = result["cells"][1:3]
                    context = (kind, down, rest_first, fault, offset)
                    if fault:
                        assert all(not c["choices"] and c["confidence"] == 0 for c in (a,b)), context
                        voice = next(d for d in initial["diagnostics"] if d["id"] == "m1.voice")
                        assert voice["box"] == a["box"][:2] + b["box"][2:], context
                        assert voice["page"] == 1 and voice["code"] == "voice.unread"
                        assert capture(source, kind, mixed=True) == result
                        for pending in ([a,b], [b]):
                            report, data = apply()
                            assert not report["canStage"] and data is None
                            assert [(d["id"],d["box"]) for d in report["diagnostics"]] == [
                                (c["id"],c["box"]) for c in pending]
                            edits[pending[0]["id"]] = pair
                        blocked += 1
                    else:
                        assert all(c["choices"] == [pair] and c["confidence"] == 1
                                   for c in (a,b)), context
                        clean += 1
                    report, data = apply()
                    assert report["canStage"] and data, (context,report["diagnostics"])
                    notes = read_core_note_window(data, 0, 3840, 100000, 10000)
                    start = 720 if rest_first else 480
                    assert len(notes) == 8
                    for note, tick in zip(notes[1:3], (start, start+480)):
                        assert (note.pitch,note.start_tick,note.end_tick) == (
                            76 if down else 66, tick, tick+240)
                    if expected is None:
                        expected = data
                    assert data == expected, context
    assert (clean, blocked) == (24,24)
    print("24 shifted inputs matched, 24 double conflicts localized and corrected")


if __name__ == "__main__":
    check()
