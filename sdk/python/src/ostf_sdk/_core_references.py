"""Logical MIDI, lyric and voice references in a draft Score."""

from . import MAX_SAFE_INTEGER, SdkError
from math import gcd
import re


def _malformed(path):
    return SdkError("SDK.INVALID_STRUCTURE", f"Invalid Core reference declaration at {path}.")


def _object(value, path):
    if not isinstance(value, dict):
        raise _malformed(path)
    return value


def _rows(value, path):
    if not isinstance(value, list):
        raise _malformed(path)
    return [_object(item, f"{path}/{index}") for index, item in enumerate(value)]


def _keyed(items, path):
    result = {}
    for item in items:
        identifier = item.get("id")
        if not isinstance(identifier, str) or not identifier or identifier in result:
            raise _malformed(path)
        result[identifier] = item
    return result


def _resolve(index, key, path, *, exact_path=False):
    if not isinstance(key, str) or key not in index:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Missing or ambiguous Core reference at {path}.", pointer=path if exact_path else None)
    return index[key]


def _ids(value, path):
    if (not isinstance(value, list) or not value or any(not isinstance(item, str) or not item for item in value)
            or len(set(value)) != len(value)):
        raise _malformed(path)
    return value


def _rational(value, path, *, nonnegative=True):
    row = _object(value, path)
    numerator, denominator = row.get("numerator"), row.get("denominator")
    minimum = 0 if nonnegative else -MAX_SAFE_INTEGER
    if (type(numerator) is not float or not numerator.is_integer() or not minimum <= numerator <= MAX_SAFE_INTEGER
            or type(denominator) is not float or not denominator.is_integer() or not 0 < denominator <= MAX_SAFE_INTEGER):
        raise _malformed(path)
    n, d = int(numerator), int(denominator)
    if gcd(n, d) != 1:
        raise _malformed(path)
    return n, d


def _pitched(note):
    return type(note.get("pitch")) is float and note.get("pitchRole") != "fixedTrigger"


