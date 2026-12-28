"""Check the monophonic lane budget independently for each vocal format."""
import json
from ostf_sdk import conversion_worker as worker


def fixture(count):
    notes = [dict(id=f"n{i}", pitch=32+i%90, velocity=64, start=0, duration=480) for i in range(count)]
    track = dict(id="choir", trackType="melodic", role="lead", name="Choir",
                 clips=[dict(id="clip", start=0, duration=480, notes=notes)])
    score = dict(format="OSTF", version="6.0.0", ppq=480, song=dict(title="Lane test"),
                 tracks=[track], soundSlots=[], resources=[], harmony=dict(chords=[], scales=[]),
                 timeline=dict(duration=480, sections=[], tempoChanges=[dict(at=0, bpm=120)],
                               meterChanges=[dict(at=0, numerator=4, denominator=4)]))
    return json.dumps(score, separators=(",", ":")).encode()


def route(fmt):
    return dict(source=worker.CORE, target=fmt, options=dict(profile="voices-v1", parts="all"))


def check():
    for fmt, count in (("svp@113", 512), ("ustx@0.6", 512), ("vsqx@4", 16)):
        meta, data = worker.prepare(route(fmt), fixture(count))
        assert meta["report"]["maxLanes"] == meta["report"]["tracks"] == count
        assert [row["line"] for row in meta["report"]["lanes"]] == list(range(1, count + 1))
        h, core = worker.prepare(dict(source=fmt, target=worker.CORE), data)
        assert h["report"]["maxLanes"] == count
        tracks = json.loads(core)["tracks"]
        assert [t["name"] for t in tracks] == ["Choir"] + [f"Choir {i}" for i in range(2, count+1)]
        for i, track in enumerate(tracks):
            note, = track["clips"][0]["notes"]
            assert (note["pitch"], note["start"], note["duration"]) == (32+i%90, 0, 480)
        assert [u["text"] for u in json.loads(core)["lyrics"]["units"]] == ["la"] * count
        print(fmt, count, "ordered monophonic lanes matched")


if __name__ == "__main__":
    check()
