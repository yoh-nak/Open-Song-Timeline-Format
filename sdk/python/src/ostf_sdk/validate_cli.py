"""Local OSTFP and standalone Core validation client."""

from dataclasses import asdict
import json
from pathlib import Path
import sys

from . import SdkError, validate_core_resource_structure, validate_core_song_references, validate_core_take_groups, validate_ostfp
from ._validation import validate_core_interchange, validate_core_special_track_references


from ._cli_input import _LIMITS, _read_bounded
_USAGE = "Usage: ostf-validate FILE.ostfp | ostf-validate --core FILE.ostf"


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
    core = len(args) == 2 and args[0] == "--core"
    if not core and (len(args) != 1 or args[0] == "--core"):
        print(_USAGE, file=sys.stderr)
        return 2
    try:
        source = _read_bounded(Path(args[1] if core else args[0]))
    except SdkError as exc:
        error = asdict(exc.diagnostic)
    except OSError:
        error = {"code": "CLI.IO", "message": "Could not read the input file."}
    else:
        availability = {}
        if core:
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
