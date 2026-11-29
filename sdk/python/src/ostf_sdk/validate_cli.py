"""Local OSTFP and standalone Core validation client."""

from dataclasses import asdict
import json
from pathlib import Path
import sys

from . import (ByteSequence, MAX_SAFE_INTEGER, SdkError, validate_candidate_core_take_groups, inspect_edition_ostfp, inspect_edition_generation_context, validate_reproducibility_graph, inspect_native_ostfp_candidate, inspect_ostfp, inspect_ostfp_host_inventory,
               validate_core_resource_structure, validate_core_song_references, validate_core_take_groups, validate_core_vocal_references,
               validate_candidate_audio_model, validate_ostfp_audio_model, validate_candidate_audio_take_groups,
               validate_ostfp_audio_take_groups, validate_ostfp, verify_packaged_pcm_audit, inspect_score_performance_plan_route)
from ._json import parse_json
from ._validation import _inspect_core_take_groups, validate_core_interchange, validate_core_special_track_references
from ._zip import read_zip


from ._cli_input import _LIMITS, _read_bounded
_USAGE = ("Usage: ostf-validate FILE.ostfp | ostf-validate --core FILE.ostf\n"
          "       ostf-validate --auto FILE.ostfp\n"
          "       ostf-validate --auto-core FILE.ostf\n"
          "       ostf-validate --candidate FILE.ostfp\n"
          "       ostf-validate --candidate-inventory FILE.ostfp\n"
          "       ostf-validate --candidate-core FILE.ostf\n"
          "       ostf-validate --audio-model --auto FILE.ostfp\n"
          "       ostf-validate --audio-take-groups --auto FILE.ostfp\n"
          "       ostf-validate --prepared-session-route --auto FILE.ostfp\n"
          "       ostf-validate --performance-plan PLAN_ID (--auto-core FILE.ostf | --auto FILE.ostfp)\n"
          "       ostf-validate --pcm-audit [--scope SCOPE] AUDIT.json PROFILE.json CLAIM_ID EVIDENCE_INDEX FILE.ostfp MEMBER [RESOURCE_ID LOCAL_FILE ...]\n"
          "       SCOPE: direct or a comma-separated selection of dependencies,process,environment")


def _validate_pcm_audit(args: list[str]) -> int:
    evidence_scope = {}
    if args[:1] == ["--scope"]:
        scope = args[1] if len(args) > 1 else ""
        tokens = [] if scope == "direct" else scope.split(",")
        names = set(tokens)
        if len(names) != len(tokens) or not names <= {"dependencies", "process", "environment"}:
            print(_USAGE, file=sys.stderr)
            return 2
        evidence_scope = dict(include_dependencies="dependencies" in names, include_process_resources="process" in names,
                              include_observation_environment_resources="environment" in names)
        args = args[2:]
    if len(args) < 6 or len(args) % 2:
        print(_USAGE, file=sys.stderr)
        return 2
    audit_path, profile_path, claim_id, index_text, package_path, member_path, *pairs = args
    if (not index_text.isascii() or not index_text.isdecimal() or len(index_text) > 16
            or (len(index_text) > 1 and index_text.startswith("0")) or int(index_text) > MAX_SAFE_INTEGER):
        print(_USAGE, file=sys.stderr)
        return 2
    stage = "input"
    try:
        files = {}
        for resource_id, path in zip(pairs[::2], pairs[1::2]):
            if resource_id in files:
                raise SdkError("SDK.INVALID_ARGUMENT", "Duplicate external resource ID.")
            files[resource_id] = path
        audit = parse_json(_read_bounded(Path(audit_path)), require_number_round_trip=True)
        profile = _read_bounded(Path(profile_path))
        package_bytes = _read_bounded(Path(package_path))
        external_resources = {}
        remaining = _LIMITS.max_expanded_bytes
        for resource_id, path in files.items():
            content = _read_bounded(Path(path), min(_LIMITS.max_archive_bytes, remaining))
            external_resources[resource_id] = content
            remaining -= len(content)
        stage = "pcm-audit"
        project = inspect_ostfp(package_bytes, _LIMITS)
        verification = verify_packaged_pcm_audit(audit, profile, _LIMITS.max_archive_bytes, claim_id, int(index_text),
            project, member_path, _LIMITS.max_archive_bytes, _LIMITS.max_archive_bytes, _LIMITS.max_expanded_bytes,
            external_resources=external_resources, **evidence_scope)
    except SdkError as exc:
        error = asdict(exc.diagnostic)
    except OSError:
        error = {"code": "CLI.IO", "message": "Could not read the input file."}
    else:
        print(json.dumps({"reportVersion": 1, "stage": stage, "diagnostics": [], "error": None,
                          "auditVerification": verification}, default=lambda value: value.as_dict()))
        return 0
    print(json.dumps({"reportVersion": 1, "stage": stage, "diagnostics": [], "error": error}))
    return 2 if stage == "input" else 1


