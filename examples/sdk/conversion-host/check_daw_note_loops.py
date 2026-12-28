"""Carry a verified note loop through DAWproject and flatten it on import."""
import json
from io import BytesIO
from zipfile import ZipFile

import check_daw_mix_snapshot as mix
from ostf_sdk import conversion_worker as worker


def fixture():
    source = json.loads(mix.score())
    clip = source["tracks"][1]["clips"][0]
    first, = clip["notes"]
    clip["duration"] = 4800
    clip["notes"].extend([dict(first, id="repeat", start=2400),
                          dict(first, id="tail", start=4320, duration=480)])
    return json.dumps(source).encode()


def export(data, fmt=worker.CORE, ids=("t0", "t1"), clip="insert"):
    req = mix.with_pan(mix.request(data, fmt, ids))
    if clip is not None:
        req["options"]["noteLoopTicks"] = {clip: 1920}
    return req


def inbound(fmt):
    opts = dict(profile="score-daw-v1", ppq=960)
    if fmt != worker.CORE:
        opts.update(profile="production-daw-v1", allowNoteOnly=True, resolveNoteLoops=True)
    return dict(source=worker.DAW, target=fmt, options=opts)


def verify(data, fmt):
    if fmt != worker.CORE:
        with ZipFile(BytesIO(data)) as z:
            data = z.read("score.ostf")
    score = json.loads(data)
    assert score["ppq"] == 960
    clip, = score["tracks"][1]["clips"]
    assert (clip["start"], clip["duration"]) == (0, 4800)
    assert [(n["start"], n["duration"], n["pitch"], n["velocity"], n["channel"]) for n in clip["notes"]] == [
        (480, 1440, 67, 89, 7), (2400, 1440, 67, 89, 7), (4320, 480, 67, 89, 7)]
    return clip["id"]


def check():
    raw = fixture()
    header, data = worker.prepare(export(raw), raw)
    assert header["report"]["noteLoops"] == 1
    for target in (worker.CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
        header, result = worker.prepare(inbound(target), data)
        assert header["report"]["expandedNoteLoops"] == 1
        key = verify(result, target)
        req = export(result, target, ("t1", "t2"), None)
        snapshot = header["report"]["noteLoopSnapshot"]
        assert snapshot["noteLoopTicks"] == {key: 1920}
        req["options"]["noteLoopSnapshot"] = snapshot
        _, back = worker.prepare(req, result)
        root = mix.verify(back)
        mix.verify_pan(root)
        loop, = root.findall(".//Clip[@loopEnd]")
        assert (float(loop.get("loopStart")), float(loop.get("loopEnd"))) == (0, 2)
        print(target, "two cycles plus half a cycle matched")


if __name__ == "__main__":
    check()