def inspect_core_vocal_references(score: dict[str, object], *, check_midi: bool = False):
    track_rows = _rows(score.get("tracks"), "/tracks")
    tracks = _keyed(track_rows, "/tracks")
    midi = _object(score.get("midi", {"buses": []}) if check_midi else {"buses": []}, "/midi")
    buses = _keyed(_rows(midi.get("buses"), "/midi/buses"), "/midi/buses")
    lyrics = _object(score.get("lyrics"), "/lyrics")
    documents = _keyed(_rows(lyrics.get("documents"), "/lyrics/documents"), "/lyrics/documents")
    phrases = _keyed(_rows(lyrics.get("phrases"), "/lyrics/phrases"), "/lyrics/phrases")
    units = _keyed(_rows(lyrics.get("units"), "/lyrics/units"), "/lyrics/units")
    voices = _keyed(_rows(lyrics.get("voices", []), "/lyrics/voices"), "/lyrics/voices")
    for phrase in phrases.values():
        _resolve(documents, phrase.get("documentId"), "/lyrics/phrases/documentId")
    document_of_unit = {key: _resolve(phrases, row.get("phraseId"), "/lyrics/units/phraseId")["documentId"]
                        for key, row in units.items()}
    for voice in voices.values():
        _resolve(tracks, voice.get("trackId"), "/lyrics/voices/trackId")
        _resolve(documents, voice.get("documentId"), "/lyrics/voices/documentId")
    notes = {}
    clips = []
    for ti, track in enumerate(track_rows):
        if check_midi and "midi" in track:
            settings = _object(track["midi"], f"/tracks/{ti}/midi")
            if "busId" in settings:
                _resolve(buses, settings["busId"], f"/tracks/{ti}/midi/busId")
        for ci, clip in enumerate(_rows(track.get("clips"), f"/tracks/{ti}/clips")):
            path = f"/tracks/{ti}/clips/{ci}"
            events = _keyed(_rows(clip.get("midiEvents", []) if check_midi else [], f"{path}/midiEvents"), f"{path}/midiEvents")
            for event in events.values():
                start = event.get("start")
                if (type(start) is not float or not start.is_integer() or not -MAX_SAFE_INTEGER <= start <= MAX_SAFE_INTEGER
                        or not 0 <= clip["start"] + start <= MAX_SAFE_INTEGER or event.get("type") not in
                        ("controlChange", "channelMode", "programChange", "pitchBend", "channelPressure", "polyPressure")):
                    raise _malformed(f"{path}/midiEvents")
            local = _keyed(_rows(clip.get("notes"), f"{path}/notes"), f"{path}/notes")
            for key, note in local.items():
                notes[key] = None if key in notes else (track, note)
            clips.append((track, clip, local, path))
    aligned = {}
    for index, row in enumerate(_rows(lyrics.get("alignments"), "/lyrics/alignments")):
        path = f"/lyrics/alignments/{index}"
        voice = _resolve(voices, row["voiceId"], f"{path}/voiceId", exact_path=True) if "voiceId" in row else None
        for key in _ids(row.get("unitIds"), f"{path}/unitIds"):
            document = _resolve(document_of_unit, key, f"{path}/unitIds")
            if voice is not None and voice["documentId"] != document:
                raise _malformed(f"{path}/unitIds")
        for key in _ids(row.get("noteIds"), f"{path}/noteIds"):
            reference = _resolve(notes, key, f"{path}/noteIds")
            if reference is None or (voice is not None and (voice["trackId"] != reference[0]["id"] or not _pitched(reference[1]))):
                raise _malformed(f"{path}/noteIds")
            if voice is not None:
                aligned.setdefault(row["voiceId"], set()).add(key)
    for track, clip, local, path in clips:
        used = set()
        for index, performance in enumerate(_rows(clip.get("vocalPerformances", []), f"{path}/vocalPerformances")):
            owner = f"{path}/vocalPerformances/{index}"
            voice_id = performance.get("voiceId")
            voice = _resolve(voices, voice_id, f"{owner}/voiceId", exact_path=True)
            if track["id"] != voice["trackId"] or voice_id in used:
                raise _malformed(f"{owner}/voiceId")
            used.add(voice_id)
            if "noteIds" in performance:
                selected = set(_ids(performance["noteIds"], f"{owner}/noteIds"))
                if (any(not _pitched(_resolve(local, key, f"{owner}/noteIds")) for key in selected)
                        or (local.keys() & aligned.get(voice_id, set())) - selected):
                    raise _malformed(f"{owner}/noteIds")
            phonemes = _keyed(_rows(performance.get("phonemeEvents", []), f"{owner}/phonemeEvents"), f"{owner}/phonemeEvents")
            for phoneme in phonemes.values():
                if _resolve(document_of_unit, phoneme.get("unitId"), f"{owner}/phonemeEvents/unitId") != voice["documentId"]:
                    raise _malformed(f"{owner}/phonemeEvents/unitId")
                if "noteId" in phoneme and not _pitched(_resolve(local, phoneme["noteId"], f"{owner}/phonemeEvents/noteId")):
                    raise _malformed(f"{owner}/phonemeEvents/noteId")
            pitch_targets = set()
            for collection in ("pitchCurves", "expressionCurves", "techniques"):
                for item in _rows(performance.get(collection, []), f"{owner}/{collection}"):
                    if collection != "pitchCurves" and "targetNoteId" not in item:
                        continue
                    target_path = f"{owner}/{collection}/targetNoteId"
                    target = item.get("targetNoteId")
                    if not _pitched(_resolve(local, target, target_path)):
                        raise _malformed(target_path)
                    if collection == "pitchCurves":
                        if target in pitch_targets:
                            raise _malformed(target_path)
                        pitch_targets.add(target)
    return documents, voices


def inspect_draft_core_references(score: dict[str, object]) -> None:
    documents, voices = inspect_core_vocal_references(score, check_midi=True)
    if "specialTracks" in score:
        path = "/specialTracks/tracks"
        profile = _object(score["specialTracks"], "/specialTracks")
        declarations = _keyed(_rows(profile.get("tracks"), path), path)
        vocal_voices = set()
        for identifier, declaration in declarations.items():
            owner = f"{path}/{identifier}"
            kind = declaration.get("kind")
            if kind == "lyrics":
                document_id = declaration.get("documentId")
                _resolve(documents, document_id, f"{owner}/documentId")
                if "voiceIds" in declaration:
                    for voice_id in _ids(declaration["voiceIds"], f"{owner}/voiceIds"):
                        if _resolve(voices, voice_id, f"{owner}/voiceIds")["documentId"] != document_id:
                            raise _malformed(f"{owner}/voiceIds")
            elif kind == "vocal":
                voice_id = declaration.get("voiceId")
                _resolve(voices, voice_id, f"{owner}/voiceId")
                if voice_id in vocal_voices:
                    raise _malformed(f"{owner}/voiceId")
                vocal_voices.add(voice_id)
            elif kind == "chorus":
                for member in _ids(declaration.get("memberTrackIds"), f"{owner}/memberTrackIds"):
                    if _resolve(declarations, member, f"{owner}/memberTrackIds").get("kind") != "vocal":
                        raise _malformed(f"{owner}/memberTrackIds")
            else:
                raise _malformed(f"{owner}/kind")
    if "notation" in score:
        _inspect_notation(score)
    if "interchange" in score:
        inspect_interchange(score)
    inspect_draft_entity_refs(score)


