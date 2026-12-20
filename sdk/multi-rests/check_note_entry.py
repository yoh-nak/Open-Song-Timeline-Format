"""Run with the optional published OSTF SDK 1.1.27 wheel installed."""
import json
from pathlib import Path

import ostf_sdk as sdk
from check_edits import read, rejected
from edit_rests import stage_reveal_ticks
from note_entry import stage_note_entry, stage_note_delete, stage_note_change


def enter(source, start, end, voice="lower-voice", key="inserted"):
    return stage_note_entry(source, read(source), voice_id=voice, note_id=key,
                            pitch=55, start_tick=start, end_tick_exclusive=end)


def check():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    source = (Path(__file__).resolve().parent / "preview.ostf").read_bytes()
    original = json.loads(source)
    middle = enter(source, 12960, 13440)
    assert middle.undo(middle.after) == source and middle.redo(source) == middle.after
    assert sdk.read_notation_multi_measure_rests(middle.after) == ((1, 3), (3, 5), (5, 7))
    assert json.loads(middle.after)["performancePlans"] == original["performancePlans"]
    assert json.loads(middle.after)["tracks"][1]["clips"][0]["notes"] == [
        {"id": "low", "start": 10080, "duration": 1440, "pitch": 48},
        {"id": "inserted", "start": 12960, "duration": 480, "pitch": 55}]
    # 480 ticks of pickup, then two repeated measures. Only one Core onset.
    repeated = enter(source, 480, 960, "voice")
    visits = original["performancePlans"][0]["visits"]
    cursor, attacks = 0, []
    for visit in visits:
        segment = visit["sourceRange"]
        for note in json.loads(repeated.after)["tracks"][0]["clips"][0]["notes"]:
            if segment["start"] <= note["start"] < segment["start"] + segment["duration"]:
                attacks.append(cursor + note["start"] - segment["start"])
        cursor += segment["duration"]
    assert attacks == [480, 7200]

    # Seven silent bars for a two-sided split and an exact bar-end exclusion.
    piano = sdk.stage_piano_score(8, [sdk.CoreNotePlacement("cross", 0, 480, 64)], [], ["cross"]).copy_bytes()
    grouped = sdk.stage_notation_multi_measure_rests(piano, [(1, 8)]).copy_bytes()
    single = enter(grouped, 9120, 9600)
    assert sdk.read_notation_multi_measure_rests(single.after) == ((1, 4), (5, 8))
    tied = enter(grouped, 9120, 10080)
    assert sdk.read_notation_multi_measure_rests(tied.after) == ((1, 4), (6, 8))
    notation = json.loads(tied.after)["notation"]
    assert len([s for s in notation["spans"] if s["kind"] == "tie"]) == 1
    assert len(json.loads(tied.after)["tracks"][1]["clips"][0]["notes"]) == 1
    assert tied.undo(tied.after) == grouped
    rejected("OUTSIDE_GROUP", lambda: enter(source, 4080, 4560))
    rejected("OUTSIDE_GROUP", lambda: enter(source, 10080, 10560))
    rejected("UNKNOWN_VOICE", lambda: enter(source, 480, 960, "missing"))
    rejected("DUPLICATE_NOTE_ID", lambda: enter(source, 480, 960, key="low"))
    rejected("INVALID_TICKS", lambda: enter(source, 960, 960))
    try:
        enter(source, 481, 960)
    except sdk.SdkError as err:
        assert err.diagnostic.code == "SDK.INVALID_ARGUMENT"
    else:
        raise AssertionError("Off-grid note accepted")
    # Reopen the saved bytes without relying on the entry history.
    def erase(data, ids=None, voice="lower-voice", key="inserted"):
        return stage_note_delete(data, read(data), voice_id=voice, note_id=key, regroup=ids)

    bars = [f"bar:{i}" for i in range(1, 8)]
    ungrouped = erase(tied.after)
    assert sdk.read_notation_multi_measure_rests(ungrouped.after) == ((1, 4), (6, 8))
    assert not [s for s in json.loads(ungrouped.after)["notation"]["spans"] if s["kind"] == "tie"]
    restored = erase(tied.after, bars)
    assert restored.after == grouped
    assert restored.undo(restored.after) == tied.after and restored.redo(tied.after) == grouped
    assert erase(middle.after, ["bar:8", "bar:9", "bar:10"]).after == source
    assert erase(repeated.after, ["bar:1", "bar:2"], "voice").after == source
    rejected("PARTIAL_GROUP", lambda: erase(tied.after, bars[1:]))
    rejected("OUTSIDE_SELECTION", lambda: erase(tied.after, bars[:3]))
    rejected("NOTE_NOT_IN_VOICE", lambda: erase(tied.after, voice="voice"))
    rejected("STALE_SOURCE", lambda: stage_note_delete(tied.after, read(grouped),
             voice_id="lower-voice", note_id="inserted"))
    chord = sdk.stage_notation_melody(3, [sdk.CoreNotePlacement("a", 0, 480, 60),
        sdk.CoreNotePlacement("b", 0, 480, 64)], allow_chords=True).copy_bytes()
    remaining = erase(chord, ["bar:0", "bar:1", "bar:2"], "voice", "a").after
    assert json.loads(remaining)["tracks"][0]["clips"][0]["notes"] == [
        {"id": "b", "start": 0, "duration": 480, "pitch": 64}]
    assert sdk.read_notation_multi_measure_rests(remaining) == ((1, 3),)
    dual = sdk.stage_notation_melody(5, [sdk.CoreNotePlacement("high", 3840, 4320, 72)],
        lower_voice=[sdk.CoreNotePlacement("bass", 3840, 4320, 43)]).copy_bytes()
    selected = [f"bar:{i}" for i in range(5)]
    bass_only = erase(dual, selected, "voice", "high")
    assert sdk.read_notation_multi_measure_rests(bass_only.after) == ((0, 2), (3, 5))
    assert json.loads(bass_only.after)["tracks"][1] == json.loads(dual)["tracks"][1]
    silent = erase(bass_only.after, selected, key="bass")
    assert sdk.read_notation_multi_measure_rests(silent.after) == ((0, 5),)
    assert bass_only.undo(silent.undo(silent.after)) == dual
    marked = sdk.stage_notation_marks(middle.after, [("inserted", "p")], []).copy_bytes()
    rejected("DEPENDENT_NOTATION", lambda: erase(marked))
    def change(data, key="low", voice="lower-voice", **kwargs):
        return stage_note_change(data, read(data), voice_id=voice, note_id=key, **kwargs)

    longer = change(source, pitch=50, end_tick_exclusive=12000)
    updated = json.loads(longer.after)
    assert updated["performancePlans"] == original["performancePlans"]
    assert updated["tracks"][1]["clips"][0]["notes"] == [
        dict(id="low", start=10080, duration=1920, pitch=50)]
    assert len([s for s in updated["notation"]["spans"] if s["kind"] == "tie"]) == 1
    assert sdk.read_notation_multi_measure_rests(longer.after) == ((1, 3), (3, 5), (5, 7), (9, 11))
    assert longer.undo(longer.after) == source and longer.redo(source) == longer.after
    assert change(longer.after, pitch=48, end_tick_exclusive=11520,
                  regroup=[f"bar:{i}" for i in range(7, 11)]).after == source
    repitched = change(marked, "inserted", pitch=56)
    assert json.loads(repitched.after)["notation"]["marks"] == json.loads(marked)["notation"]["marks"]
    assert repitched.undo(repitched.after) == marked
    assert change(longer.after, end_tick_exclusive=11520).after == change(
        stage_reveal_ticks(source, read(source), 11520, 12000).after, pitch=50).after
    assert change(chord, "a", "voice", pitch=62).after != chord
    rejected("DUPLICATE_PITCH", lambda: change(chord, "a", "voice", pitch=64))
    rejected("CHORD_DURATION", lambda: change(chord, "a", "voice", end_tick_exclusive=960))
    rejected("PLAYBACK_BOUNDARY", lambda: change(repeated.after, "inserted", "voice", end_tick_exclusive=7440))
    rejected("NOTE_OVERLAP", lambda: change(middle.after, end_tick_exclusive=13200))
    rejected("INVALID_PITCH", lambda: change(source, pitch=True))
    rejected("INVALID_TICKS", lambda: change(source, end_tick_exclusive=10080))
    rejected("UNCHANGED_NOTE", lambda: change(source, pitch=48))
    rejected("STALE_SOURCE", lambda: stage_note_change(source, read(longer.after),
             voice_id="lower-voice", note_id="low", pitch=60))
    print("Change: resize, repitch, tie, regroup, protected boundaries and undo passed.")
    print("Delete: tied and repeated notes, chords, two voices, protected dynamics and exact undo passed.")
    print("SDK", sdk.SDK_VERSION, "entry and undo passed. Repeat attacks", attacks,
          "tied note leaves groups", sdk.read_notation_multi_measure_rests(tied.after))


if __name__ == "__main__":
    check()
