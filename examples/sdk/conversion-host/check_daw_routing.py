"""Track output and send routing through both supported Production Session editions."""
from io import BytesIO
import json
from math import isclose
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from check_production_daw import EXPORT, IMPORT, LEGACY, add_pan, fixture, verify, worker


def routed(session):
    add_pan(session)
    rows = session["channels"]
    for name, key, gain in (("Band", "band", -3), ("Room", "room", -7)):
        rows.append(dict(id=key, name=name, kind="bus", outputChannelId="master", gainDb=gain, pan=0,
                         audioChannels=2, deviceIds=[], mute=key == "band", solo=False, soloSafe=False))
    for i in (0, 2):
        rows[i].update(outputChannelId="band",
                       sends=[dict(id=f"wet{i}", targetChannelId="room", gainDb=-9-i, preFader=False, enabled=True)])


def check_daw(data):
    with ZipFile(BytesIO(data)) as z:
        tree = ET.fromstring(z.read("project.xml"))
    roles = {s.get("role"): s for s in tree.findall("Structure/Track/Channel")}
    bus, ret = roles["submix"], roles["effect"]
    master = roles["master"].get("id")
    assert bus.get("destination") == ret.get("destination") == master
    for strip, db in ((bus, -3), (ret, -7)):
        assert isclose(float(strip.find("Volume").get("value")), 10**(db/20))
    assert bus.find("Mute").get("value") == "true"
    regular = tree.findall("Structure/Track/Channel[@role='regular']")
    assert len(regular) == 3 and regular[1].get("destination") == master
    for i in (0, 2):
        strip = regular[i]
        assert strip.get("destination") == bus.get("id")
        send = strip.find("Sends/Send")
        assert send.get("destination") == ret.get("id") and send.get("type") == "post"
        assert send.find("Enable").get("value") == "true"
        assert send.find("Volume").get("unit") == "decibel"
        assert isclose(float(send.find("Volume").get("value")), -9-i)


def check():
    source = fixture(routed)
    meta, daw = worker.prepare(EXPORT, source)
    assert meta["report"]["tracks"] == 3
    check_daw(daw)
    for target in ("ostfp@1.2.0", "ostfp@2.0.0"):
        info, package = worker.prepare(dict(IMPORT, target=target), daw)
        assert info["report"]["routing"] == dict(submixes=1, returns=1, sends=2, preFader=0, disabled=0)
        verify(source, package)
        _, reopened = worker.prepare(LEGACY if target == LEGACY["source"] else EXPORT, package)
        check_daw(reopened)
    print("One submix, one return, two post-fader sends and three regular tracks matched")


if __name__ == "__main__":
    check()
