"""Run beside move_staff.py with an installed Python SDK."""
from hashlib import sha256
import json

from ostf_sdk.core import (CoreNotePlacement, stage_notation_beams, stage_notation_ending,
                           stage_notation_grace_notes,
                           stage_notation_rests, stage_notation_spelling,
                           stage_notation_transposition, stage_piano_score)
from move_staff import (StaffEditError, edit_tie, preview_tie, inspect_ties, inspect_beams, inspect_rest_joins, inspect_rest_splits,
                        join_rests, move_staff, preview_rest_join, preview_rest_split, split_rest)


def digest(data):
    return sha256(data).hexdigest()


def reject(code, data, key, tick, revision=None):
    for operation in (preview_rest_split, split_rest):
        try:
            operation(data, revision or digest(data), key, tick)
        except StaffEditError as exc:
            assert str(exc) == code, (exc, code)
        else:
            raise AssertionError(code)


def check():
    # A pickup followed by a full 6/8 bar. Absolute Tick 1200 is offset 720.
    source = stage_piano_score(2, [], [], [], meters=[(0, 6, 8)], pickup_ticks=480).copy_bytes()
    kept = [("melody", 0, 0, 240), ("melody", 0, 240, 240)]
    source = stage_notation_rests(source, kept).copy_bytes()
    events = inspect_beams(source)["events"]
    key = next(r["eventId"] for r in events if r["sourceTick"] == 480 and r["voiceId"] == "lower-voice")
    args = (source, digest(source), key, 1200)
    plan = preview_rest_split(*args)
    result = split_rest(*args)
    assert plan["candidateSha256"] == digest(result)
    assert [e["value"]["dots"] for e in plan["added"]] == [1, 1]
    assert result == stage_notation_rests(source, kept + [("lower", 1, 0, 720),
                                                         ("lower", 1, 720, 720)]).copy_bytes()
    assert stage_notation_rests(result, kept).copy_bytes() == source
    for tick in (480, 1920, 2400, True):
        reject("NOT_INSIDE_REST", source, key, tick)
    reject("UNSUPPORTED_REST_SPLIT", source, key, 960)
    reject("UNSUPPORTED_REST_SPLIT", source, key, 481)
    reject("UNKNOWN_EVENT", source, "missing", 1200)
    reject("STALE_SOURCE", result, key, 1200, digest(source))

    short = stage_notation_ending(source, 720).copy_bytes()
    assert 960 in [c["splitTick"] for c in inspect_rest_splits(short, key)["candidates"]]
    divided = split_rest(short, digest(short), key, 960)
    assert inspect_beams(divided)["measures"] == inspect_beams(short)["measures"]
    assert stage_notation_rests(divided, kept).copy_bytes() == short

    # Tuplet rests and sounded notes must never be rewritten as plain rests.
    hand = [CoreNotePlacement("lead", 0, 160, 60)]
    triplet = stage_piano_score(1, hand, [], [], tuplets=[("melody", 0, 3)]).copy_bytes()
    triplet = stage_notation_beams(triplet).copy_bytes()
    rest = next(e for e in json.loads(triplet)["notation"]["events"]
                if e["kind"] == "rest" and "timeModification" in e["value"])
    assert inspect_rest_splits(triplet, rest["id"])["reason"] == "TUPLET_REST"
    reject("TUPLET_REST", triplet, rest["id"], 240)
    reject("NOT_REST", triplet, "event:lead:0", 120)
    print("PASS pickup, compound full rest, short final bar, exact reversal and 10 rejection cases")


def reject_join(code, source, ids, revision=None):
    for operation in (preview_rest_join, join_rests):
        try:
            operation(source, revision or digest(source), ids)
        except StaffEditError as exc:
            assert str(exc) == code, (exc, code)
        else:
            raise AssertionError(code)


