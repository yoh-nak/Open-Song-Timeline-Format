"""Extract retained originals without overwriting existing files."""

import json
from dataclasses import asdict
import os
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

from . import (BaselinePreparedSessionProjection, ByteSequence, replace_candidate_core_title, set_candidate_core_subtitle, MAX_SAFE_INTEGER, SdkError, extract_ostfp_interchange_original, extract_ostfp_migration_review_companions, inspect_ostfp_migration_source,
               migrate_draft_core_to_candidate, migrate_draft_ostfp_to_candidate, migrate_ostfp_to_native_draft, plan_native_ostfp_migration,
               project_candidate_core_to_baseline, project_candidate_ostfp_to_baseline,
               append_candidate_history_snapshot, append_candidate_history_snapshot_and_reissue_evidence, restore_candidate_history_snapshot, restore_candidate_migration_source, restore_draft_history_snapshot, restore_draft_migration_source,
               validate_draft_audio_render_migrations, DraftAudioRenderProvenanceLimits,
               inspect_draft_audio_render_provenance, inspect_native_ostfp_candidate, inspect_native_ostfp_draft, replace_candidate_score_title, replace_candidate_package_title_and_reissue_evidence, set_candidate_score_subtitle,
               validate_baseline_audio_render_projections, verify_candidate_audio_render_migration)
from . import _dawproject, _vocal_exchange
from ._note_exchange import LIMIT as NOTE_EXCHANGE_LIMIT
from ._musicxml_checked import checked_export
from ._score_pdf import export_pdf
from ._musicxml_container import import_score, export_mxl
from ._cli_input import _LIMITS, _read_bounded
from ._lite import LiteCollapseError, LiteConversionLocations, convert_ostfp_to_lite
from ._json import parse_json


_USAGE = ("Usage: ostf-convert extract-original FILE.ostfp SOURCE_ID OUTPUT\n"
          "       ostf-convert import-dawproject|export-dawproject FILE --preview\n"
          "       ostf-convert import-dawproject|export-dawproject FILE OUTPUT --approve TOKEN\n"
          "       ostf-convert convert-vocal FILE TARGET --preview|--approve TOKEN\n"
          "       ostf-convert import-musicxml FILE.musicxml|FILE.mxl OUTPUT.ostf\n"
          "       ostf-convert export-mxl FILE.ostf OUTPUT.mxl\n"
          "       ostf-convert export-pdf FILE.ostf OUTPUT.pdf\n"
          "       ostf-convert export-musicxml FILE.ostf OUTPUT.musicxml\n"
          "       ostf-convert collapse-package-lite FILE.ostfp OUTPUT.ostfl [--wrapper-project-id ID]\n"
          "       ostf-convert extract-migration-review FILE.ostfp MEMBER_PATH OUTPUT\n"
          "       ostf-convert restore-source DRAFT.ostfp OUTPUT\n"
          "       ostf-convert restore-candidate-source CANDIDATE.ostfp OUTPUT\n"
          "       ostf-convert restore-snapshot DRAFT.ostfp HISTORY_ID OUTPUT\n"
          "       ostf-convert append-candidate-snapshot CANDIDATE.ostfp HISTORY_ID MEMBER_PATH OUTPUT\n"
          "       ostf-convert append-candidate-snapshot-with-evidence CANDIDATE.ostfp HISTORY_ID MEMBER_PATH GENERATION_ID_OR_DASH REPRODUCIBILITY_ID_OR_DASH OUTPUT\n"
          "       ostf-convert restore-candidate-snapshot CANDIDATE.ostfp HISTORY_ID OUTPUT\n"
          "       ostf-convert plan-migration FILE.ostfp [--archive-reproducibility PATH] [--archive-generation PATH] [--archive-optional-supplement PATH] [--reissue-audio-renders]\n"
          "       ostf-convert migrate-draft FILE.ostfp OUTPUT [--archive-reproducibility PATH] [--archive-generation PATH] [--archive-optional-supplement PATH] [--reissue-audio-renders]\n"
          "       ostf-convert migrate-candidate DRAFT.ostfp OUTPUT [--reissue-audio-renders]\n"
          "       ostf-convert migrate-candidate-core DRAFT.ostf OUTPUT\n"
          "       ostf-convert project-candidate-core CANDIDATE.ostf OUTPUT\n"
          "       ostf-convert project-candidate CANDIDATE.ostfp OUTPUT [--max-archived-evidence-bytes N] [--prepared-session FILE.json]\n"
          "       ostf-convert extract-candidate-evidence CANDIDATE.ostfp MEMBER_PATH OUTPUT\n"
          "       ostf-convert set-candidate-core-title CANDIDATE.ostf TITLE OUTPUT\n"
          "       ostf-convert set-candidate-core-subtitle CANDIDATE.ostf SUBTITLE OUTPUT\n"
          "       ostf-convert remove-candidate-core-subtitle CANDIDATE.ostf OUTPUT\n"
          "       ostf-convert reissue-candidate-package-title CANDIDATE.ostfp TITLE GENERATION_ID_OR_DASH REPRODUCIBILITY_ID_OR_DASH OUTPUT\n"
          "       ostf-convert set-candidate-score-title CANDIDATE.ostfp TITLE OUTPUT\n"
          "       ostf-convert set-candidate-score-subtitle CANDIDATE.ostfp SUBTITLE OUTPUT\n"
          "       ostf-convert remove-candidate-score-subtitle CANDIDATE.ostfp OUTPUT\n"
          "       ostf-convert verify-render-migrations DRAFT.ostfp\n"
          "       ostf-convert verify-candidate-render CANDIDATE.ostfp HISTORY_ID\n"
          "       ostf-convert verify-candidate-render-projection BASELINE.ostfp CANDIDATE.ostfp [--max-archived-evidence-bytes N] [--prepared-session FILE.json]\n"
          "       ostf-convert trace-render DRAFT.ostfp RENDER_ID [--max-hops N]")


