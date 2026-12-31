"""Check the monophonic lane budget independently for each vocal format."""
from base64 import b64decode
import json
from ostf_sdk import conversion_worker as worker


def fixture(count):
    notes = [dict(id=f"n{i}", pitch=32+i%90, velocity=64, start=0, duration=480) for i in range(count)]
    track = dict(id="choir", trackType="melodic", role="lead", name="Choir",
                 clips=[dict(id="clip", start=0, duration=480, notes=notes)])
    score = dict(format="OSTF", version="6.0.0", ppq=480, song=dict(title="Lane test"),
                 tracks=[track], soundSlots=[], resources=[], harmony=dict(chords=[], scales=[]),
                 lyrics=dict(documents=[], phrases=[], units=[], alignments=[], voices=[]),
                 timeline=dict(duration=480, sections=[], tempoChanges=[dict(at=0, bpm=120)],
                               meterChanges=[dict(at=0, numerator=4, denominator=4)]))
    return json.dumps(score, separators=(",", ":")).encode()


def shared_fixture():
    """Two voices share n1. Neither owns n3."""
    score = json.loads(fixture(4))
    clip = score["tracks"][0]["clips"][0]
    score["timeline"]["duration"] = clip["duration"] = 1920
    for i, note in enumerate(clip["notes"]):
        note["start"] = i * 480
    score["lyrics"]["documents"] = [dict(id="doc", language="en", text="")]
    score["lyrics"]["voices"] = [
        dict(id="solo", documentId="doc", name="Solo", trackId="choir", role="lead"),
        dict(id="back", documentId="doc", name="Back", trackId="choir", role="chorus",
             vocalProfile=dict(deliveryMode="hum"))]
    clip["vocalPerformances"] = [dict(voiceId="solo", noteIds=["n0", "n1"]),
                                 dict(voiceId="back", noteIds=["n1", "n2"])]
    return json.dumps(score, separators=(",", ":")).encode()


def shared_route(fmt, data, policy, parts="all"):
    from hashlib import sha256
    snapshot = dict(sourceSha256=sha256(data).hexdigest(), tracks=dict(choir=dict(unassignedNotes=policy)))
    return dict(source=worker.CORE, target=fmt,
                options=dict(profile="voices-v1", parts=parts, vocalTrackSnapshot=snapshot))


def tail_fixture(*, nominal=False):
    """A pickup plus a last note held 240 ticks past the clip."""
    score = json.loads(pickup_fixture())
    if not nominal:
        del score["timeline"]["duration"]
    score["tracks"][0]["clips"][0]["notes"][-1]["duration"] = 720
    return json.dumps(score, separators=(",", ":")).encode()


def pickup_fixture():
    """A pickup at tick zero and an unchanged release at the clip end."""
    score = json.loads(fixture(3))
    score["timeline"]["duration"] = 1440
    clip = score["tracks"][0]["clips"][0]
    clip.update(start=480, duration=960)
    for note, start in zip(clip["notes"], (-480, 0, 480)):
        note["start"] = start
    return json.dumps(score, separators=(",", ":")).encode()


def short_overlap(*, touching=False):
    """At 960 PPQ, 479 and 480 both map to 240 at 480 PPQ."""
    score = json.loads(fixture(3))
    score["ppq"] = score["timeline"]["duration"] = 960
    clip = score["tracks"][0]["clips"][0]
    clip["duration"] = 960
    a, b, c = clip["notes"]
    start = 480 if touching else 479
    b.update(start=start, duration=720-start)
    c.update(start=720, duration=240)
    return json.dumps(score, separators=(",", ":")).encode()


def route(fmt):
    return dict(source=worker.CORE, target=fmt, options=dict(profile="voices-v1", parts="all"))


def expanded(report, score):
    """Recover the original per-lane IDs from the immutable input snapshot."""
    if "lanes" in report:
        return report["lanes"]
    if report["laneReport"] == "laneRefs-v1":
        raw = b64decode(report["laneRefs"], validate=True)
        assert len(raw) == 3 * report["tracks"]
        rows = []
        previous, line = None, 0
        for offset in range(0, len(raw), 3):
            ref = int.from_bytes(raw[offset:offset+3], "big")
            index = ref >> 2
            if ref & 2:
                tid, voice = score["tracks"][index]["id"], None
            else:
                owner = score["lyrics"]["voices"][index]
                tid, voice = owner["trackId"], owner["id"]
            line = line + 1 if previous == ref else 1
            previous = ref
            rows.append(dict(trackId=tid, voiceId=voice, part="lead" if ref & 1 else "chorus", line=line))
        return rows
    assert report["laneReport"] == "laneRuns-v1"
    rows = []
    for run in report["laneRuns"]:
        for offset in range(run["groups"]):
            tid = score["tracks"][run["trackIndex"] + offset]["id"]
            index = run["voiceIndex"]
            voice = None if index is None else score["lyrics"]["voices"][index + offset]["id"]
            for line in range(1, run["lines"] + 1):
                rows.append(dict(trackId=tid, voiceId=voice, part=run["part"], line=line))
    assert len(rows) == report["tracks"]
    return rows


def reversed_score(count):
    """Reverse only the voice registry, preserving track order and all ID links."""
    fmt = "ustx@0.6"
    _, project = worker.prepare(route(fmt), fixture(count))
    _, source = worker.prepare(dict(source=fmt, target=worker.CORE), project)
    score = json.loads(source)
    score["lyrics"]["voices"].reverse()
    return json.dumps(score, separators=(",", ":")).encode()


def check(full=False):
    for fmt, bound in (("svp@113", 8192), ("ustx@0.6", 8192), ("vsqx@4", 16)):
        count = bound if full else min(bound, 1024)
        source = fixture(count)
        meta, data = worker.prepare(route(fmt), source, large=full)
        assert meta["report"]["maxLanes"] == bound and meta["report"]["tracks"] == count
        rows = expanded(meta["report"], json.loads(source))
        assert rows == [dict(trackId="choir", voiceId=None, part="lead", line=i+1) for i in range(count)]
        h, core = worker.prepare(dict(source=fmt, target=worker.CORE), data, large=full)
        assert h["report"]["maxLanes"] == bound
        tracks = json.loads(core)["tracks"]
        assert [t["name"] for t in tracks] == ["Choir"] + [f"Choir {i}" for i in range(2, count+1)]
        for i, track in enumerate(tracks):
            note, = track["clips"][0]["notes"]
            assert (note["pitch"], note["start"], note["duration"]) == (32+i%90, 0, 480)
        assert [u["text"] for u in json.loads(core)["lyrics"]["units"]] == ["la"] * count
        print(fmt, count, "ordered monophonic lanes matched")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true", help="test 8192 lines with large-media-v1")
    check(parser.parse_args().full)
