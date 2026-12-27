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
