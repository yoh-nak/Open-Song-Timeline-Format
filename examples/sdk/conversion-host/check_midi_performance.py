"""Compare overlapping gates and bounded multi-channel SMF import."""
import json
import struct
from ostf_sdk import conversion_worker as worker


def fixture(fmt=0, ending="0a803c200a803c21"):
    # Program, CC, pressure, bend, channel mode, two pitched attacks and a drum.
    events = bytes.fromhex("00ff030442616e64 00c005 00b00764 00a03c28 00d01a 00e00140 "
                           "00b07b00 00903c40 00992450 0a892400 00903c42 " + ending + " 00ff2f00")
    return struct.pack(">4sIHHH4sI", b"MThd", 6, fmt, 1, 480, b"MTrk", len(events)) + events


def route(fmt=0):
    return dict(source=f"smf@{fmt}", target=worker.CORE,
                options=dict(overlap="retrigger", drumChannels=[10], omitChannelMode=True,
                             maxParts=2, maxNotes=3, maxControls=5))


def check():
    for fmt in (0, 1):
        info, data = worker.prepare(route(fmt), fixture(fmt))
        report = info["report"]
        assert [report[k] for k in ("retriggers", "extraReleases", "omittedChannelModes", "controls")] == [1, 1, 1, 5]
        melodic, drums = json.loads(data)["tracks"]
        clip = melodic["clips"][0]
        assert [(n["start"], n["duration"]) for n in clip["notes"]] == [(0, 10), (10, 10)]
        assert [e["type"] for e in clip["midiEvents"]] == [
            "programChange", "controlChange", "polyPressure", "channelPressure", "pitchBend"]
        assert drums["trackType"] == "drum" and drums["midi"]["channel"] == 10
    print("SMF 0/1 matched: two parts, retrigger, drum and five controls")


if __name__ == "__main__":
    check()
