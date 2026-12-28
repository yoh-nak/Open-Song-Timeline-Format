"""Exchange silent faders independently of channel mute and pan automation."""
from io import BytesIO
import json
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from check_production_daw import note_mix, with_notes, EXPORT, worker


def fixture(level="0", unit="linear"):
    _, source = worker.prepare(with_notes(EXPORT), note_mix())
    buf = BytesIO()
    with ZipFile(BytesIO(source)) as archive, ZipFile(buf, "w") as result:
        for name in archive.namelist():
            data = archive.read(name)
            if name == "project.xml":
                root = ET.fromstring(data)
                for strip in root.findall("Structure/Track/Channel"):
                    strip.find("Volume").attrib.update(unit=unit, value=level)
                data = ET.tostring(root, encoding="utf-8", xml_declaration=True)
            result.writestr(name, data)
    return buf.getvalue()


def route(source, target):
    opts = dict(profile="production-daw-v1", allowNoteOnly=True, zeroGainAtMinus100Db=True)
    if source == worker.DAW:
        opts["ppq"] = 960
    return dict(source=source, target=target, options=opts)


def gains(data):
    with ZipFile(BytesIO(data)) as archive:
        root = ET.fromstring(archive.read("project.xml"))
    return [(float(ch.find("Volume").get("value")), ch.find("Mute").get("value"))
            for ch in root.findall("Structure/Track/Channel")]


def check():
    data = fixture()
    for fmt in ("ostfp@1.2.0", "ostfp@2.0.0"):
        meta, package = worker.prepare(route(worker.DAW, fmt), data)
        with ZipFile(BytesIO(package)) as archive:
            session = json.loads(archive.read("session.json"))
        assert [(ch["gainDb"], ch["mute"]) for ch in session["channels"]] == [
            (-100, False), (-100, True), (-100, False)]
        assert len(session["automation"]) == 2
        result, out = worker.prepare(route(fmt, worker.DAW), package)
        for h in (meta, result):
            assert h["report"]["zeroGainChannels"] == 3
            assert len({w["path"] for w in h["warnings"] if w["code"] == "ZERO_GAIN_FLOOR"}) == 3
        assert gains(out) == gains(data)
    print("Two silent tracks and a silent master matched with independent mute states")


if __name__ == "__main__":
    check()
