"""Resolve a draft saved Tool reference against a local static inventory."""

from argparse import ArgumentParser
import json
from pathlib import Path

from check_discovered_tool_approval import APPROVAL_BOUNDS, identify_selected_tool
from preflight_editing_profile import SdkError, negotiate_draft_tool, read_description
from scan_discovery_layout import (
    ARCHITECTURES, PLATFORMS, STDIO_TRANSPORT, TOOL_ID, VERSION, reject_constant, scan_roots, unique_object,
)


def number_key(value):
    return len(value), value


def version_key(value):
    if not isinstance(value, str) or not VERSION.fullmatch(value):
        raise ValueError("expected a SemVer package version")
    release, _, prerelease = value.partition("+")[0].partition("-")
    terms = tuple(
        (0, number_key(term)) if term.isdigit() else (1, term)
        for term in prerelease.split(".") if term
    )
    return tuple(number_key(part) for part in release.split(".")), not prerelease, terms


def matches_version(version_range):
    if isinstance(version_range, dict) and version_range.keys() == {"exact"}:
        exact = version_range["exact"]
        version_key(exact)
        return lambda version: version == exact
    if isinstance(version_range, dict) and version_range.keys() == {"minInclusive", "maxExclusive"}:
        lower = version_key(version_range["minInclusive"])
        upper = version_key(version_range["maxExclusive"])
        if lower < upper:
            def in_range(version):
                key = version_key(version)
                return key[1] and lower <= key < upper
            return in_range
    raise ValueError("expected an exact version or a nonempty minInclusive/maxExclusive range")


def identical_copies(winner, tied):
    if any(candidate["version"] != winner["version"] for candidate in tied):
        return False
    try:
        identity = identify_selected_tool(winner, **APPROVAL_BOUNDS)
        return all(identify_selected_tool(candidate, **APPROVAL_BOUNDS) == identity
                   for candidate in tied if candidate is not winner)
    except (OSError, ValueError):
        return False


def validate_saved_reference(reference):
    """Check the portable fields and return the matcher for its version constraint."""
    if not isinstance(reference, dict):
        raise ValueError("expected a saved Tool reference object")
    tool_id = reference.get("toolId")
    instance_id = reference.get("instanceId")
    revision = reference.get("profileRevision")
    if not isinstance(tool_id, str) or not TOOL_ID.fullmatch(tool_id) or not isinstance(instance_id, str) or not instance_id:
        raise ValueError("expected instanceId and a reverse-domain toolId")
    if type(revision) is not int or revision < 1:
        raise ValueError("expected a positive profileRevision")
    in_version_range = matches_version(reference.get("versionRange"))
    operations = reference.get("requiredOperations")
    if not isinstance(operations, list) or not operations or any(
        not isinstance(operation, dict) or not all(isinstance(operation.get(key), str) and operation[key]
                                                     for key in ("operation", "target"))
        for operation in operations
    ):
        raise ValueError("expected requiredOperations with operation and target")
    if "settings" in reference:
        settings = reference["settings"]
        if not isinstance(settings, dict) or not isinstance(settings.get("schema"), str) or not settings["schema"] or "value" not in settings:
            raise ValueError("expected settings schema and value")
    return in_version_range


def select_tool(candidates, reference, host, features, *, preferred_descriptor=None):
    in_version_range = validate_saved_reference(reference)
    tool_id = reference["toolId"]
    instance_id = reference["instanceId"]
    revision = reference["profileRevision"]
    operations = reference["requiredOperations"]
    schema = reference["settings"]["schema"] if "settings" in reference else None

    def supports(candidate, offered_features):
        if revision != 1 or revision not in host["revisions"]:
            return False
        for operation in operations:
            agreement = negotiate_draft_tool(host | {"revisions": (revision,)}, candidate["capabilities"],
                                             operation["target"], offered_features)
            if agreement is None or operation["operation"] not in agreement["operations"]:
                return False
        return True

    matching = [
        candidate for candidate in candidates
        if candidate.get("entryPoint") and candidate["toolId"] == tool_id and in_version_range(candidate["version"])
        and (schema is None or schema in candidate["settingsSchemas"])
    ]
    if "edit-transaction" not in features and any(
        supports(candidate, set(features) | {"edit-transaction"}) for candidate in matching
    ):
        return {"status": "host-feature-unavailable", "instanceId": instance_id,
                "requiredHostFeature": "edit-transaction"}
    eligible = [candidate for candidate in matching
                if "edit-transaction" in features and supports(candidate, features)]
    if preferred_descriptor is not None:
        preferred = [candidate for candidate in eligible if candidate["descriptor"] == preferred_descriptor]
        if len(preferred) == 1:
            return {"status": "selected", "instanceId": instance_id, "candidate": preferred[0]}
        return {"status": "selection-unavailable", "instanceId": instance_id}
    if not eligible:
        return {"status": "unavailable", "instanceId": instance_id}

    best_root = min(candidate["rootRank"] for candidate in eligible)
    winner = max((candidate for candidate in eligible if candidate["rootRank"] == best_root),
                 key=lambda candidate: version_key(candidate["version"]))
    tied = [candidate for candidate in eligible if version_key(candidate["version"]) == version_key(winner["version"])]
    if len(tied) > 1 and not identical_copies(winner, tied):
        return {"status": "conflict", "instanceId": instance_id,
                "descriptors": [candidate["descriptor"] for candidate in tied]}
    return {"status": "selected", "instanceId": instance_id, "candidate": winner}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path, help="A saved Tool reference JSON file")
    parser.add_argument("host", type=Path, help="An Editing Profile host capabilities JSON file")
    parser.add_argument("roots", nargs="+", type=Path, help="Absolute search roots in priority order")
    parser.add_argument("--platform", choices=PLATFORMS, required=True)
    parser.add_argument("--arch", choices=ARCHITECTURES, required=True)
    parser.add_argument("--host-feature", action="append", default=[])
    args = parser.parse_args()
    try:
        reference = json.loads(args.reference.read_text(encoding="utf-8"),
                               object_pairs_hook=unique_object, parse_constant=reject_constant)
        host = read_description(args.host)
        result = scan_roots(args.roots, target=(args.platform, args.arch, STDIO_TRANSPORT))
        selection = select_tool(result["candidates"], reference, host, set(args.host_feature))
    except (OSError, ValueError, SdkError, RecursionError) as error:
        parser.error(str(error))
    print(json.dumps(selection | {"diagnostics": result["diagnostics"]}, indent=2))


if __name__ == "__main__":
    main()
