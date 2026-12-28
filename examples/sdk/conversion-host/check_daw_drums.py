"""Map a dedicated MIDI percussion channel, keeping a mixed track melodic."""
import json
from check_score_daw import worker, fixture as melodic, EXPORT, IMPORT


def fixture():
    score = json.loads(melodic())
    for i, track in enumerate(score["tracks"]):
        for j, clip in enumerate(track["clips"]):
            clip["notes"][0].update(channel=10 if not i or not j else 3,
                                    pitch=(36 + 2*j) if not i else 67+j)
    return json.dumps(score).encode()


def check():
    _, daw = worker.prepare(EXPORT, fixture())
    default = json.loads(worker.prepare(IMPORT, daw)[1])
    assert all(t["trackType"] == "melodic" for t in default["tracks"])
    request = dict(IMPORT, options=dict(IMPORT["options"], drumChannels=[10]))
    meta, raw = worker.prepare(request, daw)
    score = json.loads(raw)
    assert meta["report"]["drumTracks"] == 1
    assert {"DRUM_MAPPING", "MIXED_DRUM_CHANNELS"} <= {w["code"] for w in meta["warnings"]}
    assert [t["trackType"] for t in score["tracks"]] == ["drum", "melodic"]
    assert [s["midiMapping"]["note"] for s in score["soundSlots"]] == [36, 38]
    assert [c["notes"][0]["soundSlotId"] for c in score["tracks"][0]["clips"]] == ["drum36", "drum38"]
    _, again = worker.prepare(EXPORT, raw)
    assert worker.prepare(request, again)[1] == raw
    gm = dict(request, options=dict(request["options"], drumMapping="gm1"))
    _, raw = worker.prepare(gm, daw)
    kit = json.loads(raw)
    assert kit["tracks"][0]["midi"] == dict(mode="singleChannel", channel=10)
    assert kit["soundSlots"][0]["midiMapping"] == dict(standard="gm1", note=36)
    assert worker.prepare(gm, worker.prepare(EXPORT, raw)[1])[1] == raw
    print("Dedicated channel 10 and mixed channels 10/3 matched at 960 PPQ")


if __name__ == "__main__":
    check()
