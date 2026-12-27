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