def _create_draft_entity_resolver(score, production=None, *, packaged=False):
    index = {}
    ambiguous = object()

    def add(domain, entity_type, value, owner=None):
        key = f"{domain}/{entity_type}"
        entries = index.setdefault(key, {})
        for row in _rows(value, key):
            identifier = row.get("id")
            if not isinstance(identifier, str) or not identifier:
                raise _malformed(key)
            entries[identifier] = ambiguous if identifier in entries else owner

    lyrics, timeline, harmony = score["lyrics"], score["timeline"], score["harmony"]
    special = _object(score.get("specialTracks", {}), "/specialTracks")
    core = {"track": score["tracks"], "resource": score["resources"], "soundSlot": score["soundSlots"],
            "takeGroup": score.get("takeGroups", []), "performancePlan": score.get("performancePlans", []),
            "section": timeline["sections"], "chord": harmony["chords"], "scale": harmony["scales"],
            "lyricDocument": lyrics["documents"], "lyricPhrase": lyrics["phrases"], "lyricUnit": lyrics["units"],
            "lyricAlignment": lyrics["alignments"], "lyricVoice": lyrics.get("voices", []), "specialTrack": special.get("tracks", [])}
    for entity_type, value in core.items():
        add("core", entity_type, value)
    for track in score["tracks"]:
        add("core", "clip", track["clips"], track["id"])
        for clip in track["clips"]:
            for entity_type, field in (("note", "notes"), ("midiEvent", "midiEvents"), ("vocalPerformance", "vocalPerformances")):
                add("core", entity_type, clip.get(field, []), clip["id"])
    for plan in score.get("performancePlans", []):
        add("core", "visit", plan.get("visits", []), plan.get("id"))
    model = _object(score.get("musicalModel", {}), "/musicalModel")
    for entity_type, field in (("object", "objects"), ("relation", "relations"), ("clock", "clocks"),
                               ("timeMap", "timeMaps"), ("occurrence", "occurrences")):
        add("model", entity_type, model.get(field, []))
    add("model", "document", [model] if "id" in model else [])
    notation = _object(score.get("notation", {}), "/notation")
    for entity_type, field in (("part", "parts"), ("partGroup", "partGroups"), ("instrument", "instruments"), ("staff", "staves"),
                               ("voice", "voices"), ("measure", "measures"), ("event", "events"), ("attributeChange", "attributeChanges"),
                               ("mark", "marks"), ("span", "spans"), ("lyric", "lyrics"), ("navigation", "navigation"), ("layout", "layouts")):
        add("notation", entity_type, notation.get(field, []), notation.get("id"))
    add("notation", "document", [notation] if "id" in notation else [], notation.get("id"))
    production_types = {"asset": "assets", "audioRegion": "audioRegions", "channel": "channels", "device": "devices", "audioTakeGroup": "audioTakeGroups"}
    for entity_type, field in production_types.items():
        add("production", entity_type, production.get(field, []) if production is not None else [])

    audio_types = {"source": "sources", "analysis": "analyses", "hypothesis": "hypotheses", "object": "objects",
                   "representation": "representations", "decomposition": "decompositions", "editPlan": "editPlans", "render": "renders"}

    def index_audio():
        if "audio/editPlan" in index:
            return
        audio = _object(production.get("audioModel", {}) if production is not None else {}, "/audioModel")
        for entity_type, field in audio_types.items():
            add("audio", entity_type, audio.get(field, []))
        add("audio", "document", [audio] if "id" in audio else [])
        for plan in _rows(audio.get("editPlans", []), "/audioModel/editPlans"):
            add("audio", f"operation/{plan.get('id')}", plan.get("operations", []), plan.get("id"))

    def check(row, path):
        domain, entity_type, identifier, owner_id = (row.get(key) for key in ("domain", "type", "id", "ownerId"))
        if (not all(isinstance(value, str) and value for value in (domain, entity_type, identifier))
                or ("ownerId" in row and (not isinstance(owner_id, str) or not owner_id))
                or row.keys() - {"domain", "type", "id", "ownerId"}):
            raise _malformed(path)
        if domain == "production" and not packaged and entity_type in production_types:
            return
        if domain == "audio":
            if entity_type == "operation":
                if owner_id is None:
                    raise _malformed(path)
                if not packaged and production is None:
                    return
                index_audio()
                plans = index["audio/editPlan"]
                operations = index.get(f"audio/operation/{owner_id}", {})
                if (owner_id not in plans or plans[owner_id] is ambiguous
                        or identifier not in operations or operations[identifier] is ambiguous):
                    raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Missing or ambiguous scoped Audio operation at {path}.")
                return
            if entity_type == "document" or entity_type in audio_types:
                if owner_id is not None:
                    raise _malformed(path)
                if not packaged and production is None:
                    return
                index_audio()
        key = f"{domain}/{entity_type}"
        entries = index.get(key)
        if entries is None:
            if key in ("core/note", "core/clip", "core/midiEvent", "core/vocalPerformance", "core/visit"):
                raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Missing typed Core entity at {path}.")
            raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Unsupported EntityRef domain or type at {path}.")
        owner = _resolve(entries, identifier, path)
        if owner is ambiguous:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Ambiguous typed entity at {path}.")
        if (domain == "notation" and owner_id is not None and owner_id != owner) or (domain != "notation" and owner_id != owner):
            raise _malformed(path)

    return check


