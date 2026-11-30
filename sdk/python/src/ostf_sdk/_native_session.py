"""Create and verify prepared Distributed Session draft snapshots."""

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from fractions import Fraction
import json
from math import isfinite
import re
from collections.abc import Sequence

from . import ArtifactIdentity, ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._json import _append_validated_root_array_member, _equal_json, _replace_validated_nested_string, parse_json
from ._package import _source_tempos, inspect_native_ostfp_draft
from ._validation import _finite_visit, _ordered_finite_visits, _unique_visit_record, _visit_source_ranges, _visit_tick_range, validate_core_song_references
from ._zip import OstfpLimits, _write_stored_ostfp
from ._zip_path import zip_path_key


def _identifier(value: object) -> bool:
    return isinstance(value, str) and bool(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", value))


def _encode(value: dict[str, object]) -> bytes:
    return json.dumps(value, separators=(",", ":")).encode("utf-8")


def author_draft_session_snapshot(
    source: bytes | bytearray, limits: OstfpLimits, max_document_bytes: int, *,
    session_id: str, authority_participant_id: str, performance_plan_id: str, visit_id: str,
    participants: Sequence[dict[str, object]] | None = None,
) -> dict[str, object]:
    return _build_snapshot(source, limits, max_document_bytes, session_id, authority_participant_id,
                           performance_plan_id, visit_id, participants)[0]


def _build_snapshot(source, limits, max_document_bytes, session_id, authority_participant_id, performance_plan_id, visit_id, participants):
    project = inspect_native_ostfp_draft(source, limits)
    binding, visits, _, _ = _build_snapshot_for_score(project.score.original, session_id, authority_participant_id,
                                               performance_plan_id, visit_id, participants)
    ByteSequence.capture(_encode(binding), max_document_bytes)
    return binding, visits


def _valid_assigned_tracks(assigned, tracks):
    return (isinstance(assigned, (list, tuple)) and all(isinstance(item, str) and item in tracks for item in assigned)
            and len(set(assigned)) == len(assigned))


def _validate_roster(participants, tracks, authority):
    if not isinstance(participants, (list, tuple)) or not participants:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected explicit session participants.")
    roster = {}
    for participant in participants:
        identifier = participant.get("participantId") if isinstance(participant, dict) else None
        if (not _identifier(identifier) or identifier in roster
                or participant.get("kind") not in ("human", "softwareAgent", "physicalRobot")
                or not _valid_assigned_tracks(participant.get("assignedTrackIds"), tracks)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Invalid participant, kind or assigned Score Track.")
        roster[identifier] = {"participantId": identifier, "kind": participant["kind"],
                              "assignedTrackIds": list(participant["assignedTrackIds"])}
    if authority not in roster:
        raise SdkError("SDK.INVALID_ARGUMENT", "Session authority must appear in the participant roster.")
    return list(roster.values())


def _build_snapshot_for_score(score_bytes, session_id, authority_participant_id, performance_plan_id, visit_id, participants=None):
    if not all(_identifier(value) for value in (session_id, authority_participant_id, performance_plan_id, visit_id)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected valid draft session, authority, plan and Visit IDs.")
    score = parse_json(score_bytes.copy_bytes(), require_number_round_trip=True)
    document = score.get("document")
    if not isinstance(document, dict) or not _identifier(document.get("id")) or not _identifier(document.get("revisionId")):
        raise SdkError("SDK.INVALID_STRUCTURE", "Draft session requires Score document and revision IDs.")
    checks = 0

    def spend():
        nonlocal checks
        checks += 1
        if checks > 100000:
            raise SdkError("SDK.RESOURCE_LIMIT", "Draft session traversal limit exceeded.")

    plan, _ = _finite_visit(score, performance_plan_id, visit_id, spend=spend)
    visits, visit_segments, plan_settings = _project_finite_visit_route(score, plan, spend, session_ids=True)
    binding = {
        "profile": "OSTF-Draft-Distributed-Session", "profileVersion": "0.1.0-draft.1", "recordType": "snapshot",
        "sessionId": session_id, "authorityParticipantId": authority_participant_id, "performancePlanId": performance_plan_id,
        "visitId": visit_id, "documentId": document["id"], "revisionId": document["revisionId"],
        "score": score_bytes.identify().as_dict(), "sessionStatus": "prepared", "stateRevision": 0,
    }
    if participants is not None:
        binding["participants"] = _validate_roster(participants, {track["id"] for track in score["tracks"]}, authority_participant_id)
    return binding, visits, visit_segments, plan_settings


def _project_finite_visit_route(score, plan, spend, *, session_ids=False):
    ids = set()
    performance_tick = 0
    visits = []
    visit_segments = []
    parts = []
    for visit in _ordered_finite_visits(plan, spend):
        spend()
        identifier = visit.get("id") if isinstance(visit, dict) else None
        if not isinstance(identifier, str) or not identifier or (session_ids and not _identifier(identifier)) or identifier in ids:
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid or ambiguous Visit ID.")
        ids.add(identifier)
        ranges = _visit_source_ranges(score, visit, spend)
        visits.append({"visitId": identifier, "sourceTick": ranges[0][0], "performanceTick": performance_tick})
        segments = []
        for start, end in ranges:
            segments.append({"sourceStartTick": start, "performanceStartTick": performance_tick,
                             "durationTicks": end - start})
            performance_tick += end - start
        visit_segments.append({"visitId": identifier, "segments": tuple(segments)})
        parts.append({"parts": visit["parts"]} if "parts" in visit else {})
        if performance_tick > MAX_SAFE_INTEGER:
            raise SdkError("SDK.INVALID_STRUCTURE", "Performance Tick overflow.")
    settings = {"parts": parts}
    if "defaultRealization" in plan:
        settings["defaultRealization"] = plan["defaultRealization"]
    return tuple(visits), tuple(visit_segments), settings


def inspect_score_performance_plan_route(source: bytes | bytearray, max_bytes: int, plan_id: str) -> dict[str, object]:
    """Inspect finite Visit timing without a prepared session."""
    return _inspect_bound_score_performance_plan_route(ByteSequence.capture(source, max_bytes), plan_id)


def _inspect_bound_score_performance_plan_route(source: ByteSequence, plan_id: str) -> dict[str, object]:
    score = parse_json(source.copy_bytes(), require_number_round_trip=True)
    if not isinstance(score, dict) or score.get("format") != "OSTF" or score.get("version") not in ("5.4.0", "6.0.0"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a baseline or candidate Score.")
    if not isinstance(plan_id, str) or not plan_id:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a plan ID.")
    checks = 0

    def spend():
        nonlocal checks
        checks += 1
        if checks > 100000:
            raise SdkError("SDK.RESOURCE_LIMIT", "Finite plan traversal limit exceeded.")

    plan = _unique_visit_record(score.get("performancePlans", []), plan_id, spend)
    default_realization = plan.get("defaultRealization")
    if plan.get("mode") != "orderedFinite" or default_realization not in ("fixed", "silent", "unspecified"):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected an ordered finite plan and valid default realization.")
    visits, segments, _ = _project_finite_visit_route(score, plan, spend)
    if not visits:
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected at least one Visit.")
    tracks = _index_plan_tracks(score.get("tracks"), spend)
    parts = tuple(_inspect_plan_parts(visit, segment["segments"], tracks, spend)
                  for visit, segment in zip(_ordered_finite_visits(plan, spend), segments, strict=True))
    return {"planId": plan_id, "defaultRealization": default_realization, "visits": visits,
            "visitSegments": segments, "visitParts": parts}


def _index_plan_tracks(values, spend):
    tracks = {}
    for track in _plan_rows(values):
        spend()
        track_id = _plan_id_string(track.get("id"))
        if track_id in tracks:
            raise _invalid_plan_parts()
        tracks[track_id] = track
    return tracks


def _invalid_plan_parts():
    return SdkError("SDK.INVALID_STRUCTURE", "Invalid finite Visit Part or playingRole replacement.")


def _plan_rows(value):
    if not isinstance(value, list) or any(not isinstance(row, dict) for row in value):
        raise _invalid_plan_parts()
    return value


def _plan_id_string(value):
    if not isinstance(value, str) or not value:
        raise _invalid_plan_parts()
    return value


def _inspect_timed_playing_roles(track, spend):
    ids = set()
    roles = []
    for direction in _plan_rows(track.get("directions", [])):
        spend()
        if direction.get("type") != "playingRole":
            continue
        identifier = _plan_id_string(direction.get("id"))
        if identifier in ids:
            raise _invalid_plan_parts()
        ids.add(identifier)
        start, end = _visit_tick_range(direction.get("start"), direction.get("duration"))
        params = direction.get("parameters")
        role = _plan_id_string(params.get("role") if isinstance(params, dict) else None)
        roles.append((start, end, identifier, role))
    roles.sort()
    if any(left[1] > right[0] for left, right in zip(roles, roles[1:])):
        raise _invalid_plan_parts()
    return roles


def _inspect_plan_parts(visit, segments, tracks, spend):
    owners = set()
    result = []
    for part in _plan_rows(visit.get("parts")):
        spend()
        track_id = _plan_id_string(part.get("trackId"))
        track = tracks.get(track_id)
        if track is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Visit Part Track does not exist.")
        realization = part.get("realization")
        if track_id in owners or realization not in ("fixed", "open", "silent"):
            raise _invalid_plan_parts()
        owners.add(track_id)
        role = _plan_id_string(part["role"]) if "role" in part else None
        raw_ids = part.get("replacesDirectionIds", [])
        if not isinstance(raw_ids, list):
            raise _invalid_plan_parts()
        ids = []
        for value in raw_ids:
            spend()
            ids.append(_plan_id_string(value))
        replacements = set(ids)
        if len(replacements) != len(ids):
            raise _invalid_plan_parts()
        if role is not None:
            for start, end, direction_id, authored_role in _inspect_timed_playing_roles(track, spend):
                for segment in segments:
                    spend()
                    low = segment["sourceStartTick"]
                    if start < low + segment["durationTicks"] and low < end:
                        if direction_id in replacements:
                            replacements.remove(direction_id)
                        elif authored_role != role:
                            raise _invalid_plan_parts()
                        break
        if replacements:
            raise _invalid_plan_parts()
        row = {"trackId": track_id, "realization": realization}
        if role is not None:
            row["role"] = role
        if "replacesDirectionIds" in part:
            row["replacesDirectionIds"] = tuple(ids)
        result.append(row)
    return tuple(result)


@dataclass(frozen=True, slots=True)
class DraftSessionSnapshotVerification:
    original: ByteSequence
    binding: dict[str, object]
    anchor: dict[str, object]
    visits: tuple[dict[str, object], ...]
    visit_segments: tuple[dict[str, object], ...] = ()
    _plan_settings: dict[str, object] = field(default_factory=dict, repr=False, compare=False)


def verify_draft_session_snapshot(
    source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, max_document_bytes: int,
) -> DraftSessionSnapshotVerification:
    original = ByteSequence.capture(snapshot, max_document_bytes)
    project = inspect_native_ostfp_draft(source, limits)
    return _inspect_bound_draft_session_snapshot(project.score.original, original)


def _inspect_bound_draft_session_snapshot(score: ByteSequence, original: ByteSequence) -> DraftSessionSnapshotVerification:
    value = parse_json(original.copy_bytes(), require_number_round_trip=True)
    if (not isinstance(value, dict) or value.get("profile") != "OSTF-Draft-Distributed-Session"
            or value.get("profileVersion") != "0.1.0-draft.1" or value.get("recordType") != "snapshot"):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a draft session snapshot.")
    binding, visits, visit_segments, plan_settings = _build_snapshot_for_score(
        score, value.get("sessionId"), value.get("authorityParticipantId"),
        value.get("performancePlanId"), value.get("visitId"), value.get("participants"),
    )
    if not _equal_json(value, parse_json(_encode(binding))):
        raise SdkError("SDK.STALE_ARTIFACT", "Draft snapshot does not match the supplied Score and prepared state.")
    anchor = next(visit for visit in visits if visit["visitId"] == binding["visitId"])
    return DraftSessionSnapshotVerification(original, binding, anchor, visits, visit_segments, plan_settings)


_PREPARED_SESSION_CANDIDATE_FAMILY = "OSTF-Prepared-Distributed-Session"
_PREPARED_SESSION_CANDIDATE_VERSION = "0.1.0"


def _inspect_bound_candidate_session_snapshot(score, snapshot):
    value = parse_json(snapshot.copy_bytes(), require_number_round_trip=True)
    if (not isinstance(value, dict) or value.get("profile") != _PREPARED_SESSION_CANDIDATE_FAMILY
            or value.get("profileVersion") != _PREPARED_SESSION_CANDIDATE_VERSION):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a candidate prepared session snapshot.")
    expected, visits, visit_segments, plan_settings = _build_snapshot_for_score(
        score, value.get("sessionId"), value.get("authorityParticipantId"),
        value.get("performancePlanId"), value.get("visitId"), value.get("participants"),
    )
    expected.update(profile=_PREPARED_SESSION_CANDIDATE_FAMILY, profileVersion=_PREPARED_SESSION_CANDIDATE_VERSION)
    if not _equal_json(value, parse_json(_encode(expected))):
        raise SdkError("SDK.STALE_ARTIFACT", "Candidate snapshot does not match the supplied Score and prepared state.")
    anchor = next(visit for visit in visits if visit["visitId"] == expected["visitId"])
    return DraftSessionSnapshotVerification(snapshot, expected, anchor, visits, visit_segments, plan_settings)


def _migrate_prepared_session_snapshot(original_score, score, snapshot, limit):
    rebased = _rebind_prepared_candidate_session(original_score, score, snapshot, limit)
    family = _replace_validated_nested_string(rebased.copy_bytes(), None, "profile", _PREPARED_SESSION_CANDIDATE_FAMILY, limit)
    return _replace_validated_nested_string(family.copy_bytes(), None, "profileVersion", _PREPARED_SESSION_CANDIDATE_VERSION, limit)


def _rebind_prepared_candidate_session(original_score, candidate_score, snapshot, limit):
    original = _inspect_bound_draft_session_snapshot(original_score, snapshot)
    binding = original.binding
    candidate, _, visit_segments, plan_settings = _build_snapshot_for_score(
        candidate_score, binding["sessionId"], binding["authorityParticipantId"],
        binding["performancePlanId"], binding["visitId"], binding.get("participants"),
    )
    if (original.visit_segments != visit_segments or not _equal_json(original._plan_settings, plan_settings)
            or any(binding[field] != candidate[field] for field in ("documentId", "revisionId"))):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate changes the prepared session plan or Score identity fields.")
    if binding["score"] == candidate["score"]:
        return snapshot
    return ByteSequence.capture(_encode(candidate), limit)


def attach_draft_session_snapshot(
    source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, max_document_bytes: int,
    identifier: str, path: str,
) -> ByteSequence:
    """Attach one prepared snapshot while preserving other package members."""
    if not _identifier(identifier) or not isinstance(path, str) or not path:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected snapshot member ID and path.")
    original = ByteSequence.capture(snapshot, max_document_bytes)
    project = inspect_native_ostfp_draft(source, limits)
    _inspect_bound_draft_session_snapshot(project.score.original, original)
    if any(zip_path_key(member) == zip_path_key(path) for member in project.member_paths):
        raise SdkError("SDK.INVALID_MANIFEST", "Snapshot path collides with an existing member.")
    manifest_bytes = project.read_member("manifest.json").copy_bytes()
    manifest = parse_json(manifest_bytes)
    if any(doc["id"] == identifier or doc["role"] == "distributedSession" for doc in manifest["documents"]):
        raise SdkError("SDK.INVALID_MANIFEST", "Package already declares the snapshot ID or role.")
    descriptor = {"id": identifier, "path": path, "role": "distributedSession", "family": "OSTF-Draft-Distributed-Session",
                  "version": "0.1.0-draft.1", "required": False, "sha256": original.identify().sha256}
    updated = _append_validated_root_array_member(manifest_bytes, "documents", descriptor, limits.max_expanded_bytes)
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(member, project.read_member(member)) for member in project.member_paths if member not in reserved]
    trailing.append((path, original))
    output = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), updated, project.score.original, trailing, limits)
    return inspect_native_ostfp_draft(output.copy_bytes(), limits).original


def verify_draft_session_lifecycle(
    source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray],
    max_document_bytes: int, authenticated_participant_id: str,
) -> dict[str, object]:
    """Verify start/stop records using the authority identity authenticated by the caller."""
    if len(events) > 100001:
        raise SdkError("SDK.RESOURCE_LIMIT", "Draft lifecycle event count exceeds its limit.")
    originals = []
    remaining = limits.max_expanded_bytes
    for event in events:
        remaining -= len(event)
        if remaining < 0:
            raise SdkError("SDK.RESOURCE_LIMIT", "Draft lifecycle event bytes exceed their combined limit.")
        originals.append(ByteSequence.capture(event, max_document_bytes))
    project = inspect_native_ostfp_draft(source, limits)
    prepared = _inspect_bound_draft_session_snapshot(project.score.original, ByteSequence.capture(snapshot, max_document_bytes))
    session_id, authority = prepared.binding["sessionId"], prepared.binding["authorityParticipantId"]
    if authenticated_participant_id != authority:
        raise SdkError("SDK.INVALID_ARGUMENT", "Draft lifecycle requires the authenticated authority.")
    previous = prepared.original.identify()
    accepted = {}
    accepted_events = []
    visit_indices = {visit["visitId"]: index for index, visit in enumerate(prepared.visits)}
    visit_index = visit_indices[prepared.anchor["visitId"]]
    roster = {row["participantId"]: row for row in prepared.binding.get("participants", [])}
    tracks = {track["id"] for track in parse_json(project.score.original.copy_bytes())["tracks"]} if roster else set()
    state = "prepared"
    clock_id = None
    last_utc = None
    for original in originals:
        value = parse_json(original.copy_bytes(), require_number_round_trip=True)
        event_id = value.get("eventId") if isinstance(value, dict) else None
        if not _identifier(event_id):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid draft lifecycle event ID.")
        identity = original.identify()
        earlier = accepted.get(event_id)
        if earlier is not None:
            if earlier != identity:
                raise SdkError("SDK.IDEMPOTENCY_CONFLICT", "Draft event ID already binds different bytes.")
            continue
        index = len(accepted_events)
        kind = value.get("kind")
        if ((state == "prepared" and kind not in ("sessionStarted", "assignmentChanged")) or state == "stopped"
                or (state == "playing" and kind not in ("visitChanged", "sessionStopped", "assignmentChanged"))):
            raise SdkError("SDK.STALE_ARTIFACT", "Draft event is out of lifecycle order.")
        expected = {
            "profile": "OSTF-Draft-Distributed-Session", "profileVersion": "0.1.0-draft.1", "recordType": "event",
            "sessionId": session_id, "issuerParticipantId": authority, "eventId": event_id, "prior": previous.as_dict(),
            "baseStateRevision": index, "resultStateRevision": index + 1, "kind": kind,
        }
        if kind == "assignmentChanged":
            participant_id, assigned = value.get("participantId"), value.get("assignedTrackIds")
            participant = roster.get(participant_id) if isinstance(participant_id, str) else None
            if participant is None or not _valid_assigned_tracks(assigned, tracks):
                raise SdkError("SDK.UNRESOLVED_RESOURCE", "Assignment requires a pinned participant and declared Score Tracks.")
            expected.update(participantId=participant_id, assignedTrackIds=assigned)
        elif kind == "sessionStopped":
            state = "stopped"
        else:
            if kind == "visitChanged":
                target_id = value.get("targetVisitId")
                target = visit_indices.get(target_id) if isinstance(target_id, str) else None
                if target is None or target <= visit_index:
                    raise SdkError("SDK.STALE_ARTIFACT", "Draft Visit change must target a later Visit in the pinned Plan.")
                visit_index = target
            anchor = prepared.visits[visit_index]
            position = value.get("position")
            utc = position.get("utcEpochMs") if isinstance(position, dict) else None
            if (not isinstance(position, dict) or not _identifier(position.get("clockId")) or type(utc) is not float
                    or not utc.is_integer() or not 0 <= utc <= MAX_SAFE_INTEGER
                    or (last_utc is not None and (position["clockId"] != clock_id or utc <= last_utc))):
                raise SdkError("SDK.STALE_ARTIFACT", "Draft event has an invalid Visit or clock anchor.")
            clock_id, last_utc = position["clockId"], int(utc)
            expected["position"] = {**anchor, "clockId": clock_id, "utcEpochMs": last_utc}
            if kind == "visitChanged":
                expected["targetVisitId"] = anchor["visitId"]
            state = "playing"
        if not _equal_json(value, parse_json(_encode(expected))):
            raise SdkError("SDK.STALE_ARTIFACT", "Draft event does not match the verified prior state.")
        if kind == "assignmentChanged":
            roster[participant_id] = {**participant, "assignedTrackIds": list(assigned)}
        accepted[event_id] = identity
        accepted_events.append(original)
        previous = identity
    result = {"sessionId": session_id, "stateRevision": len(accepted_events), "sessionStatus": state,
              "visitId": prepared.visits[visit_index]["visitId"], "events": tuple(accepted_events)}
    if "participants" in prepared.binding:
        result["participants"] = list(roster.values())
    return result