def check_join():
    # Two events of the lower voice fill the entire bar after a pickup.
    base = stage_piano_score(2, [], [], [], meters=[(0, 6, 8)], pickup_ticks=480).copy_bytes()
    kept = [("melody", 0, 0, 240), ("melody", 0, 240, 240)]
    original = stage_notation_rests(base, kept).copy_bytes()
    parts = kept + [("lower", 1, 0, 720), ("lower", 1, 720, 720)]
    divided = stage_notation_rests(base, parts).copy_bytes()
    rows = inspect_beams(divided)["events"]
    lower = [e["eventId"] for e in rows if e["voiceId"] == "lower-voice"]
    pair = lower[1:]
    report = preview_rest_join(divided, digest(divided), pair[::-1])
    assert report["eventIds"] == pair and report["added"][0]["fullMeasureRest"]
    assert (report["startTick"], report["endTickExclusive"]) == (480, 1920)
    assert join_rests(divided, digest(divided), pair) == original
    assert report["candidateSha256"] == digest(original)
    short = stage_notation_ending(original, 720).copy_bytes()
    cut = split_rest(short, digest(short), report["added"][0]["id"], 960)
    short_ids = [e["eventId"] for e in inspect_beams(cut)["events"]
                 if e["measureId"] == "bar:1" and e["voiceId"] == "lower-voice"]
    assert join_rests(cut, digest(cut), short_ids) == short

    # Three eighth rests become a dotted quarter, keeping the final group.
    groups = kept + [("lower", 1, i*240, 240) for i in range(3)] + [parts[-1]]
    three = stage_notation_rests(base, groups).copy_bytes()
    ids = [e["eventId"] for e in inspect_beams(three)["events"]
           if e["measureId"] == "bar:1" and e["voiceId"] == "lower-voice"]
    assert join_rests(three, digest(three), [ids[2], ids[0], ids[1]]) == divided
    reject_join("NONADJACENT_RESTS", three, [ids[0], ids[2]])
    reject_join("UNSUPPORTED_REST_JOIN", three, ids[2:])
    reject_join("DIFFERENT_VOICE", divided, [rows[0]["eventId"], lower[0]])
    reject_join("DIFFERENT_MEASURE", divided, lower[:2])
    reject_join("UNKNOWN_EVENT", divided, [pair[0], "unknown"])
    reject_join("STALE_SOURCE", divided, pair, digest(original))
    reject_join("INVALID_SELECTION", divided, [pair[0], pair[0]])
    reject_join("INVALID_SELECTION", divided, pair[:1])

    note = CoreNotePlacement("n", 480, 960, 60)
    sounding = stage_piano_score(1, [note], [], []).copy_bytes()
    upper = [e["eventId"] for e in inspect_beams(sounding)["events"] if e["voiceId"] == "voice"]
    reject_join("NOT_REST", sounding, upper[:2])
    reject_join("NONADJACENT_RESTS", sounding, [upper[0], upper[2]])
    triplet = stage_piano_score(1, [], [], [], tuplets=[("melody", 0, 3)]).copy_bytes()
    tuplet_ids = [e["id"] for e in json.loads(triplet)["notation"]["events"]
                  if "timeModification" in e["value"]]
    reject_join("TUPLET_REST", triplet, tuplet_ids[:2])
    assert inspect_rest_joins(triplet, tuplet_ids[0])["reason"] == "TUPLET_REST"
    assert inspect_rest_joins(cut, short_ids[0])["candidates"][0]["candidateSha256"] == digest(short)

    # Independently enumerate all contiguous selections for each possible anchor.
    checked = 0
    for anchor in ids:
        scan = inspect_rest_joins(three, anchor)
        assert scan["reason"] is None and scan["sourceSha256"] == digest(three)
        assert scan["before"] == "MEASURE_EDGE" and scan["after"] == "VOICE_EDGE"
        got = scan["candidates"] + scan["excluded"]
        windows = [ids[i:j] for i in range(len(ids)) for j in range(i+2, len(ids)+1)
                   if anchor in ids[i:j]]
        assert sorted(row["eventIds"] for row in got) == sorted(windows)
        for choice in scan["candidates"]:
            selection = choice["eventIds"]
            assert choice == preview_rest_join(three, digest(three), selection)
            assert choice["candidateSha256"] == digest(join_rests(three, digest(three), selection))
        for excluded in scan["excluded"]:
            reject_join(excluded["reason"], three, excluded["eventIds"])
        checked += len(got)
    assert checked == 16
    assert [r["eventIds"] for r in scan["candidates"]] == [ids]
    assert scan["candidates"][0]["candidateSha256"] == digest(original)

    # Two adjacent rests across the internal 6/8 beat cannot replace the
    # entire bar because a note precedes them.
    partial = stage_piano_score(1, [CoreNotePlacement("lead", 0, 480, 60)], [], [],
                                meters=[(0, 6, 8)]).copy_bytes()
    partial = stage_notation_rests(partial, [("melody", 0, 480, 240), ("melody", 0, 720, 720)]).copy_bytes()
    anchor = next(row["eventId"] for row in inspect_beams(partial)["events"] if row["sourceTick"] == 480)
    blocked = inspect_rest_joins(partial, anchor)
    assert not blocked["candidates"] and blocked["reason"] == "NO_SUPPORTED_JOIN"
    assert blocked["excluded"][0]["reason"] == "UNSUPPORTED_REST_JOIN"
    print("PASS 16 selection windows, short ending, tuplet and no supported join")
    print("PASS full-bar, short ending and three-rest joins, 11 rejection cases")