def inspect_draft_entity_refs(score, production=None, *, packaged=False):
    if "notation" not in score and "interchange" not in score and "musicalModel" not in score:
        return
    check = _create_draft_entity_resolver(score, production, packaged=packaged)
    model = _object(score.get("musicalModel", {}), "/musicalModel")
    notation = _object(score.get("notation", {}), "/notation")
    if "musicalModel" in score:
        _inspect_model_time(score, model, production, check)

    inspect_interchange_targets(score, production, packaged=packaged, resolver=check)
    for layout in _rows(notation.get("layouts", []), "/notation/layouts"):
        path = f"/notation/layouts/{layout.get('id')}/targetRefs"
        for target in _rows(layout.get("targetRefs", []), path):
            check(target, path)
    for relation in _rows(model.get("relations", []), "/musicalModel/relations"):
        path = f"/musicalModel/relations/{relation.get('id')}"
        status = relation.get("status")
        if status not in ("proposed", "confirmed", "rejected", "stale", "conflicted"):
            raise _malformed(f"{path}/status")
        if status not in ("proposed", "confirmed"):
            continue
        for field in ("from", "to"):
            endpoints = _rows(relation.get(field), f"{path}/{field}")
            distinct = set()
            if not endpoints:
                raise _malformed(f"{path}/{field}")
            for target in endpoints:
                check(target, f"{path}/{field}")
                key = tuple(target.get(key) for key in ("domain", "type", "id", "ownerId"))
                if key in distinct:
                    raise _malformed(f"{path}/{field}")
                distinct.add(key)
        if "occurrenceId" in relation:
            check({"domain": "model", "type": "occurrence", "id": relation["occurrenceId"]}, f"{path}/occurrenceId")
        if "timeMapIds" in relation:
            maps = relation["timeMapIds"]
            if not isinstance(maps, list) or any(not isinstance(key, str) for key in maps) or len(set(maps)) != len(maps):
                raise _malformed(f"{path}/timeMapIds")
            for identifier in maps:
                check({"domain": "model", "type": "timeMap", "id": identifier}, f"{path}/timeMapIds")


