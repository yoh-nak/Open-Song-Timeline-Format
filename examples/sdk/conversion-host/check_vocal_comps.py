"""Verify a saved vocal comp and a non-destructive alternate projection."""
from copy import deepcopy
import json
from pathlib import Path
from ostf_sdk import conversion_worker as worker


def fixture():
    root = Path(__file__).resolve().parent
    score = json.loads((root / json.loads((root / "cases.json").read_bytes())["source"]).read_bytes())
    clips = score["tracks"][0]["clips"]
    active = clips[0]
    active.update(enabled=True)
    length = active["duration"]
    assert active["start"] == 0
    rows = []
    for key, shift in (("take.a", 0), ("take.b", 2), ("alt", 2)):
        clip = deepcopy(active)
        clip.update(id=key, enabled=False)
        for note in clip["notes"]:
            note["id"] = key + "." + note["id"]
            note["pitch"] += shift
        rows.append(clip)
    clips.extend(rows)
    for link in list(score["lyrics"]["alignments"]):
        if link["voiceId"] == "v.lead":
            score["lyrics"]["alignments"].append(dict(link, id="alt." + link["id"],
                                                        noteIds=["alt." + n for n in link["noteIds"]]))
    group = dict(id="solo", trackId="lead", startTick=0, durationTicks=length, activeCompId="A",
                 takes=[], comps=[])
    for i, name in enumerate(("A", "B")):
        source = rows[i]["id"]
        group["takes"].append(dict(id="src"+name, kind="take", clipIds=[source], laneOrder=i))
        region = dict(id="part"+name, kind="source", takeId="src"+name, clipId=source,
                      startTick=0, durationTicks=length)
        group["comps"].append(dict(id=name, noteBoundary="truncate", compRegions=[region],
                                   outputClipIds=[active["id"] if not i else "alt"]))
    score["takeGroups"] = [group]
    return json.dumps(score, ensure_ascii=False).encode()


def route(target, alternate):
    opts = dict(profile="voices-v1", parts="lead", primaryTrackId="lead")
    if alternate:
        opts["compSelections"] = {"solo": "B"}
    return dict(source=worker.CORE, target=target, options=opts)


def tail_fixture():
    """The last edited gate ends at the group end, 240 ticks beyond its clip."""
    score = json.loads(fixture())
    score["takeGroups"][0]["comps"][1]["noteBoundary"] = "authored"
    score["tracks"][0]["clips"][-1]["duration"] -= 240
    return json.dumps(score).encode()


def loop_tail_fixture():
    score = json.loads(tail_fixture())
    for note in score["tracks"][1]["clips"][0]["notes"]:
        note.update(pitch=65, velocity=83)
    opts = dict(profile="score-daw-v1", includeEventEnds=True, missingVelocity=90,
                compSelections={"solo": "B"}, noteLoopTicks={"clip.upper": 960})
    return dict(source=worker.CORE, target=worker.DAW, options=opts), json.dumps(score).encode()


def check_exports():
    from io import BytesIO
    from zipfile import ZipFile
    from xml.etree import ElementTree as ET
    data = tail_fixture()
    for key, expected in (("A", 62), ("B", 64)):
        for target in ("smf@0", "smf@1", worker.DAW, *worker.arrangement.TARGETS):
            opts = dict(compSelections={"solo": key}, includeEventEnds=True)
            if target == worker.DAW:
                opts["profile"] = "score-daw-v1"
            elif target in worker.arrangement.TARGETS:
                opts.update(profile="voices-v1", parts="lead")
            request = dict(source=worker.CORE, target=target, trackIds=["lead"], options=opts)
            meta, out = worker.prepare(request, data)
            assert meta["report"]["compSelections"][0]["selectedCompId"] == key
            if target == worker.DAW:
                with ZipFile(BytesIO(out)) as z:
                    root = ET.fromstring(z.read("project.xml"))
                clips = [c for c in root.iter("Clip") if c.find("Notes") is not None]
                assert [c.get("enable") for c in clips].count("false") == 3
                notes = [n for c in clips if c.get("enable") == "true" for n in c.findall("Notes/Note")]
                pitches = [int(n.get("key")) for n in notes]
            elif target.startswith("smf"):
                model = worker.midi.decode(out, int(target[-1]), worker.require)
                pitches = [bytes.fromhex(e["data"])[0] for t in model["tracks"] for e in t if e["status"] >> 4 == 9]
            else:
                pitches = [n[2] for _, notes in worker.arrangement.decode(target, out)[2] for n in notes]
            assert len(pitches) == 8 and pitches[0] == expected
    print("Two comp choices, six formats, eight active notes each")


def check():
    data = fixture()
    for target in worker.arrangement.TARGETS:
        for alternate in (False, True):
            info, out = worker.prepare(route(target, alternate), data)
            lanes = worker.arrangement.decode(target, out)[2]
            assert len(lanes) == 1
            notes = lanes[0][1]
            assert len(notes) == 8 and notes[0][2] == (64 if alternate else 62)
            assert [n[3] for n in notes[:2]] == ["あ", "お"]
            assert info["report"]["compSelections"] == [
                dict(groupId="solo", trackId="lead", savedCompId="A", selectedCompId="B" if alternate else "A")]
    print("Three formats, saved and alternate comp, eight notes without duplicated takes")


if __name__ == "__main__":
    check()
    check_exports()
