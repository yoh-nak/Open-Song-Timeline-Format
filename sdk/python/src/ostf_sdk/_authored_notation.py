"""Experimental OSTF 5.2.0 linked, untransposed pitch edits. No inferred links."""
from fractions import Fraction
from hashlib import sha256

from . import ByteSequence, SdkError
from ._json import (_array_item_token, _array_path_token, _object_field_token,
                    _replace_validated_array_scalars, parse_json)

_LIMIT = 1024 * 1024
_STEPS = {0: "C", 2: "D", 4: "E", 5: "F", 7: "G", 9: "A", 11: "B"}


def _require(ok, path):
    if not ok:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported or ambiguous authored pitch binding.", pointer=path)


def _one(rows, key, value, path):
    found = [(i, row) for i, row in enumerate(rows) if row[key] == value]
    _require(len(found) == 1, path)
    return found[0]


def _natural(pitch):
    _require(type(pitch) in (int, float) and 12 <= pitch <= 127 and pitch % 12 in _STEPS, "/notation/events")
    return {"step": _STEPS[pitch % 12], "alter": {"numerator": 0, "denominator": 1},
            "octave": int(pitch // 12) - 1}


def _quarters(q):
    a, b = q["numerator"], q["denominator"]
    _require(a == int(a) and b == int(b) and b > 0, "/notation")
    return Fraction(int(a), int(b))


def _check_map(model, bar, ppq):
    if not model["clocks"] and not model["timeMaps"]:
        return
    # The inherited 5.2 linked-note example maps one written measure to score quarters.
    clocks = model["clocks"]
    _require(len(model["timeMaps"]) == 1 and len(clocks) == 3, "/musicalModel/timeMaps")
    mapping = model["timeMaps"][0]
    _require(len({clock["id"] for clock in clocks}) == 3 and clocks == [
        {"id": mapping["toClockId"], "unit": "quarter", "role": "sourceScore"},
        {"id": clocks[1]["id"], "unit": "tick", "role": "sourceScore", "ppq": ppq},
        {"id": mapping["fromClockId"], "unit": "quarter", "role": "notationMeasure",
         "owner": {"domain": "notation", "type": "measure", "id": bar["id"]}}
    ], "/musicalModel/clocks")
    _require(mapping["kind"] == "notationToScore" and mapping["status"] == "valid"
             and mapping["accuracy"] == "exact" and mapping["interpolation"] == "linear"
             and [(_quarters(a["source"]), _quarters(a["target"])) for a in mapping["anchors"]]
             == [(0, 4 * bar["order"]), (4, 4 * bar["order"] + 4)], "/musicalModel/timeMaps")


def _binding(doc, track_id, clip_id, note_id, tick):
    _require((doc["format"], doc["version"]) == ("OSTF", "5.2.0"), "/version")
    _require(not doc.keys() - set("format version ppq song timeline harmony tracks soundSlots lyrics resources notation musicalModel".split()), "/")
    _require(not any(doc["lyrics"].values()), "/lyrics")
    _require(not doc["soundSlots"] and not doc["resources"], "/resources")
    _require(not doc["timeline"].keys() - {"sections", "tempoChanges", "meterChanges", "duration", "barOrigin"},
             "/timeline")
    ppq = doc["ppq"]
    _require(ppq > 0 and ppq == int(ppq) and doc["timeline"]["meterChanges"] == [{"at": 0, "numerator": 4, "denominator": 4}]
             and not doc["timeline"].get("barOrigin"), "/timeline")
    tracks = doc["tracks"]
    ti, track = _one(tracks, "id", track_id, "/tracks")
    ci, clip = _one(track["clips"], "id", clip_id, "/tracks")
    ni, note = _one(clip["notes"], "id", note_id, "/tracks")
    _require(sum(c["id"] == clip_id for t in tracks for c in t["clips"]) == 1, "/tracks")
    _require(track["trackType"] == "melodic" and not track.keys() - {"id", "name", "trackType", "clips"}
             and not clip.keys() - {"id", "name", "start", "duration", "notes"}
             and not note.keys() - {"id", "start", "duration", "pitch", "velocity"}
             and 0 <= note["start"] < note["start"] + note["duration"] <= clip["duration"], "/tracks")
    if clip["start"] + note["start"] != tick:
        raise SdkError("SDK.STALE_ARTIFACT", "Source Tick does not match the reviewed note.")
    n, model = doc["notation"], doc["musicalModel"]
    _require(n["profileVersion"] == model["profileVersion"] == "1.0.0", "/notation")
    _require(not n.keys() - set("id profileVersion title parts staves voices measures events spans".split())
             and not n.get("spans"), "/notation")
    _require(all(s["kind"] == "standard" and "transpose" not in s["initialAttributes"]
                 for s in n["staves"]), "/notation/staves")
    core = {"domain": "core", "type": "note", "id": note_id, "ownerId": clip_id}
    objects = model["objects"]
    _require(not model["occurrences"] and not model.keys() - set(
        "id profileVersion objects relations clocks timeMaps occurrences".split()), "/musicalModel")
    _require(sum(item["id"] == note_id for t in tracks for c in t["clips"] for item in c["notes"]) == 1,
             "/tracks")
    linked = [obj for obj in objects if core in obj["members"]]
    for item in objects:
        for member in item["members"]:
            if member.get("domain") == "core" and member.get("id") == note_id:
                _require(member == core, "/musicalModel/objects")
    _require(len(linked) == 1, "/musicalModel/objects")
    obj = linked[0]
    _one(objects, "id", obj["id"], "/musicalModel/objects")
    events = n["events"]
    _require(not any(set(e) & {"grace", "technical", "soundingPitch", "unpitched", "extensions"} for e in events),
             "/notation/events")
    matches = [(i, e) for i, e in enumerate(events) if e.get("musicalObjectId") == obj["id"]]
    _require(len(matches) == 1, "/notation/events")
    ei, event = matches[0]
    _one(events, "id", event["id"], "/notation/events")
    ref = {"domain": "notation", "type": "event", "id": event["id"]}
    _require(obj == {"id": obj["id"], "kind": "note", "state": "authored", "members": [core, ref],
                     "authorities": [{"aspect": "pitch", "source": ref, "policy": "manual"},
                                     {"aspect": "timing", "source": core, "policy": "manual"}]}
             and sum(ref in item["members"] for item in objects) == 1, "/musicalModel/objects")
    relations = [r for r in model["relations"] if any(
        member.get("id") in (note_id, event["id"], obj["id"]) for member in r["from"] + r["to"])]
    _require(len(relations) == 1 and relations[0] == {"id": relations[0]["id"], "type": "realizes",
             "from": [core], "to": [ref], "status": "confirmed", "coverage": "full"}, "/musicalModel/relations")
    part = event["partId"]
    _one(n["parts"], "id", part, "/notation/parts")
    _, staff = _one(n["staves"], "id", event["staffId"], "/notation/staves")
    _, voice = _one(n["voices"], "id", event["voiceId"], "/notation/voices")
    _require(not staff.keys() - {"id", "partId", "number", "kind", "initialAttributes"}, "/notation/staves")
    attrs = staff["initialAttributes"]
    _require(staff["partId"] == voice["partId"] == part and staff["kind"] == "standard"
             and voice["defaultStaffId"] == staff["id"] and not attrs.keys() - {"clef", "meter", "key"}
             and attrs["meter"] == {"kind": "measured", "groups": [{"beats": [4], "beatType": 4}]}
             and attrs["key"] == {"kind": "traditional", "fifths": 0}, "/notation/staves")
    _, bar = _one(n["measures"], "id", event["measureId"], "/notation/measures")
    bars = sorted((b for b in n["measures"] if b["partId"] == part), key=lambda b: b["order"])
    _require(bar["partId"] == part and all(b["order"] == i and not b.get("implicit") and
             _quarters(b["durationQuarter"]) == 4 for i, b in enumerate(bars)), "/notation/measures")
    _require(event["kind"] == "note" and not event.keys() - set(
        "id kind partId staffId voiceId measureId offsetQuarter durationQuarter value writtenPitch musicalObjectId".split())
        and event["writtenPitch"] == _natural(note["pitch"]), "/notation/events")
    _check_map(model, bar, ppq)
    _require(not any(e is not event and e["staffId"] == staff["id"] and e["measureId"] == bar["id"]
                     and e["kind"] != "rest" for e in events), "/notation/events")
    offset, length = _quarters(event["offsetQuarter"]), _quarters(event["durationQuarter"])
    value = event["value"]
    types = {"whole": 4, "half": 2, "quarter": 1, "eighth": Fraction(1, 2), "16th": Fraction(1, 4)}
    _require(value.keys() == {"type", "dots"} and value["dots"] == 0 and types.get(value["type"]) == length,
             "/notation/events")
    for rest in events:
        if rest["kind"] == "rest" and rest["voiceId"] == voice["id"] and rest["measureId"] == bar["id"]:
            left = _quarters(rest["offsetQuarter"])
            _require(left >= offset + length or left + _quarters(rest["durationQuarter"]) <= offset,
                     "/notation/events")
    _require(0 <= offset < offset + length <= 4 and (4 * bar["order"] + offset) * ppq == tick
             and length * ppq == note["duration"], "/notation/events")
    return ti, ci, ni, ei


def stage_authored_pitch(source, expected_sha256, track_id, clip_id, note_id, source_tick, pitch):
    """Stage one natural MIDI pitch on a reviewed 5.2 linked note and written event."""
    if (type(source_tick) is not int or source_tick < 0 or type(pitch) is not int or
            not all(isinstance(s, str) and s for s in (track_id, clip_id, note_id))):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected IDs, absolute Source Tick and integer MIDI pitch.")
    raw = ByteSequence.capture(source, _LIMIT).copy_bytes()
    if sha256(raw).hexdigest() != expected_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "Score differs from the reviewed bytes.")
    written = _natural(pitch)
    try:
        doc = parse_json(raw, require_number_round_trip=True)
        ti, ci, ni, ei = _binding(doc, track_id, clip_id, note_id, source_tick)
        data = _replace_validated_array_scalars(raw, ("tracks", ti, "clips", ci, "notes"),
                                                "pitch", {ni: pitch}, _LIMIT).copy_bytes()
        text = data.decode("utf8")
        row = _array_item_token(text, _array_path_token(text, ("notation", "events")), ei)
        owner = _object_field_token(text, row.start(), "writtenPitch")
        edits = []
        for field in ("step", "octave"):
            token = _object_field_token(text, owner.start(), field)
            value = written[field]
            edits.append((token.start(), token.end(), f'"{value}"' if field == "step" else str(value)))
        for start, end, value in sorted(edits, reverse=True):
            text = text[:start] + value + text[end:]
        result = ByteSequence.capture(text.encode("utf8"), _LIMIT)
        _binding(parse_json(result.copy_bytes()), track_id, clip_id, note_id, source_tick)
        return result
    except SdkError:
        raise
    except (TypeError, KeyError, IndexError, AttributeError, ValueError, ArithmeticError) as error:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported authored score structure.") from error
