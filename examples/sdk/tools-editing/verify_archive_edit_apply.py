# SPDX-License-Identifier: MIT
"""Recheck a local OSTFP preview against the host's current Apply context."""

from argparse import ArgumentParser
import json
from pathlib import Path

from check import read_artifact, read_wire, sha256
from preflight_editing_profile import ARCHIVE_EDIT_MODES, preflight_archive_edit


def _identifier(value):
    return isinstance(value, str) and bool(value.strip())


def bind_preview(preflight, native_project_id, native_revision, selected_notes):
    if not _identifier(native_project_id) or not _identifier(native_revision):
        raise ValueError("Expected a native project ID and revision from the host.")
    return {"preflight": preflight, "nativeProjectId": native_project_id, "nativeRevision": native_revision,
            "selectionSha256": sha256(selected_notes)}


def verify_apply(binding, mode, host_features, native_project_id, native_revision, notes, source, candidate, *, profile=None,
                 require_native_revision_guard=False):
    """Compare the staged identities. The host owns synchronization and mutation."""
    if not isinstance(binding, dict) or not isinstance(binding.get("preflight"), dict):
        raise ValueError("Expected a host-created archive Apply binding.")
    preflight = binding["preflight"]
    source_binding, candidate_binding = preflight.get("source"), preflight.get("candidate")
    if not isinstance(source_binding, dict) or not isinstance(candidate_binding, dict):
        raise ValueError("Expected source and candidate archive bindings.")
    instance = source_binding.get("instanceId")
    if not all(map(_identifier, (instance, binding.get("nativeProjectId"), binding.get("nativeRevision"),
                                  native_project_id, native_revision))):
        raise ValueError("Expected native project, revision and Tool instance identities.")
    requested = preflight.get("mode")
    if preflight.get("status") != "eligible" or not isinstance(requested, str) or requested not in ARCHIVE_EDIT_MODES:
        raise ValueError("Expected an eligible archive preflight.")
    for key in ("instanceId", "projectId", "memberPath", "memberSha256"):
        if not _identifier(source_binding.get(key)) or candidate_binding.get(key) != source_binding[key]:
            raise ValueError("The source and candidate must name the same Tool reference.")

    def stale(pointer, expected, current):
        return {"status": "refused", "mode": mode, "diagnostic": {
            "code": "SDK.STALE_ARTIFACT", "targetId": instance, "pointer": pointer,
            "expected": expected, "current": current,
        }}

    if mode != requested:
        return stale("/archiveEditMode", requested, mode)
    bound_guard = preflight.get("nativeRevisionGuard", False)
    if type(bound_guard) is not bool:
        raise ValueError("Expected a boolean native revision guard requirement.")
    live = preflight_archive_edit(
        mode, host_features, instance, require_native_revision_guard=bound_guard or require_native_revision_guard,
    )
    if live["status"] != "eligible":
        return {**live, "status": "refused"}
    if "profileSha256" in binding:
        profile_digest = sha256(profile) if profile is not None else None
        if profile_digest != binding["profileSha256"]:
            return stale("/implementationProfile/sha256", binding["profileSha256"], profile_digest)
    for pointer, expected, current in (
        ("/project/id", binding["nativeProjectId"], native_project_id),
        ("/project/selection", binding.get("selectionSha256"), sha256(notes)),
        ("/source/packageSha256", source_binding.get("packageSha256"), sha256(source)),
        ("/candidate/packageSha256", candidate_binding.get("packageSha256"), sha256(candidate)),
        ("/project/revision", binding["nativeRevision"], native_revision),
    ):
        if expected != current:
            return stale(pointer, expected, current)
    result = {"status": "eligible", "mode": mode, "targetId": instance, "nativeRevision": native_revision}
    if live.get("nativeRevisionGuard"):
        result["nativeRevisionGuard"] = True
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("binding", "host_config", "notes", "source", "candidate"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--mode", required=True, choices=ARCHIVE_EDIT_MODES)
    parser.add_argument("--native-project-id", required=True)
    parser.add_argument("--native-revision", required=True)
    parser.add_argument("--require-native-revision-guard", action="store_true",
                        help="Require the host's native compare-and-commit capability")
    parser.add_argument("--archive-profile", type=Path, help="Current exact profile bytes for a preview bound to an offer")
    args = parser.parse_args()
    try:
        host = read_wire(read_artifact(args.host_config))
        if not isinstance(host, dict):
            raise ValueError("Expected a host configuration object.")
        result = verify_apply(
            read_wire(read_artifact(args.binding)), args.mode, host.get("archiveEditFeatures", []),
            args.native_project_id, args.native_revision, read_artifact(args.notes),
            read_artifact(args.source), read_artifact(args.candidate),
            profile=read_artifact(args.archive_profile) if args.archive_profile else None,
            require_native_revision_guard=args.require_native_revision_guard,
        )
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result))
    return int(result["status"] != "eligible")


if __name__ == "__main__":
    raise SystemExit(main())
