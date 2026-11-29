"""Draft generation requests with exact context and writable scope bindings."""

from dataclasses import dataclass
import json
import re

from . import ArtifactIdentity, ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._json import _equal_json, _remove_validated_object_field, _replace_validated_nested_string, parse_json
from ._native_evidence import author_draft_evidence, verify_draft_evidence
from ._native_session import _rebind_prepared_candidate_session
from ._package import _DRAFT_COMPANION_VERSIONS, OstfpInspection, inspect_native_ostfp_candidate, inspect_native_ostfp_draft, inspect_ostfp
from ._validation import inspect_native_core_draft
from ._package_evidence import PACKAGE_EVIDENCE_FAMILY, build_package_evidence
from ._zip import OstfpLimits, _write_stored_ostfp


def author_draft_generation_request(
    source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, max_document_bytes: int,
    *, identifier: str, track_id: str, start_tick: int, duration_ticks: int, instruction: str,
) -> dict[str, object]:
    """Bind a single Track and Score Tick interval to exact context bytes."""
    return _build_request(source, limits, context, max_document_bytes, identifier, track_id, start_tick, duration_ticks, instruction)[0]


def _require_generation_closure(project):
    if (project.unresolved_external_asset_ids or project.unbound_resources or project.required_opaque_document_paths
            or any(use.status != "bound" for use in project.resource_uses)):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Generation input requires resolved internal dependencies.")


@dataclass(frozen=True, slots=True)
class CandidateGenerationInput:
    project: OstfpInspection
    context_id: str
    context_path: str
    context: ByteSequence
    archive_identity: ArtifactIdentity
    context_identity: ArtifactIdentity
    scope: str = "candidate-generation-input"


