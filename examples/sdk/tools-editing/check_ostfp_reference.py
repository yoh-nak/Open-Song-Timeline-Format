"""Read-only package-relative association experiment for draft Tool references."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path

from check_reference_binding import validated_instances
from preflight_editing_profile import sdk
from scan_discovery_layout import reject_constant, unique_object


FIXTURE_FAMILY = "org.example.tool-reference"
PROPOSED_FAMILY = "OSTF-Tool-References"
PROPOSED_PATH = "metadata/ostf-tool-references.json"
PROPOSED_ID = "ostf-tool-references"
LIMITS = sdk.OstfpLimits(1_000_000, 64, 1_000_000)
SdkError = sdk.SdkError


def open_reference_package(source):
    project = sdk.open_project(source, LIMITS)
    if not isinstance(project, sdk.OstfpInspection):
        raise ValueError("expected an OSTFP project")
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    return project, manifest


def inspect_package_reference(source):
    """Require a declared opaque fixture member associated with the package ID."""
    project, manifest = open_reference_package(source)
    return inspect_reference_member(project, manifest, FIXTURE_FAMILY)


def inspect_reference_member(project, manifest, family):
    documents = [row for row in manifest["documents"] if row["family"] == family]
    if not documents:
        return {"status": "reference-absent"}
    if len(documents) != 1:
        raise ValueError("expected a single fixture reference document")
    declaration = documents[0]
    path = declaration["path"]
    if (declaration["role"] != "metadata" or declaration["required"] is not False or declaration["version"] != "1"
            or path not in project.opaque_document_paths):
        raise ValueError("expected optional opaque fixture metadata")

    raw = project.read_member(path).copy_bytes()
    document = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object, parse_constant=reject_constant)
    if not isinstance(document, dict) or type(document.get("companionVersion")) is not int or document["companionVersion"] != 1:
        raise ValueError("expected fixture companion version 1")
    if "scoreSha256" in document:
        raise ValueError("expected only the OSTFP project binding")
    project_id = document.get("projectId")
    if not isinstance(project_id, str) or not project_id:
        raise ValueError("expected a package projectId")
    if project_id != manifest["projectId"]:
        return {"status": "project-mismatch", "path": path}
    return {"status": "matched", "path": path, "instances": validated_instances(document.get("instances"))}


def select_package_reference(source, instance_id):
    """Read a scoped draft reference and the exact associated Score from an OSTFP."""
    project, manifest = open_reference_package(source)
    document = inspect_reference_member(project, manifest, PROPOSED_FAMILY)
    if document["status"] != "matched":
        raise ValueError(f"Cannot select a Tool reference: {document['status']}")
    reference = next((row for row in document["instances"] if row["instanceId"] == instance_id), None)
    if reference is None:
        raise ValueError("The saved Tool instance is absent.")
    return reference, project.score.original.copy_bytes(), {
        "projectId": manifest["projectId"], "instanceId": instance_id, "packageSha256": sha256(source).hexdigest(),
        "memberPath": document["path"], "memberSha256": sha256(project.read_member(document["path"]).copy_bytes()).hexdigest(),
    }


def plan_reference_title_write(source):
    """Evaluate the proposed companion boundary without producing a modified package."""
    project, manifest = open_reference_package(source)
    return inspect_title_companion(project, manifest)


def inspect_title_companion(project, manifest):
    reference = inspect_reference_member(project, manifest, PROPOSED_FAMILY)
    if reference["status"] != "matched":
        return reference
    path = reference["path"]
    if set(project.opaque_document_paths) - {path}:
        return {"status": "additional-opaque-document"}
    # This witness can preserve a Tool reference, but cannot rebind other documents to the edited Score.
    if len(manifest["documents"]) != 1:
        return {"status": "additional-companion-document"}
    declaration, = manifest["documents"]
    return {
        "status": "draft-companion-eligible",
        "preserve": {"path": path, "sha256": declaration["sha256"]},
        "instanceIds": [row["instanceId"] for row in reference["instances"]],
    }


def prepare_reference_member(source, instances):
    """Prepare a companion member and declaration for one exact input package."""
    project, manifest = open_reference_package(source)
    documents = manifest["documents"]
    if any(row["family"] in {FIXTURE_FAMILY, PROPOSED_FAMILY} for row in documents):
        raise ValueError("package already declares a Tool reference document")
    if any(row["id"] == PROPOSED_ID for row in documents):
        raise ValueError("draft Tool reference document ID is already in use")
    path_key = PROPOSED_PATH.casefold()
    for path in project.member_paths:
        member_key = path.casefold()
        if member_key == path_key or member_key.startswith(path_key + "/") or path_key.startswith(member_key + "/"):
            raise ValueError("draft Tool reference member path is already in use")
    payload = {
        "companionVersion": 1, "projectId": manifest["projectId"], "instances": validated_instances(instances),
    }
    member = json.dumps(payload, ensure_ascii=False, allow_nan=False, indent=2) + "\n"
    return {
        "status": "draft-companion-prepared",
        "sourceSha256": sha256(source).hexdigest(),
        "declaration": {
            "id": PROPOSED_ID, "role": "metadata", "family": PROPOSED_FAMILY, "version": "1",
            "required": False, "path": PROPOSED_PATH, "sha256": sha256(member.encode("utf-8")).hexdigest(),
        },
        "memberUtf8": member,
    }


def verify_prepared_companion(source, proposed, composed):
    """Check that the composed project adds only the prepared draft companion."""
    if not isinstance(proposed, dict) or proposed.get("sourceSha256") != sha256(source).hexdigest():
        raise ValueError("draft companion proposal does not match the source package")
    member = proposed.get("memberUtf8")
    if not isinstance(member, str):
        raise ValueError("expected exact UTF-8 companion text in the proposal")
    body = json.loads(member, object_pairs_hook=unique_object, parse_constant=reject_constant)
    if not isinstance(body, dict) or proposed != prepare_reference_member(source, body.get("instances")):
        raise ValueError("draft companion proposal does not match its declaration and member")
    original, manifest = open_reference_package(source)
    result, proposed_manifest = open_reference_package(composed)
    declaration = proposed["declaration"]
    path = declaration["path"]
    expected = manifest | {"documents": [*manifest["documents"], declaration]}
    if proposed_manifest != expected:
        raise ValueError("composed Manifest differs from the proposed addition")
    if set(result.member_paths) != set(original.member_paths) | {path}:
        raise ValueError("composed package has unexpected member paths")
    if result.read_member(path).copy_bytes() != member.encode("utf-8"):
        raise ValueError("composed companion bytes differ from the proposal")
    require_unchanged_members(original, result, {"manifest.json"})
    return {
        "status": "draft-companion-composition-verified",
        "sourceSha256": proposed["sourceSha256"],
        "composedSha256": sha256(composed).hexdigest(),
        "path": path,
        "sha256": declaration["sha256"],
    }


def require_unchanged_members(original, result, changed):
    for name in original.member_paths:
        if name not in changed and original.read_member(name).copy_bytes() != result.read_member(name).copy_bytes():
            raise ValueError(f"existing member changed: {name}")


def verify_reference_title_edit(source, title, edited):
    """Check a staged title edit against the standalone SDK's exact Score edit."""
    original, manifest = open_reference_package(source)
    plan = inspect_title_companion(original, manifest)
    if plan["status"] != "draft-companion-eligible":
        raise ValueError(f"source is outside the draft companion scope: {plan['status']}")
    score = original.score.original
    expected = sdk.replace_candidate_core_title(
        score.copy_bytes(), score.identify(), title, LIMITS.max_expanded_bytes,
    ).copy_bytes()
    result, edited_manifest = open_reference_package(edited)
    digest = sha256(expected).hexdigest()
    if set(result.member_paths) != set(original.member_paths):
        raise ValueError("edited package has unexpected member paths")
    if edited_manifest != manifest | {"score": manifest["score"] | {"sha256": digest}}:
        raise ValueError("edited Manifest differs from the expected Score digest update")
    if result.score.original.copy_bytes() != expected:
        raise ValueError("edited Score differs from the exact requested title edit")
    require_unchanged_members(original, result, {"manifest.json", original.score_path})
    return {
        "status": "draft-title-edit-verified",
        "sourceSha256": sha256(source).hexdigest(),
        "editedSha256": sha256(edited).hexdigest(),
        "scoreSha256": digest,
        "preserve": plan["preserve"],
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--plan-title-write", action="store_true", help="Check the proposed companion preconditions only")
    mode.add_argument("--prepare-companion", type=Path, metavar="INSTANCES_JSON",
                      help="Prepare one draft member from a JSON array of saved Tool references")
    mode.add_argument("--verify-companion", type=Path, nargs=2, metavar=("PROPOSAL_JSON", "COMPOSED_OSTFP"),
                      help="Check a composed test package against this source and a prepared member")
    mode.add_argument("--verify-title-edit", nargs=2, metavar=("TITLE", "EDITED_OSTFP"),
                      help="Check a staged title-only edit that preserves an eligible draft companion")
    args = parser.parse_args()
    try:
        source = args.project.read_bytes()
        if args.prepare_companion:
            instances = json.loads(args.prepare_companion.read_text(encoding="utf-8"),
                                   object_pairs_hook=unique_object, parse_constant=reject_constant)
            result = prepare_reference_member(source, instances)
        elif args.verify_companion:
            proposal, composed = args.verify_companion
            proposed = json.loads(proposal.read_text(encoding="utf-8"),
                                  object_pairs_hook=unique_object, parse_constant=reject_constant)
            result = verify_prepared_companion(source, proposed, composed.read_bytes())
        elif args.verify_title_edit:
            title, edited = args.verify_title_edit
            result = verify_reference_title_edit(source, title, Path(edited).read_bytes())
        else:
            inspect = plan_reference_title_write if args.plan_title_write else inspect_package_reference
            result = inspect(source)
    except (OSError, ValueError, RecursionError, SdkError) as error:
        parser.exit(1, f"{error}\n")
    if result["status"] == "matched":
        result["instanceIds"] = [row["instanceId"] for row in result.pop("instances")]
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