def _inspect_model_time(score, model, production, check):
    clocks = _keyed(_rows(model.get("clocks"), "/musicalModel/clocks"), "/musicalModel/clocks")
    occurrences = _keyed(_rows(model.get("occurrences"), "/musicalModel/occurrences"), "/musicalModel/occurrences")
    plans = _keyed(_rows(score.get("performancePlans", []), "/performancePlans"), "/performancePlans")
    assets = _keyed(_rows(production.get("assets", []) if production is not None else [], "/production/assets"), "/production/assets")

    def finite(identifier, path):
        plan = _resolve(plans, identifier, path)
        if plan.get("mode") != "orderedFinite":
            raise _malformed(path)
        return plan

    def positive_integer(value, maximum):
        return type(value) is float and value.is_integer() and 1 <= value <= maximum

    for identifier, clock in clocks.items():
        path = f"/musicalModel/clocks/{identifier}"
        unit, role = clock.get("unit"), clock.get("role")
        if unit not in ("quarter", "tick", "second", "sampleFrame") or role not in ("sourceScore", "performance", "audioAsset", "notationMeasure"):
            raise _malformed(path)
        owner = _object(clock["owner"], f"{path}/owner") if "owner" in clock else None
        if owner is not None:
            check(owner, f"{path}/owner")
        if unit == "tick" and (not positive_integer(clock.get("ppq"), 960000)
                               or (role in ("sourceScore", "performance") and clock["ppq"] != score["ppq"])):
            raise _malformed(f"{path}/ppq")
        if role == "notationMeasure" and (unit != "quarter" or owner is None or owner.get("domain") != "notation" or owner.get("type") != "measure"):
            raise _malformed(f"{path}/owner")
        if role == "performance":
            if owner is None or owner.get("domain") != "core" or owner.get("type") != "performancePlan":
                raise _malformed(f"{path}/owner")
            finite(owner["id"], f"{path}/owner")
        if role == "audioAsset" or unit == "sampleFrame":
            if owner is None or owner.get("domain") != "production" or owner.get("type") != "asset":
                raise _malformed(f"{path}/owner")
            if unit == "sampleFrame" and not positive_integer(clock.get("sampleRateHz"), 768000):
                raise _malformed(f"{path}/sampleRateHz")
            if production is not None:
                asset = _resolve(assets, owner["id"], f"{path}/owner")
                if asset.get("purpose") != "audioSource" or (unit == "sampleFrame" and asset.get("sampleRateHz") != clock["sampleRateHz"]):
                    raise _malformed(path)
    visits_by_plan = {}
    for identifier, occurrence in occurrences.items():
        path = f"/musicalModel/occurrences/{identifier}"
        plan = finite(occurrence.get("performancePlanId"), f"{path}/performancePlanId")
        if plan["id"] not in visits_by_plan:
            visits_by_plan[plan["id"]] = _keyed(_rows(plan.get("visits"), f"{path}/visitId"), f"{path}/visitId")
        _resolve(visits_by_plan[plan["id"]], occurrence.get("visitId"), f"{path}/visitId")
        if "source" in occurrence:
            check(_object(occurrence["source"], f"{path}/source"), f"{path}/source")
    for time_map in _rows(model.get("timeMaps"), "/musicalModel/timeMaps"):
        path = f"/musicalModel/timeMaps/{time_map.get('id')}"
        _resolve(clocks, time_map.get("fromClockId"), f"{path}/fromClockId")
        _resolve(clocks, time_map.get("toClockId"), f"{path}/toClockId")
        anchors = _rows(time_map.get("anchors"), f"{path}/anchors")
        if (time_map["fromClockId"] == time_map["toClockId"] or time_map.get("interpolation") != "linear" or len(anchors) < 2
                or time_map.get("kind") not in ("notationToScore", "scoreToAudio", "sourceToPerformance", "warp", "alignment")
                or time_map.get("accuracy") not in ("exact", "estimated", "approximated")
                or time_map.get("status") not in ("valid", "stale", "conflicted")):
            raise _malformed(path)
        if "occurrenceId" in time_map:
            _resolve(occurrences, time_map["occurrenceId"], f"{path}/occurrenceId")
        if "maxError" in time_map:
            _rational(time_map["maxError"], f"{path}/maxError")
        previous = ()
        for index, anchor in enumerate(anchors):
            pair = tuple(_rational(anchor.get(field), f"{path}/anchors/{index}/{field}", nonnegative=False)
                         for field in ("source", "target"))
            if any(n * prior_d <= prior_n * d for (n, d), (prior_n, prior_d) in zip(pair, previous)):
                raise _malformed(f"{path}/anchors/{index}")
            previous = pair


