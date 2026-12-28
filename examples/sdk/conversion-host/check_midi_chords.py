"""Opt-in score harmony exchange via an explicitly named MIDI track."""
import json
from check_score_daw import fixture as score_fixture
from ostf_sdk import conversion_worker as worker


def fixture(name="Harmony"):
    score = json.loads(score_fixture())
    track = score["tracks"][0]
    track["name"] = name
    for clip in track["clips"]:
        clip["notes"][0]["channel"] = 1
    score["harmony"]["chords"] = [
        dict(id="one", start=480, duration=1440, label="Dm7", root=dict(step="D", alter=0),
             intervals=[0, 3, 7, 10]),
        dict(id="two", start=4320, duration=1440, label="Bbmaj7/D", root=dict(step="B", alter=-1),
             bass=dict(step="D", alter=0), intervals=[0, 4, 7, 11])]
    return json.dumps(score).encode()


def multi_fixture():
    score = json.loads(fixture())
    score["tracks"] = score["tracks"][:1]
    for i, clip in enumerate(score["tracks"][0]["clips"]):
        note = clip["notes"][0]
        clip["notes"].append(dict(note, id=f"extra{i}", channel=7, pitch=note["pitch"]+4))
    return json.dumps(score).encode()


def check_multi():
    raw = multi_fixture()
    opts = dict(chordMarkerTrack="Harmony", multiChannelChords=True)
    export = dict(source=worker.CORE, target="smf@1", options=opts)
    info, data = worker.prepare(export, raw)
    assert info["report"]["chordTrackChannels"] == [1, 7]
    assert not any(w["code"] == "CHORD_TRACK_SPLIT" for w in info["warnings"])
    for fmt in (0, 1):
        if fmt == 0:
            _, single = worker.prepare(dict(export, trackIds=["t0"], options=dict(opts, trackOnly=True)), raw)
            assert single[:10] == bytes.fromhex("4d546864000000060001")
            # A single performance track is also a format 0 fixture after changing the format field.
            source = single[:9] + bytes([0]) + single[10:]
        else:
            source = data
        load = dict(source=f"smf@{fmt}", target=worker.CORE, options=opts)
        meta, back = worker.prepare(load, source)
        score = json.loads(back)
        assert meta["report"]["chordTrackChannels"] == [1, 7]
        assert any(w["code"] == "CHORD_TRACK_SPLIT" for w in meta["warnings"])
        assert [(t["name"], t["midi"]["channel"]) for t in score["tracks"]] == [
            ("Harmony / Ch 1", 1), ("Harmony / Ch 7", 7)]
        assert [(c["start"], c["duration"], c["label"]) for c in score["harmony"]["chords"]] == [
            (480, 1440, "Dm7"), (4320, 1440, "Bbmaj7/D")]
        ids = meta["report"]["chordPartIds"]
        assert ids == [t["id"] for t in score["tracks"]]
        joined = dict(opts, chordPartIds=ids, trackOnly=True)
        request = dict(export, options=joined, trackIds=ids)
        report, rebuilt = worker.prepare(request, back)
        assert report["report"]["smfTracks"] == 1
        assert rebuilt == single
        assert any(w["code"] == "CHORD_PARTS_MERGED" for w in report["warnings"])
        if fmt == 1:
            _, full = worker.prepare(dict(export, options=dict(opts, chordPartIds=ids)), back)
            assert full == data
        for project in ("ostfp@1.2.0", "ostfp@2.0.0"):
            project_info, package = worker.prepare(dict(load, target=project, options=dict(opts, projectId="test")), source)
            assert project_info["report"]["chordPartIds"] == ids
            assert worker.prepare(dict(request, source=project), package)[1] == single
            _, reopened = worker.prepare(dict(source=project, target=worker.package.VERSIONS[project]), package)
            assert json.loads(reopened)["harmony"]["chords"] == score["harmony"]["chords"]
    print("SMF 1 export and SMF 0/1 import: channels 1/7, two markers, both project editions")


def check():
    raw = fixture()
    opts = dict(chordMarkerTrack="Harmony")
    export = dict(source=worker.CORE, target="smf@1", options=opts)
    load = dict(source="smf@1", target=worker.CORE, options=opts)
    info, data = worker.prepare(export, raw)
    assert info["report"]["chordMarkers"] == 2
    _, back = worker.prepare(load, data)
    for a, b in zip(json.loads(raw)["harmony"]["chords"], json.loads(back)["harmony"]["chords"], strict=True):
        a.pop("id")
        b.pop("id")
        assert a == b
    _, plain = worker.prepare(dict(load, options={}), data)
    assert not json.loads(plain)["harmony"]["chords"]
    print("Minor seventh and slash chord matched with note-derived durations")


if __name__ == "__main__":
    check()
    check_multi()