def check_split_positions():
    # Expected measure-relative ticks, independent of SDK enumeration.
    profiles = [
        ((0, 3, 4), [480, 720, 960]),
        ((0, 4, 4), [240, 480, 960, 1440, 1680]),
        ((0, 5, 8), [720]), ((0, 5, 8, [2, 3]), [480]),
        ((0, 6, 8), [720]), ((0, 7, 8), []),
        ((0, 9, 8), []), ((0, 12, 8), []),
    ]
    checked = accepted = 0
    for meter, offsets in profiles:
        source = stage_piano_score(2, [], [], [], meters=[meter], pickup_ticks=480).copy_bytes()
        rows = inspect_beams(source)["events"]
        for voice in ("voice", "lower-voice"):
            key = next(r["eventId"] for r in rows if r["voiceId"] == voice and r["measureId"] == "bar:1")
            scan = inspect_rest_splits(source, key)
            assert scan["sourceSha256"] == digest(source)
            assert scan["startTick"] == 480 and scan["endTickExclusive"] == 480 + meter[1]*1920//meter[2]
            assert scan["reason"] == (None if offsets else "NO_SUPPORTED_SPLIT")
            assert [c["splitTick"]-480 for c in scan["candidates"]] == offsets, (meter, scan)
            positions = [c["splitTick"] for c in scan["candidates"] + scan["excluded"]]
            assert sorted(positions) == list(range(600, scan["endTickExclusive"], 120))
            for choice in scan["candidates"]:
                args = source, digest(source), key, choice["splitTick"]
                assert preview_rest_split(*args) == choice
                changed = split_rest(*args)
                assert digest(changed) == choice["candidateSha256"]
                assert all(e["voiceId"] == voice for e in choice["added"])
                assert join_rests(changed, digest(changed), [e["id"] for e in choice["added"]]) == source
                accepted += 1
            for blocked in scan["excluded"]:
                assert blocked["reason"] == "UNSUPPORTED_REST_SPLIT"
                reject(blocked["reason"], source, key, blocked["splitTick"])
            checked += len(positions)
    print(f"PASS {checked} split positions, {accepted} accepted, both voices and seven meters")


def check_meter_changes():
    def score(regroup):
        meters = [(0, 4, 4), (1, 5, 8, [3, 2])]
        if regroup:
            meters.append((3, 5, 8, [2, 3]))
        meters.append((4, 6, 8))
        return stage_piano_score(5, [], [], [], meters=meters, pickup_ticks=480).copy_bytes()

    source = score(True)
    overview = inspect_beams(source)
    for order, tick in enumerate((1200, 2400, 3360, 4800), 1):
        bar = overview["measures"][order]
        for voice in ("voice", "lower-voice"):
            key = next(e["eventId"] for e in overview["events"]
                       if e["measureId"] == bar["measureId"] and e["voiceId"] == voice)
            scan = inspect_rest_splits(source, key)
            assert scan["measure"] == bar
            assert [c["splitTick"] for c in scan["candidates"]] == [tick]
            choice, = scan["candidates"]
            changed = split_rest(source, digest(source), key, tick)
            assert digest(changed) == choice["candidateSha256"]
            ids = [e["id"] for e in choice["added"]]
            assert inspect_rest_joins(changed, ids[1])["measure"] == bar
            assert join_rests(changed, digest(changed), ids) == source
            if order == 3:
                reject("STALE_SOURCE", score(False), key, tick, digest(source))
    print("PASS meter changes and exact restoration in both voices")


