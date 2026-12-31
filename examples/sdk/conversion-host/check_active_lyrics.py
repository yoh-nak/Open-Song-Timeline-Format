"""Check lyric positions when a disabled note is inside an alignment."""
import json
from pathlib import Path
from ostf_sdk import conversion_worker as worker


def fixture(paired=True):
    root = Path(__file__).resolve().parent
    source = json.loads((root / "cases.json").read_bytes())["source"]
    score = json.loads((root / source).read_bytes())
    links = score["lyrics"]["alignments"]
    first, middle, last = links[:3]
    first["noteIds"] = last["noteIds"] + first["noteIds"] + middle["noteIds"]
    if paired:
        first["unitIds"] += middle["unitIds"] + last["unitIds"]
    del links[1:3]
    score["tracks"][0]["clips"][0]["notes"][1]["enabled"] = False
    return json.dumps(score, ensure_ascii=False).encode()


def clipped(paired=True):
    """Declared order is lead2, lead0, lead1. Only lead1 is in the muted clip."""
    score = json.loads(fixture(paired))
    clips = score["tracks"][0]["clips"]
    note = clips[0]["notes"].pop(1)
    del note["enabled"]
    clips.append(dict(id="muted", enabled=False, start=0, duration=clips[0]["duration"], notes=[note]))
    return json.dumps(score, ensure_ascii=False).encode()


def clip_options():
    return dict(profile="voices-v1", parts="lead", activeLyrics=True, disabledClipLyrics=True)


def trigger(paired=True, index=1, enabled=True):
    score = json.loads(fixture(paired))
    del score["lyrics"]["alignments"][0]["voiceId"]
    notes = score["tracks"][0]["clips"][0]["notes"]
    notes[1]["enabled"] = True
    notes[index].update(pitchRole="fixedTrigger", enabled=enabled)
    return json.dumps(score, ensure_ascii=False).encode()


def check_triggers():
    opts = dict(profile="voices-v1", parts="lead", activeLyrics=True, fixedTriggerLyrics=True)
    for paired, index, enabled, expected in (
            (True, 1, True, ["あ", "mi"]), (False, 1, True, ["あ", "-"]),
            (False, 0, True, ["-", "-"]), (False, 0, False, ["あ", "-"])):
        data = trigger(paired, index, enabled)
        for target in worker.arrangement.TARGETS:
            route = dict(source=worker.CORE, target=target, options=opts)
            meta, payload = worker.prepare(route, data)
            events = worker.arrangement.decode(target, payload)[2][0][1]
            assert len(events) == 7 and [e[3] for e in events[:2]] == expected
            assert meta["report"]["fixedTriggerLyricLinks"] == 1
            assert dict(code="FIXED_TRIGGER_LYRICS", path="/lyrics/alignments/0") in meta["warnings"]


def check():
    for paired in (True, False):
        data = fixture(paired)
        for target in ("svp@113", "vsqx@4", "ustx@0.6"):
            route = dict(source=worker.CORE, target=target,
                         options=dict(profile="voices-v1", parts="lead", activeLyrics=True))
            meta, payload = worker.prepare(route, data)
            events = worker.arrangement.decode(target, payload)[2][0][1]
            assert len(events) == 7 and [e[3] for e in events[:2]] == ["あ", "mi" if paired else "-"]
            assert meta["report"]["filteredLyricLinks"] == 1
            assert dict(code="INACTIVE_LYRIC_NOTES", path="/lyrics/alignments/0") in meta["warnings"]
    print("Three voice formats matched paired syllables and a held lyric across an inactive note")


if __name__ == "__main__":
    check()
    check_triggers()
