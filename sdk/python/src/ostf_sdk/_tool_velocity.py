"""Byte-preserving standalone Core output for scoped tool velocity changes."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from . import ArtifactIdentity, ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._core import CoreInspection, _inspect_core_value
from ._json import _rewrite_validated_note_velocities, parse_json
from ._validation import _audit_clip_choice_dependencies, _audit_core_take_groups


@dataclass(frozen=True, slots=True)
class DraftVelocityChange:
    note_id: str
    before: int | None
    after: int


@dataclass(frozen=True, slots=True)
class DraftClipVelocityEdit:
    track_id: str
    clip_id: str
    selected_note_ids: Sequence[str]
    changes: Sequence[DraftVelocityChange]


def write_draft_core_velocity_batch(
    source: bytes | bytearray, expected: ArtifactIdentity, max_byte_length: int,
    edits: Sequence[DraftClipVelocityEdit],
) -> DraftCoreVelocityOutput:
    """Prepare one candidate for distinct direct Clip owners on a pinned Score."""
    original = ByteSequence.capture(source, max_byte_length)
    if original.identify() != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since the velocity selection.")
    if not edits or len({(edit.track_id, edit.clip_id) for edit in edits}) != len(edits):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected one velocity edit per distinct Clip owner.")
    output = original
    for edit in edits:
        result = write_draft_core_note_velocities(
            output.copy_bytes(), max_byte_length, track_id=edit.track_id, clip_id=edit.clip_id,
            selected_note_ids=edit.selected_note_ids, changes=edit.changes,
        )
        output = result.output
    return DraftCoreVelocityOutput(original, output, result.inspection)


@dataclass(frozen=True, slots=True)
class DraftCoreVelocityOutput:
    original: ByteSequence
    output: ByteSequence
    inspection: CoreInspection


def _velocity(value: object) -> bool:
    return type(value) in (int, float) and 1 <= value <= 127 and value == int(value)


def _tick(value):
    return type(value) in (int, float) and 0 <= value <= MAX_SAFE_INTEGER and value == int(value)


def resolve_draft_core_velocity_comp_spans(
    source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str,
    start_tick: int, end_tick: int,
) -> tuple[dict, ...]:
    """Validate Core Take Groups before looking up a host-selected Comp."""
    _, track_id, comp = _read_draft_core_comp(source, max_byte_length, max_checks, group_id, comp_id)
    return resolve_draft_velocity_comp_spans(track_id, comp["compRegions"], start_tick, end_tick)


def inspect_draft_core_comp_note_links(
    source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str,
) -> dict:
    """Read the selected Comp's declared source-to-output Note links in order."""
    _, track_id, comp = _read_draft_core_comp(source, max_byte_length, max_checks, group_id, comp_id)
    links = tuple({"sourceNoteId": row["sourceNoteId"], "outputNoteId": row["outputNoteId"]}
                  for row in comp.get("noteLinks", []))
    return {"trackId": track_id, "groupId": group_id, "compId": comp_id, "noteLinks": links}


def resolve_draft_core_comp_output_notes(
    source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, note_ids: Sequence[str],
) -> tuple[dict, ...]:
    """Locate explicitly selected Notes in the chosen Comp's authored output Clips."""
    if not note_ids or len(set(note_ids)) != len(note_ids):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected unique Comp output Note IDs.")
    root, track_id, comp = _read_draft_core_comp(source, max_byte_length, max_checks, group_id, comp_id)
    tracks = [row for row in root["tracks"] if isinstance(row, dict) and row.get("id") == track_id]
    if len(tracks) != 1:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing or ambiguous Comp Track.")
    output = set(comp["outputClipIds"])
    by_id = {note["id"]: (clip["id"], note) for clip in tracks[0].get("clips", []) if clip.get("id") in output
             for note in clip.get("notes", []) if "id" in note}
    result = []
    for identifier in note_ids:
        match = by_id.get(identifier)
        if match is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Note is outside the selected Comp output.")
        clip_id, note = match
        velocity = note.get("velocity")
        if "velocity" in note and not _velocity(velocity):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid authored velocity.")
        result.append({"trackId": track_id, "clipId": clip_id, "noteId": identifier,
                       "before": None if velocity is None else int(velocity)})
    return tuple(result)


