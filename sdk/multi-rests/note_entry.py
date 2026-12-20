"""Optional note-entry host for the public OSTF Python SDK 1.1.27."""
import json

import ostf_sdk as sdk
from edit_rests import RestEdit, _checked, stage_reveal
from multi_rests import inspect_rests, require


def stage_note_entry(source: bytes, report: dict, *, voice_id: str, note_id: str,
                     pitch: int, start_tick: int, end_tick_exclusive: int) -> RestEdit:
    """Open only the bars touched by one sounding note. No intermediate edits escape."""
    require(sdk.SDK_VERSION == "1.1.27", "UNSUPPORTED_SDK")
    doc, checked = _checked(source, report)
    require(checked["measures"][0]["startTick"] == 0, "UNSUPPORTED_ORIGIN")
    require(type(start_tick) is int and type(end_tick_exclusive) is int and
            0 <= start_tick < end_tick_exclusive <= checked["measures"][-1]["endTickExclusive"],
            "INVALID_TICKS")
    require(type(pitch) is int and 0 <= pitch <= 127, "INVALID_PITCH")
    require(isinstance(note_id, str) and note_id, "INVALID_NOTE_ID")
    sdk.read_notation_multi_measure_rests(source)  # Exact SDK re-entry before any reconstruction.
    touched = [m["measureId"] for m in checked["measures"]
               if m["startTick"] < end_tick_exclusive and m["endTickExclusive"] > start_tick]
    require(any(set(touched) <= set(g["measureIds"]) for g in checked["saved"]), "OUTSIDE_GROUP")
    n = doc["notation"]
    voices = [v["id"] for v in n["voices"]]
    require(voice_id in voices, "UNKNOWN_VOICE")
    track = voices.index(voice_id)
    lines = [[sdk.CoreNotePlacement(a["id"], a["start"], a["start"] + a["duration"], a["pitch"])
              for a in t["clips"][0]["notes"]] for t in doc["tracks"]]
    require(all(a.id != note_id for line in lines for a in line), "DUPLICATE_NOTE_ID")
    lines[track].append(sdk.CoreNotePlacement(note_id, start_tick, end_tick_exclusive, pitch))
    opened = stage_reveal(source, checked, touched).after
    count = len(n["measures"])
    if len(n["staves"]) == 2:
        defaults = {v["id"]: v["defaultStaffId"] for v in n["voices"]}
        crossed = [e["id"][len("event:"):-2] for e in n["events"]
                   if e["kind"] == "note" and "grace" not in e and e["id"].endswith(":0")
                   and e["staffId"] != defaults[e["voiceId"]]]
        candidate = sdk.stage_piano_score(count, lines[0], lines[1], crossed, opened)
    else:
        candidate = sdk.stage_notation_melody(count, lines[0], opened, allow_chords=True,
                                              lower_voice=lines[1] if len(lines) == 2 else None)
    after = candidate.copy_bytes()
    sdk.read_notation_multi_measure_rests(after)
    require(inspect_rests(after, origin_tick=0)["saved"] ==
            inspect_rests(opened, origin_tick=0)["saved"], "GROUP_MISMATCH")

    # Compare all non-target data, including other voices, surviving rests and visit ranges.
    before_doc, after_doc = json.loads(opened), json.loads(after)
    notes = after_doc["tracks"][track]["clips"][0]["notes"]
    expected = dict(id=note_id, start=start_tick, duration=end_tick_exclusive-start_tick, pitch=pitch)
    require(notes.count(expected) == 1, "PLAYBACK_MISMATCH")
    notes.remove(expected)
    written = after_doc["notation"]
    new_ids = {e["id"] for e in written["events"] if e["voiceId"] == voice_id
               and e["measureId"] in touched and e["kind"] == "note"}
    require(new_ids, "MISSING_WRITTEN_NOTE")
    written["spans"] = [s for s in written["spans"]
                        if not (s["kind"] == "tie" and s["start"].get("eventId") in new_ids
                                and s["end"].get("eventId") in new_ids)]
    for score in (before_doc, after_doc):
        notation = score["notation"]
        notation["events"] = [e for e in notation["events"]
                              if e["voiceId"] != voice_id or e["measureId"] not in touched]
    require(before_doc == after_doc, "UNRELATED_CHANGE")
    return RestEdit(source, after)
