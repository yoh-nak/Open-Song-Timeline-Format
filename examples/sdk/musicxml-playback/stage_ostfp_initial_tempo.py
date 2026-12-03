"""Stage a MusicXML tempo edit in a bounded OSTFP 2.0 project."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

from ostf_sdk import ByteSequence, OstfpInspection, OstfpLimits, SdkError, open_project
from ostf_sdk._package import _prepare_ostfp_score_members
from ostf_sdk._zip import _write_stored_ostfp

from plan_initial_tempo import plan_initial_tempo
from read_initial_tempo import MAX_BYTES, TempoError
from stage_initial_tempo import stage_initial_tempo


LIMITS = OstfpLimits(max_archive_bytes=16 * 1024 * 1024, max_expanded_bytes=16 * 1024 * 1024, max_members=256)
MANIFEST_FIELDS = {"packageFormat", "packageVersion", "projectId", "title", "score", "documents", "assets", "bindings"}
CORE_REVIEW_FIELDS = {"document", "extensions", "generation", "interchange", "provenance"}
ROUTING_FIELDS = {"profile", "profileVersion", "score", "channels", "notes"}
EMPTY_ROUTING_FIELDS = {"assets", "automation", "devices", "audioRegions", "audioTakeGroups", "sidechainConnections"}


def inspect_package_scope(project, score_bytes, *, native_region_review=False):
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    if manifest.keys() - MANIFEST_FIELDS:
        raise TempoError("package-review", "Manifest history, external assets or extension metadata require separate review.")
    if CORE_REVIEW_FIELDS.intersection(json.loads(score_bytes)):
        raise TempoError("score-review", "Core revision identities, provenance or extensions require separate review.")
    documents = manifest["documents"]
    paths = {"mimetype", "manifest.json", project.score_path}
    paths.update(item["path"] for item in documents)
    paths.update(item["path"] for item in manifest["assets"])
    if set(project.member_paths) != paths:
        raise TempoError("package-review", "Undeclared ZIP members require separate review.")
    if len(documents) > 1 or any(item["role"] != "productionSession" for item in documents):
        raise TempoError("companion-review", "Only one routing-only Production Session companion can be rebound.")
    production = None
    if documents:
        production = json.loads(project.read_member(documents[0]["path"]).copy_bytes())
        allowed_state = {"assets", "audioRegions"} if native_region_review else set()
        if (
            production.keys() - ROUTING_FIELDS - EMPTY_ROUTING_FIELDS
            or any(production.get(key, []) != [] for key in EMPTY_ROUTING_FIELDS - allowed_state)
            or production["score"].keys() - {"formatVersion", "sha256"}
            or any(channel["deviceIds"] or (channel["kind"] == "audioTrack" and not native_region_review)
                   for channel in production["channels"])
            or project.production_routing is None
            or project.production_routing.issues
        ):
            raise TempoError("companion-review", "Production contains audio placement, time-dependent state or other bindings.")
    return documents, production


def open_tempo_project(package, limits):
    project = open_project(package, limits)
    if not isinstance(project, OstfpInspection) or project.score.version != "6.0.0":
        raise TempoError("unsupported-package", "Use an OSTFP 2.0 project containing OSTF Core 6.0.")
    return project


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


def rebuild_tempo_package(project, revised, limits):
    """Rebind and reopen the output after the caller has checked edit scope."""
    score = ByteSequence.capture(revised, limits.max_expanded_bytes)
    manifest, score, members, _ = _prepare_ostfp_score_members(project, score, limits)
    candidate = _write_stored_ostfp(
        project.score_path, project.read_member("mimetype"), manifest, score, members, limits,
    ).copy_bytes()
    reopened = open_project(candidate, limits)
    if not isinstance(reopened, OstfpInspection) or reopened.score.original.copy_bytes() != revised:
        raise TempoError("candidate-mismatch", "The reopened OSTFP does not contain the staged score.")
    return candidate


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
