"""Stage a MusicXML tempo edit in a bounded OSTFP 2.0 project."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

from ostf_sdk import OstfpLimits, SdkError
from ostf_sdk._musicxml_package import LIMITS, inspect_package_scope, open_tempo_project, rebuild_tempo_package

from plan_initial_tempo import plan_initial_tempo
from read_initial_tempo import MAX_BYTES, TempoError
from stage_initial_tempo import stage_initial_tempo


def preview_ostfp_initial_tempo(xml, package, *, measure_id=None, mark_id=None, limits=LIMITS):
    project = open_tempo_project(package, limits)
    score = project.score.original.copy_bytes()
    preview = plan_initial_tempo(xml, score, measure_id=measure_id, mark_id=mark_id)
    changed = []
    if any(preview[part]["action"] == "insert" for part in ("playback", "notation")):
        documents, _ = inspect_package_scope(project, score)
        changed = ["manifest.json", project.score_path, *(item["path"] for item in documents)]
    return {**preview, "packageSha256": project.original.identify().sha256, "changedMembers": changed}


def stage_ostfp_initial_tempo(
    xml: bytes, package: bytes, *, expected_package_sha256: str, expected_source_sha256: str,
    expected_base_sha256: str, measure_id: str | None = None, mark_id: str | None = None, limits: OstfpLimits = LIMITS,
) -> bytes:
    """Return a new standalone archive candidate, or the original bytes for a no-op."""
    if len(package) > limits.max_archive_bytes:
        raise TempoError("input-limit", "The OSTFP input exceeds the archive size limit.")
    package = bytes(package)
    if sha256(package).hexdigest() != expected_package_sha256:
        raise TempoError("package-changed", "The OSTFP bytes changed after the package was selected.")
    project = open_tempo_project(package, limits)
    score_bytes = project.score.original.copy_bytes()
    revised = stage_initial_tempo(
        xml, score_bytes, expected_source_sha256=expected_source_sha256, expected_base_sha256=expected_base_sha256,
        measure_id=measure_id, mark_id=mark_id,
    )
    if revised == score_bytes:
        return package

    inspect_package_scope(project, score_bytes)
    return rebuild_tempo_package(project, revised, limits)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("musicxml", type=Path)
    parser.add_argument("package", type=Path)
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--package-sha256")
    parser.add_argument("--source-sha256")
    parser.add_argument("--base-sha256", help="SHA-256 of the embedded Core bytes")
    parser.add_argument("--measure-id")
    parser.add_argument("--mark-id")
    args = parser.parse_args()
    if not args.preview and not all((args.package_sha256, args.source_sha256, args.base_sha256)):
        parser.error("Staging requires the package, source and embedded Core SHA-256 values from --preview.")
    try:
        with args.musicxml.open("rb") as source, args.package.open("rb") as package:
            xml = source.read(MAX_BYTES + 1)
            raw = package.read(LIMITS.max_archive_bytes + 1)
            if args.preview:
                preview = preview_ostfp_initial_tempo(xml, raw, measure_id=args.measure_id, mark_id=args.mark_id)
                print(json.dumps(preview, ensure_ascii=True, indent=2))
                return
            candidate = stage_ostfp_initial_tempo(
                xml, raw,
                expected_package_sha256=args.package_sha256, expected_source_sha256=args.source_sha256,
                expected_base_sha256=args.base_sha256, measure_id=args.measure_id, mark_id=args.mark_id,
            )
    except (OSError, SdkError, TempoError) as error:
        parser.exit(2, json.dumps({"code": getattr(error, "code", "input-read"), "message": str(error)}) + "\n")
    sys.stdout.buffer.write(candidate)


if __name__ == "__main__":
    main()
