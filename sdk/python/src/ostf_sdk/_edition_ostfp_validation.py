"""Bounded validation of OSTFP packages with a 6.0 Core score."""

from dataclasses import dataclass

from . import ByteSequence, Diagnostic, SdkError
from ._generation_exchange import inspect_edition_generation_context
from ._implementation_profile import validate_reproducibility_graph
from ._json import parse_json
from ._package import OstfpCoreResourceStructureDiagnostic, OstfpInspection, _inspect_edition_ostfp_for_validation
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


def validate_edition_ostfp(source: bytes | bytearray, limits: OstfpLimits) -> EditionOstfpValidationReport:
    """Check bound members, Take Groups, Generation Context and the Reproducibility graph."""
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
        project = _inspect_edition_ostfp_for_validation(source, limits, report_member)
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
        return EditionOstfpValidationReport(project, tuple(diagnostics), error.diagnostic, member_path, error.pointer)
    return EditionOstfpValidationReport(project, tuple(diagnostics))