@dataclass(frozen=True, slots=True)
class BaselinePreparedSession:
    original: ByteSequence
    original_identity: ArtifactIdentity
    output: ByteSequence
    output_identity: ArtifactIdentity
    score_identity: ArtifactIdentity
    source_archive_identity: ArtifactIdentity
    anchor: dict[str, object]


def inspect_baseline_session_state_event(
    baseline_score: bytes | bytearray, snapshot: bytes | bytearray, event: bytes | bytearray,
    max_score_bytes: int, max_document_bytes: int, authenticated_participant_id: str, current_revision: int,
    accepted_event: bytes | bytearray | None = None,
) -> dict[str, object]:
    """Check the fixed 0.7 state-event envelope against the host's current revision."""
    score = ByteSequence.capture(baseline_score, max_score_bytes)
    original_snapshot = ByteSequence.capture(snapshot, max_document_bytes)
    original = ByteSequence.capture(event, max_document_bytes)
    accepted_original = ByteSequence.capture(accepted_event, max_document_bytes) if accepted_event is not None else None
    context = _inspect_baseline_session_context(score, original_snapshot, authenticated_participant_id)
    return _inspect_bound_baseline_state_event(context, original, current_revision, accepted_original)


def _inspect_baseline_session_context(score, original_snapshot, authenticated_participant_id):
    score_bytes = score.copy_bytes()
    validate_core_song_references(score_bytes, len(score_bytes))
    root = parse_json(score_bytes)
    snap = parse_json(original_snapshot.copy_bytes(), require_number_round_trip=True)
    revision = snap.get("stateRevision") if isinstance(snap, dict) else None
    if (not isinstance(snap, dict) or snap.get("profile") != "OSTF-Distributed-Session-0.7"
            or snap.get("recordType") != "snapshot"
            or not all(_identifier(snap.get(key)) for key in ("sessionId", "performancePlanId", "authorityParticipantId"))
            or type(revision) is not float or not revision.is_integer() or not 0 <= revision <= MAX_SAFE_INTEGER):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a fixed Distributed 0.7 snapshot envelope.")
    if authenticated_participant_id != snap["authorityParticipantId"]:
        raise SdkError("SDK.INVALID_ARGUMENT", "State event requires the authenticated session authority.")
    document = root.get("document")
    if (not isinstance(document, dict) or not _identifier(document.get("id")) or not _identifier(document.get("revisionId"))
            or snap.get("scoreSha256") != score.identify().sha256
            or snap.get("documentId") != document["id"] or snap.get("revisionId") != document["revisionId"]):
        raise SdkError("SDK.STALE_ARTIFACT", "Snapshot does not match the supplied exact Score.")
    tracks = {track["id"] for track in root["tracks"]}
    roster = _validate_roster(snap.get("participants"), tracks, snap["authorityParticipantId"])
    plans = root.get("performancePlans")
    matching = ([plan for plan in plans if isinstance(plan, dict) and plan.get("id") == snap["performancePlanId"]]
                if isinstance(plans, list) else [])
    if len(matching) != 1 or matching[0].get("mode") != "orderedFinite":
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Snapshot does not identify one finite Score Performance Plan.")
    return score, original_snapshot, root, snap, matching[0], roster, tracks, authenticated_participant_id


