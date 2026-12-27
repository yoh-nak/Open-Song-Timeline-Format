"""Compare SMF 0, SMF 1 and a conductor-free SMF 1 part."""
import json
from check_score_daw import fixture as score_fixture
from ostf_sdk import conversion_worker as worker
from ostf_sdk import _midi_events as smf


def fixture():
    score = json.loads(score_fixture())
    track = score["tracks"][1]
    track.pop("midi")
    first, last = track["clips"]
    first["notes"][0].pop("channel")
    first["midiEvents"] = [dict(id="program", start=0, type="programChange", program=12),
                           dict(id="pedal", start=480, type="controlChange", controller=64, value=100,
                                channel=16)]
    last["notes"][0]["channel"] = 3
    score["tracks"].append(dict(id="empty", name="Rest", trackType="melodic", clips=[]))
    return json.dumps(score).encode()


def route():
    return dict(source=worker.CORE, target="smf@1", trackIds=["t1"],
                options=dict(trackOnly=True, channels={"t1": 7}))


def check():
    raw = fixture()
    req = route()
    info, data = worker.prepare(req, raw)
    model = smf.decode(data, 1, worker.require)
    assert len(model["tracks"]) == info["report"]["smfTracks"] == 1
    assert model["ppq"] == 960 and info["report"]["conductorOmitted"]
    assert "CONDUCTOR_OMITTED" in {w["code"] for w in info["warnings"]}
    part = model["tracks"][0]
    assert [(e["tick"], e["meta"]) for e in part if e["status"] == 255] == [(0, 3), (7680, 47)]
    assert bytes.fromhex(part[0]["data"]).decode() == "Part 2"
    assert [(e["tick"], e["status"]) for e in part[1:-1]] == [
        (0, 0xc6), (480, 0xbf), (480, 0x96), (1920, 0x86), (4320, 0x92), (5760, 0x82)]
    assert [e["data"] for e in part[1:-1]] == ["0c", "4064", "4359", "4320", "445a", "4421"]
    for fmt in (0, 1):
        opts = dict(defaultChannel=1, meterBytes=[1, 96])
        if fmt:
            opts["keepEmptyTracks"] = True
        info, data = worker.prepare(dict(source=worker.CORE, target=f"smf@{fmt}", options=opts), raw)
        tracks = smf.decode(data, fmt, worker.require)["tracks"]
        assert len(tracks) == (4 if fmt else 1)
        assert all(t[-1]["tick"] == 7680 for t in tracks)
        assert [e["data"] for e in tracks[0] if e.get("meta") == 88] == ["04020160", "03020160"]
        if fmt:
            assert [e.get("meta") for e in tracks[-1]] == [3, 47]
            assert tracks[2][1]["status"] == 0xc0
    print("Single part and both full SMF layouts matched")


if __name__ == "__main__":
    check()
