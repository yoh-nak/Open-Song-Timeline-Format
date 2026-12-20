"""Run with the optional published OSTF SDK 1.1.27 wheel installed."""
import json
from pathlib import Path

import ostf_sdk as sdk
from check_edits import read, rejected
from note_entry import stage_note_entry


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
    print("SDK", sdk.SDK_VERSION, "entry and undo passed. Repeat attacks", attacks,
          "tied note leaves groups", sdk.read_notation_multi_measure_rests(tied.after))


if __name__ == "__main__":
    check()