def check_key_changes():
    piano = stage_piano_score(4, [CoreNotePlacement("n", 480, 960, 60)], [], [],
                              meters=[(0, 4, 4), (1, 5, 8, [3, 2])], pickup_ticks=480).copy_bytes()
    source = stage_notation_spelling(piano, [(0, 0), (1, 2), (2, -1)], []).copy_bytes()
    view = inspect_beams(source)
    assert all(m["keySignature"] is None for m in inspect_beams(piano)["measures"])
    assert [m["keySignature"] for m in view["measures"]] == [
        {"fifths": f, "at": at} for f, at in [(0, 0), (2, 480), (-1, 1680), (-1, 1680)]]
    for voice in ("voice", "lower-voice"):
        key = next(e["eventId"] for e in view["events"]
                   if e["voiceId"] == voice and e["measureId"] == "bar:2")
        scan = inspect_rest_splits(source, key)
        assert scan["measure"]["meter"]["at"] == 480
        assert scan["measure"]["keySignature"]["at"] == 1680
        assert scan["measure"]["clefsByStaff"] == {
            "staff": {"sign": "G", "line": 2}, "bass": {"sign": "F", "line": 4}}
        choice, = scan["candidates"]
        assert choice["splitTick"] == 2400
        reject("STALE_SOURCE", piano, key, 2400, digest(source))
        changed = split_rest(source, digest(source), key, 2400)
        before, after = json.loads(source), json.loads(changed)
        assert before["tracks"] == after["tracks"] and before["timeline"] == after["timeline"]
        for field in ("staves", "attributeChanges", "measures"):
            assert before["notation"][field] == after["notation"][field]
        ids = [e["id"] for e in choice["added"]]
        assert inspect_rest_joins(changed, ids[0])["measure"] == scan["measure"]
        assert join_rests(changed, digest(changed), ids) == source

    # A changing clef cannot be reconstructed by this piano writer.
    doc = json.loads(source)
    doc["notation"]["attributeChanges"].append({
        "id": "clef:2", "partId": "part", "staffId": "bass", "measureId": "bar:2",
        "offsetQuarter": {"numerator": 0, "denominator": 1},
        "attributes": {"clef": {"sign": "G", "line": 2}}})
    unsupported = json.dumps(doc, separators=(",", ":")).encode()
    reject("UNSUPPORTED_SOURCE", unsupported, key, 2400)
    for inspect in (inspect_rest_splits, inspect_rest_joins):
        try:
            inspect(unsupported, key)
        except StaffEditError as exc:
            assert str(exc) == "UNSUPPORTED_SOURCE"
        else:
            raise AssertionError("Unexpected acceptance of a clef change")
    print("PASS keys, fixed clefs, unchanged tracks and rejection of a clef change")


