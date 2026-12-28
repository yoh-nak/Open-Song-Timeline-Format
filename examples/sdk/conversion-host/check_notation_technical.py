"""Check authored fingerings, string and fret on a tied chord member."""
import json
from pathlib import Path
from xml.etree import ElementTree as ET

from ostf_sdk import conversion_worker as worker

XML = "musicxml@4.0"
EXPECTED = dict(fingerings=["2", "p"], stringNumber=1, fret=0)


def fixture():
    source = Path(__file__).resolve().parents[1] / "musicxml-playback/chord-input.musicxml"
    return source.read_bytes().replace(
        b"<lyric>", b"<notations><technical><fingering>2</fingering><fingering>p</fingering>"
        b"<string>1</string><fret>0</fret></technical></notations><lyric>")


def check():
    _, core = worker.prepare(dict(source=XML, target=worker.CORE), fixture())
    events = json.loads(core)["notation"]["events"]
    marked = [e for e in events if "technical" in e]
    assert len(marked) == 1 and marked[0]["writtenPitch"]["step"] == "E"
    assert marked[0]["technical"] == EXPECTED
    for fmt in (XML, "mxl@4.0"):
        _, canonical = worker.prepare(dict(source=worker.CORE, target=fmt), core)
        for dst in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            opts = {} if dst == worker.CORE else dict(projectId="technical")
            _, data = worker.prepare(dict(source=fmt, target=dst, options=opts), canonical)
            _, replay = worker.prepare(dict(source=dst, target=fmt), data)
            assert replay == canonical
            _, xml = worker.prepare(dict(source=dst, target=XML), data)
            notes = ET.fromstring(xml).findall(".//note")
            attack, = [n for n in notes if n.find("notations/technical") is not None]
            assert attack.findtext("pitch/step") == "E" and attack.find("lyric") is not None
            assert attack.find("notations/tied[@type='start']") is not None
            print(fmt, dst, "matched")


def check_parts():
    path = Path(__file__).resolve().parents[1] / "musicxml-playback/choir-input.musicxml"
    load = dict(source=XML, target=worker.CORE)
    _, core = worker.prepare(load, path.read_bytes())
    score = json.loads(core)
    for i, event in enumerate(score["notation"]["events"]):
        if event["kind"] == "note":
            event["technical"] = dict(fingerings=[f"指{i}", "p & <x>"], stringNumber=i+1, fret=i)
    _, xml = worker.prepare(dict(source=worker.CORE, target=XML), json.dumps(score).encode())
    _, back = worker.prepare(load, xml)

    def projection(doc):
        return [(e["id"], e.get("technical")) for e in doc["notation"]["events"]]

    assert projection(score) == projection(json.loads(back))
    assert len(ET.fromstring(xml).findall(".//technical")) == 4
    print("Four distinct indications across two parts matched")


if __name__ == "__main__":
    check()
    check_parts()