def _migration_report(operation: str, data: bytearray, options: dict, output: str | None) -> tuple[dict, int]:
    plan = plan_native_ostfp_migration(inspect_ostfp_migration_source(data, _LIMITS), **options)
    blockers = [{key: value for key, value in (("code", item.code), ("path", item.path),
                                               ("id", item.id), ("pointer", item.pointer),
                                               ("diagnostic", asdict(item.diagnostic) if item.diagnostic else None)) if value is not None}
                for item in plan.blockers]
    report = {"reportVersion": 1, "operation": operation, "eligible": plan.eligible, "blockers": blockers,
              "sourceIdentity": plan.history_identity.as_dict(), "targetPackageVersion": plan.target_package_version,
              "targetScoreVersion": plan.target_score_version, "archiveReproducibilityPath": plan.archive_reproducibility_path,
              "archiveGenerationPath": plan.archive_generation_path, "reissueAudioRenders": plan.reissue_audio_renders}
    if plan.archive_optional_supplement_path is not None:
        report["archiveOptionalSupplementPath"] = plan.archive_optional_supplement_path
    if not plan.eligible or output is None:
        return report, 0 if plan.eligible else 1
    result = migrate_ostfp_to_native_draft(data, _LIMITS, **options)
    _write_new(Path(output), result.output.copy_bytes())
    report["identity"] = result.output_identity.as_dict()
    return report, 0


def _read_migration_options(args: list[str]) -> dict | None:
    options = {}
    path_options = {"--archive-reproducibility": "archive_reproducibility_path", "--archive-generation": "archive_generation_path",
                    "--archive-optional-supplement": "archive_optional_supplement_path"}
    remaining = iter(args)
    for flag in remaining:
        if flag == "--reissue-audio-renders" and "reissue_audio_renders" not in options:
            options["reissue_audio_renders"] = True
        elif flag in path_options and path_options[flag] not in options:
            path = next(remaining, "")
            if not path or path.startswith("--"):
                return None
            options[path_options[flag]] = path
        else:
            return None
    return options


def _render_identity(item) -> dict:
    return {"renderId": item.render_id, "originalRenderId": item.original_render_id,
            "sourceHistoryId": item.source_history_id, "productionPath": item.production_path,
            "historyIdentity": item.history_identity.as_dict(), "outputIdentity": item.output_identity.as_dict()}


def _trace_render(data: bytearray, render_id: str, max_hops: int) -> tuple[dict, int]:
    draft = inspect_native_ostfp_draft(data, _LIMITS)
    bounds = DraftAudioRenderProvenanceLimits(_LIMITS, max_hops, 64 * 1024 * 1024, 256 * 1024 * 1024)
    result = inspect_draft_audio_render_provenance(draft, render_id, bounds)
    issue = result.diagnostic
    diagnostic = None if issue is None else {"code": issue.code, "message": issue.message, "documentPath": issue.document_path,
                                              "pointer": issue.pointer, "hopIndex": issue.hop_index, "renderId": issue.render_id}
    return {"reportVersion": 1, "operation": "trace-render", "status": result.status, "renderId": result.render_id,
            "hops": [{"kind": hop.kind, **_render_identity(hop)} for hop in result.hops],
            "historyArchiveBytes": result.history_archive_bytes, "historyExpandedBytes": result.history_expanded_bytes,
            "diagnostic": diagnostic}, 0 if result.status == "baseline" else 1