def check_transposed_rests():
    piano = stage_piano_score(4, [CoreNotePlacement("n", 480, 960, 60)], [], [],
                              meters=[(0, 4, 4), (1, 5, 8, [3, 2])], pickup_ticks=480).copy_bytes()
    original = stage_notation_spelling(piano, [(0, 0), (2, -1)], []).copy_bytes()
    concert = inspect_beams(original)["measures"]
    assert all(m["writtenToSounding"] is None and m["soundingKeySignature"] == m["keySignature"]
               for m in concert)
    unkeyed = stage_notation_transposition(piano, -1, -2).copy_bytes()
    assert all(m["keySignature"] is None and m["soundingKeySignature"] is None
               for m in inspect_beams(unkeyed)["measures"])
    for interval, shift, step, octave in [((-1, -2, 0), 2, "D", 4), ((-5, -9, 0), 3, "A", 4),
                                          ((0, 0, 1), 0, "C", 3), ((1, 2, -1), -2, "B", 4)]:
        source = stage_notation_transposition(original, *interval).copy_bytes()
        view = inspect_beams(source)
        for bar, base in zip(view["measures"], concert, strict=True):
            assert bar["soundingKeySignature"] == base["keySignature"]
            assert bar["keySignature"]["fifths"] == base["keySignature"]["fifths"] + shift
            assert bar["writtenToSounding"] == dict(zip(("diatonic", "chromaticSemitones", "octaveChange"),
                                                        interval))
        doc = json.loads(source)
        note = next(e for e in doc["notation"]["events"] if e["kind"] == "note")
        assert (note["writtenPitch"]["step"], note["writtenPitch"]["octave"]) == (step, octave)
        assert note["soundingPitch"]["step"] == "C" and note["soundingPitch"]["octave"] == 4
        for voice in ("voice", "lower-voice"):
            key = next(e["eventId"] for e in view["events"]
                       if e["voiceId"] == voice and e["measureId"] == "bar:2")
            scan = inspect_rest_splits(source, key)
            assert scan["measure"] == view["measures"][2]
            choice, = scan["candidates"]
            assert choice["splitTick"] == 2400
            reject("STALE_SOURCE", original, key, 2400, digest(source))
            changed = split_rest(source, digest(source), key, 2400)
            cut = split_rest(original, digest(original), key, 2400)
            assert changed == stage_notation_transposition(cut, *interval).copy_bytes()
            after = json.loads(changed)
            assert note in after["notation"]["events"]
            assert after["tracks"] == doc["tracks"] and after["timeline"] == doc["timeline"]
            ids = [e["id"] for e in choice["added"]]
            assert inspect_rest_joins(changed, ids[0])["measure"] == scan["measure"]
            assert join_rests(changed, digest(changed), ids) == source
    print("PASS four written-to-sounding intervals, both voices, absent key and exact rejoin")


def check_linked_notes():
    for upper in (True, False):
        held = [CoreNotePlacement("held:a", 1440, 4320, 60)]
        hands = (held, []) if upper else ([], held)
        home, display = ("staff", "bass") if upper else ("bass", "staff")
        voice, other = ("voice", "lower-voice") if upper else ("lower-voice", "voice")
        piano = stage_piano_score(3, *hands, ["held:a"]).copy_bytes()
        source = stage_notation_transposition(piano, -1, -2).copy_bytes()
        view = inspect_beams(source)
        ids = [f"event:held:a:{i}" for i in range(3)]
        for i, bar in enumerate(view["measures"]):
            assert bar["linkedNotes"] == [{
                "eventId": ids[i], "noteId": "held:a", "voiceId": voice,
                "homeStaffId": home, "staffId": display,
                "tieFromEventId": ids[i - 1] if i else None,
                "tieToEventId": ids[i + 1] if i < 2 else None}]
        key = next(e["eventId"] for e in view["events"]
                   if e["measureId"] == "bar:1" and e["voiceId"] == other)
        scan = inspect_rest_splits(source, key)
        assert scan["measure"] == view["measures"][1]
        cut = next(c for c in scan["candidates"] if c["splitTick"] == 2880)
        changed = split_rest(source, digest(source), key, 2880)
        before, after = json.loads(source), json.loads(changed)
        assert before["tracks"] == after["tracks"] and before["timeline"] == after["timeline"]
        assert before["notation"]["spans"] == after["notation"]["spans"]
        assert [e for e in before["notation"]["events"] if e["kind"] == "note"] == [
            e for e in after["notation"]["events"] if e["kind"] == "note"]
        pair = [e["id"] for e in cut["added"]]
        assert inspect_rest_joins(changed, pair[1])["measure"] == scan["measure"]
        assert join_rests(changed, digest(changed), pair) == source
        restored = move_staff(changed, digest(changed), [], "home", event_ids=[ids[1]])
        for bar in inspect_beams(restored)["measures"]:
            segment, = bar["linkedNotes"]
            assert segment["staffId"] == segment["homeStaffId"] == home
        reject_join("STALE_SOURCE", restored, pair, digest(changed))
        assert join_rests(restored, digest(restored), pair) == move_staff(
            source, digest(source), [], "home", event_ids=[ids[0]])

    single = stage_piano_score(1, [CoreNotePlacement("solo", 0, 480, 60)], [], ["solo"]).copy_bytes()
    segment, = inspect_beams(single)["measures"][0]["linkedNotes"]
    assert segment["tieFromEventId"] is None and segment["tieToEventId"] is None
    plain = move_staff(single, digest(single), ["solo"], "home")
    assert inspect_beams(plain)["measures"][0]["linkedNotes"] == []
    print("PASS transposed ties in both staff directions, rest edits and return to home staff")