def _inspect_bound_baseline_state_event(context, original, current_revision, accepted_original=None, spend=None):
    if type(current_revision) is not int or not 0 <= current_revision <= MAX_SAFE_INTEGER:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe current revision.")
    score, original_snapshot, root, snap, plan, roster, tracks, authenticated_participant_id = context
    revision = snap["stateRevision"]
    value = parse_json(original.copy_bytes(), require_number_round_trip=True)
    if (not isinstance(value, dict) or value.get("profile") != snap["profile"] or value.get("recordType") != "event"
            or not _identifier(value.get("eventId"))):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a fixed Distributed 0.7 event envelope.")
    if value.get("kind") != "sessionStateChanged":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a state-changing session event.")
    pins = ("sessionId", "documentId", "revisionId", "performancePlanId", "scoreSha256")
    if (value.get("issuerParticipantId") != authenticated_participant_id or current_revision < revision
            or any(value.get(key) != snap[key] for key in pins)):
        raise SdkError("SDK.STALE_ARTIFACT", "State event authority or session pin does not match.")
    base, result = value.get("baseStateRevision"), value.get("resultStateRevision")
    if accepted_original is not None:
        prior = parse_json(accepted_original.copy_bytes(), require_number_round_trip=True)
        accepted_revision = prior.get("resultStateRevision") if isinstance(prior, dict) else None
        if (not isinstance(prior, dict) or prior.get("eventId") != value["eventId"] or prior.get("profile") != value["profile"]
                or prior.get("recordType") != "event" or prior.get("kind") != value["kind"]
                or prior.get("issuerParticipantId") != authenticated_participant_id
                or any(prior.get(key) != value[key] for key in pins)
                or type(accepted_revision) is not float or not accepted_revision.is_integer()
                or not 0 < accepted_revision <= current_revision):
            raise SdkError("SDK.INVALID_ARGUMENT", "Accepted event does not belong to the supplied session and revision.")
        if not _equal_json(prior, value):
            raise SdkError("SDK.IDEMPOTENCY_CONFLICT", "Accepted event ID already binds a different JSON value.")
    elif base != current_revision:
        raise SdkError("SDK.STALE_ARTIFACT", "State event base revision does not match the current revision.")
    if (type(base) is not float or not base.is_integer() or not 0 <= base < MAX_SAFE_INTEGER
            or type(result) is not float or result != base + 1):
        raise SdkError("SDK.STALE_ARTIFACT", "State event revisions do not describe one safe advance.")
    tick = value.get("effectivePerformanceTick")
    if type(tick) is not float or not tick.is_integer() or not 0 <= tick <= MAX_SAFE_INTEGER:
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a nonnegative effective Performance Tick.")
    change_kind = _inspect_baseline_state_payload(value.get("payload"), tick, root, plan,
                                                  snap["performancePlanId"], roster, tracks, spend)
    inspection = {"scope": "baseline-session-state-event-envelope", "original": original,
                  "originalSnapshot": original_snapshot, "score": score, "eventId": value["eventId"],
                  "resultStateRevision": current_revision if accepted_original is not None else int(base) + 1,
                  "changeKind": change_kind, "replayed": accepted_original is not None}
    if accepted_original is not None:
        inspection["acceptedOriginal"] = accepted_original
    return inspection