def _verify_render_migrations(data: bytearray) -> tuple[dict, int]:
    try:
        audit = validate_draft_audio_render_migrations(data, _LIMITS, _LIMITS)
    except SdkError as error:
        verified = []
        diagnostics = [{"code": error.diagnostic.code, "message": error.diagnostic.message,
                        "documentPath": None, "pointer": None}]
    else:
        verified = [_render_identity(item) for item in audit.verified]
        diagnostics = [{"code": item.code, "message": item.message, "documentPath": item.document_path, "pointer": item.pointer}
                       for item in audit.diagnostics]
    status = "invalid" if diagnostics else "verified" if verified else "absent"
    return {"reportVersion": 1, "operation": "verify-render-migrations", "status": status,
            "verified": verified, "diagnostics": diagnostics}, 0 if status == "verified" else 1


def _write_new(destination: Path, payload: bytes) -> None:
    with TemporaryDirectory(prefix=".ostf-output-", dir=destination.parent) as staging:
        temporary = Path(staging) / "artifact"
        with temporary.open("xb") as stream:
            stream.write(payload)
        if os.name == "nt":
            # Windows rename rejects an existing destination, including on exFAT.
            os.rename(temporary, destination)
        else:
            os.link(temporary, destination)


def _read_projection_options(args: list[str]) -> dict | None:
    if len(args) % 2:
        return None
    options = {}
    for flag, value in zip(args[::2], args[1::2]):
        if flag == "--max-archived-evidence-bytes" and "max_archived_evidence_bytes" not in options and re.fullmatch(r"[0-9]+", value):
            digits = value.lstrip("0") or "0"
            if len(digits) > 16 or int(digits) > MAX_SAFE_INTEGER:
                return None
            options["max_archived_evidence_bytes"] = int(digits)
        elif flag == "--prepared-session" and "session_file" not in options and value and not value.startswith("--"):
            options["session_file"] = value
        else:
            return None
    return options