def check_chord_selection():
    notes = [CoreNotePlacement("held:" + letter, 1440, 4320, pitch)
             for letter, pitch in zip("abc", (60, 64, 67))]
    for upper in (True, False):
        hands = (notes, []) if upper else ([], notes)
        home, other = ("staff", "bass") if upper else ("bass", "staff")

        def score(crossed):
            raw = stage_piano_score(3, *hands, crossed).copy_bytes()
            return stage_notation_transposition(raw, -1, -2).copy_bytes()

        source = score(["held:a", "held:b"])
        view = inspect_beams(source)
        for i, bar in enumerate(view["measures"]):
            group, = bar["chordGroups"]
            assert group["sourceTick"] == (1440, 1920, 3840)[i]
            assert group["homeStaffId"] == home and group["mixedStaves"]
            assert [m["staffId"] for m in group["members"]] == [other, other, home]
            assert [m["noteId"] for m in group["members"]] == ["held:a", "held:b", "held:c"]
            assert [m["eventId"] for m in group["members"]] == [
                link["eventId"] for link in bar["linkedNotes"]]
            for j, member in enumerate(group["members"][:2]):
                moved = move_staff(source, digest(source), [], "home", event_ids=[member["eventId"]])
                assert moved == score([group["members"][1 - j]["noteId"]])
        rest = next(e for e in view["events"] if e["measureId"] == "bar:1" and e["reason"] == "REST")
        scan = inspect_rest_splits(source, rest["eventId"])
        assert scan["measure"] == view["measures"][1]
        choice = next(c for c in scan["candidates"] if c["splitTick"] == 2880)
        changed = split_rest(source, digest(source), rest["eventId"], 2880)
        pair = [e["id"] for e in choice["added"]]
        assert inspect_rest_joins(changed, pair[0])["measure"] == scan["measure"]
        assert join_rests(changed, digest(changed), pair) == source

    # Two simultaneous untied chords remain distinct, including members on their home staff.
    lower = [CoreNotePlacement("low:" + str(i), 0, 480, pitch) for i, pitch in enumerate((48, 52))]
    right = [CoreNotePlacement("high:" + str(i), 0, 480, pitch) for i, pitch in enumerate((60, 64))]
    same = stage_piano_score(1, right, lower, ["high:0", "high:1", "low:0"]).copy_bytes()
    bar, = inspect_beams(same)["measures"]
    groups = {g["voiceId"]: g for g in bar["chordGroups"]}
    assert len(bar["chordGroups"]) == 2
    assert not groups["voice"]["mixedStaves"] and groups["lower-voice"]["mixedStaves"]
    assert [m["noteId"] for m in groups["lower-voice"]["members"]] == ["low:0", "low:1"]
    assert len(bar["linkedNotes"]) == 3
    print("PASS 12 single-member tie selections, both staff directions and simultaneous chords")