def verify_baseline_session_state_history(
    baseline_score: bytes | bytearray, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray],
    limits: OstfpLimits, max_document_bytes: int, authenticated_participant_id: str,
) -> dict[str, object]:
    """Derive state from a trusted positionless prepared snapshot and received events."""
    if len(events) > 100001:
        raise SdkError("SDK.RESOURCE_LIMIT", "Session event count exceeds its limit.")
    score = ByteSequence.capture(baseline_score, limits.max_expanded_bytes)
    original_snapshot = ByteSequence.capture(snapshot, max_document_bytes)
    remaining = limits.max_expanded_bytes - original_snapshot.byte_length
    if remaining < 0:
        raise SdkError("SDK.RESOURCE_LIMIT", "Session history exceeds its combined byte limit.")
    originals = []
    for event in events:
        remaining -= len(event)
        if remaining < 0:
            raise SdkError("SDK.RESOURCE_LIMIT", "Session history exceeds its combined byte limit.")
        originals.append(ByteSequence.capture(event, max_document_bytes))
    context = _inspect_baseline_session_context(score, original_snapshot, authenticated_participant_id)
    _, _, _, snap, _, roster, _, _ = context
    if snap.get("sessionStatus") != "prepared" or "position" in snap:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "State history requires a positionless prepared snapshot.")
    revision, state, position = int(snap["stateRevision"]), "prepared", None
    participants = {row["participantId"]: row for row in roster}
    accepted = {}
    checks = 0

    def spend():
        nonlocal checks
        checks += 1
        if checks > 100000:
            raise SdkError("SDK.RESOURCE_LIMIT", "Session history traversal limit exceeded.")

    for original in originals:
        event = parse_json(original.copy_bytes(), require_number_round_trip=True)
        identifier = event.get("eventId") if isinstance(event, dict) else None
        retained = accepted.get(identifier) if isinstance(identifier, str) else None
        inspected = _inspect_bound_baseline_state_event(context, original, revision, retained, spend)
        if inspected["replayed"]:
            continue
        kind, payload = inspected["changeKind"], event["payload"]
        if (state == "stopped" or (kind == "sessionStarted" and state != "prepared")
                or (kind in ("visitChanged", "sessionStopped") and state != "playing")):
            raise SdkError("SDK.STALE_ARTIFACT", "State event is out of lifecycle order.")
        if kind in ("sessionStarted", "visitChanged"):
            following = payload["position"]
            if position is not None and (position["clockDomainId"] != following["clockDomainId"]
                    or position["visitId"] == following["visitId"]
                    or following["performanceTick"] <= position["performanceTick"]):
                raise SdkError("SDK.STALE_ARTIFACT", "State event must move forward to a distinct Visit on the same clock.")
            position, state = following, "playing"
        elif kind == "sessionStopped":
            state = "stopped"
        else:
            participant = payload["participantId"]
            participants[participant] = {**participants[participant], "assignedTrackIds": list(payload["assignedTrackIds"])}
        accepted[inspected["eventId"]] = original
        revision = inspected["resultStateRevision"]
    return {"originalSnapshot": original_snapshot, "score": score, "sessionId": snap["sessionId"],
            "sessionStatus": state, "stateRevision": revision, "position": position,
            "participants": list(participants.values()), "events": tuple(accepted.values())}


