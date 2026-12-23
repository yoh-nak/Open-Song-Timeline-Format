"""CC0 last beat: shifted leading symbol, changed pitch, unchanged following bar."""
from check_mixed import page, sources, capture, bridge, review, read_core_note_window


def check():
    clean = corrected = 0
    for rest_first, steps, name, pitch in (
            (False, 2, "G", 67), (False, 3, "A", 69),
            (True, 2, "D", 74), (True, 3, "C", 72)):
        note = dict(kind="note", step=name, octave=5 if rest_first else 4, accidental="none")
        rest = dict(kind="rest")
        pair = dict(kind="mixedEighths", notes=[rest,note] if rest_first else [note,rest])
        baseline = None
        for dx in (-4, 4):
            for damage in (None, "stem", "flag", "stacked"):
                pdf = page(rest_first, damage, down=rest_first, boundary=True,
                           head_steps=steps, first_dx=dx)
                for source, kind in sources(pdf):
                    result = capture(source, kind, mixed=True)
                    raw = bridge.dump(result).encode()
                    req = result["request"]
                    last, following = result["cells"][3:5]
                    context = (name, dx, damage, kind, last)
                    line = result["marks"]["m1.measure"]["box"][2]
                    assert last["box"][2] <= line <= following["box"][0], context
                    initial, _ = review.review(req, raw)
                    edits = dict(review.structure(2))

                    def apply():
                        return review.review(req, raw, dict(
                            resultSha256=initial["resultSha256"], edits=edits))

                    if damage:
                        report, data = apply()
                        assert not data and not report["canStage"], context
                        assert not last["choices"] and last["confidence"] == 0, context
                        pending = {d["id"]: d for d in report["diagnostics"]}
                        assert pending["m1b4"]["box"] == last["box"], context
                        assert pending["m1b4"]["code"] == "event.unread"
                        edits["m1b4"] = pair
                        if damage == "stacked":
                            assert result["marks"]["m1.voice"]["box"] == last["box"], context
                            edits["m2b1"] = dict(kind="mixedEighths", notes=[
                                rest, dict(note, step="E")] if rest_first else [dict(note, step="F"), rest])
                        else:
                            assert list(pending) == ["m1b4"], context
                        corrected += 1
                    else:
                        assert last["choices"] == [pair] and last["confidence"] == 1, context
                        clean += 1
                    final, data = apply()
                    assert final["canStage"] and data, (context, final["diagnostics"])
                    notes = read_core_note_window(data, 0, 3840, 100000, 10000)
                    for key, tick, midi in (("m1b4", 1440, pitch), ("m2b1", 1920, 76 if rest_first else 65)):
                        event, = [n for n in notes if n.id == key + (".2" if rest_first else ".1")]
                        start = tick + 240*rest_first
                        assert (event.pitch,event.start_tick,event.end_tick) == (midi,start,start+240)
                    if baseline is None:
                        baseline = data
                    assert data == baseline, context
    assert (clean, corrected) == (24, 72)
    print(clean, "matched,", corrected, "blocked then corrected across four pitches")


if __name__ == "__main__":
    check()