def check_manual_ties():
    def apply(source, action, note, tick, before, after):
        args = source, digest(source), note, tick, action
        preview = preview_tie(*args)
        assert (preview["tieBefore"], preview["tieAfter"]) == (before, after)
        candidate = edit_tie(*args)
        assert digest(candidate) == preview["candidateSha256"]
        return candidate

    def blocked(code, source, note, tick, action, revision=None):
        for operation in (edit_tie, preview_tie):
            try:
                operation(source, revision or digest(source), note, tick, action)
            except StaffEditError as error:
                assert str(error) == code, (code, error)
            else:
                raise AssertionError(code)

    for dotted in (True, False):
        chord = [CoreNotePlacement("held:a", 1440, 4320, 60), CoreNotePlacement("held:b", 1440, 4320, 64)]
        lower = [CoreNotePlacement("low", 1920, 3840, 48)]
        raw = stage_piano_score(3, chord, lower, ["held:a"], dotted=dotted).copy_bytes()
        source = stage_notation_transposition(raw, -1, -2).copy_bytes()
        kept = apply(source, "split-note", "low", 2880, False, True)
        first = apply(kept, "split-note", "held:a", 2400, False, True)
        shared = apply(first, "split-note", "held:b", 2400, True, True)
        remaining = apply(shared, "join-note", "held:a", 2400, True, True)
        view = inspect_beams(remaining)
        assert view["manualSplits"] == [{"noteId": "held:b", "sourceTick": 2400},
                                        {"noteId": "low", "sourceTick": 2880}]
        group = next(g for g in view["measures"][1]["chordGroups"] if g["sourceTick"] == 2400)
        assert group["mixedStaves"]
        member = next(m for m in group["members"] if m["noteId"] == "held:a")
        moved = move_staff(remaining, digest(remaining), [], "home", event_ids=[member["eventId"]])
        assert inspect_beams(moved)["manualSplits"] == view["manualSplits"]
        assert apply(remaining, "join-note", "held:b", 2400, True, False) == kept
        assert apply(kept, "join-note", "low", 2880, True, False) == source
        blocked("NO_MANUAL_SPLIT", first, "held:b", 2400, "join-note")
        blocked("ALREADY_SPLIT", first, "held:a", 2400, "split-note")
        blocked("BARLINE", source, "held:a", 1920, "split-note")
        blocked("OUTSIDE_NOTE", source, "held:a", 1440, "split-note")
        blocked("UNSUPPORTED_TIE_EDIT", source, "held:a", 2401, "split-note")
        blocked("STALE_SOURCE", first, "held:a", 2400, "join-note", digest(source))
        blocked("UNKNOWN_NOTE", source, "missing", 2400, "split-note")
        blocked("INVALID_SELECTION", source, "held:a", True, "split-note")
    print("PASS manual tie ownership, other voice, staff selection, exact restoration and 8 rejection cases")


def check_tie_inspection():
    for count, ticks in [(None, [120, 240, 360]), (3, [160, 320]), (5, [96, 192, 288, 384])]:
        source = stage_piano_score(1, [], [CoreNotePlacement("low:x", 0, 480, 48)], ["low:x"],
                                   tuplets=[("lower", 0, count)] if count else []).copy_bytes()
        event = "event:low:x:0"
        scan = inspect_ties(source, event)
        assert scan["noteId"] == "low:x" and scan["sourceSha256"] == digest(source)
        assert [c["sourceTick"] for c in scan["candidates"]] == ticks
        assert [c["sourceTick"] for c in scan["excluded"]] == ([120, 240, 360] if count else [])
        for blocked in scan["excluded"]:
            assert blocked["reason"] == "OFF_TUPLET_GRID"
        for candidate in scan["candidates"]:
            tick = candidate["sourceTick"]
            assert candidate["tieBefore"] == bool(count) and candidate["manualNoteIds"] == []
            args = source, digest(source), "low:x", tick, "split-note"
            assert candidate == dict(preview_tie(*args), manualNoteIds=[])
            changed = edit_tie(*args)
            assert digest(changed) == candidate["candidateSha256"]
            updated = inspect_ties(changed, event)
            join = next(c for c in updated["candidates"] if c["sourceTick"] == tick)
            assert join["action"] == "join-note" and join["manualNoteIds"] == ["low:x"]
            assert join["tieAfter"] == bool(count) and join["candidateSha256"] == digest(source)
            assert edit_tie(changed, digest(changed), "low:x", tick, "join-note") == source

    short = stage_piano_score(1, [CoreNotePlacement("brief", 0, 120, 60)], [], [], dotted=True).copy_bytes()
    assert inspect_ties(short, "event:brief:0")["reason"] == "NO_INTERIOR_GRID_POINT"
    rest = next(e for e in inspect_beams(short)["events"] if e["reason"] == "REST")
    for event, code in [(rest["eventId"], "NOT_PRINCIPAL_NOTE"), ("missing", "UNKNOWN_EVENT")]:
        try:
            inspect_ties(short, event)
        except StaffEditError as error:
            assert str(error) == code
        else:
            raise AssertionError(code)

    # A pickup shifts the barline. The same playback note has two separate scan windows.
    piano = stage_piano_score(2, [CoreNotePlacement("held", 240, 960, 60)], [], [],
                              pickup_ticks=480).copy_bytes()
    first = inspect_ties(piano, "event:held:0")
    second = inspect_ties(piano, "event:held:1")
    assert [c["sourceTick"] for c in first["candidates"]] == [360]
    assert [c["sourceTick"] for c in second["candidates"]] == [600, 720, 840]
    assert [(e["sourceTick"], e["reason"]) for e in second["excluded"]] == [(480, "BARLINE")]
    assert second["measureStartTick"] == 480 and second["startTick"] == 240
    print("PASS tie scans across pickup, ordinary notes, triplets and quintuplets with exact rejoin")