def _inspect_notation(score):
    notation = _object(score["notation"], "/notation")
    if notation.get("profileVersion") != "1.0.0" or not isinstance(notation.get("id"), str) or not notation["id"]:
        raise _malformed("/notation")
    seen = {notation["id"]}
    required = {"parts", "staves", "voices", "measures", "events"}
    registry = {}
    for field in ("parts", "staves", "voices", "measures", "events", "partGroups", "instruments", "attributeChanges",
                  "marks", "spans", "lyrics", "navigation", "layouts"):
        path = f"/notation/{field}"
        entries = _keyed(_rows(notation.get(field, None if field in required else []), path), path)
        if seen.intersection(entries):
            raise _malformed(path)
        seen.update(entries)
        registry[field] = entries
    model = _object(score.get("musicalModel", {"objects": []}), "/musicalModel")
    objects = _keyed(_rows(model.get("objects"), "/musicalModel/objects"), "/musicalModel/objects")
    for collection in ("staves", "voices", "measures", "events"):
        for identifier, entry in registry[collection].items():
            path = f"/notation/{collection}/{identifier}"
            part_id = entry.get("partId")
            _resolve(registry["parts"], part_id, f"{path}/partId")
            if collection == "voices" and "defaultStaffId" in entry:
                if _resolve(registry["staves"], entry["defaultStaffId"], f"{path}/defaultStaffId").get("partId") != part_id:
                    raise _malformed(f"{path}/defaultStaffId")
            if collection == "events":
                for field, target in (("staffId", "staves"), ("voiceId", "voices"), ("measureId", "measures")):
                    if _resolve(registry[target], entry.get(field), f"{path}/{field}").get("partId") != part_id:
                        raise _malformed(f"{path}/{field}")
    for collection, field, target in (("parts", "instrumentIds", "instruments"), ("events", "instrumentIds", "instruments"),
                                      ("partGroups", "partIds", "parts"), ("measures", "alignedMeasureIds", "measures")):
        for identifier, entry in registry[collection].items():
            if collection != "partGroups" and (field not in entry or entry[field] == []):
                continue
            path = f"/notation/{collection}/{identifier}/{field}"
            for key in _ids(entry.get(field), path):
                _resolve(registry[target], key, path)
    for collection in ("parts", "events"):
        for identifier, entry in registry[collection].items():
            if "musicalObjectId" in entry:
                _resolve(objects, entry["musicalObjectId"], f"/notation/{collection}/{identifier}/musicalObjectId")
    for identifier, lyric in registry["lyrics"].items():
        _resolve(registry["events"], lyric.get("eventId"), f"/notation/lyrics/{identifier}/eventId")

    def anchor(value, path):
        row = _object(value, path)
        if "eventId" in row:
            if row.get("edge") not in ("start", "end") or "measureId" in row or "offsetQuarter" in row:
                raise _malformed(path)
            _resolve(registry["events"], row["eventId"], path)
        else:
            if "edge" in row:
                raise _malformed(path)
            measure = _resolve(registry["measures"], row.get("measureId"), path)
            offset, scale = _rational(row.get("offsetQuarter"), path)
            extent, divisions = _rational(measure.get("durationQuarter"), path)
            if offset * divisions > extent * scale:
                raise _malformed(path)

    grace_parents = {}
    grace_orders = set()
    for identifier, event in registry["events"].items():
        path = f"/notation/events/{identifier}"
        measure = _resolve(registry["measures"], event.get("measureId"), f"{path}/measureId")
        offset, offset_scale = _rational(event.get("offsetQuarter"), f"{path}/offsetQuarter")
        duration, duration_scale = _rational(event.get("durationQuarter"), f"{path}/durationQuarter")
        extent, extent_scale = _rational(measure.get("durationQuarter"), f"{path}/measureId")
        if (("grace" not in event and duration == 0) or ("grace" in event and (duration != 0 or duration_scale != 1))
                or (offset * duration_scale + duration * offset_scale) * extent_scale > extent * offset_scale * duration_scale):
            raise _malformed(f"{path}/durationQuarter")
        if "grace" in event:
            grace = _object(event["grace"], f"{path}/grace")
            target = _resolve(registry["events"], grace.get("anchorEventId"), f"{path}/grace/anchorEventId")
            order = grace.get("order")
            if (target.get("partId") != event.get("partId") or grace.get("placement") not in ("before", "after")
                    or type(order) is not float or not order.is_integer() or not 0 <= order <= MAX_SAFE_INTEGER):
                raise _malformed(f"{path}/grace")
            key = (target["id"], grace["placement"], order)
            if key in grace_orders:
                raise _malformed(f"{path}/grace/order")
            grace_orders.add(key)
            grace_parents[identifier] = target["id"]
    checked_grace = set()
    for identifier in grace_parents:
        chain = set()
        current = identifier
        while current is not None and current not in checked_grace:
            if current in chain:
                raise _malformed(f"/notation/events/{current}/grace/anchorEventId")
            chain.add(current)
            current = grace_parents.get(current)
        checked_grace.update(chain)

    for identifier, mark in registry["marks"].items():
        anchor(mark.get("anchor"), f"/notation/marks/{identifier}/anchor")
    for identifier, span in registry["spans"].items():
        anchor(span.get("start"), f"/notation/spans/{identifier}/start")
        anchor(span.get("end"), f"/notation/spans/{identifier}/end")
    for identifier, item in registry["navigation"].items():
        anchor(item.get("anchor"), f"/notation/navigation/{identifier}/anchor")
        if "end" in item:
            anchor(item["end"], f"/notation/navigation/{identifier}/end")
    if "performancePlanRefs" in notation:
        path = "/notation/performancePlanRefs"
        plans = _keyed(_rows(score.get("performancePlans", []), "/performancePlans"), "/performancePlans")
        for ref in _rows(notation["performancePlanRefs"], path):
            if ref.get("domain") != "core" or ref.get("type") != "performancePlan" or "ownerId" in ref:
                raise _malformed(path)
            _resolve(plans, ref.get("id"), path)


