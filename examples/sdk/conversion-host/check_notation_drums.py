"""A single written percussion staff with two explicit MIDI assignments."""
import json
from ostf_sdk import conversion_worker as worker


XML = "musicxml@4.0"


def fixture():
    return b"""<score-partwise version="4.0">
<part-list><score-part id="P1"><part-name>Kit</part-name>
<score-instrument id="P1-I36"><instrument-name>Kick</instrument-name></score-instrument>
<score-instrument id="P1-I42"><instrument-name>Hat</instrument-name></score-instrument>
<midi-instrument id="P1-I36"><midi-channel>10</midi-channel><midi-unpitched>37</midi-unpitched></midi-instrument>
<midi-instrument id="P1-I42"><midi-channel>10</midi-channel><midi-unpitched>43</midi-unpitched></midi-instrument>
</score-part></part-list><part id="P1"><measure number="1">
<attributes><divisions>480</divisions><time><beats>4</beats><beat-type>4</beat-type></time>
<clef><sign>percussion</sign><line>3</line></clef></attributes><sound tempo="120"/>
<note><unpitched><display-step>F</display-step><display-octave>4</display-octave></unpitched>
<duration>960</duration><instrument id="P1-I36"/><voice>1</voice><type>half</type></note>
<note><unpitched><display-step>G</display-step><display-octave>5</display-octave></unpitched>
<duration>960</duration><instrument id="P1-I42"/><voice>1</voice><type>half</type><notehead>x</notehead></note>
</measure></part></score-partwise>"""


def check():
    request = dict(source=XML, target=worker.CORE)
    no_type = fixture().replace(b"<type>half</type>", b"")
    _, core = worker.prepare(request, no_type)
    score = json.loads(core)
    assert [s["midiMapping"]["note"] for s in score["soundSlots"]] == [36, 42]
    events = score["notation"]["events"]
    assert [(e["unpitched"]["displayStep"], e.get("notehead")) for e in events] == [("F", None), ("G", "x")]
    _, midi = worker.prepare(dict(source=worker.CORE, target="smf@1"), core)
    notes = worker.midi.decode(midi, 1, worker.require)["tracks"][1]
    assert [(e["tick"], e["data"][:2]) for e in notes if e["status"] == 0x99] == [(0, "24"), (960, "2a")]
    for fmt in (XML, "mxl@4.0"):
        _, expected = worker.prepare(dict(source=worker.CORE, target=fmt), core)
        for target in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            meta, data = worker.prepare(dict(source=fmt, target=target), expected)
            assert meta["report"]["percussionInstruments"] == 2
            _, actual = worker.prepare(dict(source=target, target=fmt), data)
            assert actual == expected
            print(fmt, target, "matched")


if __name__ == "__main__":
    check()
