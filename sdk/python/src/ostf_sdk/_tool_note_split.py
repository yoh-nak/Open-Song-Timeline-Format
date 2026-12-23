"""Read-only validation for draft note-splitting proposals."""

import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from . import ArtifactIdentity, ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._core import CoreInspection, _inspect_core_value
from ._json import _extend_validated_scale_targets, _replace_validated_clip_note_rows, parse_json
from ._validation import _ordered_finite_visits, _require_core_note_edit_extension_review, _visit_source_ranges, _visit_tick_range


@dataclass(frozen=True, slots=True)
class DraftCoreNoteSplitOutput:
    original: ByteSequence
    output: ByteSequence
    inspection: CoreInspection


def write_draft_core_note_splits(
    source: bytes, expected: ArtifactIdentity, max_byte_length: int, track_id: str, clip_id: str,
    selected_ids: Sequence[str], proposal: bytes, new_note_ids: Sequence[str],
) -> DraftCoreNoteSplitOutput:
    """Prepare an edit to direct Notes in a baseline or native Core Score."""
    original = ByteSequence.capture(source, max_byte_length)
    if original.identify() != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since the Note split selection.")
    data = original.copy_bytes()
    root = parse_json(data)
    version = root.get("version") if isinstance(root, dict) else None
    if version not in ("5.4.0", "6.0.0-draft.1", "6.0.0"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Core 5.4.0, 6.0.0-draft.1 or 6.0.0.")
    _inspect_core_value(original, root, version)
    root_fields = set("format version ppq song timeline harmony tracks soundSlots lyrics resources performancePlans extensions".split())
    if version != "5.4.0":
        root_fields.add("document")
    if (root.keys() - root_fields
            or not all(isinstance(value, list) and not value for value in root["lyrics"].values())
            or root["harmony"].keys() - {"chords", "scales"}
            or not isinstance(root["harmony"].get("chords"), list) or not isinstance(root["harmony"].get("scales", []), list)):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Core references require separate Note split review.")
    if any(not isinstance(track, dict) or not isinstance(track.get("clips", []), list)
           or any(not isinstance(clip, dict) or not isinstance(clip.get("notes", []), list)
                  for clip in track.get("clips", [])) for track in root["tracks"]):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected Track, Clip and Note containers.")
    def fields(value, allowed):
        return isinstance(value, dict) and value.keys() <= set(allowed.split())

    def valid_id(value):
        return isinstance(value, str) and bool(value)

    def invalid_direction():
        return SdkError("SDK.INVALID_STRUCTURE", "Invalid playingRole Direction or Visit replacement for Note split.")

    role_cache = {}
    checks = 0

    def spend():
        nonlocal checks
        checks += 1
        if checks > 100000:
            raise SdkError("SDK.RESOURCE_LIMIT", "Performance Plan Note split check limit exceeded.")

    def role_directions(track):
        key = id(track)
        if key in role_cache:
            return role_cache[key]
        rows = track.get("directions", [])
        if not isinstance(rows, list):
            raise invalid_direction()
        roles, ids = {}, set()
        for direction in rows:
            spend()
            if not isinstance(direction, dict) or not valid_id(direction.get("id")) or direction["id"] in ids:
                raise invalid_direction()
            ids.add(direction["id"])
            if direction.get("type") != "playingRole":
                continue
            parameters = direction.get("parameters")
            if (not fields(direction, "id start duration label instruction type parameters")
                    or any(key in direction and not isinstance(direction[key], str) for key in ("label", "instruction"))
                    or not fields(parameters, "role") or not valid_id(parameters.get("role"))):
                raise invalid_direction()
            start, end = _visit_tick_range(direction.get("start"), direction.get("duration"))
            roles[direction["id"]] = (start, end, parameters["role"])
        ordered = sorted(roles.values())
        if any(current[0] < previous[1] for previous, current in zip(ordered, ordered[1:])):
            raise invalid_direction()
        role_cache[key] = roles
        return roles

    if "performancePlans" in root:
        def invalid_plan():
            return SdkError("SDK.INVALID_STRUCTURE", "Invalid Performance Plan for Note split.")

        plans = root["performancePlans"]
        if not isinstance(plans, list):
            raise invalid_plan()
        plan_ids = set()
        owners = {}
        for track in root["tracks"]:
            identifier = track.get("id")
            if valid_id(identifier):
                owners[identifier] = None if identifier in owners else track

        for plan in plans:
            spend()
            if (not fields(plan, "id name mode defaultRealization visits") or not valid_id(plan.get("id"))
                    or plan["id"] in plan_ids or plan.get("mode") != "orderedFinite"
                    or plan.get("defaultRealization") not in ("fixed", "silent", "unspecified")
                    or ("name" in plan and not isinstance(plan["name"], str))
                    or not isinstance(plan.get("visits"), list) or not plan["visits"]):
                raise invalid_plan()
            plan_ids.add(plan["id"])
            visit_ids = set()
            for visit in _ordered_finite_visits(plan, spend):
                if (not fields(visit, "id ordinal label sourceSectionIds sourceRange parts") or not valid_id(visit.get("id"))
                        or visit["id"] in visit_ids or ("label" in visit and not isinstance(visit["label"], str))
                        or not isinstance(visit.get("parts"), list)
                        or ("sourceRange" in visit and not fields(visit["sourceRange"], "start duration"))):
                    raise invalid_plan()
                visit_ids.add(visit["id"])
                ranges = _visit_source_ranges(root, visit, spend)
                parts = set()
                for part in visit["parts"]:
                    spend()
                    if (not fields(part, "trackId realization role replacesDirectionIds") or not valid_id(part.get("trackId"))
                            or owners.get(part["trackId"]) is None or part["trackId"] in parts
                            or part.get("realization") not in ("fixed", "open", "silent")
                            or ("role" in part and not valid_id(part["role"]))):
                        raise invalid_plan()
                    parts.add(part["trackId"])
                    replacements = part.get("replacesDirectionIds", [])
                    if (not isinstance(replacements, list) or any(not valid_id(value) for value in replacements)
                            or len(set(replacements)) != len(replacements) or (replacements and "role" not in part)):
                        raise invalid_direction()
                    if "role" in part:
                        intersecting = {}
                        for direction_id, (start, end, role) in role_directions(owners[part["trackId"]]).items():
                            for low, high in ranges:
                                spend()
                                if start < high and low < end:
                                    intersecting[direction_id] = role
                                    break
                        replaced = set(replacements)
                        if (replaced - intersecting.keys() or any(
                                role != part["role"] and direction_id not in replaced
                                for direction_id, role in intersecting.items())):
                            raise invalid_direction()
    tracks = [(i, track) for i, track in enumerate(root["tracks"]) if isinstance(track, dict) and track.get("id") == track_id]
    owned = tracks[0][1].get("clips", []) if len(tracks) == 1 else []
    clips = [(i, clip) for i, clip in enumerate(owned) if isinstance(clip, dict) and clip.get("id") == clip_id]
    if len(clips) != 1:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing or ambiguous Clip owner.")
    track_index, track = tracks[0]
    clip_index, clip = clips[0]
    start, duration = clip.get("start"), clip.get("duration")
    if (track.keys() - set("id name role instrument enabled clips trackType preferredView soundSource directions".split())
            or clip.keys() - set("id name start duration enabled notes".split())
            or not isinstance(clip.get("notes"), list) or not _integer(start, 0, MAX_SAFE_INTEGER)
            or not _integer(duration, 1, MAX_SAFE_INTEGER - start)):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Clip is outside the supported Note split scope.")
    role_directions(track)
    pitch_intervals = []
    improvisation_intervals = []
    key_changes = None

    def valid_tonic(value):
        return (fields(value, "step alter") and value.get("step") in ("A", "B", "C", "D", "E", "F", "G")
                and _integer(value.get("alter"), -2, 2))

    def intervals(values, maximum):
        return (isinstance(values, list) and all(_integer(value, 0, maximum) for value in values)
                and 0 in values and len(set(values)) == len(values))

    def scale_fields(scale):
        return (valid_tonic(scale.get("tonic")) and ("label" not in scale or isinstance(scale["label"], str))
                and intervals(scale.get("intervals"), 11))

    chord_ids = set()
    for chord in root["harmony"]["chords"]:
        spend()
        if (not fields(chord, "id start duration label root intervals bass voicing")
                or not valid_id(chord.get("id")) or chord["id"] in chord_ids or not valid_id(chord.get("label"))
                or (("root" in chord or "intervals" in chord)
                    and (not valid_tonic(chord.get("root")) or not intervals(chord.get("intervals"), 35)))
                or ("bass" in chord and not valid_tonic(chord["bass"]))):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Harmony Chord for Note split.")
        _visit_tick_range(chord.get("start"), chord.get("duration"))
        chord_ids.add(chord["id"])
        if "voicing" in chord:
            voicing = chord["voicing"]
            if (not fields(voicing, "pitches velocities") or not isinstance(voicing.get("pitches"), list)
                    or not voicing["pitches"] or any(not _integer(pitch, 0, 127) for pitch in voicing["pitches"])
                    or ("velocities" in voicing and (not isinstance(voicing["velocities"], list)
                        or len(voicing["velocities"]) != len(voicing["pitches"])
                        or any(value is not None and not _integer(value, 1, 127) for value in voicing["velocities"])))):
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Harmony Chord voicing for Note split.")

    harmony_ranges = {}
    scales = root["harmony"].get("scales", [])
    note_targets = []
    if scales:
        counts = {}

        def index(kind, owner):
            spend()
            identifier = owner.get("id") if isinstance(owner, dict) else None
            if valid_id(identifier):
                key = (kind, identifier)
                counts[key] = counts.get(key, 0) + 1

        for owner in root["tracks"]:
            index("track", owner)
            for item in owner.get("clips", []):
                index("clip", item)
                for note in item.get("notes", []):
                    index("note", note)
        for section in root["timeline"]["sections"]:
            index("section", section)

        for chord_id in chord_ids:
            index("chord", {"id": chord_id})

        for scale_index, scale in enumerate(scales):
            spend()
            if (not fields(scale, "id start duration tonic intervals label targets") or not valid_id(scale.get("id"))
                    or scale["id"] in harmony_ranges or not scale_fields(scale)):
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Harmony Scale for Note split.")
            harmony_ranges[scale["id"]] = _visit_tick_range(scale.get("start"), scale.get("duration"))
            if "targets" not in scale:
                continue
            targets = scale["targets"]
            if not isinstance(targets, list) or not targets:
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Harmony Scale targets for Note split.")
            seen = set()
            for target_index, target in enumerate(targets):
                spend()
                if (not fields(target, "type id") or not valid_id(target.get("id"))
                        or target.get("type") not in ("section", "track", "clip", "chord", "note")):
                    raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Harmony Scale target for Note split.")
                key = (target["type"], target["id"])
                if key in seen or counts.get(key) != 1:
                    raise SdkError("SDK.INVALID_STRUCTURE", "Duplicate or unresolved Harmony Scale target for Note split.")
                seen.add(key)
                if target["type"] == "note":
                    note_targets.append((scale_index, target_index, target["id"]))

    def supported_key(key):
        return (fields(key, "state tonic mode label") and key.get("state") == "tonal" and valid_tonic(key.get("tonic"))
                and ("label" not in key or isinstance(key["label"], str))
                and key.get("mode") in ("major", "minor", "dorian", "phrygian", "lydian", "mixolydian", "locrian"))

    def pitch_bounds(value):
        low, high = value.get("lowPitch"), value.get("highPitch")
        if not _integer(low, 0, 127) or not _integer(high, low, 127):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Note split pitch range bounds.")
        return low, high

    for direction in track.get("directions", []):
        kind = direction.get("type")
        if kind == "playingRole":
            continue
        if kind == "vendor":
            point = "at" in direction
            parameters = direction.get("parameters")
            if (not fields(direction, "id at label instruction type parameters" if point
                           else "id start duration label instruction type parameters")
                    or any(key in direction and not isinstance(direction[key], str) for key in ("label", "instruction"))
                    or not fields(parameters, "namespace name version data")
                    or not isinstance(parameters.get("namespace"), str)
                    or not re.fullmatch(r"[a-z][a-z0-9-]*(?:\.[a-z][a-z0-9-]*){2,}", parameters["namespace"])
                    or parameters["namespace"].startswith("org.ostf.")
                    or not isinstance(parameters.get("name"), str) or not parameters["name"]
                    or ("version" in parameters and (not isinstance(parameters["version"], str) or not parameters["version"]))
                    or not isinstance(parameters.get("data"), dict)):
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid vendor Direction for Note split.")
            if point:
                tick = direction["at"]
                if not isinstance(tick, float) or not tick.is_integer() or not 0 <= tick <= MAX_SAFE_INTEGER:
                    raise SdkError("SDK.INVALID_STRUCTURE", "Invalid vendor Direction point Tick.")
            else:
                _visit_tick_range(direction.get("start"), direction.get("duration"))
            continue
        if (not fields(direction, "id start duration label instruction type parameters")
                or any(key in direction and not isinstance(direction[key], str) for key in ("label", "instruction"))):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Direction fields for Note split.")
        interval = _visit_tick_range(direction.get("start"), direction.get("duration"))
        parameters = direction.get("parameters")
        if kind == "improvisation":
            if (not fields(parameters, "pitchSource adherence") or parameters.get("adherence") not in ("strict", "preferred")
                    or not fields(parameters.get("pitchSource"), "type scale scaleIds")):
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid improvisation Direction for Note split.")
            source = parameters["pitchSource"]
            source_type = source.get("type")
            if source_type == "explicitScale":
                scale = source.get("scale")
                if not fields(source, "type scale") or not fields(scale, "tonic intervals label") or not scale_fields(scale):
                    raise SdkError("SDK.INVALID_STRUCTURE", "Invalid explicitScale for Note split.")
            elif source_type == "songScale":
                scale = root["song"].get("scale")
                if (not fields(source, "type") or not fields(scale, "id tonic intervals label")
                        or not valid_id(scale.get("id")) or not scale_fields(scale)):
                    raise SdkError("SDK.INVALID_STRUCTURE", "Unresolved songScale for Note split.")
            elif source_type == "harmonyScales":
                ids = source.get("scaleIds")
                if (not fields(source, "type scaleIds") or not isinstance(ids, list) or not ids
                        or any(not valid_id(value) for value in ids) or len(set(ids)) != len(ids)):
                    raise SdkError("SDK.INVALID_STRUCTURE", "Invalid harmonyScales reference for Note split.")
                ranges = []
                for scale_id in ids:
                    spend()
                    if scale_id not in harmony_ranges:
                        raise SdkError("SDK.INVALID_STRUCTURE", "Unresolved harmonyScales reference for Note split.")
                    low, high = harmony_ranges[scale_id]
                    low, high = max(low, interval[0]), min(high, interval[1])
                    if low < high:
                        ranges.append((low, high))
                ranges.sort()
                if any(current[0] < previous[1] for previous, current in zip(ranges, ranges[1:])):
                    raise SdkError("SDK.INVALID_STRUCTURE", "Overlapping harmonyScales inside improvisation Direction.")
            elif source_type == "effectiveKeyScale":
                if not fields(source, "type"):
                    raise SdkError("SDK.INVALID_STRUCTURE", "Invalid effectiveKeyScale reference.")
                if key_changes is None:
                    entries = root["timeline"].get("keyChanges", [])
                    if not isinstance(entries, list):
                        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Key changes for Note split.")
                    times, key_ids = set(), set()
                    key_changes = []
                    for entry in entries:
                        spend()
                        if (not fields(entry, "id at key label") or not valid_id(entry.get("id")) or entry["id"] in key_ids
                                or not _integer(entry.get("at"), 1, MAX_SAFE_INTEGER) or entry["at"] in times
                                or "key" not in entry or ("label" in entry and not isinstance(entry["label"], str))):
                            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Key changes for Note split.")
                        times.add(entry["at"])
                        key_ids.add(entry["id"])
                        key_changes.append((entry["at"], entry["key"]))
                    key_changes.sort(key=lambda change: change[0])
                direction_start, direction_end = interval
                key = root["song"].get("key")
                for at, next_key in key_changes:
                    spend()
                    if at >= direction_end:
                        break
                    if at > direction_start and not supported_key(key):
                        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unresolved effectiveKeyScale for Note split.")
                    key = next_key
                if not supported_key(key):
                    raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unresolved effectiveKeyScale for Note split.")
            else:
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported improvisation pitch source on the edited Track.")
            improvisation_intervals.append(interval)
            continue
        if kind != "pitchRange":
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported Direction type on the edited Track.")
        if (not fields(parameters, "lowPitch highPitch constraint")
                or parameters.get("constraint") not in ("strict", "preferred")):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid pitchRange Direction for Note split.")
        low, high = pitch_bounds(parameters)
        instrument = track.get("instrument")
        if isinstance(instrument, dict) and "playablePitchRange" in instrument:
            capability = instrument["playablePitchRange"]
            if not fields(capability, "lowPitch highPitch"):
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid instrument playable pitch range.")
            playable_low, playable_high = pitch_bounds(capability)
            if low < playable_low or high > playable_high:
                raise SdkError("SDK.INVALID_STRUCTURE", "Direction exceeds the instrument playable pitch range.")
        pitch_intervals.append(interval)
    for kind, ranges in (("pitchRange", pitch_intervals), ("improvisation", improvisation_intervals)):
        ranges.sort()
        if any(current[0] < previous[1] for previous, current in zip(ranges, ranges[1:])):
            raise SdkError("SDK.INVALID_STRUCTURE", f"Overlapping {kind} Directions on the edited Track.")
    _check_ids(selected_ids)
    wanted = set(selected_ids)
    if len(wanted) != len(selected_ids):
        raise SdkError("SDK.INVALID_ARGUMENT", "Duplicate selected Note ID.")
    selected, positions = [], {}
    for index, note in enumerate(clip["notes"]):
        key = note.get("id") if isinstance(note, dict) else None
        if isinstance(key, str) and key in wanted:
            if key in positions:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", "Ambiguous selected Note.")
            positions[key] = index, note
    for identifier in selected_ids:
        if identifier not in positions:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing selected Note.")
        index, note = positions[identifier]
        at, length = note.get("start"), note.get("duration")
        probability, deviation, velocity = (note.get(key) for key in ("probability", "velocityDeviation", "velocity"))
        if (note.keys() - set("id start duration pitch velocity enabled releaseVelocity probability velocityDeviation".split())
                or not _integer(at, 0, duration - 1) or not _integer(length, 1, duration - at)
                or not _integer(note.get("pitch"), 0, 127)
                or ("velocity" in note and not _integer(velocity, 1, 127))
                or ("releaseVelocity" in note and not _integer(note["releaseVelocity"], 0, 127))
                or ("probability" in note and not _integer(probability, 0, 1))
                or ("velocityDeviation" in note and (not _integer(deviation, -126, 126)
                    or not _integer(velocity, 1, 127) or not 1 <= velocity + deviation <= 127))
                or ("enabled" in note and type(note["enabled"]) is not bool)):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Selected Note attributes or timing require review.")
        selected.append({"noteId": identifier, "startTick": int(start + at), "endTick": int(start + at + length)})
    reserved = [note["id"] for track in root["tracks"] for clip in track.get("clips", [])
                for note in clip.get("notes", []) if isinstance(note, dict) and isinstance(note.get("id"), str)]
    edits = _plan_note_splits(proposal, selected, [*reserved, *chord_ids, *harmony_ranges], new_note_ids)
    def unchanged(group):
        _, note = positions[group["sourceNoteId"]]
        stroke = group["notes"][0]
        return (len(group["notes"]) == 1 and stroke["startTick"] == start + note["start"]
                and stroke["endTick"] - stroke["startTick"] == note["duration"]
                and stroke["velocity"] == note.get("velocity"))

    edits = [group for group in edits if not unchanged(group)]
    _require_core_note_edit_extension_review(root, len(data), track_id, clip_id,
                                             {group["sourceNoteId"] for group in edits})
    replacements = {}
    for group in edits:
        index, note = positions[group["sourceNoteId"]]
        deviation = note.get("velocityDeviation")
        if deviation is not None and any(not 1 <= stroke["velocity"] + deviation <= 127 for stroke in group["notes"]):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Note split velocity would put the inherited deviation outside 1..127.")
        note = {key: int(value) if key in ("releaseVelocity", "probability", "velocityDeviation") else value
                for key, value in note.items()}
        replacements[index] = [{**note, "pitch": int(note["pitch"]), "id": stroke["noteId"], "start": stroke["startTick"] - int(start),
                                "duration": stroke["endTick"] - stroke["startTick"], "velocity": stroke["velocity"]}
                               for stroke in group["notes"]]
    fragment_ids = {group["sourceNoteId"]: [note["noteId"] for note in group["notes"][1:]] for group in edits}
    target_additions = {}
    for scale_index, target_index, note_id in note_targets:
        additions = fragment_ids.get(note_id)
        if additions:
            target_additions.setdefault(scale_index, {})[target_index] = additions
    edited_notes = (_replace_validated_clip_note_rows(data, track_index, clip_index, replacements, max_byte_length)
                    if replacements else original)
    output = _extend_validated_scale_targets(edited_notes, target_additions, max_byte_length)
    return DraftCoreNoteSplitOutput(original, output, _inspect_core_value(output, parse_json(output.copy_bytes()), version))


def _integer(value, low, high):
    return type(value) in (int, float) and low <= value <= high and value == int(value)


def stage_draft_note_splits(
    source: bytes, selected_notes: Sequence[Mapping[str, object]], expected_revision: int, current_revision: int,
    reserved_ids: Sequence[str], new_note_ids: Sequence[str],
) -> tuple[dict, ...]:
    """Assign host-provided IDs to a proposal at the same project revision."""
    if not all(_integer(value, 0, MAX_SAFE_INTEGER) for value in (expected_revision, current_revision)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative safe revisions.")
    if expected_revision != current_revision:
        raise SdkError("SDK.STALE_ARTIFACT", "Note split selection revision changed.")
    return _plan_note_splits(source, selected_notes, reserved_ids, new_note_ids)


def _check_ids(ids):
    if (not isinstance(ids, Sequence) or isinstance(ids, (str, bytes, bytearray))
            or any(not isinstance(key, str) or not key for key in ids)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a sequence of Note IDs.")


def _plan_note_splits(source, selected_notes, reserved_ids, new_note_ids):
    _check_ids(reserved_ids)
    _check_ids(new_note_ids)
    groups = [group for group in parse_draft_note_splits(source, selected_notes) if group["strokes"]]
    if len(new_note_ids) != sum(len(group["strokes"]) - 1 for group in groups):
        raise SdkError("SDK.INVALID_ARGUMENT", "Incorrect number of new Note IDs.")
    occupied = set(reserved_ids) | {note["noteId"] for note in selected_notes}
    for identifier in new_note_ids:
        if (not isinstance(identifier, str) or re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", identifier) is None
                or identifier in occupied):
            raise SdkError("SDK.INVALID_ARGUMENT", "Invalid or occupied new Note ID.")
        occupied.add(identifier)
    fresh = iter(new_note_ids)
    return tuple({"sourceNoteId": group["noteId"], "notes": tuple(
        {**stroke, "noteId": next(fresh) if index else group["noteId"]}
        for index, stroke in enumerate(group["strokes"])
    )} for group in groups)


def parse_draft_note_splits(source: bytes, selected_notes: Sequence[Mapping[str, object]]) -> tuple[dict, ...]:
    """Check proposed strokes against host-owned selected Note intervals."""
    if len(source) > 65536:
        raise SdkError("SDK.RESOURCE_LIMIT", "Note split proposal exceeds 65536 bytes.")
    selected: dict[str, tuple[int, int]] = {}
    if not isinstance(selected_notes, Sequence) or isinstance(selected_notes, (str, bytes, bytearray)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected selected Note intervals.")
    for note in selected_notes:
        if not isinstance(note, Mapping):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a selected Note interval.")
        identifier, start, end = note.get("noteId"), note.get("startTick"), note.get("endTick")
        if (not isinstance(identifier, str) or not identifier or identifier in selected
                or not _integer(start, 0, MAX_SAFE_INTEGER) or not _integer(end, start + 1, MAX_SAFE_INTEGER)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Invalid or duplicate selected Note interval.")
        selected[identifier] = int(start), int(end)
    groups = parse_json(source, require_number_round_trip=True)
    if not isinstance(groups, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Note split array.")
    seen: set[str] = set()
    result = []
    for row in groups:
        if (not isinstance(row, dict) or row.keys() != {"noteId", "strokes"}
                or not isinstance(row["noteId"], str) or not isinstance(row["strokes"], list) or row["noteId"] in seen):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid or duplicate Note split group.")
        identifier = row["noteId"]
        if identifier not in selected:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Note split is outside the selection.")
        seen.add(identifier)
        cursor, limit = selected[identifier]
        strokes = []
        for stroke in row["strokes"]:
            if not isinstance(stroke, dict) or stroke.keys() != {"startTick", "endTick", "velocity"}:
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Note split stroke.")
            start, end, velocity = stroke["startTick"], stroke["endTick"], stroke["velocity"]
            if not (_integer(start, cursor, limit - 1) and _integer(end, start + 1, limit) and _integer(velocity, 1, 127)):
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid or overlapping Note split stroke.")
            cursor = int(end)
            strokes.append({"startTick": int(start), "endTick": cursor, "velocity": int(velocity)})
        result.append({"noteId": identifier, "strokes": tuple(strokes)})
    return tuple(result)