def inspect_interchange_targets(score, production=None, *, packaged=False, resolver=None) -> tuple[str, ...]:
    if "interchange" not in score:
        return ()
    interchange = _object(score["interchange"], "/interchange")
    deferred = []
    def check_targets(value, path, required):
        nonlocal resolver
        targets = _rows(value, path)
        if required and not targets:
            raise _malformed(path)
        for i, target in enumerate(targets):
            pointer = f"{path}/{i}"
            if resolver is None:
                resolver = _create_draft_entity_resolver(score, production, packaged=packaged)
            resolver(target, pointer)
            if not packaged and production is None and target.get("domain") in ("production", "audio"):
                deferred.append(pointer)

    for index, binding in enumerate(_rows(interchange.get("bindings"), "/interchange/bindings")):
        if binding.get("status") in ("mapped", "estimated"):
            check_targets(binding.get("targets"), f"/interchange/bindings/{index}/targets", True)
    for index, conversion in enumerate(_rows(interchange.get("conversions"), "/interchange/conversions")):
        path = f"/interchange/conversions/{index}/decisions"
        for i, decision in enumerate(_rows(conversion.get("decisions"), path)):
            if "targets" in decision and decision.get("disposition") in ("mapped", "approximated"):
                check_targets(decision["targets"], f"{path}/{i}/targets", False)
    return tuple(deferred)


def _inspect_interchange_locator(value, path, source_length=None):
    locator = _object(value, path)
    kind, text = locator.get("kind"), locator.get("value")
    if not isinstance(text, str) or not text:
        raise _malformed(f"{path}/value")
    if kind not in ("xmlId", "xpath", "byteRange", "midiEvent", "pageRegion", "opaque") or (
        locator.keys() - {"kind", "value", "namespaces", "pageIndex", "region"}
    ):
        raise _malformed(path)
    if "namespaces" in locator and any(not isinstance(uri, str) for uri in
                                       _object(locator["namespaces"], f"{path}/namespaces").values()):
        raise _malformed(f"{path}/namespaces")
    if kind == "pageRegion" or "pageIndex" in locator:
        page_index = locator.get("pageIndex")
        if type(page_index) is not float or not page_index.is_integer() or not 0 <= page_index <= MAX_SAFE_INTEGER:
            raise _malformed(f"{path}/pageIndex")
    if kind == "pageRegion" or "region" in locator:
        region = _object(locator.get("region"), f"{path}/region")
        if region.keys() != {"x", "y", "width", "height"} or any(type(number) is not float for number in region.values()):
            raise _malformed(f"{path}/region")
        x, y, width, height = (region[key] for key in ("x", "y", "width", "height"))
        if x < 0 or y < 0 or width <= 0 or height <= 0 or x + width > 1 or y + height > 1:
            raise _malformed(f"{path}/region")
    if kind not in ("byteRange", "midiEvent"):
        return
    if not re.fullmatch(r"[0-9]+:[0-9]+", text):
        raise _malformed(f"{path}/value")
    if kind == "midiEvent":
        return
    offset, length = (part.lstrip("0") for part in text.split(":"))
    if not length:
        raise _malformed(f"{path}/value")
    if source_length is not None:
        digits = len(str(source_length))
        if len(offset) > digits or len(length) > digits or int(offset or "0") + int(length) > source_length:
            raise _malformed(f"{path}/value")


