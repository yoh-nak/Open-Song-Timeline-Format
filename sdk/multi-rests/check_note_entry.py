"""Run with the optional published OSTF SDK 1.1.27 wheel installed."""
import json
from pathlib import Path

import ostf_sdk as sdk
from check_edits import read, rejected
from edit_rests import stage_reveal_ticks
from note_entry import (stage_note_entry, stage_note_delete, stage_note_change,
                        stage_chord_change, stage_chord_add, stage_chord_delete, stage_chord_transpose,
                        stage_chord_revoice, stage_note_move, stage_note_copy, stage_phrase_copy, stage_phrase_move,
                        stage_phrase_delete, stage_phrase_stretch, stage_phrase_transpose,
                        inspect_phrase_visits, inspect_playhead, stage_phrase_quantize)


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
    def played_attacks(data):
        cursor, attacks = 0, []
        for visit in data["performancePlans"][0]["visits"]:
            segment = visit["sourceRange"]
            for note in data["tracks"][0]["clips"][0]["notes"]:
                if segment["start"] <= note["start"] < segment["start"] + segment["duration"]:
                    attacks.append(cursor + note["start"] - segment["start"])
            cursor += segment["duration"]
        return attacks

    assert played_attacks(json.loads(repeated.after)) == [480, 7200]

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
    for end in (960, 4320, 7200):
        edit = change(repeated.after, "inserted", "voice", pitch=57, end_tick_exclusive=end)
        result = json.loads(edit.after)
        assert result["performancePlans"] == original["performancePlans"]
        assert played_attacks(result) == [480, 7200]
        attack, = result["tracks"][0]["clips"][0]["notes"]
        assert attack == dict(id="inserted", pitch=57, start=480, duration=end-480)
        assert edit.undo(edit.after) == repeated.after

    def harmony(data, key="e", **kwargs):
        return stage_chord_change(data, read(data), voice_id="voice", note_id=key, **kwargs)

    triad = sdk.stage_notation_melody(6, [
        sdk.CoreNotePlacement(key, 1440, 1920, pitch)
        for key, pitch in zip("ceg", (60, 64, 67))] + [sdk.CoreNotePlacement("next", 9600, 10080, 72)],
        lower_voice=[sdk.CoreNotePlacement("bass", 1440, 1920, 48)], allow_chords=True).copy_bytes()
    saved = sdk.stage_notation_multi_measure_rests(triad, [(1, 5)]).copy_bytes()
    extended = harmony(saved, semitones=2, end_tick_exclusive=2400)
    result = json.loads(extended.after)
    assert result["tracks"][1] == json.loads(saved)["tracks"][1]
    assert result["tracks"][0]["clips"][0]["notes"] == [
        dict(id=k, pitch=p, start=1440, duration=960) for k, p in zip("ceg", (62, 66, 69))
    ] + [dict(id="next", pitch=72, start=9600, duration=480)]
    ties = [s for s in result["notation"]["spans"] if s["kind"] == "tie"]
    assert len(ties) == 3
    assert {(s["start"]["eventId"], s["end"]["eventId"]) for s in ties} == {
        (f"event:{key}:0", f"event:{key}:1") for key in "ceg"}
    assert sdk.read_notation_multi_measure_rests(extended.after) == ((2, 5),)
    assert extended.undo(extended.after) == saved and extended.redo(saved) == extended.after
    assert harmony(extended.after, "g", semitones=-2, end_tick_exclusive=1920,
                   regroup=[f"bar:{i}" for i in range(5)]).after == saved
    assert harmony(saved, semitones=4).after == harmony(saved, "c", semitones=4).after
    rejected("INVALID_PITCH", lambda: harmony(saved, semitones=61))
    rejected("INVALID_SEMITONES", lambda: harmony(saved, semitones=True))
    rejected("NOT_A_CHORD", lambda: harmony(saved, "next", semitones=2))
    rejected("NOTE_OVERLAP", lambda: harmony(saved, end_tick_exclusive=9840))
    rejected("UNCHANGED_NOTE", lambda: harmony(saved))
    loop = sdk.stage_notation_repeats(triad, [(0, 2, 2)]).copy_bytes()
    boundary = harmony(loop, end_tick_exclusive=3840)
    assert played_attacks(json.loads(boundary.after)) == [1440]*3 + [5280]*3 + [13440]
    assert json.loads(boundary.after)["performancePlans"] == json.loads(loop)["performancePlans"]
    rejected("PLAYBACK_BOUNDARY", lambda: harmony(loop, end_tick_exclusive=4080))
    rejected("STALE_SOURCE", lambda: stage_chord_change(extended.after, read(saved),
             voice_id="voice", note_id="c", semitones=1))
    def add(data, key, new_id, pitch, voice="voice"):
        return stage_chord_add(data, read(data), voice_id=voice, note_id=key,
                               new_note_id=new_id, pitch=pitch)

    crossed = add(grouped, "cross", "partner", 67)
    written = [e for e in json.loads(crossed.after)["notation"]["events"] if e["kind"] == "note"]
    assert len(written) == 2 and written[0]["staffId"] == written[1]["staffId"]
    assert all(e["voiceId"] == "voice" for e in written)
    assert erase(crossed.after, voice="voice", key="partner").after == grouped
    pair = add(longer.after, "low", "third", 54, "lower-voice")
    pair_doc = json.loads(pair.after)
    assert len([s for s in pair_doc["notation"]["spans"] if s["kind"] == "tie"]) == 2
    assert dict(id="third", start=10080, duration=1920, pitch=54) in pair_doc["tracks"][1]["clips"][0]["notes"]
    assert pair.undo(pair.after) == longer.after and pair.redo(longer.after) == pair.after
    assert erase(pair.after, key="third").after == longer.after
    assert erase(add(marked, "inserted", "below", 50, "lower-voice").after, key="below").after == marked
    fourth = add(boundary.after, "e", "seventh", 71)
    assert played_attacks(json.loads(fourth.after)) == [1440]*4 + [5280]*4 + [13440]
    assert erase(fourth.after, voice="voice", key="seventh").after == boundary.after
    rejected("DUPLICATE_NOTE_ID", lambda: add(saved, "e", "bass", 71))
    rejected("DUPLICATE_PITCH", lambda: add(saved, "e", "again", 60))
    rejected("INVALID_PITCH", lambda: add(saved, "e", "bad", True))
    rejected("NOTE_NOT_IN_VOICE", lambda: add(saved, "bass", "bad", 60))
    rejected("STALE_SOURCE", lambda: stage_chord_add(saved, read(triad), voice_id="voice",
             note_id="e", new_note_id="seventh", pitch=71))

    # Build to the limit one member at a time, then cross two barlines.
    one = sdk.stage_notation_melody(6, [sdk.CoreNotePlacement("n0", 1440, 1920, 48)]).copy_bytes()
    full = sdk.stage_notation_multi_measure_rests(one, [(1, 6)]).copy_bytes()
    for i in range(1, 8):
        full = add(full, "n0", f"n{i}", 48 + 2*i).after
    rejected("CHORD_FULL", lambda: add(full, "n0", "n8", 64))
    wide = harmony(full, "n4", semitones=12, end_tick_exclusive=4320)
    data = json.loads(wide.after)
    assert len(data["tracks"][0]["clips"][0]["notes"]) == 8
    assert len([s for s in data["notation"]["spans"] if s["kind"] == "tie"]) == 16
    assert sdk.read_notation_multi_measure_rests(wide.after) == ((3, 6),)
    assert wide.undo(wide.after) == full
    assert harmony(wide.after, "n0", semitones=-12, end_tick_exclusive=1920,
                   regroup=[f"bar:{i}" for i in range(6)]).after == full
    def remove(data, ids, regroup=None):
        return stage_chord_delete(data, read(data), voice_id="voice", note_ids=ids, regroup=regroup)

    root = sdk.stage_notation_melody(6, [sdk.CoreNotePlacement("root", 1440, 4320, 60)]).copy_bytes()
    root = sdk.stage_notation_multi_measure_rests(root, [(3, 6)]).copy_bytes()
    third = add(root, "root", "third", 64)
    fifth = add(third.after, "third", "fifth", 67)
    assert third.undo(fifth.undo(fifth.after)) == root
    assert fifth.redo(third.redo(root)) == fifth.after
    without_third = erase(fifth.after, voice="voice", key="third")
    assert erase(without_third.after, voice="voice", key="fifth").after == root
    partial = remove(fifth.after, ["third", "fifth"])
    assert partial.after == root == remove(fifth.after, ["fifth", "third"]).after
    assert partial.undo(root) == fifth.after and partial.redo(fifth.after) == root
    marked_root = sdk.stage_notation_marks(fifth.after, [("root", "p")], []).copy_bytes()
    assert remove(marked_root, ["third", "fifth"]).after == sdk.stage_notation_marks(
        root, [("root", "p")], []).copy_bytes()
    rejected("DEPENDENT_NOTATION", lambda: remove(marked_root, ["third", "root"]))
    all_keys = ["root", "third", "fifth"]
    assert sdk.read_notation_multi_measure_rests(remove(fifth.after, all_keys).after) == ((3, 6),)
    silent = remove(fifth.after, all_keys, [f"bar:{i}" for i in range(6)])
    assert sdk.read_notation_multi_measure_rests(silent.after) == ((0, 6),)
    assert not json.loads(silent.after)["tracks"][0]["clips"][0]["notes"]
    assert silent.undo(silent.after) == fifth.after
    two = remove(fourth.after, ["e", "seventh"])
    assert played_attacks(json.loads(two.after)) == [1440]*2 + [5280]*2 + [13440]
    assert json.loads(two.after)["tracks"][1] == json.loads(fourth.after)["tracks"][1]
    upper_silent = remove(saved, ["c", "e", "g"], [f"bar:{i}" for i in range(5)])
    assert sdk.read_notation_multi_measure_rests(upper_silent.after) == ((1, 5),)
    assert json.loads(upper_silent.after)["tracks"][1] == json.loads(saved)["tracks"][1]
    assert upper_silent.undo(upper_silent.after) == saved
    rejected("OUTSIDE_SELECTION", lambda: remove(fifth.after, all_keys, ["bar:0", "bar:1"]))
    rejected("DIFFERENT_CHORDS", lambda: remove(saved, ["c", "next"]))
    rejected("NOTE_NOT_IN_VOICE", lambda: remove(saved, ["e", "bass"]))
    rejected("DUPLICATE_SELECTION", lambda: remove(saved, ["e", "e"]))
    rejected("INVALID_SELECTION", lambda: remove(saved, ["e"]))
    rejected("INVALID_NOTE_ID", lambda: remove(saved, ["e", None]))
    rejected("STALE_SOURCE", lambda: stage_chord_delete(saved, read(triad), voice_id="voice",
             note_ids=["c", "e"]))
    ids = [f"n{i}" for i in range(8)]
    eight = harmony(wide.after, "n4", semitones=-12).after
    for size in (7, 8):
        deletion = remove(eight, ids[:size], [f"bar:{i}" for i in range(6)])
        score = json.loads(deletion.after)
        survivor = [dict(id="n7", pitch=62, start=1440, duration=2880)] if size == 7 else []
        assert score["tracks"][0]["clips"][0]["notes"] == survivor
        assert len([s for s in score["notation"]["spans"] if s["kind"] == "tie"]) == 2*(8-size)
        assert sdk.read_notation_multi_measure_rests(deletion.after) == ((3 if size == 7 else 0, 6),)
        assert deletion.undo(deletion.after) == eight and deletion.redo(eight) == deletion.after

    def shift(data, keys, steps):
        return stage_chord_transpose(data, read(data), voice_id="voice", note_ids=keys, semitones=steps)

    upper = ["third", "fifth"]
    shifted = shift(marked_root, upper, 3)  # E moves to G as G moves to A-sharp.
    moved = json.loads(shifted.after)
    assert {n["id"]: n["pitch"] for n in moved["tracks"][0]["clips"][0]["notes"]} == {
        "root": 60, "third": 67, "fifth": 70}
    written_pitches = {e["id"]: e["writtenPitch"] for e in moved["notation"]["events"]
                       if e["kind"] == "note"}
    assert written_pitches == {
        f"event:{key}:{part}": dict(step=step, octave=4, alter=dict(numerator=alter, denominator=1))
        for key, step, alter in [("root", "C", 0), ("third", "G", 0), ("fifth", "A", 1)]
        for part in range(3)}
    assert moved["notation"]["marks"] == json.loads(marked_root)["notation"]["marks"]
    assert moved["notation"]["spans"] == json.loads(marked_root)["notation"]["spans"]
    assert sdk.read_notation_multi_measure_rests(shifted.after) == ((3, 6),)
    assert shift(marked_root, upper[::-1], 3).after == shifted.after
    assert shift(shifted.after, upper, -3).after == marked_root
    assert shifted.undo(shifted.after) == marked_root and shifted.redo(marked_root) == shifted.after
    assert shift(eight, ids, 12).after == wide.after
    moved_mark = shift(marked_root, ["root", "third"], -1)
    assert json.loads(moved_mark.after)["notation"]["marks"] == moved["notation"]["marks"]
    assert moved_mark.undo(moved_mark.after) == marked_root
    repeated_shift = json.loads(shift(fourth.after, ["e", "g"], 1).after)
    assert played_attacks(repeated_shift) == [1440]*4 + [5280]*4 + [13440]
    assert repeated_shift["tracks"][1] == json.loads(fourth.after)["tracks"][1]
    rejected("DUPLICATE_PITCH", lambda: shift(marked_root, upper[::-1], -4))
    rejected("INVALID_PITCH", lambda: shift(marked_root, upper, 61))
    rejected("INVALID_SEMITONES", lambda: shift(marked_root, upper, True))
    rejected("UNCHANGED_NOTE", lambda: shift(marked_root, upper, 0))
    rejected("DIFFERENT_CHORDS", lambda: shift(saved, ["c", "next"], 1))
    rejected("NOTE_NOT_IN_VOICE", lambda: shift(saved, ["c", "bass"], 1))
    rejected("DUPLICATE_SELECTION", lambda: shift(saved, ["e", "e"], 1))
    rejected("INVALID_SELECTION", lambda: shift(saved, ["e"], 1))
    rejected("STALE_SOURCE", lambda: stage_chord_transpose(shifted.after, read(marked_root),
             voice_id="voice", note_ids=upper, semitones=1))
    def revoice(data, pitches):
        return stage_chord_revoice(data, read(data), voice_id="voice", pitches=pitches)

    def by_id(data):
        return sorted(json.loads(data)["notation"]["spans"], key=lambda span: span["id"])

    for delta in (-64, 60):
        edge = shift(marked_root, upper, delta)
        assert edge.after == revoice(marked_root, {"third": 64+delta, "fifth": 67+delta}).after
        assert by_id(edge.after) == by_id(marked_root)
        assert shift(edge.after, upper, -delta).after == marked_root
        assert edge.undo(edge.after) == marked_root
    rejected("INVALID_PITCH", lambda: shift(marked_root, upper, -65))

    # C-E-G becomes A-E-F. The root crosses the stationary E and the moving fifth.
    voicing = revoice(marked_root, {"root": 69, "fifth": 65})
    result = json.loads(voicing.after)
    assert {a["id"]: a["pitch"] for a in result["tracks"][0]["clips"][0]["notes"]} == {
        "root": 69, "third": 64, "fifth": 65}
    assert {e["id"]: e["writtenPitch"]["step"] for e in result["notation"]["events"]
            if e["kind"] == "note"} == {
        f"event:{key}:{part}": step for key, step in zip(all_keys, "AEF") for part in range(3)}
    assert result["notation"]["marks"] == json.loads(marked_root)["notation"]["marks"]
    assert by_id(voicing.after) == by_id(marked_root)
    assert revoice(marked_root, {"fifth": 65, "root": 69}).after == voicing.after
    assert revoice(voicing.after, {"root": 60, "fifth": 67}).after == marked_root
    assert voicing.undo(voicing.after) == marked_root and voicing.redo(marked_root) == voicing.after
    swap = revoice(marked_root, {"root": 67, "fifth": 60})
    assert by_id(swap.after) == by_id(marked_root)
    assert revoice(swap.after, {"root": 60, "fifth": 67}).after == marked_root
    repeated_voicing = json.loads(revoice(fourth.after, {"e": 63, "seventh": 70}).after)
    assert played_attacks(repeated_voicing) == [1440]*4 + [5280]*4 + [13440]
    assert repeated_voicing["tracks"][1] == json.loads(fourth.after)["tracks"][1]
    rejected("DUPLICATE_PITCH", lambda: revoice(saved, {"c": 62, "e": 62}))
    rejected("DUPLICATE_PITCH", lambda: revoice(saved, {"c": 62, "e": 67}))
    rejected("INVALID_PITCH", lambda: revoice(saved, {"c": True, "e": 62}))
    rejected("INVALID_PITCH", lambda: revoice(saved, {"c": 0, "e": 128}))
    rejected("INVALID_SELECTION", lambda: revoice(saved, {"c": 60}))
    rejected("UNCHANGED_NOTE", lambda: revoice(saved, {"c": 60, "e": 64}))
    rejected("DIFFERENT_CHORDS", lambda: revoice(saved, {"c": 61, "next": 72}))
    rejected("NOTE_NOT_IN_VOICE", lambda: revoice(saved, {"c": 61, "bass": 52}))
    rejected("STALE_SOURCE", lambda: stage_chord_revoice(saved, read(triad), voice_id="voice",
             pitches={"c": 62, "e": 66}))
    cycle = {key: 48 + 2*((i+1) % 8) for i, key in enumerate(ids)}
    rotated = revoice(eight, cycle)
    assert by_id(rotated.after) == by_id(eight)
    assert revoice(eight, dict(reversed(list(cycle.items())))).after == rotated.after
    assert revoice(rotated.after, {key: 48 + 2*i for i, key in enumerate(ids)}).after == eight
    assert rotated.undo(rotated.after) == eight and rotated.redo(eight) == rotated.after

    def move(data, key, tick, voice="voice", regroup=None):
        return stage_note_move(data, read(data), voice_id=voice, note_id=key,
                               start_tick=tick, regroup=regroup)

    # One selected member moves all three notes. The simultaneous bass stays put.
    delayed = move(saved, "e", 3600)
    score = json.loads(delayed.after)
    assert score["tracks"][1] == json.loads(saved)["tracks"][1]
    assert score["tracks"][0]["clips"][0]["notes"] == [
        dict(id=k, pitch=p, start=3600, duration=480) for k, p in zip("ceg", (60, 64, 67))
    ] + [dict(id="next", pitch=72, start=9600, duration=480)]
    assert len([s for s in score["notation"]["spans"] if s["kind"] == "tie"]) == 3
    assert sdk.read_notation_multi_measure_rests(delayed.after) == ((3, 5),)
    assert delayed.undo(delayed.after) == saved and delayed.redo(saved) == delayed.after
    assert move(delayed.after, "g", 1440, regroup=[f"bar:{i}" for i in range(5)]).after == saved
    assert sdk.read_notation_multi_measure_rests(move(saved, "c", 3360).after) == ((2, 5),)
    adjacent = move(saved, "g", 9120)
    assert adjacent.after == move(saved, "c", 9120).after
    assert adjacent.undo(adjacent.after) == saved
    moved_repeat = move(repeated.after, "inserted", 960)
    assert played_attacks(json.loads(moved_repeat.after)) == [960, 7680]
    assert json.loads(moved_repeat.after)["performancePlans"] == original["performancePlans"]
    assert move(moved_repeat.after, "inserted", 480).after == repeated.after
    meter = move(repeated.after, "inserted", 4080)
    assert played_attacks(json.loads(meter.after)) == [4080, 10800]
    assert len([s for s in json.loads(meter.after)["notation"]["spans"] if s["kind"] == "tie"]) == 1
    assert meter.undo(meter.after) == repeated.after
    rejected("OUTSIDE_SELECTION", lambda: move(saved, "e", 3600, regroup=["bar:1", "bar:2"]))
    marked_move = move(marked, "inserted", 13440, "lower-voice")
    assert json.loads(marked_move.after)["notation"]["marks"] == json.loads(marked)["notation"]["marks"]
    rejected("PLAYBACK_BOUNDARY", lambda: move(repeated.after, "inserted", 7200))
    rejected("PLAYBACK_BOUNDARY", lambda: move(repeated.after, "inserted", 0))
    rejected("NOTE_OVERLAP", lambda: move(saved, "c", 9360))
    rejected("NOTE_OVERLAP", lambda: move(saved, "e", 9600))
    rejected("UNCHANGED_NOTE", lambda: move(saved, "c", 1440))
    for tick in (-1, True, 11520):
        rejected("INVALID_TICKS", lambda: move(saved, "e", tick))
    rejected("STALE_SOURCE", lambda: stage_note_move(saved, read(triad), voice_id="voice",
             note_id="e", start_tick=3600))
    six = [f"bar:{i}" for i in range(6)]
    edge = move(eight, "n4", 8640, regroup=six)
    edge_score = json.loads(edge.after)
    assert len([s for s in edge_score["notation"]["spans"] if s["kind"] == "tie"]) == 8
    assert sdk.read_notation_multi_measure_rests(edge.after) == ((0, 4),)
    assert move(edge.after, "n4", 1440, regroup=six).after == eight
    assert edge.undo(edge.after) == eight and edge.redo(eight) == edge.after
    rejected("INVALID_TICKS", lambda: move(eight, "n4", 8641, regroup=six))

    def duplicate(data, key, tick, mapping, voice="voice"):
        return stage_note_copy(data, read(data), voice_id=voice, note_id=key,
                               start_tick=tick, new_ids=mapping)

    mapping = {"c": "c2", "e": "e2", "g": "g2"}
    copied = duplicate(saved, "e", 3600, mapping)
    score = json.loads(copied.after)
    assert score["tracks"][1] == json.loads(saved)["tracks"][1]
    expected = json.loads(saved)["tracks"][0]["clips"][0]["notes"]
    assert score["tracks"][0]["clips"][0]["notes"] == expected[:3] + [
        dict(id=k, pitch=p, start=3600, duration=480) for k, p in zip(mapping.values(), (60, 64, 67))
    ] + expected[3:]
    assert {(s["start"]["eventId"], s["end"]["eventId"]) for s in score["notation"]["spans"]
            if s["kind"] == "tie"} == {(f"event:{k}:0", f"event:{k}:1") for k in mapping.values()}
    assert sdk.read_notation_multi_measure_rests(copied.after) == ((3, 5),)
    assert copied.undo(copied.after) == saved and copied.redo(saved) == copied.after
    assert remove(copied.after, list(mapping.values()), six).after == saved
    assert duplicate(saved, "g", 3600, dict(reversed(list(mapping.items())))).after == copied.after
    earlier = duplicate(saved, "next", 9120, {"next": "lead"})
    earlier_notes = json.loads(earlier.after)["tracks"][0]["clips"][0]["notes"]
    assert [a["start"] for a in earlier_notes] == [1440]*3 + [9120, 9600]
    assert earlier.undo(earlier.after) == saved
    loop_copy = duplicate(repeated.after, "inserted", 4080, {"inserted": "echo"})
    assert played_attacks(json.loads(loop_copy.after)) == [480, 4080, 7200, 10800]
    assert json.loads(loop_copy.after)["performancePlans"] == original["performancePlans"]
    marked_copy = duplicate(marked, "inserted", 13440, {"inserted": "echo"}, "lower-voice")
    assert json.loads(marked_copy.after)["notation"]["marks"] == json.loads(marked)["notation"]["marks"]
    piano_copy = duplicate(grouped, "cross", 1920, {"cross": "echo"})
    assert len({e["staffId"] for e in json.loads(piano_copy.after)["notation"]["events"]
                if e["kind"] == "note"}) == 1
    rejected("INVALID_TICKS", lambda: duplicate(saved, "e", 11041, mapping))
    rejected("INCOMPLETE_ID_MAP", lambda: duplicate(saved, "e", 3600, dict(mapping, next="extra")))
    rejected("INCOMPLETE_ID_MAP", lambda: duplicate(saved, "e", 3600, {"e": "e2"}))
    rejected("DUPLICATE_NOTE_ID", lambda: duplicate(saved, "e", 3600, dict(mapping, e="bass")))
    rejected("DUPLICATE_NOTE_ID", lambda: duplicate(saved, "e", 3600, dict(mapping, e="g2")))
    rejected("INVALID_NOTE_ID", lambda: duplicate(saved, "e", 3600, dict(mapping, e=None)))
    rejected("NOTE_OVERLAP", lambda: duplicate(saved, "e", 1680, mapping))
    rejected("NOTE_OVERLAP", lambda: duplicate(saved, "e", 9600, mapping))
    rejected("PLAYBACK_BOUNDARY", lambda: duplicate(repeated.after, "inserted", 7200, {"inserted": "x"}))
    rejected("STALE_SOURCE", lambda: stage_note_copy(saved, read(triad), voice_id="voice",
             note_id="e", start_tick=3600, new_ids=mapping))
    eight_map = {key: "copy-" + key for key in ids}
    end_copy = duplicate(eight, "n4", 8640, eight_map)
    end_doc = json.loads(end_copy.after)
    assert len(end_doc["tracks"][0]["clips"][0]["notes"]) == 16
    original_ties = [s for s in json.loads(eight)["notation"]["spans"] if s["kind"] == "tie"]
    all_ties = [s for s in end_doc["notation"]["spans"] if s["kind"] == "tie"]
    assert len(original_ties) == 16 and len(all_ties) == 24 and all(t in all_ties for t in original_ties)
    assert {(s["start"]["eventId"], s["end"]["eventId"]) for s in all_ties if s not in original_ties} == {
        (f"event:{key}:0", f"event:{key}:1") for key in eight_map.values()}
    assert remove(end_copy.after, list(eight_map.values()), six[3:]).after == eight
    rejected("INVALID_TICKS", lambda: duplicate(eight, "n4", 8641, eight_map))

    # Two leading eighths of space, a chord, a silent bar and one note.
    phrase_notes = [sdk.CoreNotePlacement(k, 480, 960, p) for k, p in zip("ceg", (60, 64, 67))]
    phrase_notes.append(sdk.CoreNotePlacement("d", 3840, 4320, 62))
    raw = sdk.stage_notation_melody(9, phrase_notes, allow_chords=True,
        lower_voice=[sdk.CoreNotePlacement("bass", 7200, 7680, 48)]).copy_bytes()
    phrase = sdk.stage_notation_multi_measure_rests(raw, [(4, 9)]).copy_bytes()
    keys = dict(mapping, d="d2")

    def paste(data, left=0, right=4800, tick=8880, names=keys):
        return stage_phrase_copy(data, read(data), voice_id="voice", source_start_tick=left,
                                 source_end_tick_exclusive=right, start_tick=tick, new_ids=names)

    pair_copy = paste(phrase)
    copied_doc = json.loads(pair_copy.after)
    assert copied_doc["tracks"][1] == json.loads(phrase)["tracks"][1]
    attacks = copied_doc["tracks"][0]["clips"][0]["notes"]
    assert attacks[:4] == json.loads(phrase)["tracks"][0]["clips"][0]["notes"]
    assert attacks[4:] == [dict(id=k, start=t, duration=480, pitch=p) for k, t, p in
        zip(keys.values(), (9360, 9360, 9360, 12720), (60, 64, 67, 62))]
    assert {(s["start"]["eventId"], s["end"]["eventId"]) for s in copied_doc["notation"]["spans"]
            if s["kind"] == "tie"} == {(f"event:{k}:0", f"event:{k}:1") for k in keys.values()}
    assert sdk.read_notation_multi_measure_rests(pair_copy.after) == ((7, 9),)
    assert pair_copy.undo(pair_copy.after) == phrase and pair_copy.redo(phrase) == pair_copy.after
    # A silent gap between copied attacks must stay grouped if at least two bars remain.
    sparse = sdk.stage_notation_melody(12, [sdk.CoreNotePlacement("a", 0, 480, 64),
        sdk.CoreNotePlacement("b", 5760, 6240, 65)]).copy_bytes()
    sparse = sdk.stage_notation_multi_measure_rests(sparse, [(4, 12)]).copy_bytes()
    spaced = paste(sparse, 0, 6240, 11520, {"a": "aa", "b": "bb"})
    assert sdk.read_notation_multi_measure_rests(spaced.after) == ((4, 6), (7, 9), (10, 12))
    assert spaced.undo(spaced.after) == sparse
    rejected("NOTE_OVERLAP", lambda: paste(phrase, tick=1920))
    rejected("STALE_SOURCE", lambda: stage_phrase_copy(phrase, read(raw), voice_id="voice",
             source_start_tick=0, source_end_tick_exclusive=4800, start_tick=8880, new_ids=keys))
    rejected("PARTIAL_NOTE", lambda: paste(phrase, left=720))
    rejected("PARTIAL_NOTE", lambda: paste(phrase, right=4080))
    rejected("EMPTY_SELECTION", lambda: paste(phrase, left=960, right=3840))
    rejected("NOTE_OVERLAP", lambda: paste(phrase, tick=0))
    rejected("INCOMPLETE_ID_MAP", lambda: paste(phrase, names=mapping))
    rejected("DUPLICATE_NOTE_ID", lambda: paste(phrase, names=dict(keys, d="bass")))
    rejected("INVALID_TICKS", lambda: paste(phrase, tick=12481))
    rejected("PLAYBACK_BOUNDARY", lambda: paste(repeated.after, 480, 960, 7200, {"inserted": "echo"}))
    def slide(data, tick, left=0, right=4800, regroup=None):
        return stage_phrase_move(data, read(data), voice_id="voice", source_start_tick=left,
                                 source_end_tick_exclusive=right, start_tick=tick, regroup=regroup)

    moved_phrase = slide(phrase, 8880)
    result = json.loads(moved_phrase.after)
    assert result["tracks"][1] == json.loads(phrase)["tracks"][1]
    assert result["tracks"][0]["clips"][0]["notes"] == [
        dict(id=k, start=t, duration=480, pitch=p)
        for k, t, p in zip("cegd", (9360, 9360, 9360, 12720), (60, 64, 67, 62))]
    assert {(s["start"]["eventId"], s["end"]["eventId"]) for s in result["notation"]["spans"]
            if s["kind"] == "tie"} == {(f"event:{k}:0", f"event:{k}:1") for k in "cegd"}
    assert sdk.read_notation_multi_measure_rests(moved_phrase.after) == ((7, 9),)
    assert moved_phrase.undo(moved_phrase.after) == phrase and moved_phrase.redo(phrase) == moved_phrase.after
    bars = [m["measureId"] for m in read(phrase)["measures"]]
    grouped = slide(phrase, 8880, regroup=bars).after
    assert sdk.read_notation_multi_measure_rests(grouped) == ((0, 3), (7, 9))
    assert slide(grouped, 0, 8880, 13680, bars).after == phrase
    nudged = slide(phrase, 240).after
    assert slide(nudged, 0, 240, 5040).after == phrase
    rejected("UNCHANGED_NOTE", lambda: slide(phrase, 0))
    rejected("NOTE_OVERLAP", lambda: slide(phrase, 2880, 0, 1920))
    rejected("PARTIAL_NOTE", lambda: slide(phrase, 240, 720))
    rejected("EMPTY_SELECTION", lambda: slide(phrase, 0, 960, 3840))
    rejected("INVALID_TICKS", lambda: slide(phrase, 12481))
    rejected("PLAYBACK_BOUNDARY", lambda: slide(repeated.after, 7200, 480, 960))
    rejected("STALE_SOURCE", lambda: stage_phrase_move(phrase, read(raw), voice_id="voice",
             source_start_tick=0, source_end_tick_exclusive=4800, start_tick=8880))
    def cut(data, left=0, right=4800, regroup=None, voice="voice"):
        return stage_phrase_delete(data, read(data), voice_id=voice, source_start_tick=left,
                                   source_end_tick_exclusive=right, regroup=regroup)

    # Removing a second, tied phrase restores the source, including its display groups.
    restored = cut(pair_copy.after, 8880, 13680, bars[4:])
    assert restored.after == phrase
    assert restored.undo(phrase) == pair_copy.after and restored.redo(pair_copy.after) == phrase
    cleared = cut(phrase, regroup=bars).after
    assert sdk.read_notation_multi_measure_rests(cleared) == ((0, 3), (4, 9))
    assert json.loads(cleared)["tracks"][1] == json.loads(phrase)["tracks"][1]
    assert not json.loads(cleared)["tracks"][0]["clips"][0]["notes"]
    assert sdk.read_notation_multi_measure_rests(cut(phrase).after) == ((4, 9),)
    bass_cut = cut(phrase, 7200, 7680, bars, "lower-voice").after
    assert json.loads(bass_cut)["tracks"][0] == json.loads(phrase)["tracks"][0]
    assert sdk.read_notation_multi_measure_rests(bass_cut) == ((3, 9),)
    single = cut(phrase, 480, 3840).after
    assert json.loads(single)["tracks"][0]["clips"][0]["notes"] == [dict(id="d", start=3840, duration=480, pitch=62)]
    rejected("DEPENDENT_NOTATION", lambda: cut(sdk.stage_notation_marks(phrase, [("d", "p")], []).copy_bytes()))
    rejected("PARTIAL_NOTE", lambda: cut(pair_copy.after, 9600, 13680))
    rejected("PARTIAL_NOTE", lambda: cut(phrase, 0, 4080))
    rejected("EMPTY_SELECTION", lambda: cut(phrase, 960, 3840))
    rejected("INVALID_TICKS", lambda: cut(phrase, False))
    rejected("INVALID_TICKS", lambda: cut(phrase, 0, 17281))
    rejected("OUTSIDE_SELECTION", lambda: cut(phrase, regroup=bars[:2]))
    rejected("PLAYBACK_BOUNDARY", lambda: cut(repeated.after, 0, 7680))
    rejected("STALE_SOURCE", lambda: stage_phrase_delete(phrase, read(raw), voice_id="voice",
             source_start_tick=0, source_end_tick_exclusive=4800))
    def stretch(data, end, left=0, right=4800, regroup=None):
        return stage_phrase_stretch(data, read(data), voice_id="voice", source_start_tick=left,
                                    source_end_tick_exclusive=right, target_end_tick_exclusive=end,
                                    regroup=regroup)

    expanded = stretch(phrase, 9600)
    doc = json.loads(expanded.after)
    assert doc["tracks"][1] == json.loads(phrase)["tracks"][1]
    assert doc["tracks"][0]["clips"][0]["notes"] == [
        dict(id=k, start=t, duration=960, pitch=p)
        for k, t, p in zip("cegd", (960, 960, 960, 7680), (60, 64, 67, 62))]
    assert sdk.read_notation_multi_measure_rests(expanded.after) == ((5, 9),)
    assert expanded.undo(expanded.after) == phrase and expanded.redo(phrase) == expanded.after
    assert stretch(expanded.after, 4800, right=9600, regroup=bars).after == phrase
    compressed = stretch(phrase, 2400).after
    assert stretch(compressed, 4800, right=2400).after == phrase
    # With the origin at tick 480, only the triad crosses a barline.
    tied_scale = stretch(phrase, 2400, 480, 960).after
    assert {(s["start"]["eventId"], s["end"]["eventId"])
            for s in json.loads(tied_scale)["notation"]["spans"] if s["kind"] == "tie"} == {
        (f"event:{k}:{i}", f"event:{k}:{i+1}") for k in "ceg" for i in (0, 1)}
    assert json.loads(tied_scale)["tracks"][0]["clips"][0]["notes"][:3] == [
        dict(id=k, start=480, duration=1920, pitch=p) for k, p in zip("ceg", (60, 64, 67))]
    assert stretch(tied_scale, 960, 480, 2400).after == phrase
    rejected("FRACTIONAL_TICK", lambda: stretch(phrase, 4801))
    rejected("FRACTIONAL_TICK", lambda: stretch(phrase, 1441, 480, 1440))
    rejected("EMPTY_SELECTION", lambda: stretch(phrase, 1920, 960, 3840))
    rejected("OUTSIDE_SELECTION", lambda: stretch(phrase, 9600, regroup=bars[:3]))
    rejected("INVALID_TICKS", lambda: stretch(phrase, None))
    rejected("INVALID_TICKS", lambda: stretch(phrase, 17281))
    rejected("UNCHANGED_NOTE", lambda: stretch(phrase, 4800))
    rejected("PARTIAL_NOTE", lambda: stretch(phrase, 7200, 720))
    rejected("NOTE_OVERLAP", lambda: stretch(phrase, 4080, right=1920))
    rejected("PLAYBACK_BOUNDARY", lambda: stretch(repeated.after, 7680, 480, 960))
    rejected("STALE_SOURCE", lambda: stage_phrase_stretch(phrase, read(raw), voice_id="voice",
             source_start_tick=0, source_end_tick_exclusive=4800, target_end_tick_exclusive=9600))
    def quantize(data, grid, left=0, right=4800, *, strength=100, swing=50):
        return stage_phrase_quantize(data, read(data), voice_id="voice", source_start_tick=left,
                                     source_end_tick_exclusive=right, grid_ticks=grid,
                                     strength_percent=strength, swing_percent=swing)

    quantized = quantize(phrase, 960)
    edited = json.loads(quantized.after)
    assert edited["tracks"][0]["clips"][0]["notes"] == [
        dict(id=key, start=tick, duration=480, pitch=pitch)
        for key, tick, pitch in zip("cegd", (960, 960, 960, 3840), (60, 64, 67, 62))]
    assert edited["tracks"][1] == json.loads(phrase)["tracks"][1]
    assert quantized.undo(quantized.after) == phrase and quantized.redo(phrase) == quantized.after
    assert quantized.after == stage_phrase_quantize(
        phrase, read(phrase), voice_id="voice", source_start_tick=0,
        source_end_tick_exclusive=4800, grid_ticks=960).after
    halfway = quantize(phrase, 1440, strength=50)
    partial = json.loads(halfway.after)
    assert partial["tracks"][0]["clips"][0]["notes"] == [
        dict(id=key, start=tick, duration=480, pitch=pitch)
        for key, tick, pitch in zip("cegd", (240, 240, 240, 4080), (60, 64, 67, 62))]
    assert partial["tracks"][1] == json.loads(phrase)["tracks"][1]
    assert halfway.undo(halfway.after) == phrase and halfway.redo(phrase) == halfway.after
    rejected("UNCHANGED_NOTE", lambda: quantize(phrase, 960, strength=0))
    for invalid in (True, -1, 101, 50.0):
        rejected("INVALID_STRENGTH", lambda: quantize(phrase, 960, strength=invalid))
    earlier = json.loads(quantize(phrase, 1440).after)
    assert [a["start"] for a in earlier["tracks"][0]["clips"][0]["notes"]] == [0, 0, 0, 4320]
    tie_source = sdk.stage_notation_melody(4, [sdk.CoreNotePlacement("tied", 1440, 2400, 60)]).copy_bytes()
    moved_tie = quantize(tie_source, 960, right=2880)
    assert json.loads(moved_tie.after)["tracks"][0]["clips"][0]["notes"] == [
        dict(id="tied", start=1920, duration=960, pitch=60)]
    assert moved_tie.undo(moved_tie.after) == tie_source
    rejected("INVALID_GRID", lambda: quantize(phrase, True))
    rejected("INVALID_GRID", lambda: quantize(phrase, 0))
    rejected("UNCHANGED_NOTE", lambda: quantize(phrase, 480))
    rejected("OUTSIDE_SELECTION", lambda: quantize(phrase, 960, 480, 960))
    rejected("NOTE_OVERLAP", lambda: quantize(phrase, 9600, right=9600))
    rejected("PARTIAL_NOTE", lambda: quantize(phrase, 960, 720))
    rejected("PLAYBACK_BOUNDARY", lambda: quantize(repeated.after, 960, right=7680))
    rejected("STALE_SOURCE", lambda: stage_phrase_quantize(phrase, read(raw), voice_id="voice",
             source_start_tick=0, source_end_tick_exclusive=4800, grid_ticks=960))

    swing_source = sdk.stage_notation_melody(4, [
        sdk.CoreNotePlacement("c", 960, 1200, 60),
        sdk.CoreNotePlacement("e", 960, 1200, 64),
        sdk.CoreNotePlacement("next", 1920, 2160, 65),
        sdk.CoreNotePlacement("offbeat", 2880, 3120, 67),
    ], allow_chords=True).copy_bytes()
    for strength, expected in ((100, [1440, 1440, 1920, 3360]), (50, [1200, 1200, 1920, 3120])):
        swung = quantize(swing_source, 960, strength=strength, swing=75)
        assert json.loads(swung.after)["tracks"][0]["clips"][0]["notes"] == [
            dict(id=key, start=tick, duration=240, pitch=pitch)
            for key, tick, pitch in zip(("c", "e", "next", "offbeat"), expected, (60, 64, 65, 67))]
        assert swung.undo(swung.after) == swing_source and swung.redo(swing_source) == swung.after
    tie_swing = sdk.stage_notation_melody(4, [sdk.CoreNotePlacement("tie", 1680, 1920, 60)]).copy_bytes()
    assert json.loads(quantize(tie_swing, 960, swing=75).after)["tracks"][0]["clips"][0]["notes"][0]["start"] == 1920
    crowded = sdk.stage_notation_melody(4, [
        sdk.CoreNotePlacement("one", 960, 1200, 60),
        sdk.CoreNotePlacement("two", 1440, 1680, 62),
    ]).copy_bytes()
    rejected("NOTE_OVERLAP", lambda: quantize(crowded, 960, swing=75))
    rejected("OUTSIDE_SELECTION", lambda: quantize(swing_source, 960, right=1440, swing=75))
    rejected("INVALID_SWING", lambda: quantize(swing_source, 1, swing=75))
    for invalid in (True, 49, 76, 66.7):
        rejected("INVALID_SWING", lambda: quantize(swing_source, 960, swing=invalid))

    def transpose(data, steps, left=0, right=4800, voice="voice"):
        return stage_phrase_transpose(data, read(data), voice_id=voice, source_start_tick=left,
                                      source_end_tick_exclusive=right, semitones=steps)

    marked_phrase = sdk.stage_notation_marks(phrase, [("d", "p")], []).copy_bytes()
    raised = transpose(marked_phrase, 2)
    changed = json.loads(raised.after)
    original = json.loads(marked_phrase)
    assert changed["tracks"][1] == original["tracks"][1]
    assert changed["tracks"][0]["clips"][0]["notes"] == [
        dict(a, pitch=a["pitch"] + 2) for a in original["tracks"][0]["clips"][0]["notes"]]
    assert sdk.read_notation_multi_measure_rests(raised.after) == ((4, 9),)
    assert transpose(raised.after, -2).after == marked_phrase
    assert raised.undo(raised.after) == marked_phrase and raised.redo(marked_phrase) == raised.after
    tied_up = transpose(moved_phrase.after, 2, 8880, 13680).after
    written = json.loads(tied_up)["notation"]
    assert written["spans"] == json.loads(moved_phrase.after)["notation"]["spans"]
    for event in written["events"]:
        if event["kind"] == "note" and event["voiceId"] == "voice":
            p = event["writtenPitch"]
            assert (p["step"], p["alter"]["numerator"], p["octave"]) == {
                "c": ("D", 0, 4), "e": ("F", 1, 4), "g": ("A", 0, 4), "d": ("E", 0, 4)
            }[event["id"].split(":")[1]]
    assert transpose(tied_up, -2, 8880, 13680).after == moved_phrase.after
    low = transpose(phrase, -48, 7200, 7680, "lower-voice").after
    assert json.loads(low)["tracks"][1]["clips"][0]["notes"][0]["pitch"] == 0
    assert json.loads(low)["tracks"][0] == json.loads(phrase)["tracks"][0]
    high = transpose(phrase, 60, 480, 3840).after
    assert [a["pitch"] for a in json.loads(high)["tracks"][0]["clips"][0]["notes"]] == [120, 124, 127, 62]
    rejected("INVALID_PITCH", lambda: transpose(phrase, 61))
    rejected("INVALID_PITCH", lambda: transpose(phrase, -61))
    rejected("INVALID_SEMITONES", lambda: transpose(phrase, True))
    rejected("UNCHANGED_NOTE", lambda: transpose(phrase, 0))
    rejected("INVALID_TICKS", lambda: transpose(phrase, 1, -1))
    rejected("EMPTY_SELECTION", lambda: transpose(phrase, 1, 960, 3840))
    rejected("PARTIAL_NOTE", lambda: transpose(moved_phrase.after, 1, 9600, 13680))
    rejected("PLAYBACK_BOUNDARY", lambda: transpose(repeated.after, 1, 0, 7680))
    rejected("STALE_SOURCE", lambda: stage_phrase_transpose(phrase, read(raw), voice_id="voice",
             source_start_tick=0, source_end_tick_exclusive=4800, semitones=2))
    def visits(data, start=0, end=15360, voice="voice", left=1440, right=3840):
        return inspect_phrase_visits(data, read(data), voice_id=voice, source_start_tick=left,
                                     source_end_tick_exclusive=right, plan_id="notation-repeat",
                                     performance_start_tick=start, performance_end_tick_exclusive=end,
                                     max_checks=100000)

    marked_loop = sdk.stage_notation_marks(fourth.after, [("e", "p")], []).copy_bytes()
    moved_loop = transpose(marked_loop, 2, 1440, 3840)
    for data, steps in [(marked_loop, 0), (moved_loop.after, 2)]:
        hits = visits(data)
        assert len(hits) == 8
        assert {(h.visit_id, h.performance_start_tick, h.performance_end_tick, h.note.id,
                 h.note.pitch, h.note.start_tick, h.note.end_tick) for h in hits} == {
            (f"visit:{i}", tick, tick + 2400, key, pitch + steps, 1440, 3840)
            for i, tick in enumerate((1440, 5280))
            for key, pitch in zip(("c", "e", "g", "seventh"), (60, 64, 67, 71))}
        assert visits(data, 3840, 5280) == []
        assert visits(data, 5281, 5282) == [h for h in hits if h.visit_id == "visit:1"]
        assert [h.note.pitch for h in visits(data, voice="lower-voice")] == [48, 48]
        assert [h.performance_start_tick for h in visits(data, left=9600, right=10080)] == [13440]
    before_loop, after_loop = map(json.loads, (marked_loop, moved_loop.after))
    assert after_loop["performancePlans"] == before_loop["performancePlans"]
    for key in ("marks", "spans"):
        assert before_loop["notation"][key] and after_loop["notation"][key] == before_loop["notation"][key]
    assert transpose(moved_loop.after, -2, 1440, 3840).after == marked_loop
    assert moved_loop.undo(moved_loop.after) == marked_loop
    rejected("INVALID_PERFORMANCE_TICKS", lambda: visits(marked_loop, 3, 3))
    rejected("INVALID_PERFORMANCE_TICKS", lambda: visits(marked_loop, False))
    rejected("PARTIAL_NOTE", lambda: visits(marked_loop, left=1920))
    rejected("PLAYBACK_BOUNDARY", lambda: visits(marked_loop, right=9600))
    rejected("STALE_SOURCE", lambda: inspect_phrase_visits(moved_loop.after, read(marked_loop),
             voice_id="voice", source_start_tick=1440, source_end_tick_exclusive=3840,
             plan_id="notation-repeat", performance_start_tick=0, performance_end_tick_exclusive=15360,
             max_checks=100000))
    def cursor(tick, voice="voice", data=marked_loop):
        return inspect_playhead(data, read(data), voice_id=voice, plan_id="notation-repeat",
                                performance_tick=tick, max_checks=100000)

    for index, offset in enumerate((0, 3840)):
        assert cursor(offset + 1439) == [] and cursor(offset + 3840) == []
        for tick, bar, fragment in [(1440, 0, 0), (1919, 0, 0), (1920, 1, 1), (3839, 1, 1)]:
            rows = cursor(tick + offset)
            assert len(rows) == 4
            assert {r["noteId"]: r["pitch"] for r in rows} == dict(c=60, e=64, g=67, seventh=71)
            for r in rows:
                assert r["visitId"] == f"visit:{index}" and r["sourceTick"] == tick
                assert r["performanceTick"] == tick + offset and r["measureId"] == f"bar:{bar}"
                assert r["eventId"] == f"event:{r['noteId']}:{fragment}"
                assert r["staffId"] and r["voiceId"] == "voice"
        assert [r["noteId"] for r in cursor(1440 + offset, "lower-voice")] == ["bass"]
        assert cursor(1920 + offset, "lower-voice") == []
    assert [r["noteId"] for r in cursor(13440)] == ["next"]
    assert sorted(r["pitch"] for r in cursor(5760, data=moved_loop.after)) == [62, 66, 69, 73]
    assert cursor(15360) == []
    for bad in (-1, False, 1.5, 2**53-1):
        rejected("INVALID_PERFORMANCE_TICKS", lambda: cursor(bad))
    rejected("STALE_SOURCE", lambda: inspect_playhead(moved_loop.after, read(marked_loop),
             voice_id="voice", plan_id="notation-repeat", performance_tick=5760, max_checks=100000))
    crossed_score = sdk.stage_piano_score(6, [sdk.CoreNotePlacement("cross", 1440, 2400, 64)],
                                          [sdk.CoreNotePlacement("bass", 1440, 1920, 48)], ["cross"]).copy_bytes()
    crossed_loop = sdk.stage_notation_repeats(crossed_score, [(0, 2, 2)]).copy_bytes()
    for offset in (0, 3840):
        for tick, fragment in [(1440, 0), (1920, 1)]:
            hit, = cursor(offset + tick, data=crossed_loop)
            assert (hit["voiceId"], hit["staffId"], hit["eventId"], hit["sourceTick"]) == (
                "voice", "bass", f"event:cross:{fragment}", tick)
        assert [h["noteId"] for h in cursor(offset + 1440, "lower-voice", crossed_loop)] == ["bass"]
        assert cursor(offset + 1920, "lower-voice", crossed_loop) == []
    print("Cross-staff playhead: upper voice on bass staff and lower release passed on both visits.")
    print("Playhead: both visits, tied chord, barline, bass release, silence and transpose passed.")
    print("Phrase visits: marked tied chord, two passes, window overlap, bass and inverse passed.")
    print("Phrase transpose: both voices, tied written pitches, marks, range limits and inverse passed.")
    print("Phrase stretch: exact expansion, compression, fixed origin, six ties, regroup and undo passed.")
    print("Phrase quantize: straight/swing targets, chord duration, other voice, exact undo/redo and refusals passed.")
    print("Phrase delete: four ties, preserved bass, half-open range, regroup and exact restoration passed.")
    print("Phrase move: overlap, stable IDs, four ties, second voice, regroup, inverse and undo passed.")
    print("Phrase copy: relative timing, fresh IDs, independent ties, silent gaps and exact undo passed.")
    print("Copy: original retained, fresh IDs, tied triad, marks, staff, repeat visits and undo passed.")
    print("Move: tied triad, lower voice, repeat visits, rest boundaries, exact regroup and undo passed.")
    print("Revoice: pitch boundaries, crossings, swaps, stable ties, marks, repeated attacks and undo passed.")
    print("Selection transpose: simultaneous pitches, ties, marks, repeats, collision and undo passed.")
    print("Chord deletion: chained entry, surviving ties and dynamic, repeats, regroup and undo passed.")
    print("Add: tied pair, marked note, repeated chord, eight attacks, 16 ties and exact inverse passed.")
    print("Chord: three ties, second voice unchanged, exact regroup and undo. Repeat endpoints passed.")
    print("Change: resize, repitch, tie, regroup, protected boundaries and undo passed.")
    print("Delete: tied and repeated notes, chords, two voices, protected dynamics and exact undo passed.")
    print("SDK", sdk.SDK_VERSION, "entry and undo passed. Repeat attacks", played_attacks(json.loads(repeated.after)),
          "tied note leaves groups", sdk.read_notation_multi_measure_rests(tied.after))


if __name__ == "__main__":
    check()
