"""Bounded validation of OSTFP packages with a 6.0 Core score."""

from dataclasses import dataclass
import re
from typing import Callable, Mapping

from . import ByteSequence, Diagnostic, SdkError
from ._core import CoreInspection
from ._generation_exchange import inspect_edition_generation_context
from ._implementation_profile import validate_reproducibility_graph
from ._json import parse_json
from ._package import (
    OstfpCoreResourceStructureDiagnostic, OstfpInspection, _CompanionProfileError, _ExternalAssetError,
    _ManifestBindingError, _MemberDeclarationError, _MemberIdentityError, _inspect_edition_ostfp_for_validation,
)
from ._ostfp_host_inventory import inspect_ostfp_host_inventory
from ._validation import _inspect_core_take_groups
from ._zip import OstfpLimits


@dataclass(frozen=True, slots=True)
class EditionOstfpValidationReport:
    """Result and available locations from the bounded 6.0 package checks."""

    project: OstfpInspection | None
    diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]
    error: Diagnostic | None = None
    error_member_path: str | None = None
    error_pointer: str | None = None
    error_target_id: str | None = None


def validate_edition_ostfp(
    source: bytes | bytearray, limits: OstfpLimits, *,
    external_assets: Mapping[str, bytes | bytearray] | None = None,
) -> EditionOstfpValidationReport:
    """Check bound members, Take Groups, Generation Context and the Reproducibility graph."""
    report, _ = _validate_edition_ostfp(source, limits, external_assets)
    return report


def _validate_edition_ostfp(
    source: bytes | bytearray | ByteSequence, limits: OstfpLimits,
    external_assets: Mapping[str, bytes | bytearray] | None,
    *, external_findings: list[_ExternalAssetError] | None = None,
    report_versions: Callable[[str, str], None] | None = None,
    report_score: Callable[[str, CoreInspection, str], None] | None = None,
) -> tuple[EditionOstfpValidationReport, str | None]:
    project = None
    member_path = None
    diagnostics = []

    def report_graph(path: str, data: ByteSequence) -> None:
        graph = validate_reproducibility_graph(data.copy_bytes(), limits.max_expanded_bytes, 32)
        diagnostics.extend(OstfpCoreResourceStructureDiagnostic(item["pointer"], item["code"], path)
                           for item in graph["findings"])
        if graph["truncated"]:
            diagnostics.append(OstfpCoreResourceStructureDiagnostic("", "SDK.RESOURCE_LIMIT", path))

    def report_member(path: str | None, reproducibility: ByteSequence | None) -> None:
        nonlocal member_path
        member_path = path
        if path is not None and reproducibility is not None:
            try:
                report_graph(path, reproducibility)
            except SdkError:
                # Keep the package reader's original rejection if the graph cannot be inspected.
                pass

    try:
        original = source if isinstance(source, ByteSequence) else ByteSequence.capture(source, limits.max_archive_bytes)
        project = _inspect_edition_ostfp_for_validation(original, limits, report_member, external_assets,
                                                       external_findings=external_findings, report_versions=report_versions,
                                                       report_score=report_score)
        member_path = project.score_path
        diagnostics.extend(OstfpCoreResourceStructureDiagnostic(item.pointer, item.code, member_path)
                           for item in _inspect_core_take_groups(project.score, 100000).diagnostics)
        member_path = "manifest.json"
        manifest = parse_json(project.read_member(member_path).copy_bytes())
        for doc in manifest["documents"]:
            member_path = doc["path"]
            if doc["role"] == "generation" and doc["family"] == "OSTF-Generative-Music":
                context = inspect_edition_generation_context(project, limits)
                diagnostics.extend(OstfpCoreResourceStructureDiagnostic(item.pointer, item.code, member_path)
                                   for item in context.diagnostics)
            if doc["role"] == "reproducibility" and doc["family"] == "OSTF-Reproducibility":
                report_graph(member_path, project.read_member(member_path))
    except SdkError as error:
        # Preflight may continue through the asset declarations, retaining the reader's first refusal.
        if external_findings:
            error = external_findings[0]
        target_id = None
        manifest_pointer = None
        if isinstance(error, _ExternalAssetError):
            member_path, target_id = "manifest.json", error.asset_id
        elif isinstance(error, _CompanionProfileError):
            member_path, target_id = error.member_path, error.document_id
        elif isinstance(error, _ManifestBindingError):
            member_path, target_id = "manifest.json", error.resource_id
        elif isinstance(error, _MemberDeclarationError):
            member_path, target_id = "manifest.json", error.target_id
        elif isinstance(error, _MemberIdentityError):
            target_id, manifest_pointer = error.target_id, error.manifest_pointer
        report = EditionOstfpValidationReport(
            project, tuple(diagnostics), error.diagnostic, member_path, error.pointer, target_id,
        )
        return report, manifest_pointer
    return EditionOstfpValidationReport(project, tuple(diagnostics)), None