def _resolve_projection_options(parsed: dict) -> dict:
    projection_options = dict(parsed)
    session_file = projection_options.pop("session_file", None)
    if session_file:
        value = parse_json(_read_bounded(Path(session_file)))
        if (not isinstance(value, dict) or set(value) != {"participants", "maxDocumentBytes"}
                or not isinstance(value["participants"], list) or type(value["maxDocumentBytes"]) not in (int, float)
                or not 1 <= value["maxDocumentBytes"] <= MAX_SAFE_INTEGER
                or value["maxDocumentBytes"] % 1 != 0):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected participants and a positive maxDocumentBytes in the prepared session options.")
        projection_options["prepared_session"] = BaselinePreparedSessionProjection(
            participants=tuple(value["participants"]), max_document_bytes=int(value["maxDocumentBytes"]))
    return projection_options


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) == 1 and args[0] in ("-h", "--help"):
        print(_USAGE)
        return 0
    restore = len(args) == 3 and args[0] == "restore-source"
    operation = args[0] if args else None
    collapse_package = operation == "collapse-package-lite" and (
        len(args) == 3 or (len(args) == 5 and args[3] == "--wrapper-project-id" and bool(args[4])))
    extract_review = operation == "extract-migration-review" and len(args) == 4
    restore_candidate = operation == "restore-candidate-source" and len(args) == 3
    restore_snapshot = {
        "restore-snapshot": restore_draft_history_snapshot,
        "restore-candidate-snapshot": restore_candidate_history_snapshot,
    }.get(operation) if len(args) == 4 else None
    verify_renders = operation == "verify-render-migrations" and len(args) == 2
    verify_candidate = operation == "verify-candidate-render" and len(args) == 3 and bool(args[2])
    remove_core_subtitle = operation == "remove-candidate-core-subtitle" and len(args) == 3
    edit_candidate_core = remove_core_subtitle or (
        operation in ("set-candidate-core-title", "set-candidate-core-subtitle") and len(args) == 4
    )
    set_subtitle = operation == "set-candidate-score-subtitle" and len(args) == 4
    remove_subtitle = operation == "remove-candidate-score-subtitle" and len(args) == 3
    append_snapshot = operation == "append-candidate-snapshot" and len(args) == 5
    reissue_snapshot = operation == "append-candidate-snapshot-with-evidence" and len(args) == 7
    reissue_title = operation == "reissue-candidate-package-title" and len(args) == 6
    edit_candidate = (operation == "set-candidate-score-title" and len(args) == 4) or set_subtitle or remove_subtitle
    candidate_core = operation in ("migrate-candidate-core", "project-candidate-core") and len(args) == 3
    projection_options = _read_projection_options(args[3:]) if operation == "project-candidate" and len(args) >= 3 else None
    project_candidate = projection_options is not None
    replay_options = (_read_projection_options(args[3:])
                      if operation == "verify-candidate-render-projection" and len(args) >= 3 else None)
    extract_candidate_evidence = operation == "extract-candidate-evidence" and len(args) == 4
    hop_count = None
    if operation == "trace-render" and len(args) in (3, 5) and args[2]:
        if len(args) == 3:
            hop_count = 16
        elif args[3] == "--max-hops" and re.fullmatch(r"[0-9]+", args[4]):
            digits = args[4].lstrip("0") or "0"
            if len(digits) <= 16 and int(digits) <= 9007199254740991:
                hop_count = int(digits)
    plan_only = operation == "plan-migration"
    migrate = operation == "migrate-draft"
    candidate = operation == "migrate-candidate" and (len(args) == 3 or args[3:] == ["--reissue-audio-renders"])
    required = 2 if plan_only else 3
    options = _read_migration_options(args[required:]) if (plan_only or migrate) and len(args) >= required else None
    migration_command = options is not None
    score_converters = {"import-musicxml": import_score, "export-mxl": export_mxl, "export-musicxml": checked_export,
                        "export-pdf": export_pdf}
    score_file = operation in score_converters and len(args) == 3
    daw_preview = len(args) == 3 and args[2] == "--preview"
    daw_file = operation in ("import-dawproject", "export-dawproject") and (
        daw_preview or (len(args) == 5 and args[3] == "--approve"))
    vocal_preview = len(args) == 4 and args[3] == "--preview"
    vocal_file = operation == "convert-vocal" and (
        vocal_preview or (len(args) == 5 and args[3] == "--approve"))
    if (not vocal_file and not daw_file and not score_file and not collapse_package and not extract_review and not restore and not restore_candidate and not restore_snapshot and not verify_renders and not verify_candidate
            and hop_count is None and not migration_command and not candidate and not append_snapshot and not reissue_snapshot and not reissue_title and not edit_candidate and not edit_candidate_core and not candidate_core
            and not project_candidate and replay_options is None and not extract_candidate_evidence
            and (len(args) != 4 or args[0] != "extract-original")):
        print(_USAGE, file=sys.stderr)
        return 2
    operation, source = args[:2]
    try:
        if daw_file or vocal_file:
            data = bytes(_read_bounded(Path(source), NOTE_EXCHANGE_LIMIT))
            if vocal_file:
                payload, report = _vocal_exchange.prepare(
                    data, Path(source).suffix.lower(), Path(args[2]).suffix.lower())
            else:
                payload, report = _dawproject.prepare(operation, data)
            preview = vocal_preview or daw_preview
            if not preview:
                if args[4] != report["approval"]:
                    raise SdkError("SDK.INVALID_ARGUMENT", "Preview changed. Review the current conversion first.")
                _write_new(Path(args[2]), payload)
            print(json.dumps(dict(report, written=not preview)))
            return 0
        if score_file:
            payload, report = score_converters[operation](_read_bounded(Path(source), 1024 * 1024))
            _write_new(Path(args[2]), payload)
            print(json.dumps(report))
            return 0
        data = _read_bounded(Path(source))
        if collapse_package:
            output = Path(args[2])
            locations = LiteConversionLocations(Path(source).absolute().as_uri(), output.absolute().as_uri())
            result = convert_ostfp_to_lite(data, _LIMITS, args[4] if len(args) == 5 else None,
                                           _LIMITS.max_expanded_bytes, 250_000, locations=locations)
            _write_new(output, result.output.copy_bytes())
            print(json.dumps(result.report))
            return 0
        if hop_count is not None:
            report, status = _trace_render(data, args[2], hop_count)
            print(json.dumps(report))
            return status
        if verify_renders:
            report, status = _verify_render_migrations(data)
            print(json.dumps(report))
            return status
        if replay_options is not None:
            candidate_bytes = _read_bounded(Path(args[2]))
            audit = validate_baseline_audio_render_projections(data, _LIMITS, candidate_bytes, _LIMITS,
                                                               candidate_source=True, **_resolve_projection_options(replay_options))
            records = [{"renderId": row.render_id, "sourceRenderId": row.source_render_id,
                        "sourceIdentity": row.draft_identity.as_dict(), "baselineIdentity": row.baseline_identity.as_dict(),
                        "productionPath": row.production_path} for row in audit.verified]
            diagnostics = [{"code": row.code, "message": row.message, "documentPath": row.document_path,
                            "pointer": row.pointer} for row in audit.diagnostics]
            status = "invalid" if diagnostics else "verified" if records else "absent"
            print(json.dumps({"reportVersion": 1, "operation": operation, "status": status,
                              "verified": records, "diagnostics": diagnostics}))
            return 0 if status == "verified" else 1
        if verify_candidate:
            report = {"reportVersion": 1, "operation": operation}
            try:
                verified = verify_candidate_audio_render_migration(data, _LIMITS, args[2], _LIMITS)
            except SdkError as exc:
                print(json.dumps({**report, "status": "invalid", "verified": None, "error": asdict(exc.diagnostic)}))
                return 1
            result = {"sourceHistoryId": verified.source_history_id, "sourceIdentity": verified.source_identity.as_dict(),
                      "outputIdentity": verified.output_identity.as_dict()}
            print(json.dumps({**report, "status": "verified", "verified": result, "error": None}))
            return 0
        if migration_command:
            report, status = _migration_report(operation, data, options, None if plan_only else args[2])
            print(json.dumps(report))
            return status
        if extract_candidate_evidence:
            project = inspect_native_ostfp_candidate(data, _LIMITS)
            path, output = args[2:]
            manifest = json.loads(project.read_member("manifest.json").copy_bytes())
            descriptor = next((row for row in manifest["documents"]
                               if row["path"] == path and row["role"] in ("generation", "reproducibility")), None)
            if descriptor is None:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", "No candidate evidence at the selected path.")
            member = project.read_member(path)
            _write_new(Path(output), member.copy_bytes())
            report = {"reportVersion": 1, "operation": operation, "path": path, "role": descriptor["role"],
                      "sourceIdentity": project.original.identify().as_dict(), "identity": member.identify().as_dict()}
        elif project_candidate:
            projection_options = _resolve_projection_options(projection_options)
            projected = project_candidate_ostfp_to_baseline(data, _LIMITS, **projection_options)
            _write_new(Path(args[2]), projected.output.copy_bytes())
            report = {"reportVersion": 1, "operation": operation, "sourceIdentity": projected.original_identity.as_dict(),
                      "identity": projected.output_identity.as_dict(), "targetPackageVersion": "1.4.0",
                      "targetScoreVersion": projected.inspection.score.version, "omittedHistoryIds": projected.omitted_history_ids}
            if "max_archived_evidence_bytes" in projection_options:
                report["archivedEvidence"] = [{"path": entry.blocker.path, "role": entry.blocker.role,
                                               "identity": entry.identity.as_dict()} for entry in projected.archived_evidence]
            if projected.prepared_session is not None:
                report["preparedSession"] = {"identity": projected.prepared_session.output_identity.as_dict(),
                                             "anchor": projected.prepared_session.anchor}
        elif candidate_core:
            convert = migrate_draft_core_to_candidate if operation == "migrate-candidate-core" else project_candidate_core_to_baseline
            migrated = convert(data, _LIMITS.max_archive_bytes)
            _write_new(Path(args[2]), migrated.output.copy_bytes())
            report = {"reportVersion": 1, "operation": operation, "sourceIdentity": migrated.original_identity.as_dict(),
                      "identity": migrated.output_identity.as_dict(), "targetScoreVersion": migrated.inspection.version}
        elif edit_candidate_core:
            source_identity = ByteSequence.capture(data, _LIMITS.max_archive_bytes).identify()
            if operation == "set-candidate-core-title":
                output = replace_candidate_core_title(data, source_identity, args[2], _LIMITS.max_archive_bytes)
            else:
                output = set_candidate_core_subtitle(data, source_identity, None if remove_core_subtitle else args[2],
                                                     _LIMITS.max_archive_bytes)
            _write_new(Path(args[-1]), output.copy_bytes())
            report = {"reportVersion": 1, "operation": operation, "sourceIdentity": source_identity.as_dict(),
                      "identity": output.identify().as_dict()}
        elif append_snapshot:
            history_id, path, output = args[2:]
            appended = append_candidate_history_snapshot(data, _LIMITS, history_id, path)
            _write_new(Path(output), appended.output.copy_bytes())
            report = {"reportVersion": 1, "operation": operation, "historyId": history_id, "path": path,
                      "sourceIdentity": appended.original.identify().as_dict(), "identity": appended.output_identity.as_dict()}
        elif reissue_title or reissue_snapshot:
            generation, reproducibility, output = args[-3:]
            ids = {role: identifier for role, identifier in
                   (("generation", generation), ("reproducibility", reproducibility)) if identifier != "-"}
            edited = (append_candidate_history_snapshot_and_reissue_evidence(
                data, _LIMITS, args[2], args[3], ids, _LIMITS.max_expanded_bytes) if reissue_snapshot else
                replace_candidate_package_title_and_reissue_evidence(data, _LIMITS, args[2], ids, _LIMITS.max_expanded_bytes))
            reissued = [{key: item[key] for key in ("role", "path", "oldId", "id", "identity")}
                        for item in edited["reissued"]]
            _write_new(Path(output), edited["output"].copy_bytes())
            report = {"reportVersion": 1, "operation": operation, "sourceIdentity": edited["original"].identify().as_dict(),
                      "identity": edited["output"].identify().as_dict(), "reissued": reissued}
            if reissue_snapshot:
                report.update(historyId=args[2], path=args[3])
        elif edit_candidate:
            edited = (set_candidate_score_subtitle(data, _LIMITS, None if remove_subtitle else args[2])
                      if set_subtitle or remove_subtitle else replace_candidate_score_title(data, _LIMITS, args[2]))
            report = {"reportVersion": 1, "operation": operation, "sourceIdentity": edited["original"].identify().as_dict(),
                      "identity": edited["output"].identify().as_dict(), "rebound": edited["rebound"]}
            _write_new(Path(args[-1]), edited["output"].copy_bytes())
        elif candidate:
            migrated = migrate_draft_ostfp_to_candidate(data, _LIMITS, reissue_audio_renders=len(args) == 4)
            _write_new(Path(args[2]), migrated.output.copy_bytes())
            report = {"reportVersion": 1, "operation": operation, "sourceIdentity": migrated.original_identity.as_dict(),
                      "identity": migrated.output_identity.as_dict(), "targetPackageVersion": "2.0.0",
                      "targetScoreVersion": migrated.inspection.score.version}
        elif extract_review:
            path, output = args[2:]
            extraction = extract_ostfp_migration_review_companions(data, _LIMITS, _LIMITS.max_expanded_bytes)
            entry = next((item for item in extraction.entries if item.blocker.path == path), None)
            if entry is None:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", "No migration review member at the selected path.")
            _write_new(Path(output), entry.bytes.copy_bytes())
            report = {"reportVersion": 1, "operation": operation, "path": path, "code": entry.blocker.code,
                      "sourceIdentity": extraction.original_identity.as_dict(), "identity": entry.identity.as_dict()}
        elif restore or restore_candidate or restore_snapshot:
            restore_source = restore_candidate_migration_source if restore_candidate else restore_draft_migration_source
            restored = (restore_snapshot(data, _LIMITS, args[2], _LIMITS) if restore_snapshot
                        else restore_source(data, _LIMITS, _LIMITS))
            _write_new(Path(args[3] if restore_snapshot else args[2]), restored.output.copy_bytes())
            report = {"reportVersion": 1, "operation": operation, "historyId": restored.history_id,
                      "identity": restored.output_identity.as_dict()}
        else:
            source_id, output = args[2:]
            result = extract_ostfp_interchange_original(data, _LIMITS, source_id)
            _write_new(Path(output), result.output.copy_bytes())
            report = {"reportVersion": 1, "operation": operation, "sourceId": source_id,
                      "resourceId": result.resource_id, "mediaType": result.media_type, "identity": result.identity.as_dict()}
    except SdkError as exc:
        if isinstance(exc, LiteCollapseError) and exc.report is not None:
            print(json.dumps(exc.report))
        else:
            print(f"{exc.diagnostic.code}: {exc.diagnostic.message}", file=sys.stderr)
    except FileExistsError:
        print("CLI.OUTPUT_EXISTS: Output already exists.", file=sys.stderr)
    except OSError:
        print("CLI.IO: Could not read input or create output.", file=sys.stderr)
    else:
        print(json.dumps(report))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