def _inspect_baseline_state_payload(payload, tick, score, plan, plan_id, roster, tracks, shared_spend=None):
    def invalid():
        return SdkError("SDK.INVALID_STRUCTURE", "Invalid Distributed 0.7 state-event payload.")

    if not isinstance(payload, dict):
        raise invalid()
    kind = payload.get("changeKind")
    if kind == "sessionStopped":
        if len(payload) != 1:
            raise invalid()
        return kind
    if kind == "assignmentChanged":
        participant, assigned = payload.get("participantId"), payload.get("assignedTrackIds")
        if (len(payload) != 3 or not _identifier(participant) or not isinstance(assigned, list)
                or not all(_identifier(track) for track in assigned) or len(set(assigned)) != len(assigned)):
            raise invalid()
        if not any(row["participantId"] == participant for row in roster) or not _valid_assigned_tracks(assigned, tracks):
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Assignment refers to an unknown participant or Score Track.")
        return kind
    if kind not in ("sessionStarted", "visitChanged"):
        raise invalid()
    position = payload.get("position")
    source_tick = position.get("sourceTick") if isinstance(position, dict) else None
    uncertainty = position.get("uncertaintyMs") if isinstance(position, dict) else None
    if (not isinstance(position, dict) or len(payload) != (3 if kind == "visitChanged" else 2)
            or not _identifier(position.get("visitId")) or not _identifier(position.get("clockDomainId"))
            or position.get("performancePlanId") != plan_id or type(source_tick) is not float or not source_tick.is_integer()
            or not 0 <= source_tick <= MAX_SAFE_INTEGER or type(position.get("performanceTick")) is not float
            or position["performanceTick"] != tick or type(uncertainty) is not float or not isfinite(uncertainty)
            or uncertainty < 0 or set(position) - {"visitId", "clockDomainId", "performancePlanId", "sourceTick",
                                                   "performanceTick", "uncertaintyMs", "epochUtc", "tempoBpm"}
            or (kind == "visitChanged" and position["visitId"] != payload.get("targetVisitId"))):
        raise invalid()
    utc = position.get("epochUtc")
    if not isinstance(utc, str) or not re.fullmatch(
        r"[0-9]{4}-[0-9]{2}-[0-9]{2}[Tt](?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]"
        r"(?:\.[0-9]+)?(?:[Zz]|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])", utc,
    ):
        raise invalid()
    try:
        datetime.fromisoformat(utc.replace("z", "+00:00").replace("Z", "+00:00"))
    except ValueError as error:
        raise invalid() from error
    count = 0

    def local_spend():
        nonlocal count
        count += 1
        if count > 100000:
            raise SdkError("SDK.RESOURCE_LIMIT", "Session Visit traversal limit exceeded.")

    spend = shared_spend or local_spend
    cursor, matched = 0, False
    ids = set()
    for visit in _ordered_finite_visits(plan, spend):
        spend()
        identifier = visit.get("id") if isinstance(visit, dict) else None
        if not _identifier(identifier) or identifier in ids:
            raise invalid()
        ids.add(identifier)
        for index, (start, end) in enumerate(_visit_source_ranges(score, visit, spend)):
            limit = cursor + (end - start)
            if limit > MAX_SAFE_INTEGER:
                raise invalid()
            if (identifier == position["visitId"] and cursor <= tick < limit and source_tick == start + tick - cursor
                    and (kind != "visitChanged" or (index == 0 and tick == cursor))):
                matched = True
            cursor = limit
    if not matched:
        raise SdkError("SDK.STALE_ARTIFACT", "State event position does not match its pinned Visit.")
    tempos = _source_tempos(score, spend) or []
    tempo = next((bpm for at, bpm in reversed(tempos) if at <= source_tick), None)
    if tempo is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "State event has no effective Score tempo.")
    if "tempoBpm" in position:
        bpm = position["tempoBpm"]
        if type(bpm) is not float or not isfinite(bpm) or bpm <= 0:
            raise invalid()
        if Fraction(bpm) != tempo:
            raise SdkError("SDK.STALE_ARTIFACT", "State event tempo differs from the pinned Score.")
    return kind