def write_draft_core_comp_output_velocities(
    source: bytes, expected: ArtifactIdentity, max_byte_length: int, max_checks: int, group_id: str, comp_id: str,
    selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange],
) -> DraftCoreVelocityOutput:
    """Prepare a velocity-only edit to the explicitly selected Comp's authored outputs."""
    data = ByteSequence.capture(source, max_byte_length).copy_bytes()
    outputs = resolve_draft_core_comp_output_notes(data, max_byte_length, max_checks, group_id, comp_id, selected_note_ids)
    by_id = {note["noteId"]: note for note in outputs}
    edits: dict[tuple[str, str], list[DraftVelocityChange]] = {}
    for change in changes:
        owner = by_id.get(change.note_id)
        if owner is None:
            raise SdkError("SDK.INVALID_ARGUMENT", "Change is outside the selected Comp output Notes.")
        edits.setdefault((owner["trackId"], owner["clipId"]), []).append(change)
    return write_draft_core_velocity_batch(data, expected, max_byte_length, tuple(
        DraftClipVelocityEdit(track, clip, tuple(change.note_id for change in rows), tuple(rows))
        for (track, clip), rows in edits.items()
    ))


def _read_draft_core_comp(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str):
    if not group_id or not comp_id:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected Take Group and Comp IDs.")
    original = ByteSequence.capture(source, max_byte_length)
    root = parse_json(original.copy_bytes())
    if not isinstance(root, dict) or root.get("format") != "OSTF" or root.get("version") not in ("5.2.0", "5.4.0"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Core 5.2.0 or 5.4.0 for Comp inspection.")
    if root["version"] == "5.4.0":
        _inspect_core_value(original, root)
    diagnostics = _audit_core_take_groups(root, max_checks)
    if diagnostics:
        issue = diagnostics[0]
        raise SdkError("SDK.INVALID_STRUCTURE", f"Core Take Group {issue.code} at {issue.pointer}.")
    group = next((row for row in root.get("takeGroups", []) if row["id"] == group_id), None)
    comp = next((row for row in group["comps"] if row["id"] == comp_id), None) if group else None
    if group is None or comp is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Core Take Group or Comp.")
    return root, group["trackId"], comp


def resolve_draft_velocity_comp_spans(
    track_id: str, regions: Sequence[Mapping[str, object]], start_tick: int, end_tick: int,
) -> tuple[dict, ...]:
    """Project the host-selected Core Comp region list to editable ownership spans."""
    if not isinstance(track_id, str) or not track_id:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a Comp Track ID.")
    owners = []
    previous_end = 0
    for region in regions:
        start, duration = region.get("startTick"), region.get("durationTicks")
        if (not _tick(start) or start < previous_end or not _tick(duration)
                or duration < 1 or duration > MAX_SAFE_INTEGER - start):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid or unordered Comp region.")
        end = start + duration
        previous_end = end
        if region.get("kind") == "source":
            owners.append({"trackId": track_id, "clipId": region.get("clipId"), "takeId": region.get("takeId"),
                           "startTick": start, "endTick": end})
        elif region.get("kind") != "silence":
            raise SdkError("SDK.INVALID_STRUCTURE", "Unknown Comp region kind.")
    return resolve_draft_velocity_owner_spans(start_tick, end_tick, owners)


def resolve_draft_velocity_owner_spans(
    start_tick: int, end_tick: int, spans: Sequence[Mapping[str, object]],
) -> tuple[dict, ...]:
    """Partition an edit range using the host's adopted Take/Clip ownership."""
    if not _tick(start_tick) or not _tick(end_tick) or end_tick <= start_tick:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a nonempty velocity edit range.")
    clipped = []
    for span in spans:
        start, end = span.get("startTick"), span.get("endTick")
        keys = ("trackId", "clipId", "takeId")
        if not _tick(start) or not _tick(end) or end <= start or not all(
            isinstance(span.get(key), str) and span[key] for key in keys
        ):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid adopted Take ownership span.")
        start, end = max(start_tick, start), min(end_tick, end)
        if start < end:
            clipped.append({**{key: span[key] for key in keys}, "startTick": int(start), "endTick": int(end)})
    clipped.sort(key=lambda span: span["startTick"])
    cursor = start_tick
    for span in clipped:
        if span["startTick"] < cursor:
            raise SdkError("SDK.INVALID_STRUCTURE", "Overlapping adopted Take ownership.")
        if span["startTick"] > cursor:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Gap in adopted Take ownership.")
        cursor = span["endTick"]
    if cursor != end_tick:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Gap in adopted Take ownership.")
    return tuple(clipped)


def _owner_key(row):
    return row["trackId"], row["clipId"], row["takeId"]


def plan_draft_velocity_clip_edits(
    candidates: Sequence[Mapping[str, object]], targets: Sequence[Mapping[str, object]],
    proposals: Sequence[Mapping[str, object]],
) -> tuple[DraftClipVelocityEdit, ...]:
    """Bind validated host-owned candidates to explicit direct Score destinations."""
    writable = {_owner_key(target): target for target in targets}
    if len(writable) != len(targets):
        raise SdkError("SDK.INVALID_ARGUMENT", "Duplicate velocity write target.")
    entries = [((_owner_key(span), note["noteId"]), note) for span in candidates for note in span["notes"]]
    notes = dict(entries)
    if len(notes) != len(entries):
        raise SdkError("SDK.INVALID_STRUCTURE", "Duplicate scoped Note.")
    edits: dict[tuple[str, str], dict[str, DraftVelocityChange]] = {}
    for proposal in proposals:
        owner = _owner_key(proposal)
        target = writable.get(owner)
        change = proposal["change"]
        note = notes.get((owner, change.note_id))
        if not target or not target.get("targetTrackId") or not target.get("targetClipId") or note is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing writable Clip or scoped Note.")
        if type(change.before) is bool or note["before"] != change.before:
            raise SdkError("SDK.STALE_ARTIFACT", "Original velocity has changed.")
        if not _velocity(change.after):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid proposed velocity.")
        key = target["targetTrackId"], target["targetClipId"]
        changes = edits.setdefault(key, {})
        if change.note_id in changes:
            raise SdkError("SDK.INVALID_ARGUMENT", "Repeated destination Note.")
        changes[change.note_id] = change
    return tuple(DraftClipVelocityEdit(track, clip, tuple(changes), tuple(changes.values()))
                 for (track, clip), changes in edits.items())


def resolve_draft_velocity_owner_notes(
    start_tick: int, end_tick: int, spans: Sequence[Mapping[str, object]],
    owners: Sequence[Mapping[str, object]], default_velocity: int,
) -> tuple[dict, ...]:
    """Resolve Note candidates for each adopted ownership interval."""
    by_owner = {_owner_key(owner): owner for owner in owners}
    if len(by_owner) != len(owners):
        raise SdkError("SDK.INVALID_STRUCTURE", "Duplicate Take note source.")
    results = []
    for span in resolve_draft_velocity_owner_spans(start_tick, end_tick, spans):
        owner = by_owner.get(_owner_key(span))
        if owner is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing notes for adopted Take owner.")
        notes = resolve_draft_velocity_scope(
            owner["notes"], span["startTick"], span["endTick"], default_velocity, owner.get("selectedNoteIds"),
        )
        results.append({**span, "notes": notes})
    return tuple(results)


def resolve_draft_velocity_target_range(
    source: bytes, max_byte_length: int, kind: str, identifier: str, bounds: tuple[int, int] | None = None,
) -> dict[str, int] | None:
    """Resolve a Core Chord or Section by ID in Score ticks."""
    if (kind not in ("chord", "section") or not isinstance(identifier, str) or not identifier
            or (bounds is not None and (not isinstance(bounds, tuple) or len(bounds) != 2
                                       or not all(_tick(value) for value in bounds) or bounds[1] <= bounds[0]))):
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid velocity target or bounds.")
    original = ByteSequence.capture(source, max_byte_length)
    value = parse_json(original.copy_bytes())
    version = value.get("version") if isinstance(value, dict) else None
    if version not in ("5.4.0", "6.0.0-draft.1"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Core 5.4.0 or 6.0.0-draft.1.")
    _inspect_core_value(original, value, version)
    parent, child = ("harmony", "chords") if kind == "chord" else ("timeline", "sections")
    container = value.get(parent)
    rows = container.get(child) if isinstance(container, dict) else None
    if not isinstance(rows, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Missing velocity target collection.")
    matches = [row for row in rows if isinstance(row, dict) and row.get("id") == identifier]
    if len(matches) != 1:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing or ambiguous velocity target.")
    start, duration = matches[0].get("start"), matches[0].get("duration")
    if not _tick(start) or not _tick(duration) or duration == 0 or duration > MAX_SAFE_INTEGER - start:
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid velocity target tick range.")
    start_tick, end_tick = int(start), int(start + duration)
    if bounds is not None:
        start_tick, end_tick = max(start_tick, int(bounds[0])), min(end_tick, int(bounds[1]))
    return {"startTick": start_tick, "endTick": end_tick} if end_tick > start_tick else None


def resolve_draft_velocity_scope(
    notes: Sequence[Mapping[str, object]], start_tick: int, end_tick: int, default_velocity: int,
    selected_note_ids: Sequence[str] | None = None,
) -> tuple[dict, ...]:
    """Resolve a host-supplied range in the active Take while preserving missing velocities."""
    if not _tick(start_tick) or not _tick(end_tick) or end_tick <= start_tick or not _velocity(default_velocity):
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid velocity scope range or default.")
    ids: set[str] = set()
    for note in notes:
        identifier, onset, velocity = note.get("id"), note.get("startTick"), note.get("velocity")
        if not isinstance(identifier, str) or not identifier or identifier in ids or not _tick(onset) or (
            velocity is not None and not _velocity(velocity)
        ):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid or duplicate Take note.")
        ids.add(identifier)
    selected = None if selected_note_ids is None else set(selected_note_ids)
    if selected is not None and (len(selected) != len(selected_note_ids) or not selected <= ids):
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid or duplicate selected Note ID.")
    return tuple(
        {"noteId": note["id"], "startTick": int(note["startTick"]),
         "before": None if note.get("velocity") is None else int(note["velocity"]),
         "effectiveVelocity": int(default_velocity if note.get("velocity") is None else note["velocity"])}
        for note in notes if start_tick <= note["startTick"] < end_tick and (selected is None or note["id"] in selected)
    )


def parse_draft_velocity_changes(source: bytes) -> tuple[DraftVelocityChange, ...]:
    """Decode only the proposed changes. Selection and project identity belong to the host."""
    if len(source) > 65536:
        raise SdkError("SDK.RESOURCE_LIMIT", "Velocity proposal exceeds 65536 bytes.")
    rows = parse_json(source, require_number_round_trip=True)
    if not isinstance(rows, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a velocity change array.")
    seen: set[str] = set()
    changes: list[DraftVelocityChange] = []
    for row in rows:
        if (not isinstance(row, dict) or row.keys() != {"noteId", "before", "after"}
                or not isinstance(row["noteId"], str) or not row["noteId"] or row["noteId"] in seen
                or not (row["before"] is None or _velocity(row["before"])) or not _velocity(row["after"])):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid velocity change or duplicate Note ID.")
        seen.add(row["noteId"])
        changes.append(DraftVelocityChange(row["noteId"], None if row["before"] is None else int(row["before"]), int(row["after"])))
    return tuple(changes)


def write_draft_core_note_velocities(
    source: bytes | bytearray, max_byte_length: int, *, track_id: str, clip_id: str,
    selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange],
) -> DraftCoreVelocityOutput:
    """Prepare standalone Core output for selected notes directly owned by a Clip."""
    original = ByteSequence.capture(source, max_byte_length)
    data = original.copy_bytes()
    root = parse_json(data)
    version = root.get("version") if isinstance(root, dict) else None
    if version not in ("5.4.0", "6.0.0-draft.1"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Core 5.4.0 or 6.0.0-draft.1.")
    _inspect_core_value(original, root, version)

    def unique_index(rows, identifier):
        found = [index for index, row in enumerate(rows) if isinstance(row, dict) and row.get("id") == identifier]
        if len(found) != 1:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing or ambiguous Clip owner.")
        return found[0]

    track_index = unique_index(root["tracks"], track_id)
    clips = root["tracks"][track_index].get("clips")
    if not isinstance(clips, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected Track clips.")
    clip_index = unique_index(clips, clip_id)
    notes = clips[clip_index].get("notes")
    if not isinstance(notes, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected direct Clip Notes.")
    note_indices = {}
    for index, note in enumerate(notes):
        if not isinstance(note, dict) or not isinstance(note.get("id"), str) or not note["id"]:
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected valid direct Clip Note IDs.")
        velocity = note.get("velocity")
        deviation = note.get("velocityDeviation", 0)
        if (note["id"] in note_indices or ("velocity" in note and not _velocity(velocity)) or
                ("velocityDeviation" in note and (type(deviation) is not float or not deviation.is_integer()
                                                 or velocity is None or not _velocity(velocity + deviation)))):
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected unique Note IDs and valid velocity fields.")
        note_indices[note["id"]] = index
    selected = set(selected_note_ids)
    if not selected or len(selected) != len(selected_note_ids) or selected - note_indices.keys():
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected unique selected Note IDs in the Clip.")
    if not changes:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected at least one velocity change.")
    updates = {}
    for change in changes:
        if change.note_id not in selected or note_indices[change.note_id] in updates:
            raise SdkError("SDK.INVALID_ARGUMENT", "Change is outside selection or repeats a Note.")
        index = note_indices[change.note_id]
        note = notes[index]
        if type(change.before) is bool or note.get("velocity") != change.before:
            raise SdkError("SDK.STALE_ARTIFACT", "Original velocity has changed.")
        if not _velocity(change.after) or not _velocity(change.after + note.get("velocityDeviation", 0)):
            raise SdkError("SDK.INVALID_STRUCTURE", "Velocity or retained deviation endpoint is out of range.")
        updates[index] = (change.before, int(change.after))
    extensions = root.get("extensions")
    changed_notes = {notes[index]["id"] for index, (before, after) in updates.items() if before != after}
    if isinstance(extensions, dict) and changed_notes:
        checks = len(data)

        def spend():
            nonlocal checks
            checks -= 1
            if checks < 0:
                raise SdkError("SDK.RESOURCE_LIMIT", "Core extension dependency check limit exceeded.")

        changed = {"note": changed_notes, "clip": {clip_id}, "track": {track_id}}
        for namespace, extension in extensions.items():
            if not isinstance(extension, dict) or extension.get("status") != "current":
                continue
            dependencies = extension.get("dependencies")
            scope = dependencies.get("scope") if isinstance(dependencies, dict) else None
            if scope == "none":
                continue
            key = namespace.replace("~", "~0").replace("/", "~1")

            def review(_finding=None):
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Velocity edit requires review of a current Core extension dependency.",
                               pointer=f"/extensions/{key}")

            if scope != "objects":
                review()
            _audit_clip_choice_dependencies(root, extension, spend, review)
            for ref in dependencies["refs"]:
                kind = ref["type"]
                if kind not in changed or ref["id"] in changed[kind]:
                    review()
    output = _rewrite_validated_note_velocities(data, track_index, clip_index, updates, max_byte_length)
    return DraftCoreVelocityOutput(original, output, _inspect_core_value(output, parse_json(output.copy_bytes()), version))