def check_tie_attachments():
    def breaks(score):
        return [(e["voiceId"], e["sourceTick"]) for e in inspect_beams(score)["events"]
                if e["action"] == "join"]

    for upper in (True, False):
        hand = [CoreNotePlacement("held:a", 0, 360, 60), CoreNotePlacement("tail", 360, 480, 62)]
        other = [CoreNotePlacement("one", 0, 240, 48), CoreNotePlacement("two", 240, 480, 50)]
        hands = (hand, other) if upper else (other, hand)
        piano = stage_piano_score(1, *hands, ["held:a"], dotted=True).copy_bytes()
        graces = [("pre", "held:a", "before", 59, "16th", True),
                  ("post", "held:a", "after", 61, "eighth", False)]
        ornate = stage_notation_grace_notes(piano, graces).copy_bytes()
        cuts = ["event:tail:0", "event:two:0"]
        source = stage_notation_beams(ornate, cuts).copy_bytes()
        voice = "voice" if upper else "lower-voice"
        first = edit_tie(source, digest(source), "held:a", 120, "split-note")
        assert breaks(first) == breaks(source)
        assert edit_tie(first, digest(first), "held:a", 120, "join-note") == source

        # The break at 240 must move from segment 1 to 2 when a new cut is inserted at 120.
        base = edit_tie(source, digest(source), "held:a", 240, "split-note")
        protected = stage_notation_beams(base, cuts + ["event:held:a:1"]).copy_bytes()
        report = inspect_ties(protected, "event:held:a:0")
        assert [(e["sourceTick"], e["reason"]) for e in report["excluded"]] == [(240, "BEAM_BREAK_CONFLICT")]
        for operation in (preview_tie, edit_tie):
            try:
                operation(protected, digest(protected), "held:a", 240, "join-note")
            except StaffEditError as error:
                assert str(error) == "BEAM_BREAK_CONFLICT"
            else:
                raise AssertionError("Lost manual beam break")
        changed = edit_tie(protected, digest(protected), "held:a", 120, "split-note")
        assert digest(changed) == report["candidates"][0]["candidateSha256"]
        assert breaks(changed) == breaks(protected)
        assert [tick for v, tick in breaks(changed) if v == voice] == [240, 360]
        events = json.loads(changed)["notation"]["events"]
        assert [e["grace"]["anchorEventId"] for e in events if "grace" in e] == [
            "event:held:a:0", "event:held:a:2"]
        assert edit_tie(changed, digest(changed), "held:a", 120, "join-note") == protected
    print("PASS manual beam breaks in both voices, renumbered segments, grace anchors and conflicts")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    check()
    check_join()
    check_split_positions()
    check_meter_changes()
    check_key_changes()
    check_transposed_rests()
    check_linked_notes()
    check_chord_selection()
    check_manual_ties()
    check_tie_inspection()
    check_tie_attachments()
