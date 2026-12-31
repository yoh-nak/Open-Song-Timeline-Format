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


def empty_fixture():
    score = json.loads(score_fixture())
    for track in score["tracks"]:
        track["clips"] = []
    return json.dumps(score).encode()


def empty_routes():
    for fmt in (0, 1):
        opts = dict(allowEmptyPerformance=True, meterBytes=[1, 96])
        if fmt:
            opts["keepEmptyTracks"] = True
        yield dict(source=worker.CORE, target=f"smf@{fmt}", options=opts)
    yield dict(source=worker.CORE, target="smf@1", trackIds=["t1"],
               options=dict(trackOnly=True, allowEmptyPerformance=True))


def check_extent():
    score = json.loads(fixture())
    del score["timeline"]["duration"]
    clip = score["tracks"][1]["clips"][-1]
    note = clip["notes"][0]
    note["duration"] = 8000 - clip["start"] - note["start"]
    clip["midiEvents"] = [dict(id="tail", type="controlChange", controller=64,
                               value=0, start=8160 - clip["start"])]
    data = json.dumps(score).encode()
    for req in [dict(source=worker.CORE, target=f"smf@{i}") for i in (0, 1)] + [route()]:
        meta, out = worker.prepare(req, data)
        assert meta["report"]["scoreExtentTick"] == 8161
        assert "DERIVED_DURATION" in {w["code"] for w in meta["warnings"]}
        tracks = smf.decode(out, int(req["target"][-1]), worker.require)["tracks"]
        assert all(t[-1]["tick"] == 8161 for t in tracks)
        assert any(e["tick"] == 8000 and e["status"] >> 4 == 8 for t in tracks for e in t)
        assert any(e["tick"] == 8160 and e["data"] == "4000" for t in tracks for e in t)
    print("Release at 8000, pedal off at 8160, end at 8161")


def check_empty():
    for index, req in enumerate(empty_routes()):
        info, data = worker.prepare(req, empty_fixture())
        assert info["report"]["emptyPerformance"]
        assert info["report"]["tracks"] == info["report"]["notes"] == 0
        assert "EMPTY_PERFORMANCE" in {w["code"] for w in info["warnings"]}
        tracks = smf.decode(data, int(req["target"][-1]), worker.require)["tracks"]
        assert len(tracks) == (1, 3, 1)[index]
        assert all(t[-1]["tick"] == 7680 and t[-1]["meta"] == 47 for t in tracks)
        assert all(e["status"] == 255 for t in tracks for e in t)
        assert [bytes.fromhex(t[0]["data"]).decode() for t in tracks] == [
            ["Changing clocks"], ["Changing clocks", "Part 1", "Part 2"], ["Part 2"]][index]
        assert [e["tick"] for e in tracks[0] if e["meta"] == 81] == ([] if index == 2 else [0, 2880])
        assert [e["tick"] for e in tracks[0] if e["meta"] == 88] == ([] if index == 2 else [0, 3840])


def check_snapshot():
    """Project an edit using the current channel map without rewriting its source."""
    for explicit in (True, False):
        score = json.loads(empty_fixture())
        track = score["tracks"][1]
        note = dict(id="edit", start=480, duration=1440, pitch=67, velocity=89)
        if explicit:
            note["channel"] = 1
        else:
            track["midi"] = dict(mode="singleChannel", channel=1)
        track["clips"] = [dict(id="edited", start=0, duration=3840, notes=[note])]
        snapshot = json.dumps(score).encode()
        for index, req in enumerate(empty_routes()):
            req["options"].pop("allowEmptyPerformance")
            req["options"]["channels"] = {"t1": 7} if index == 2 else {"t0": 4, "t1": 7}
            info, data = worker.prepare(req, snapshot)
            events = smf.decode(data, int(req["target"][-1]), worker.require)["tracks"]
            channel = 0 if explicit else 6
            assert [(e["tick"], e["status"], e["data"]) for part in events for e in part
                    if e["status"] != 255] == [(480, 144+channel, "4359"), (1920, 128+channel, "4300")]
            assert info["report"]["notes"] == 1


def check_end():
    raw = fixture()
    for request in (dict(source=worker.CORE, target="smf@0", options={}),
                    dict(source=worker.CORE, target="smf@1", options=dict(keepEmptyTracks=True)), route()):
        fmt = int(request["target"][-1])
        _, baseline = worker.prepare(request, raw)
        expected = smf.decode(baseline, fmt, worker.require)
        for track in expected["tracks"]:
            assert track[-1]["meta"] == 47 and track[-1]["tick"] == 7680
            track[-1]["tick"] = 11520
        request["options"]["endTick"] = 11520
        info, output = worker.prepare(request, raw)
        assert info["report"]["endTick"] == 11520
        assert "EXTENDED_END" in {w["code"] for w in info["warnings"]}
        assert smf.decode(output, fmt, worker.require) == expected
    print("SMF 0, SMF 1 and part: only EOT moved from 7680 to 11520")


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
    check_empty()
    check_extent()
    check_snapshot()
    check_end()
