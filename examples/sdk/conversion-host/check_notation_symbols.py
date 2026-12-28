"""Two chords and rehearsal labels across changing divisions and tempo."""
import json
from check_notation_tempos import fixture as tempo_fixture, worker


def fixture():
    def section(name):
        return f"<direction><direction-type><rehearsal>{name}</rehearsal></direction-type></direction>".encode()
    first = (b'<harmony><root><root-step>C</root-step></root><kind text="maj7">major-seventh</kind>'
             b'<bass><bass-step>E</bass-step></bass></harmony>')
    second = (b'<harmony><root><root-step>B</root-step><root-alter>-1</root-alter></root>'
              b'<kind text="m">minor</kind><offset>12</offset></harmony>')
    a, b = tempo_fixture().split(b'<measure number="2">')
    return (a.replace(b"<note>", first + section("Intro") + b"<note>", 1)
            + b'<measure number="2">' + b.replace(b"<note>", second + section("サビ &amp; A") + b"<note>", 1))


def check():
    route = dict(source="musicxml@4.0", target=worker.CORE)
    meta, raw = worker.prepare(route, fixture())
    score = json.loads(raw)
    assert meta["report"]["chordCount"] == meta["report"]["sectionCount"] == 2
    assert [(c["label"], c["start"], c["duration"]) for c in score["harmony"]["chords"]] == [
        ("Cmaj7/E", 0, 2400), ("Bbm", 2400, 1440)]
    assert [(s["name"], s["start"], s["duration"]) for s in score["timeline"]["sections"]] == [
        ("Intro", 0, 1920), ("サビ & A", 1920, 1920)]
    for fmt in ("musicxml@4.0", "mxl@4.0"):
        _, xml = worker.prepare(dict(source=worker.CORE, target=fmt), raw)
        assert worker.prepare(dict(route, source=fmt), xml)[1] == raw
    # Independent MusicXML kind names without the optional display text.
    for suffix, kind in (("", "major"), ("m", "minor"), ("7", "dominant"), ("maj7", "major-seventh"),
                         ("m7", "minor-seventh"), ("dim", "diminished"), ("dim7", "diminished-seventh"),
                         ("m7b5", "half-diminished"), ("aug", "augmented"), ("sus4", "suspended-fourth"),
                         ("sus2", "suspended-second"), ("6", "major-sixth"), ("m6", "minor-sixth"),
                         ("9", "dominant-ninth"), ("maj9", "major-ninth"), ("m9", "minor-ninth")):
        src = fixture().replace(b'<kind text="maj7">major-seventh</kind>', f"<kind>{kind}</kind>".encode())
        _, first = worker.prepare(route, src)
        assert json.loads(first)["harmony"]["chords"][0]["label"] == "C" + suffix + "/E"
        _, back = worker.prepare(dict(source=worker.CORE, target=route["source"]), first)
        assert worker.prepare(route, back)[1] == first
    print("Harmony, section names, offsets and durations matched")


if __name__ == "__main__":
    check()