def inspect_candidate_generation_input(
    source: bytes | bytearray, limits: OstfpLimits, context_id: str, expected_archive: ArtifactIdentity | None = None,
) -> CandidateGenerationInput:
    """Inspect the active candidate Generation context and pin the exact package examined."""
    if not isinstance(context_id, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", context_id):
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid Generation context ID.")
    if expected_archive is not None and (
        not isinstance(expected_archive, ArtifactIdentity) or type(expected_archive.byte_length) is not int
        or not 0 <= expected_archive.byte_length <= MAX_SAFE_INTEGER or not isinstance(expected_archive.sha256, str)
        or not re.fullmatch(r"[0-9a-f]{64}", expected_archive.sha256)
    ):
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid Generation archive identity.")
    project = inspect_native_ostfp_candidate(source, limits)
    archive_identity = project.original.identify()
    if expected_archive is not None and archive_identity != expected_archive:
        raise SdkError("SDK.STALE_ARTIFACT", "The candidate Generation input archive has changed.")
    manifest = parse_json(project.read_member("manifest.json").copy_bytes())
    declaration = next((row for row in manifest["documents"] if row["role"] == "generation" and row["id"] == context_id), None)
    if declaration is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The requested active Generation context is absent.")
    _require_generation_closure(project)
    context = project.read_member(declaration["path"])
    return CandidateGenerationInput(project, context_id, declaration["path"], context, archive_identity, context.identify())


def _build_request(source, limits, context, max_document_bytes, identifier, track_id, start_tick, duration_ticks, instruction):
    if (not isinstance(identifier, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", identifier)
            or not isinstance(track_id, str) or not track_id or not isinstance(instruction, str) or not instruction.strip(" \t\r\n")
            or re.search(r"[\ud800-\udfff]", track_id) or re.search(r"[\ud800-\udfff]", instruction)
            or type(start_tick) is not int or not 0 <= start_tick <= MAX_SAFE_INTEGER
            or type(duration_ticks) is not int or not 0 < duration_ticks <= MAX_SAFE_INTEGER - start_tick):
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid draft request ID, instruction or writable Tick scope.")
    verified = verify_draft_evidence(source, limits, context, max_document_bytes)
    if verified.binding["kind"] != "generation-context":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Draft request requires a generation context.")
    _require_generation_closure(verified.project)
    score = verified.project.score
    root = parse_json(score.original.copy_bytes())
    if sum(isinstance(track, dict) and track.get("id") == track_id for track in root["tracks"]) != 1:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Draft writable scope requires one declared Core Track.")
    request = {
        "profile": "OSTF-Draft-Generation-Request", "profileVersion": "0.1.0-draft.1", "id": identifier,
        "baseContext": {"id": verified.binding["id"], "artifact": verified.original.identify().as_dict()},
        "scope": {"clock": "score-tick", "ppq": score.ppq, "trackId": track_id,
                  "startTick": start_tick, "durationTicks": duration_ticks},
        "instruction": instruction,
    }
    ByteSequence.capture(_encode_request(request), max_document_bytes)
    return request, verified.project


def _encode_request(request: dict[str, object]) -> bytes:
    return json.dumps(request, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


@dataclass(frozen=True, slots=True)
class DraftGenerationRequestVerification:
    original: ByteSequence
    binding: dict[str, object]
    project: OstfpInspection


def verify_draft_generation_request(
    source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, request: bytes | bytearray,
    max_document_bytes: int,
) -> DraftGenerationRequestVerification:
    """Verify an external generation request with the supplied context and ZIP."""
    original = ByteSequence.capture(request, max_document_bytes)
    value = parse_json(original.copy_bytes(), require_number_round_trip=True)
    if (not isinstance(value, dict) or value.get("profile") != "OSTF-Draft-Generation-Request"
            or value.get("profileVersion") != "0.1.0-draft.1" or not isinstance(value.get("scope"), dict)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid draft generation request.")
    scope = value["scope"]
    start, duration = scope.get("startTick"), scope.get("durationTicks")
    if not all(type(tick) is float and tick.is_integer() for tick in (start, duration)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected integer Tick values in draft request.")
    binding, project = _build_request(
        source, limits, context, max_document_bytes, value.get("id"), scope.get("trackId"), int(start), int(duration), value.get("instruction"),
    )
    if not _equal_json(value, parse_json(_encode_request(binding))):
        raise SdkError("SDK.STALE_ARTIFACT", "Draft request does not match the supplied context and scope.")
    return DraftGenerationRequestVerification(original, binding, project)


@dataclass(frozen=True, slots=True)
class DraftGenerationArtifacts:
    project: bytes | bytearray
    context: bytes | bytearray


def author_draft_generation_outcome(
    base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits,
    request: bytes | bytearray, max_document_bytes: int, identifier: str,
) -> dict[str, object]:
    """Bind a verified request to a distinct output project and context."""
    return _build_outcome(base, output, limits, request, max_document_bytes, identifier)[0]


def _build_outcome(base, output, limits, request, max_document_bytes, identifier):
    if not isinstance(identifier, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", identifier):
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid draft outcome ID.")
    verified_request = verify_draft_generation_request(base.project, limits, base.context, request, max_document_bytes)
    verified_output = verify_draft_evidence(output.project, limits, output.context, max_document_bytes)
    base_context = verified_request.binding["baseContext"]
    if (verified_output.binding["kind"] != "generation-context" or verified_output.binding["id"] == base_context["id"]
            or verified_output.project.original.identify() == verified_request.project.original.identify()):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a distinct output generation context and package.")
    _require_generation_closure(verified_output.project)
    binding = {
        "profile": "OSTF-Draft-Generation-Outcome", "profileVersion": "0.1.0-draft.1", "id": identifier,
        "request": {"id": verified_request.binding["id"], "artifact": verified_request.original.identify().as_dict()},
        "baseContext": base_context,
        "outputContext": {"id": verified_output.binding["id"], "artifact": verified_output.original.identify().as_dict()},
    }
    ByteSequence.capture(_encode_request(binding), max_document_bytes)
    return binding, verified_request, verified_output.project


@dataclass(frozen=True, slots=True)
class DraftGenerationOutcomeVerification:
    original: ByteSequence
    binding: dict[str, object]
    verified_request: DraftGenerationRequestVerification
    output_project: OstfpInspection


def verify_draft_generation_outcome(
    base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits,
    request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int,
) -> DraftGenerationOutcomeVerification:
    """Verify a received outcome without applying or adopting the candidate."""
    original = ByteSequence.capture(outcome, max_document_bytes)
    value = parse_json(original.copy_bytes(), require_number_round_trip=True)
    if (not isinstance(value, dict) or value.get("profile") != "OSTF-Draft-Generation-Outcome"
            or value.get("profileVersion") != "0.1.0-draft.1" or not isinstance(value.get("id"), str)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid draft generation outcome.")
    binding, verified_request, output_project = _build_outcome(base, output, limits, request, max_document_bytes, value["id"])
    if not _equal_json(value, parse_json(_encode_request(binding))):
        raise SdkError("SDK.STALE_ARTIFACT", "Draft outcome does not match the supplied request and contexts.")
    return DraftGenerationOutcomeVerification(original, binding, verified_request, output_project)


_NOTE_FIELDS = {"id", "start", "duration", "pitch", "velocity"}


def _indexed_objects(value, owner):
    if not isinstance(value, list):
        raise SdkError("SDK.INVALID_STRUCTURE", f"Expected {owner} array.")
    index = {}
    for item in value:
        identifier = item.get("id") if isinstance(item, dict) else None
        if not isinstance(identifier, str) or not identifier or identifier in index:
            raise SdkError("SDK.INVALID_STRUCTURE", f"Missing or ambiguous {owner} ID.")
        index[identifier] = item
    return index


def _outside():
    raise SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate changes data outside the supported Note scope.")


def _tick(value, minimum=0, maximum=MAX_SAFE_INTEGER):
    if type(value) is not float or not value.is_integer() or not minimum <= value <= maximum:
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Clip or Note numeric field.")
    return int(value)


def verify_draft_generation_note_scope(
    base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits,
    request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int,
) -> dict[str, object]:
    """Check Score-only Note differences after exact outcome verification."""
    verified = verify_draft_generation_outcome(base, output, limits, request, outcome, max_document_bytes)
    return _inspect_note_differences(verified)


def _inspect_note_differences(verified: DraftGenerationOutcomeVerification) -> dict[str, object]:
    scope = verified.verified_request.binding["scope"]
    before = parse_json(verified.verified_request.project.score.original.copy_bytes(), require_number_round_trip=True)
    after = parse_json(verified.output_project.score.original.copy_bytes(), require_number_round_trip=True)
    left_tracks = _indexed_objects(before.pop("tracks"), "Track")
    right_tracks = _indexed_objects(after.pop("tracks"), "Track")
    track_id = scope["trackId"]
    if (not _equal_json(before, after) or list(left_tracks) != list(right_tracks)
            or any(not _equal_json(track, right_tracks.get(key)) for key, track in left_tracks.items() if key != track_id)):
        _outside()
    old_track, new_track = left_tracks[track_id], right_tracks[track_id]
    old_clips = _indexed_objects(old_track.pop("clips", None), "Clip")
    new_clips = _indexed_objects(new_track.pop("clips", None), "Clip")
    if not _equal_json(old_track, new_track) or list(old_clips) != list(new_clips):
        _outside()
    changes = []
    missing = object()
    for clip_id, clip in old_clips.items():
        candidate_clip = new_clips[clip_id]
        old_notes, new_notes = clip.pop("notes", missing), candidate_clip.pop("notes", missing)
        if not _equal_json(clip, candidate_clip):
            _outside()
        if _equal_json(old_notes, new_notes):
            continue
        left, right = _indexed_objects(old_notes, "Note"), _indexed_objects(new_notes, "Note")
        if [key for key in left if key in right] != [key for key in right if key in left]:
            _outside()
        clip_start = _tick(clip.get("start"))
        clip_duration = _tick(clip.get("duration"), 1, MAX_SAFE_INTEGER - clip_start)
        for note_id in dict.fromkeys((*left, *right)):
            previous, current = left.get(note_id), right.get(note_id)
            if _equal_json(previous, current):
                continue
            for note in (previous, current):
                if note is None:
                    continue
                if note.keys() - _NOTE_FIELDS:
                    _outside()
                relative = _tick(note.get("start"), 0, clip_duration - 1)
                duration = _tick(note.get("duration"), 1, clip_duration - relative)
                _tick(note.get("pitch"), 0, 127)
                if "velocity" in note:
                    _tick(note["velocity"], 1, 127)
                if clip_start + relative < scope["startTick"] or clip_start + relative + duration > scope["startTick"] + scope["durationTicks"]:
                    _outside()
            action = "add" if previous is None else "remove" if current is None else "update"
            changes.append({"clipId": clip_id, "noteId": note_id, "action": action})
    return {"scope": "score-note-difference", "changes": tuple(changes), "outcome": verified.original}


def verify_draft_generation_package_scope(
    base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits,
    request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int,
) -> dict[str, object]:
    """Verify a bounded package delta, including exact dependent digest updates."""
    verified = verify_draft_generation_outcome(base, output, limits, request, outcome, max_document_bytes)
    notes = _inspect_note_differences(verified)
    left, right = verified.verified_request.project, verified.output_project
    if left.score_path != right.score_path or set(left.member_paths) != set(right.member_paths):
        _outside_package()
    before = parse_json(left.read_member("manifest.json").copy_bytes(), require_number_round_trip=True)
    after = parse_json(right.read_member("manifest.json").copy_bytes(), require_number_round_trip=True)
    score_digest = after["score"]["sha256"]
    production_digest = next((doc["sha256"] for doc in after["documents"] if doc["role"] == "productionSession"), None)
    compared = {left.score_path, "manifest.json"}
    rebound = []
    archived_expression_report_paths = []
    changes_note_membership = any(change["action"] != "update" for change in notes["changes"])
    if len(before["documents"]) != len(after["documents"]):
        _outside_package()
    old_ids = {descriptor["id"] for descriptor in before["documents"]}
    for descriptor, target in zip(before["documents"], after["documents"]):
        path, role = descriptor["path"], descriptor["role"]
        if target["path"] != path or target["role"] != role:
            _outside_package()
        if descriptor["family"] == PACKAGE_EVIDENCE_FAMILY and before["score"]["sha256"] != score_digest:
            if changes_note_membership or not notes["changes"] or target["id"] in old_ids:
                _outside_package()
            descriptor["id"], descriptor["sha256"] = target["id"], target["sha256"]
            compared.add(path)
            rebound.append(path)
            # The reader already checked this evidence member's exact projected subject.
            continue
        if role not in _DRAFT_COMPANION_VERSIONS and role != "distributedSession":
            continue
        if changes_note_membership:
            _outside_package()
        member = left.read_member(path)
        record = parse_json(member.copy_bytes(), require_number_round_trip=True)
        if notes["changes"] and isinstance(record.get("reports"), list) and record["reports"]:
            target_record = parse_json(right.read_member(path).copy_bytes(), require_number_round_trip=True)
            if role != "expression" or "reports" in target_record:
                _outside_package()
            member = _archive_candidate_expression_reports(left, path, member, record, limits)
            archived_expression_report_paths.append(path)
        if notes["changes"] and isinstance(record.get("renderAlternatives"), list) and record["renderAlternatives"]:
            _outside_package()
        limit = limits.max_expanded_bytes
        expected = (_rebind_prepared_candidate_session(left.score.original, right.score.original, member, limit)
                    if role == "distributedSession"
                    else _rebind_candidate_companion(member, record, before["score"]["sha256"], score_digest, production_digest, limit))
        if expected.identify() != right.read_member(path).identify():
            _outside_package()
        if descriptor["sha256"] != target["sha256"]:
            rebound.append(path)
        descriptor["sha256"] = target["sha256"]
        compared.add(path)
    before["score"]["sha256"] = score_digest
    if not _equal_json(before, after):
        _outside_package()
    if any(left.read_member(path).identify() != right.read_member(path).identify() for path in left.member_paths if path not in compared):
        _outside_package()
    return {"scope": "draft-package-difference", "changes": notes["changes"], "rebound": tuple(rebound),
            "archived_expression_report_paths": tuple(archived_expression_report_paths),
            "outcome": verified.original, "baseIdentity": left.original.identify().as_dict(),
            "candidateIdentity": right.original.identify().as_dict()}


def _outside_package():
    raise SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate package changes exceed the supported scope.")


def _rebind_candidate_companion(member, record, old_digest, score_digest, production_digest, limit):
    output = member
    if old_digest != score_digest:
        if record.get("hostExtensions"):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Production host extensions require separate Score edit review.")
        output = _replace_validated_nested_string(member.copy_bytes(), "score", "sha256", score_digest, limit)
    old_production = record.get("productionSha256")
    if isinstance(old_production, str) and old_production != production_digest:
        if production_digest is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing candidate Production binding.")
        output = _replace_validated_nested_string(output.copy_bytes(), None, "productionSha256", production_digest, limit)
    return output


@dataclass(frozen=True, slots=True)
class DraftGenerationCandidate:
    candidate: ByteSequence
    context: ByteSequence
    outcome: ByteSequence
    verification: dict[str, object]


@dataclass(frozen=True, slots=True)
class CandidateRenderDependency:
    render_id: str
    document_path: str
    pointer: str
    previous_score_sha256: str
    candidate_score_sha256: str
    output_asset_id: str
    output_identity: ArtifactIdentity


@dataclass(frozen=True, slots=True)
class DraftCandidateRenderDependencies:
    original: ByteSequence
    original_identity: ArtifactIdentity
    original_score_identity: ArtifactIdentity
    candidate_score_identity: ArtifactIdentity
    dependencies: tuple[CandidateRenderDependency, ...]
    scope: str = "draft-candidate-render-dependencies"


def _inspect_candidate_render_dependencies(project, path, record, original, candidate):
    if original == candidate:
        return ()
    model = record.get("audioModel", {})
    sources = {source["id"]: source["assetId"] for source in model.get("sources", [])}
    dependencies = []
    for index, render in enumerate(model.get("renders", [])):
        asset_id = sources[render["output"]["sourceId"]]
        output = project.resolve_resource(path, "productionAsset", asset_id)
        dependencies.append(CandidateRenderDependency(render["id"], path, f"/audioModel/renders/{index}/scoreSha256",
                                                      render["scoreSha256"], candidate.sha256, asset_id, output.identify()))
    return tuple(dependencies)


def inspect_draft_candidate_render_dependencies(
    source: bytes | bytearray, limits: OstfpLimits, proposed_score: bytes | bytearray,
) -> DraftCandidateRenderDependencies:
    """Inspect saved Render dependencies of a proposed Score without packaging a candidate."""
    project = inspect_native_ostfp_draft(source, limits)
    score = inspect_native_core_draft(proposed_score, limits.max_expanded_bytes)
    manifest = parse_json(project.read_member("manifest.json").copy_bytes())
    production = next((doc for doc in manifest["documents"] if doc["role"] == "productionSession"), None)
    original_identity = project.score.original.identify()
    candidate_identity = score.original.identify()
    dependencies = ()
    if production is not None:
        path = production["path"]
        dependencies = _inspect_candidate_render_dependencies(project, path, parse_json(project.read_member(path).copy_bytes()),
                                                              original_identity, candidate_identity)
    return DraftCandidateRenderDependencies(project.original, project.original.identify(), original_identity,
                                             candidate_identity, dependencies)


@dataclass(frozen=True, slots=True)
class DraftCandidateRenderReplacementVerification:
    previous_render_id: str
    replacement_render_id: str
    document_path: str
    score_identity: ArtifactIdentity
    previous_asset_id: str
    previous_identity: ArtifactIdentity
    asset_id: str
    output_identity: ArtifactIdentity
    source_identity: ArtifactIdentity
    candidate_identity: ArtifactIdentity
    scope: str = "draft-replacement-render-binding"


def _candidate_render_production(project):
    manifest = parse_json(project.read_member("manifest.json").copy_bytes())
    production = next((doc for doc in manifest["documents"] if doc["role"] == "productionSession"), None)
    if production is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Render replacement requires Production.")
    path = production["path"]
    model = parse_json(project.read_member(path).copy_bytes()).get("audioModel")
    if model is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Render replacement requires an Audio Model.")
    return path, model


def verify_draft_candidate_render_replacement(
    source: bytes | bytearray, source_limits: OstfpLimits, candidate: bytes | bytearray, candidate_limits: OstfpLimits,
    proposed_score: bytes | bytearray, previous_render_id: str, replacement_render_id: str,
) -> DraftCandidateRenderReplacementVerification:
    """Check independently supplied replacement bindings without admitting a Note-only candidate."""
    base = inspect_native_ostfp_draft(source, source_limits)
    output = inspect_native_ostfp_draft(candidate, candidate_limits)
    proposed = inspect_native_core_draft(proposed_score, candidate_limits.max_expanded_bytes)
    score_identity = output.score.original.identify()
    if score_identity != proposed.original.identify() or score_identity == base.score.original.identify():
        raise SdkError("SDK.STALE_ARTIFACT", "Replacement must bind the exact changed Score.")
    before_path, before = _candidate_render_production(base)
    after_path, after = _candidate_render_production(output)
    old_renders = before.get("renders", [])
    previous = next((row for row in old_renders if row["id"] == previous_render_id), None)
    replacement = next((row for row in after.get("renders", []) if row["id"] == replacement_render_id), None)
    if previous is None or replacement is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Requested Render record is missing.")
    old_plan = next((row for row in before.get("editPlans", []) if row["id"] == previous["editPlanId"]), None)
    new_plan = next((row for row in after.get("editPlans", []) if row["id"] == replacement["editPlanId"]), None)
    if (before_path != after_path or any(row["id"] == replacement_render_id for row in old_renders)
            or old_plan is None or not _equal_json(old_plan, new_plan)
            or any(not _equal_json(previous[field], replacement[field])
                   for field in ("mode", "stage", "inputs", "coveredAudioRegionIds"))
            or not _equal_json(previous.get("dataInputs", []), replacement.get("dataInputs", []))):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Replacement changes the Render's supported plan, inputs or covered scope.")
    asset_id = next(row["assetId"] for row in after["sources"] if row["id"] == replacement["output"]["sourceId"])
    previous_asset_id = next(row["assetId"] for row in before["sources"] if row["id"] == previous["output"]["sourceId"])
    output_identity = output.resolve_resource(after_path, "productionAsset", asset_id).identify()
    previous_identity = base.resolve_resource(before_path, "productionAsset", previous_asset_id).identify()
    if asset_id == previous_asset_id or previous_identity == output_identity:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Replacement requires distinct bound output asset identity and bytes.")
    return DraftCandidateRenderReplacementVerification(
        previous_render_id, replacement_render_id, after_path, score_identity, previous_asset_id, previous_identity,
        asset_id, output_identity, base.original.identify(), output.original.identify(),
    )


def verify_draft_render_replacement_package_scope(
    base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits,
    request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int,
    previous_render_id: str, replacement_render_id: str,
) -> dict[str, object]:
    """Verify a single replacement Render package delta and the exact bound generation outcome."""
    verified = verify_draft_generation_outcome(base, output, limits, request, outcome, max_document_bytes)
    notes = _inspect_note_differences(verified)
    left, right = verified.verified_request.project, verified.output_project
    binding = verify_draft_candidate_render_replacement(
        left.original.copy_bytes(), limits, right.original.copy_bytes(), limits,
        right.score.original.copy_bytes(), previous_render_id, replacement_render_id,
    )
    if not notes["changes"] or any(change["action"] != "update" for change in notes["changes"]) or left.score_path != right.score_path:
        _outside_package()

    def read(project, path):
        return parse_json(project.read_member(path).copy_bytes(), require_number_round_trip=True)

    def take(rows, predicate):
        for index, row in enumerate(rows):
            if predicate(row):
                return rows.pop(index)
        _outside_package()

    before, after = read(left, "manifest.json"), read(right, "manifest.json")
    asset = take(after["assets"], lambda row: row["id"] == binding.asset_id)
    if asset["path"] in left.member_paths:
        _outside_package()
    take(after["bindings"], lambda row: row == {"assetId": binding.asset_id, "documentPath": binding.document_path,
                                                "resourceKind": "productionAsset", "resourceId": binding.asset_id})
    old_doc = next(doc for doc in before["documents"] if doc["path"] == binding.document_path)
    new_doc = next(doc for doc in after["documents"] if doc["path"] == binding.document_path)
    production_digest = new_doc["sha256"]
    new_doc["sha256"] = old_doc["sha256"]
    old_score_digest = before["score"]["sha256"]
    permitted = {left.score_path, "manifest.json", binding.document_path}
    rebound = []
    for index, descriptor in enumerate(before["documents"]):
        if descriptor["role"] not in ("expression", "dsp"):
            continue
        if index >= len(after["documents"]):
            _outside_package()
        target = after["documents"][index]
        path = descriptor["path"]
        if target["path"] != path or target["role"] != descriptor["role"]:
            _outside_package()
        document = read(left, path)
        if document.get("reports") or document.get("renderAlternatives"):
            _outside_package()
        expected = _rebind_candidate_companion(left.read_member(path), document, old_score_digest,
                                               binding.score_identity.sha256, production_digest, limits.max_expanded_bytes)
        if expected.identify() != right.read_member(path).identify():
            _outside_package()
        if target["sha256"] != descriptor["sha256"]:
            rebound.append(path)
        target["sha256"] = descriptor["sha256"]
        permitted.add(path)
    after["score"]["sha256"] = old_score_digest
    if not _equal_json(before, after):
        _outside_package()
    if set(right.member_paths) != set(left.member_paths) | {asset["path"]}:
        _outside_package()
    for path in left.member_paths:
        if path not in permitted and left.read_member(path).identify() != right.read_member(path).identify():
            _outside_package()
    old_production, new_production = read(left, binding.document_path), read(right, binding.document_path)
    new_production["score"]["sha256"] = old_production["score"]["sha256"]
    old_model, new_model = old_production["audioModel"], new_production["audioModel"]
    old_render = next(row for row in old_model["renders"] if row["id"] == previous_render_id)
    new_render = next(row for row in new_model["renders"] if row["id"] == replacement_render_id)
    old_output, new_output = old_render["output"], new_render["output"]
    if any(row["id"] == new_output["sourceId"] for row in old_model["sources"]):
        _outside_package()
    new_source = take(new_model["sources"], lambda row: row["id"] == new_output["sourceId"])
    old_source = next(row for row in old_model["sources"] if row["id"] == old_output["sourceId"])
    if not _equal_json({**new_source, **{key: old_source[key] for key in ("id", "assetId", "assetSha256")}}, old_source):
        _outside_package()
    new_asset = take(new_production["assets"], lambda row: row["id"] == binding.asset_id)
    old_asset = next(row for row in old_production["assets"] if row["id"] == binding.previous_asset_id)
    fields = ("id", "uri", "sha256", "byteLength")
    if not _equal_json({key: value for key, value in new_asset.items() if key not in fields},
                       {key: value for key, value in old_asset.items() if key not in fields}):
        _outside_package()
    for region in new_production["audioRegions"]:
        if region["id"] in old_render["outputAudioRegionIds"] and region["sourceAssetId"] == binding.asset_id:
            region["sourceAssetId"] = binding.previous_asset_id
    new_render["id"], new_render["scoreSha256"] = old_render["id"], old_render["scoreSha256"]
    new_output["sourceId"] = old_output["sourceId"]
    if not _equal_json(old_production, new_production):
        _outside_package()
    return {"scope": "draft-render-replacement-package-difference", "binding": binding,
            "changes": notes["changes"], "rebound": tuple(rebound), "outcome_identity": verified.original.identify()}


class DraftCandidateReportReissueError(SdkError):
    def __init__(self, document_path: str, fields: tuple[str, ...]) -> None:
        super().__init__("SDK.UNSUPPORTED_FORMAT", f"Candidate requires separate report reissuance at {document_path}.")
        self.document_path = document_path
        self.fields = fields


def _archive_candidate_expression_reports(project, path, member, document, limits):
    entry = next((row for row in project.history.entries if row.id == project.history.source_history_id), None) if project.history else None
    reports = document.get("reports")
    if (entry is None or entry.kind != "project" or entry.format_version != "1.4.0"
            or not isinstance(reports, list) or not reports
            or any(not isinstance(row, dict) or row.get("basis") != "authored-fixture" for row in reports)):
        raise DraftCandidateReportReissueError(path, ("reports",))
    original = inspect_ostfp(project.read_member(entry.path).copy_bytes(), limits)
    manifest = parse_json(original.read_member("manifest.json").copy_bytes())
    if not any(row["path"] == path and row["role"] == "expression" for row in manifest["documents"]):
        raise DraftCandidateReportReissueError(path, ("reports",))
    historical = parse_json(original.read_member(path).copy_bytes(), require_number_round_trip=True)
    if not _equal_json(historical.get("reports"), reports):
        raise DraftCandidateReportReissueError(path, ("reports",))
    return _remove_validated_object_field(member.copy_bytes(), None, "reports", limits.max_expanded_bytes)


def author_draft_generation_candidate(
    base: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, proposed_score: bytes | bytearray, *,
    context_id: str, outcome_id: str, max_document_bytes: int, evidence_ids: dict[str, str] | None = None,
    archive_expression_reports: tuple[str, ...] = (),
) -> DraftGenerationCandidate:
    """Package a proposed Score and verify its Note scope before returning the candidate."""
    verified = verify_draft_generation_request(base.project, limits, base.context, request, max_document_bytes)
    project = verified.project
    limit = limits.max_expanded_bytes
    score = ByteSequence.capture(proposed_score, limit)
    score_identity = score.identify()
    score_digest = score_identity.sha256
    original_score_identity = project.score.original.identify()
    source_manifest = project.read_member("manifest.json").copy_bytes()
    declared = parse_json(source_manifest, require_number_round_trip=True)
    evidence = [(index, doc) for index, doc in enumerate(declared["documents"]) if doc["family"] == PACKAGE_EVIDENCE_FAMILY]
    evidence_ids = evidence_ids if evidence_ids is not None else {}
    archive_paths = set(archive_expression_reports)
    occupied_ids = {doc["id"] for doc in declared["documents"]}
    if set(evidence_ids) - {doc["role"] for _, doc in evidence}:
        raise SdkError("SDK.INVALID_ARGUMENT", "Candidate evidence IDs include a role that is absent.")
    for _, doc in evidence:
        identifier = evidence_ids.get(doc["role"])
        if identifier is None:
            path = doc["path"]
            raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Candidate requires separate evidence reissuance at {path}.")
        if not isinstance(identifier, str) or identifier in occupied_ids:
            raise SdkError("SDK.INVALID_ARGUMENT", "Candidate evidence IDs must be new and unique.")
        occupied_ids.add(identifier)
    manifest = _replace_validated_nested_string(source_manifest, "score", "sha256", score_digest, limit)
    companions = sorted(((index, doc) for index, doc in enumerate(declared["documents"])
                         if doc["role"] in _DRAFT_COMPANION_VERSIONS or doc["role"] == "distributedSession"), key=lambda pair: pair[1]["role"] != "productionSession")
    rewritten = {}
    production_digest = None
    for index, descriptor in companions:
        path = descriptor["path"]
        member = project.read_member(path)
        record = parse_json(member.copy_bytes(), require_number_round_trip=True)
        if descriptor["role"] == "productionSession":
            dependencies = _inspect_candidate_render_dependencies(project, path, record, original_score_identity, score_identity)
            if dependencies:
                identifiers = ", ".join(item.render_id for item in dependencies)
                raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Candidate requires new Render evidence at {path}: {identifiers}.")
        if score_digest != declared["score"]["sha256"]:
            fields = tuple(field for field in ("reports", "renderAlternatives")
                           if isinstance(record.get(field), list) and record[field])
            if fields:
                if descriptor["role"] == "expression" and fields == ("reports",) and path in archive_paths:
                    archive_paths.remove(path)
                    member = _archive_candidate_expression_reports(project, path, member, record, limits)
                else:
                    raise DraftCandidateReportReissueError(path, fields)
        document = (_rebind_prepared_candidate_session(project.score.original, score, member, limit)
                    if descriptor["role"] == "distributedSession"
                    else _rebind_candidate_companion(member, record, declared["score"]["sha256"], score_digest, production_digest, limit))
        digest = document.identify().sha256
        if descriptor["role"] == "productionSession":
            production_digest = digest
        manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", "sha256", digest, limit, index=index)
        rewritten[path] = document
    if archive_paths:
        raise SdkError("SDK.INVALID_ARGUMENT", "No candidate Expression reports to archive at the selected paths.")
    subject = parse_json(manifest.copy_bytes(), require_number_round_trip=True)
    for index, doc in evidence:
        identifier = evidence_ids[doc["role"]]
        content = ByteSequence.capture(_encode_request(build_package_evidence(subject, doc["role"], identifier)), max_document_bytes)
        manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", "id", identifier, limit, index=index)
        manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", "sha256", content.identify().sha256, limit, index=index)
        rewritten[doc["path"]] = content
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(path, rewritten[path] if path in rewritten else project.read_member(path))
                for path in project.member_paths if path not in reserved]
    candidate = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), manifest, score, trailing, limits)
    candidate_bytes = candidate.copy_bytes()
    context = ByteSequence.capture(_encode_request(author_draft_evidence(
        candidate_bytes, limits, kind="generation-context", identifier=context_id)), max_document_bytes)
    artifacts = DraftGenerationArtifacts(candidate_bytes, context.copy_bytes())
    request_bytes = verified.original.copy_bytes()
    outcome = ByteSequence.capture(_encode_request(author_draft_generation_outcome(
        base, artifacts, limits, request_bytes, max_document_bytes, outcome_id)), max_document_bytes)
    verification = verify_draft_generation_package_scope(base, artifacts, limits, request_bytes, outcome.copy_bytes(), max_document_bytes)
    if not verification["changes"]:
        raise SdkError("SDK.INVALID_ARGUMENT", "A candidate must contain a supported Note change.")
    return DraftGenerationCandidate(candidate, context, outcome, verification)