def project_draft_session_lifecycle_to_baseline(
    source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray],
    baseline_score: bytes | bytearray, max_document_bytes: int, authenticated_participant_id: str,
    session_id: str, evidence: Sequence[dict[str, object]],
) -> dict[str, object]:
    """Reissue an authenticated draft lifecycle as a distinct 0.7 session."""
    if not _identifier(session_id) or len(evidence) > 100001:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a new baseline session ID and bounded event evidence.")
    evidence_by_id = {}
    for row in evidence:
        identifier = row.get("eventId") if isinstance(row, dict) else None
        if not _identifier(identifier) or identifier in evidence_by_id:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected one evidence record per accepted event ID.")
        evidence_by_id[identifier] = dict(row)
    prepared = verify_draft_session_snapshot(source, limits, snapshot, max_document_bytes)
    participants = prepared.binding.get("participants")
    if session_id == prepared.binding["sessionId"] or participants is None:
        raise SdkError("SDK.INVALID_ARGUMENT", "Baseline event projection requires a distinct session ID and pinned participants.")
    lifecycle = verify_draft_session_lifecycle(source, limits, snapshot, events, max_document_bytes, authenticated_participant_id)
    projected = author_baseline_prepared_session(source, limits, snapshot, baseline_score, participants, max_document_bytes)
    baseline = json.loads(projected.output.copy_bytes())
    baseline["sessionId"] = session_id
    output = ByteSequence.capture(_encode(baseline), max_document_bytes)
    remaining = limits.max_expanded_bytes - output.byte_length
    if remaining < 0:
        raise SdkError("SDK.RESOURCE_LIMIT", "Projected session records exceed the combined byte limit.")
    projected_events = []
    for original in lifecycle["events"]:
        event = json.loads(original.copy_bytes())
        supplied = evidence_by_id.pop(event["eventId"], None)
        if supplied is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing projection evidence for a draft event.")
        payload = {"changeKind": event["kind"]}
        if "position" in event:
            pos = event["position"]
            uncertainty = supplied.get("uncertaintyMs")
            if (type(uncertainty) not in (int, float) or not 0 <= uncertainty <= float.fromhex("0x1.fffffffffffffp+1023")
                    or "effectivePerformanceTick" in supplied or pos["utcEpochMs"] > 253402300799999):
                raise SdkError("SDK.INVALID_ARGUMENT", "Anchored projection needs clock uncertainty and a representable UTC timestamp.")
            tick = pos["performanceTick"]
            epoch = datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(milliseconds=pos["utcEpochMs"])
            payload["position"] = {"performancePlanId": baseline["performancePlanId"], "visitId": pos["visitId"],
                                   "sourceTick": pos["sourceTick"], "performanceTick": tick, "clockDomainId": pos["clockId"],
                                   "epochUtc": epoch.isoformat(timespec="milliseconds").replace("+00:00", "Z"),
                                   "uncertaintyMs": uncertainty}
            if "targetVisitId" in event:
                payload["targetVisitId"] = event["targetVisitId"]
        else:
            tick = supplied.get("effectivePerformanceTick")
            if (type(tick) not in (int, float) or not 0 <= tick <= MAX_SAFE_INTEGER or tick != int(tick)
                    or "uncertaintyMs" in supplied):
                raise SdkError("SDK.INVALID_ARGUMENT", "Positionless projection needs an explicit effective Performance Tick.")
            tick = int(tick)
            if event["kind"] == "assignmentChanged":
                payload.update(participantId=event["participantId"], assignedTrackIds=event["assignedTrackIds"])
        value = {key: baseline[key] for key in ("profile", "sessionId", "documentId", "revisionId", "performancePlanId", "scoreSha256")}
        value.update({key: event[key] for key in ("eventId", "issuerParticipantId", "baseStateRevision", "resultStateRevision")})
        value.update(recordType="event", kind="sessionStateChanged", effectivePerformanceTick=tick, payload=payload)
        event_output = ByteSequence.capture(_encode(value), max_document_bytes)
        remaining -= event_output.byte_length
        if remaining < 0:
            raise SdkError("SDK.RESOURCE_LIMIT", "Projected session records exceed the combined byte limit.")
        projected_events.append({"original": original, "output": event_output})
    if evidence_by_id:
        raise SdkError("SDK.INVALID_ARGUMENT", "Projection evidence refers to an unaccepted event.")
    return {"original": prepared.original, "output": output, "events": tuple(projected_events)}