def _validate_core(source: bytearray) -> tuple[str, list[dict], dict | None]:
    stage = "core-resources"
    diagnostics = []
    try:
        result = validate_core_resource_structure(source, _LIMITS.max_archive_bytes)
        diagnostics = [{"memberPath": None, "pointer": item.pointer, "keyword": item.keyword}
                       for item in result.diagnostics]
        stage = "core-song-references"
        validate_core_song_references(source, _LIMITS.max_archive_bytes)
        if not diagnostics:
            stage = "take-groups"
            groups = validate_core_take_groups(source, _LIMITS.max_archive_bytes, 100000)
            diagnostics = [{"memberPath": None, "pointer": item.pointer, "keyword": item.code}
                           for item in groups.diagnostics]
        if not diagnostics:
            stage = "special-tracks"
            validate_core_special_track_references(source, _LIMITS.max_archive_bytes)
            stage = "core-vocal-references"
            validate_core_vocal_references(source, _LIMITS.max_archive_bytes)
            stage = "interchange"
            interchange = validate_core_interchange(source, _LIMITS.max_archive_bytes)
            diagnostics = [{"memberPath": None, "pointer": pointer, "keyword": "requires-production-context"}
                           for pointer in interchange.deferred_targets]
    except SdkError as exc:
        return stage, diagnostics, asdict(exc.diagnostic)
    return stage, diagnostics, None


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) == 1 and args[0] in ("-h", "--help"):
        print(_USAGE)
        return 0
    if args and args[0] == "--pcm-audit":
        return _validate_pcm_audit(args[1:])
    prepared_session = args[:1] == ["--prepared-session-route"]
    audio_model = args[:1] == ["--audio-model"]
    audio_take_groups = args[:1] == ["--audio-take-groups"]
    if prepared_session or audio_model or audio_take_groups:
        if len(args) != 3 or args[1] != "--auto":
            print(_USAGE, file=sys.stderr)
            return 2
        args = args[1:]
    plan_id = None
    if args[:1] == ["--performance-plan"]:
        if len(args) != 4 or not args[1] or args[2] not in ("--auto", "--auto-core"):
            print(_USAGE, file=sys.stderr)
            return 2
        plan_id = args[1]
        args = args[2:]
    core = len(args) == 2 and args[0] == "--core"
    auto = len(args) == 2 and args[0] == "--auto"
    auto_core = len(args) == 2 and args[0] == "--auto-core"
    candidate_inventory = len(args) == 2 and args[0] == "--candidate-inventory"
    candidate = candidate_inventory or (len(args) == 2 and args[0] == "--candidate")
    candidate_core = len(args) == 2 and args[0] == "--candidate-core"
    if not any((auto, auto_core, core, candidate, candidate_core)) and (
            len(args) != 1 or args[0] in ("--auto", "--auto-core", "--core", "--candidate", "--candidate-core", "--candidate-inventory")):
        print(_USAGE, file=sys.stderr)
        return 2
    try:
        source = _read_bounded(Path(args[1] if auto or auto_core or core or candidate or candidate_core else args[0]))
    except SdkError as exc:
        error = asdict(exc.diagnostic)
    except OSError:
        error = {"code": "CLI.IO", "message": "Could not read the input file."}
    else:
        availability = {}
        if auto or auto_core:
            try:
                if auto_core:
                    score = parse_json(source)
                    if (not isinstance(score, dict) or score.get("format") != "OSTF"
                            or score.get("version") not in ("5.4.0", "6.0.0")):
                        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an OSTF Core 5.4.0 or 6.0.0 Score.")
                    core = score["version"] == "5.4.0"
                    candidate_core = not core
                else:
                    members = read_zip(ByteSequence.capture(source, _LIMITS.max_archive_bytes), _LIMITS)
                    manifest = parse_json(members["manifest.json"].copy_bytes())
                    if (not isinstance(manifest, dict) or manifest.get("packageFormat") != "OSTFP"
                            or manifest.get("packageVersion") not in ("1.4.0", "2.0.0")):
                        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an OSTFP 1.4.0 or 2.0.0 Manifest.")
                    candidate = manifest["packageVersion"] == "2.0.0"
            except SdkError as exc:
                print(json.dumps({"reportVersion": 1, "stage": "format-detection", "diagnostics": [],
                                  "error": asdict(exc.diagnostic)}))
                return 1
        if audio_model:
            stage, diagnostics = "audio-model", []
            try:
                validator = validate_candidate_audio_model if candidate else validate_ostfp_audio_model
                audit = validator(source, _LIMITS)

                def location(item):
                    return {"documentPath": item.document_path, "pointer": item.pointer}

                def diagnostic(item):
                    return {"code": item.code, "message": item.message, **location(item)}

                diagnostics = [diagnostic(item) for item in audit.diagnostics]
                availability["scope"] = audit.scope
                availability["deferredRenders"] = [
                    {"renderId": item.render_id, **location(item), "blockedBy": diagnostic(item.blocked_by)}
                    for item in audit.deferred_renders
                ]
                error = None
            except SdkError as exc:
                error = asdict(exc.diagnostic)
        elif audio_take_groups:
            stage, diagnostics = "audio-take-groups", []
            try:
                validator = validate_candidate_audio_take_groups if candidate else validate_ostfp_audio_take_groups
                audit = validator(source, _LIMITS)
                availability.update(scope=audit.scope, productionPresent=audit.production_present)
                for item in audit.diagnostics:
                    row = {"code": item.code, "documentPath": item.document_path, "pointer": item.pointer,
                           "subjectId": item.subject_id}
                    crop = item.crop_check
                    if crop is not None:
                        frame_range = crop.ideal_frame_range
                        row["cropCheck"] = {
                            "groupId": crop.group_id, "compId": crop.comp_id, "outputRegionId": crop.output_region_id,
                            "candidateRegionId": crop.candidate_region_id, "status": crop.status,
                            "gainStatus": crop.gain_status, "fadeStatus": crop.fade_status,
                            "idealFrameRange": (dict(zip(("start", "end"), (asdict(frame) for frame in frame_range)))
                                                if frame_range is not None else None),
                        }
                    diagnostics.append(row)
                error = None
            except SdkError as exc:
                error = asdict(exc.diagnostic)
        elif prepared_session:
            stage, diagnostics = "prepared-session-route", []
            try:
                inspector = inspect_native_ostfp_candidate if candidate else inspect_ostfp
                availability["preparedSessionRoute"] = inspector(source, _LIMITS).inspect_prepared_session_route()
                error = None
            except SdkError as exc:
                error = asdict(exc.diagnostic)
        elif plan_id is not None:
            stage, diagnostics = "performance-plan", []
            try:
                if auto_core:
                    route = inspect_score_performance_plan_route(source, _LIMITS.max_archive_bytes, plan_id)
                else:
                    inspector = inspect_edition_ostfp if candidate else inspect_ostfp
                    route = inspector(source, _LIMITS).inspect_performance_plan_route(plan_id)
                availability["performancePlan"] = route
                error = None
            except SdkError as exc:
                error = asdict(exc.diagnostic)
        elif candidate or candidate_core:
            stage, diagnostics = ("candidate-core" if candidate_core else "candidate-package"), []
            try:
                if candidate_core:
                    take_groups = validate_candidate_core_take_groups(source, _LIMITS.max_archive_bytes, 100000)
                    score = take_groups.core
                    member_path = None
                    availability["candidateCore"] = {"version": score.version, **score.original.identify().as_dict()}
                else:
                    project = inspect_edition_ostfp(source, _LIMITS)
                    take_groups = _inspect_core_take_groups(project.score, 100000)
                    member_path = project.score_path
                    availability["candidatePackage"] = {
                        "packageVersion": "2.0.0", "archive": project.original.identify().as_dict(),
                        "score": {"path": project.score_path, "version": project.score.version,
                                  **project.score.original.identify().as_dict()},
                    }
                    if candidate_inventory:
                        availability["inventory"] = inspect_ostfp_host_inventory(project)
                diagnostics = [{"memberPath": member_path, "pointer": item.pointer, "keyword": item.code}
                               for item in take_groups.diagnostics]
                if not candidate_core:
                    manifest = parse_json(project.read_member("manifest.json").copy_bytes())
                    for doc in manifest["documents"]:
                        if doc["role"] == "generation" and doc["family"] == "OSTF-Generative-Music":
                            context = inspect_edition_generation_context(project, _LIMITS)
                            diagnostics.extend({"memberPath": doc["path"], "pointer": row.pointer, "keyword": row.code}
                                               for row in context.diagnostics)
                        if doc["role"] == "reproducibility" and doc["family"] == "OSTF-Reproducibility":
                            graph = validate_reproducibility_graph(project.read_member(doc["path"]).copy_bytes(), _LIMITS.max_expanded_bytes, 32)
                            diagnostics.extend({"memberPath": doc["path"], "pointer": row["pointer"], "keyword": row["code"]}
                                               for row in graph["findings"])
                            if graph["truncated"]:
                                diagnostics.append({"memberPath": doc["path"], "pointer": "", "keyword": "SDK.RESOURCE_LIMIT"})
                error = None
            except SdkError as exc:
                error = asdict(exc.diagnostic)
        elif core:
            stage, diagnostics, error = _validate_core(source)
        else:
            report = validate_ostfp(source, _LIMITS)
            stage = report.stage
            diagnostics = [{"memberPath": item.member_path, "pointer": item.pointer, "keyword": item.keyword}
                           for item in report.diagnostics]
            error = asdict(report.error) if report.error is not None else None
            if report.unbound_evidence:
                availability["evidenceAvailability"] = {
                    "unbound": [{"documentPath": row.document_path, "resourceKind": row.resource_kind,
                                 "resourceId": row.resource_id} for row in report.unbound_evidence],
                    "truncated": report.unbound_evidence_truncated,
                }
        print(json.dumps({"reportVersion": 1, "stage": stage, "diagnostics": diagnostics, "error": error, **availability}))
        return 1 if error or diagnostics else 0
    print(json.dumps({"reportVersion": 1, "stage": "input", "diagnostics": [], "error": error}))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
