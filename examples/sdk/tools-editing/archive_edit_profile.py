# SPDX-License-Identifier: MIT
"""Project bounded draft archive-edit offers into Implementation Profile 1.0."""

from argparse import ArgumentParser
import json
from pathlib import Path

from check import read_artifact, read_wire, sha256
from host import LIMIT
from preflight_editing_profile import (
    ARCHIVE_EDIT_MODES, NATIVE_REVISION_GUARD, SdkError, archive_edit_requirements, preflight_archive_edit, sdk,
)


def requirement(mode, *, require_native_revision_guard=False):
    required = archive_edit_requirements(mode, require_native_revision_guard=require_native_revision_guard)
    action = {"embedded-project": "edit", "standalone-export": "write"}[mode]
    features = [f"org.ostf.draft.archive-edit.{mode}.v1"]
    if NATIVE_REVISION_GUARD in required:
        features.append(f"org.ostf.draft.archive-edit.{NATIVE_REVISION_GUARD}.v1")
    return {"module": "basic", "moduleVersion": "1.0.0", "family": "OSTFP", "version": "2.0.0",
            "action": action, "featureIds": features}


def profile_for_host(implementation, features):
    """Return a self-declaration limited to the implemented reference modes."""
    claims = []
    offers = []
    for mode in ARCHIVE_EDIT_MODES:
        if preflight_archive_edit(mode, features, "profile-preview")["status"] != "eligible":
            continue
        need = requirement(mode, require_native_revision_guard=mode == "embedded-project" and NATIVE_REVISION_GUARD in features)
        claims.append({
            "id": mode, "module": need["module"], "moduleVersion": need["moduleVersion"],
            "actions": [need["action"]], "featureIds": need["featureIds"],
            "families": [{"family": need["family"], "versions": [need["version"]]}],
            "scope": "bounded",
            "limitations": [
                "Draft Editing Profile revision 1, direct note velocities and one explicitly checked Tool reference.",
                "The host must verify current capability, selection, project revision and exact archive bytes.",
            ], "limits": {"maxProjectBytes": LIMIT},
            "basis": "self-declared", "evidence": [], "dependencyIds": [],
        })
        offers.append({"id": mode, "claimIds": [mode], "dependencyIds": []})
    if not offers:
        raise ValueError("The host has no draft archive-edit mode to declare.")
    document = {"profile": "OSTF-Implementation-Profile", "profileVersion": "1.0.0", "id": "draft-archive-edit-host",
                "implementation": implementation, "claims": claims, "offers": offers, "dependencies": []}
    sdk.inspect_implementation_profile(json.dumps(document).encode(), LIMIT)
    return document


def assess(profile, offer_id, mode, package_size, *, require_native_revision_guard=False):
    """Keep generic offer findings and identify when host-specific checks may proceed."""
    if type(package_size) is not int or package_size < 1:
        raise ValueError("Expected the positive byte length of the source OSTFP.")
    need = requirement(mode, require_native_revision_guard=require_native_revision_guard)
    request = {"requirements": [need], "limits": {"maxProjectBytes": package_size}}
    base = {"profileSha256": sha256(profile), "offerId": offer_id, "mode": mode, "request": request}
    try:
        decision = sdk.check_implementation_offer(profile, LIMIT, offer_id, request)
    except SdkError as error:
        if error.diagnostic.code != "SDK.UNRESOLVED_RESOURCE":
            raise
        return {**base, "status": "refused", "profileStatus": "unsupported",
                "findings": [{"status": "unsupported", "code": "offer-not-in-profile", "path": "/offerId"}]}
    findings = list(decision["findings"])
    features_found = any(row["code"] == "feature-semantics-unchecked" for row in findings)
    only_operation_checks = all(
        row["code"] in ("bounded-claim-scope", "feature-semantics-unchecked") for row in findings
    )
    # An unknown feature must be declared on the requested family/version/action.
    # Unknown limits or dependencies are outside this reference adapter's review.
    gate = ("requires-live-check" if decision["status"] == "unknown" and features_found
            and only_operation_checks else "refused")
    return {**base, "status": gate, "profileStatus": decision["status"], "findings": findings}


def main():
    parser = ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    declare = commands.add_parser("declare")
    declare.add_argument("host_config", type=Path)
    declare.add_argument("--implementation-id", required=True)
    declare.add_argument("--implementation-name", required=True)
    declare.add_argument("--implementation-version", required=True)
    check = commands.add_parser("assess")
    check.add_argument("profile", type=Path)
    check.add_argument("--offer", required=True)
    check.add_argument("--mode", required=True, choices=ARCHIVE_EDIT_MODES)
    check.add_argument("--package-size", required=True, type=int)
    check.add_argument("--require-native-revision-guard", action="store_true")
    args = parser.parse_args()
    try:
        if args.command == "declare":
            config = read_wire(read_artifact(args.host_config))
            implementation = {"id": args.implementation_id, "name": args.implementation_name,
                              "version": args.implementation_version}
            result = profile_for_host(implementation, config.get("archiveEditFeatures", []))
        else:
            result = assess(read_artifact(args.profile), args.offer, args.mode, args.package_size,
                            require_native_revision_guard=args.require_native_revision_guard)
    except (OSError, ValueError, SdkError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result, indent=2))
    return int(args.command == "assess" and result["status"] == "refused")


if __name__ == "__main__":
    raise SystemExit(main())