def author_baseline_prepared_session(
    source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, baseline_score: bytes | bytearray,
    participants: Sequence[dict[str, object]], max_document_bytes: int,
) -> BaselinePreparedSession:
    """Author a positionless 0.7 prepared snapshot pinned to the projected Score."""
    draft = inspect_native_ostfp_draft(source, limits)
    return _author_bound_baseline_prepared_session(draft, limits, snapshot, baseline_score, participants, max_document_bytes)


def _author_bound_baseline_prepared_session(draft, limits, snapshot, baseline_score, participants, max_document_bytes):
    original = ByteSequence.capture(snapshot, max_document_bytes)
    candidate = draft.score.version == "6.0.0"
    inspect = _inspect_bound_candidate_session_snapshot if candidate else _inspect_bound_draft_session_snapshot
    verified = inspect(draft.score.original, original)
    score = ByteSequence.capture(baseline_score, limits.max_expanded_bytes)
    expected = _replace_validated_nested_string(
        draft.score.original.copy_bytes(), None, "version", "5.4.0", limits.max_expanded_bytes)
    score_identity = score.identify()
    if score_identity != expected.identify():
        raise SdkError("SDK.STALE_ARTIFACT", "Baseline Score differs from the projected source Score.")
    score_bytes = score.copy_bytes()
    validate_core_song_references(score_bytes, limits.max_expanded_bytes)
    track_ids = {track["id"] for track in parse_json(score_bytes)["tracks"]}
    if not isinstance(participants, (list, tuple)) or not participants:
        raise SdkError("SDK.INVALID_ARGUMENT", "Prepared session requires explicit participants.")
    roster = []
    participant_ids = set()
    for participant in participants:
        if not isinstance(participant, dict):
            raise SdkError("SDK.INVALID_ARGUMENT", "Invalid participant declaration.")
        identifier = participant.get("participantId")
        kind = participant.get("kind")
        assigned = participant.get("assignedTrackIds")
        if (not _identifier(identifier) or identifier in participant_ids
                or kind not in ("human", "softwareAgent", "physicalRobot")
                or not isinstance(assigned, (list, tuple))
                or any(not isinstance(track, str) or track not in track_ids for track in assigned)
                or len(set(assigned)) != len(assigned)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Invalid participant, kind or assigned Score Track.")
        participant_ids.add(identifier)
        roster.append({"participantId": identifier, "kind": kind, "assignedTrackIds": list(assigned)})
    binding = verified.binding
    if binding["authorityParticipantId"] not in participant_ids:
        raise SdkError("SDK.INVALID_ARGUMENT", "The draft authority must appear in the baseline participant roster.")
    if "participants" in binding and roster != binding["participants"]:
        raise SdkError("SDK.STALE_ARTIFACT", "Projection roster differs from the pinned draft participants.")
    payload = {
        "profile": "OSTF-Distributed-Session-0.7", "recordType": "snapshot",
        **{key: binding[key] for key in ("sessionId", "documentId", "revisionId", "performancePlanId")},
    }
    if not candidate:
        payload["authorityParticipantId"] = binding["authorityParticipantId"]
    payload.update(scoreSha256=score_identity.sha256, sessionStatus="prepared", stateRevision=0,
                   authorityParticipantId=binding["authorityParticipantId"], participants=roster)
    output = ByteSequence.capture(_encode(payload), max_document_bytes)
    return BaselinePreparedSession(original, original.identify(), output, output.identify(),
                                  score_identity, draft.original.identify(), verified.anchor)