def preflight_edition_ostfp(
    source: bytes | bytearray, limits: OstfpLimits, *,
    external_assets: Mapping[str, bytes | bytearray] | None = None,
    include_score_overview: bool = False,
    expected_archive_sha256: str | None = None,
) -> dict[str, object]:
    """Assess opening and exact retention, optionally checking a reviewed archive pin first."""
    if expected_archive_sha256 is not None and (
        not isinstance(expected_archive_sha256, str) or re.fullmatch(r"[0-9a-f]{64}", expected_archive_sha256) is None
    ):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a lowercase SHA-256 archive pin.",
                       pointer="/expectedArchiveSha256")
    findings = []
    versions = None
    declared_versions = None
    score_overview = None

    def report_score(path: str, score: CoreInspection, sha256: str) -> None:
        nonlocal score_overview
        score_overview = {
            "memberPath": path, "version": score.version, "title": score.title, "ppq": score.ppq,
            "identity": {"byteLength": score.original.byte_length, "sha256": sha256},
        }

    def report_versions(package: str, score: str) -> None:
        nonlocal declared_versions
        declared_versions = {"package": package, "score": score}

    alternatives = []
    verified_external_assets = []
    snapshot = None
    report = None
    try:
        snapshot = ByteSequence.capture(source, limits.max_archive_bytes)
    except SdkError as error:
        findings.append({"code": error.diagnostic.code, "cause": error.diagnostic.message})
    reviewed_identity = snapshot.identify() if snapshot is not None and expected_archive_sha256 is not None else None
    stale_archive = reviewed_identity is not None and reviewed_identity.sha256 != expected_archive_sha256
    if stale_archive:
        findings.append({"code": "SDK.STALE_ARTIFACT", "targetId": "archive", "pointer": "/originalIdentity/sha256",
                         "cause": "The archive changed since the previous assessment."})
    elif snapshot is not None:
        external_findings: list[_ExternalAssetError] = []
        report, manifest_pointer = _validate_edition_ostfp(snapshot, limits, external_assets,
                                                 external_findings=external_findings, report_versions=report_versions,
                                                 report_score=report_score if include_score_overview else None)
        if report.error is not None:
            finding = {"code": report.error.code, "cause": report.error.message}
            if report.error_member_path is not None:
                finding["memberPath"] = report.error_member_path
            if report.error_pointer is not None:
                finding["pointer"] = report.error_pointer
            if report.error_target_id is not None:
                finding["targetId"] = report.error_target_id
            if manifest_pointer is not None:
                finding["manifestPointer"] = manifest_pointer
            findings.append(finding)
        findings.extend({"code": error.diagnostic.code, "cause": error.diagnostic.message,
                         "memberPath": "manifest.json", "pointer": error.pointer, "targetId": error.asset_id}
                        for error in external_findings[1:])
        findings.extend({"code": item.keyword, "cause": "The bounded edition validator reported a finding.",
                         "memberPath": item.member_path, "pointer": item.pointer} for item in report.diagnostics)

    readable = report is not None and report.error is None and report.project is not None
    required_opaque_paths = set()
    if readable:
        project = report.project
        inventory = inspect_ostfp_host_inventory(project)
        versions = {
            "package": inventory["packageVersion"],
            "score": inventory["score"]["version"],
            "documents": [{key: row[key] for key in ("path", "family", "version")}
                          for row in inventory["documents"]],
        }
        unresolved_assets = set(project.unresolved_external_asset_ids)
        for index, descriptor in enumerate(inventory["externalAssets"]):
            asset_id = descriptor["id"]
            pointer = f"/externalAssets/{index}"
            if asset_id in unresolved_assets:
                findings.append({"code": "unresolved-external-asset", "cause": "The external asset was not supplied.",
                                 "targetId": asset_id, "memberPath": "manifest.json", "pointer": pointer})
            else:
                verified_external_assets.append({
                    "id": asset_id, "pointer": pointer,
                    "identity": project.resolve_external_asset(asset_id).identify().as_dict(),
                })
        required_opaque_paths = set(project.required_opaque_document_paths)
        findings.extend({"code": "opaque-required-document", "cause": "A required companion has no semantic reader.",
                         "memberPath": descriptor["path"], "manifestPointer": f"/documents/{index}/required",
                         "targetId": descriptor["id"]}
                        for index, descriptor in enumerate(inventory["documents"])
                        if descriptor["path"] in required_opaque_paths)
        findings.extend({"code": "unbound-resource", "cause": "The document resource has no local package binding.",
                         "memberPath": row.document_path, "targetId": row.resource_id}
                        for row in project.unbound_resources)
        if project.stored_renderers is not None:
            alternatives = [
                {"id": row.id, "deviceId": row.device_id, "graphId": row.graph_id, "assetId": row.asset_id,
                 "assetStatus": row.asset_status, "savedRegionIds": list(row.saved_region_ids),
                 "relationship": row.relationship, "issues": list(row.issues)}
                for row in project.stored_renderers.alternatives
            ]

    def operation(status, reason):
        return {"status": status, "reason": reason}

    blocked_reason = "archive-review-required" if stale_archive else "edition-unreadable"

    def later(reason):
        if not readable:
            return operation("blocked", blocked_reason)
        return operation("requires-check", "required-companion-semantics-required" if required_opaque_paths else reason)

    preview = later("retained-audio-subjects-and-decoder-required")
    if readable and not any(row["assetStatus"] == "bound" and row["savedRegionIds"] and not row["issues"]
                            for row in alternatives):
        preview = operation("blocked", "no-bound-retained-audio-candidate")
    return {
        "version": 1,
        "originalIdentity": (reviewed_identity or snapshot.identify()).as_dict() if snapshot is not None else None,
        "declaredVersions": declared_versions,
        "documentVersions": versions,
        **({"scoreOverview": score_overview} if include_score_overview else {}),
        "operations": {
            "read": operation("ready", "bounded-edition-read") if readable else operation("blocked", blocked_reason),
            **({"readScore": operation("ready", "bounded-score-overview") if score_overview is not None
                else operation("blocked", blocked_reason)} if include_score_overview else {}),
            "preserve": operation("ready", "exact-original-bytes") if snapshot is not None
            else operation("blocked", "input-not-captured"),
            "edit": later("edit-scope-and-dependencies-required"),
            "preview": preview,
            "offlineRender": later("render-invocation-and-resources-required"),
            "realTime": later("runtime-abi-and-host-evidence-required"),
        },
        "retainedAudioCandidates": alternatives,
        **({"verifiedExternalAssets": verified_external_assets} if verified_external_assets else {}),
        "findings": findings,
    }
