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


def mixed(*, drums_first=False, assigned=True):
    """One pitched lane and an independent mapped percussion lane."""
    from xml.etree import ElementTree as ET
    tree = ET.fromstring(fixture())
    work = ET.Element("work")
    ET.SubElement(work, "work-title").text = "Ensemble"
    tree.insert(0, work)
    parts = tree.find("part-list")
    lead = ET.Element("score-part", id="Lead")
    ET.SubElement(lead, "part-name").text = "Lead"
    if assigned:
        ET.SubElement(ET.SubElement(lead, "score-instrument", id="Lead-I"), "instrument-name").text = "Lead"
        ET.SubElement(ET.SubElement(lead, "midi-instrument", id="Lead-I"), "midi-channel").text = "3"
    melody = ET.fromstring("""<part id="Lead"><measure number="1">
<attributes><divisions>480</divisions><time><beats>4</beats><beat-type>4</beat-type></time>
<clef><sign>G</sign><line>2</line></clef></attributes>
<note><pitch><step>C</step><octave>4</octave></pitch><duration>1920</duration>
<voice>1</voice><type>whole</type></note></measure></part>""")
    if drums_first:
        parts.append(lead)
        tree.append(melody)
    else:
        parts.insert(0, lead)
        kit = tree.find("part/measure")
        tempo = kit.find("sound")
        kit.remove(tempo)
        melody[0].insert(1, tempo)
        tree.insert(2, melody)
    return ET.tostring(tree, encoding="utf-8", xml_declaration=True)


def print_example():
    """Eight bars with simultaneous mapped heads, single hits and rests."""
    from copy import deepcopy
    from xml.etree import ElementTree as ET
    root = ET.fromstring(mixed())
    lead, kit = root.findall("part")
    low, high = kit[0].findall("note")
    for attack in (low, high):
        attack.find("duration").text = "480"
        attack.find("type").text = "quarter"
    for attack in (low, high):
        kit[0].remove(attack)
    rest = ET.fromstring("<note><rest/><duration>480</duration><voice>1</voice><type>quarter</type></note>")
    for i in range(8):
        if i:
            bar = ET.SubElement(lead, "measure", number=str(i+1))
            bar.append(deepcopy(lead[0].find("note")))
            ET.SubElement(kit, "measure", number=str(i+1))
        together = deepcopy(high)
        together.insert(0, ET.Element("chord"))
        for n in (low, together, high, rest if i % 2 else low, high if i % 2 else rest):
            kit[i].append(deepcopy(n))
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def fast_example():
    """Alternating stem directions, adjacent hits and sixteenth rests."""
    from copy import deepcopy
    from xml.etree import ElementTree as ET
    root = ET.fromstring(print_example())
    _, kit = root.findall("part")
    for i, bar in enumerate(kit):
        low, high = bar.findall("note")[:2]
        high.remove(high.find("chord"))
        rest = bar.find("note/rest/..")
        for node in bar.findall("note"):
            bar.remove(node)
        for node, step in ((low, "B" if i % 2 else "E"), (high, "C" if i % 2 else "F")):
            node.find("unpitched/display-step").text = step
            node.find("unpitched/display-octave").text = "5" if step == "C" else "4"
        for node in (low, high, rest):
            node.find("duration").text = "120"
            node.find("type").text = "16th"
        if i % 4 >= 2:
            for tick in range(16):
                note = deepcopy(high if tick % 2 else low)
                for level in ("1", "2"):
                    ET.SubElement(note, "beam", number=level).text = ("begin", "continue", "continue", "end")[tick % 4]
                bar.append(note)
            continue
        for tick in range(16):
            if tick % 4 == 0:
                bar.append(deepcopy(low))
                chord = deepcopy(high)
                chord.insert(0, ET.Element("chord"))
                bar.append(chord)
            else:
                bar.append(deepcopy(rest if tick % 4 in (1, 3) else high))
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def beam_example(*, offbeat=False):
    """Four patterns per bar. The first attack of every beat is a chord."""
    from copy import deepcopy
    from xml.etree import ElementTree as ET
    root = ET.fromstring(print_example())
    opening = (120, 240, 120) if offbeat else (360, 120)
    patterns = (opening, (240, 120, 120), (120, 120, 240), (120, 120, 120, 120))
    for i, bar in enumerate(root.findall("part")[1]):
        low, high = bar.findall("note")[:2]
        high.remove(high.find("chord"))
        for note in bar.findall("note"):
            bar.remove(note)
        for head, step in ((low, "B" if i % 2 else "E"), (high, "C" if i % 2 else "F")):
            head.find("unpitched/display-step").text = step
            head.find("unpitched/display-octave").text = "5" if step == "C" else "4"
        for pattern in patterns:
            for j, ticks in enumerate(pattern):
                note = deepcopy(low if j % 2 == 0 else high)
                note.find("duration").text = str(ticks)
                note.find("type").text = "16th" if ticks == 120 else "eighth"
                if ticks == 360:
                    ET.SubElement(note, "dot")
                ET.SubElement(note, "beam", number="1").text = (
                    "begin" if not j else "end" if j == len(pattern)-1 else "continue")
                if ticks == 120:
                    before = j > 0 and pattern[j-1] == 120
                    after = j+1 < len(pattern) and pattern[j+1] == 120
                    ET.SubElement(note, "beam", number="2").text = (
                        "continue" if before and after else "begin" if after else "end" if before
                        else "backward hook" if j else "forward hook")
                bar.append(note)
                if not j:
                    companion = deepcopy(high)
                    companion.insert(0, ET.Element("chord"))
                    companion.find("duration").text = str(ticks)
                    companion.find("type").text = note.findtext("type")
                    if ticks == 360:
                        companion.find("unpitched/display-step").text = "E" if i % 2 else "G"
                        companion.insert(list(companion).index(companion.find("type"))+1, ET.Element("dot"))
                    bar.append(companion)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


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