def inspect_interchange(score: dict[str, object], resource_length=None) -> set[str]:
    """Return resources whose exact bytes must be locally bound in a draft OSTFP."""
    required = set()
    if "interchange" not in score:
        return required
    interchange = _object(score["interchange"], "/interchange")
    if interchange.get("profileVersion") != "1.0.0":
        raise _malformed("/interchange/profileVersion")
    resources = _keyed(_rows(score["resources"], "/resources"), "/resources")
    sources = _keyed(_rows(interchange.get("sources"), "/interchange/sources"), "/interchange/sources")

    def check_resource(entry, path, retained):
        resource = _resolve(resources, entry.get("resourceId"), f"{path}/resourceId")
        digest = entry.get("sha256")
        if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest) or digest != resource.get("sha256"):
            raise SdkError("SDK.STALE_ARTIFACT", f"Interchange resource digest mismatch at {path}.")
        if retained:
            required.add(resource["id"])

    for identifier, entry in sources.items():
        path = f"/interchange/sources/{identifier}"
        if type(entry.get("originalPreserved")) is not bool:
            raise _malformed(f"{path}/originalPreserved")
        check_resource(entry, path, entry["originalPreserved"])
        if "parentSourceId" in entry:
            _resolve(sources, entry["parentSourceId"], f"{path}/parentSourceId")
    checked = set()
    for source in sources:
        chain = set()
        key = source
        while key is not None and key not in checked:
            if key in chain:
                raise _malformed(f"/interchange/sources/{key}/parentSourceId")
            chain.add(key)
            key = sources[key].get("parentSourceId")
        checked.update(chain)
    for collection in ("bindings", "fragments", "conversions"):
        entries = _keyed(_rows(interchange.get(collection), f"/interchange/{collection}"), f"/interchange/{collection}")
        for identifier, entry in entries.items():
            path = f"/interchange/{collection}/{identifier}"
            if collection == "conversions":
                _inspect_interchange_conversion(entry, path, sources, resources, required)
            else:
                source = _resolve(sources, entry.get("sourceId"), f"{path}/sourceId")
                if collection == "bindings" or "locator" in entry:
                    locator = _object(entry.get("locator"), f"{path}/locator")
                    current = entry.get("status") not in ("stale", "unresolved", "conflicted")
                    length = (resource_length(source["resourceId"])
                              if locator.get("kind") == "byteRange" and current and resource_length is not None else None)
                    _inspect_interchange_locator(locator, f"{path}/locator", length)
                if collection == "fragments":
                    check_resource(entry, path, True)
    return required


def _inspect_interchange_conversion(entry, path, sources, resources, required):
    source_ids = entry.get("sourceIds")
    if not isinstance(source_ids, list):
        raise _malformed(f"{path}/sourceIds")
    inputs = [_resolve(sources, identifier, f"{path}/sourceIds") for identifier in source_ids]
    if len(set(source_ids)) != len(source_ids):
        raise _malformed(f"{path}/sourceIds")
    output = _resolve(resources, entry["outputResourceId"], f"{path}/outputResourceId") if "outputResourceId" in entry else None
    features = set()
    for index, decision in enumerate(_rows(entry.get("decisions"), f"{path}/decisions")):
        pointer = f"{path}/decisions/{index}"
        for key in ("code", "feature", "message"):
            if not isinstance(decision.get(key), str) or not decision[key]:
                raise _malformed(f"{pointer}/{key}")
        if decision.get("disposition") not in ("mapped", "preservedOpaque", "approximated", "omitted", "conflicted", "unsupported"):
            raise _malformed(f"{pointer}/disposition")
        severity = decision.get("severity")
        if severity not in ("info", "warning", "error") or (entry.get("status") == "complete" and severity == "error"):
            raise _malformed(f"{pointer}/severity")
        if "sourceId" in decision:
            _resolve(sources, decision["sourceId"], f"{pointer}/sourceId")
        features.add(decision["feature"])
    fidelity = entry.get("fidelity")
    if fidelity == "semanticSubset" or "featureScope" in entry:
        scope = entry.get("featureScope")
        if (not isinstance(scope, list) or not scope or any(not isinstance(feature, str) or not feature for feature in scope)
                or len(set(scope)) != len(scope) or (fidelity == "semanticSubset" and not set(scope) <= features)):
            raise _malformed(f"{path}/featureScope")
    if fidelity == "byteIdentical":
        originals = [source for source in inputs if source.get("originalPreserved") is True]
        if entry.get("direction") != "export" or entry.get("status") == "failed" or not originals:
            raise _malformed(f"{path}/fidelity")
        if output is not None and not any(source["sha256"] == output.get("sha256") for source in originals):
            raise SdkError("SDK.STALE_ARTIFACT", f"Byte-identical Interchange output disagrees with the original at {path}/outputResourceId.")
    if output is not None:
        required.add(output["id"])
