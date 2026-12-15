"""Check saved Editing Profile capabilities without starting a host or Tool."""

from argparse import ArgumentParser
import json
import os
from pathlib import Path
import sys

installed = os.environ.get("OSTF_TEST_INSTALLED_PYTHON")
sdk_root = Path(installed).resolve() if installed else Path(__file__).resolve().parents[3] / "sdk/python/src"
sdk_entry = sdk_root / "ostf_sdk" / "__init__.py"
if installed and not sdk_entry.is_file():
    raise ImportError(f"Installed OSTF SDK not found: {sdk_entry}")
sys.path.insert(0, str(sdk_root))
import ostf_sdk as sdk
from ostf_sdk import SdkError, negotiate_draft_tool, parse_draft_tool_description

if installed and Path(sdk.__file__).resolve() != sdk_entry.resolve():
    raise ImportError(f"Expected installed OSTF SDK at {sdk_entry}, got {sdk.__file__}")

ARCHIVE_EDIT_MODES = {
    "embedded-project": ("edit-transaction", "project-owned-ostfp", "shared-archive-note-undo"),
    "standalone-export": ("edit-transaction", "standalone-ostfp-export"),
}
NATIVE_REVISION_GUARD = "native-revision-guard"


def archive_edit_requirements(mode, *, require_native_revision_guard=False):
    if mode not in ARCHIVE_EDIT_MODES:
        raise ValueError("Unknown OSTFP edit mode.")
    if require_native_revision_guard and mode != "embedded-project":
        raise ValueError("The native revision guard applies to embedded project editing.")
    required = ARCHIVE_EDIT_MODES[mode]
    return (*required, NATIVE_REVISION_GUARD) if require_native_revision_guard else required


def preflight_archive_edit(mode, host_features, instance_id, *, require_native_revision_guard=False):
    """Evaluate a local host declaration without negotiating a different save mode."""
    required = archive_edit_requirements(mode, require_native_revision_guard=require_native_revision_guard)
    if not isinstance(host_features, list) or any(
        not isinstance(feature, str) or not feature for feature in host_features
    ):
        raise ValueError("Expected archiveEditFeatures to be an array of host feature names.")
    missing = [feature for feature in required if feature not in host_features]
    result = {"mode": mode, "status": "host-feature-unavailable" if missing else "eligible"}
    if require_native_revision_guard:
        result["nativeRevisionGuard"] = True
    if missing:
        result["diagnostic"] = {
            "code": "TOOLS.ARCHIVE_HOST_FEATURE_UNAVAILABLE",
            "targetId": instance_id,
            "pointer": "/archiveEditFeatures",
            "missingHostFeatures": missing,
        }
    return result


def read_description(path):
    with path.open("rb") as descriptor:
        return parse_draft_tool_description(descriptor.read(65537))


def _evaluate(host, tool, operation, target, features):
    # This profile uses revision 1 even when another revision is common.
    if 1 not in host["revisions"] or 1 not in tool["revisions"]:
        return {"status": "revision-unavailable"}
    if "edit-transaction" not in features:
        return {"status": "host-feature-unavailable"}
    agreement = negotiate_draft_tool(
        host | {"revisions": (1,)}, tool | {"revisions": (1,)}, target, features,
    )
    if agreement is None or operation not in agreement["operations"]:
        return {"status": "operation-unavailable"}
    return {"status": "eligible", "agreement": agreement}


def index_description_operations(description, stage):
    index = {}
    for row in description["operations"]:
        key = row["operation"], row["target"]
        if key in index:
            raise ValueError(f"Duplicate operation and target in the {stage} description: {key[0]} / {key[1]}")
        index[key] = set(row["requiredHostFeatures"])
    return index


def check_description_subset(advertised, runtime):
    before = index_description_operations(advertised, "prelaunch")
    live = index_description_operations(runtime, "runtime")
    added_revisions = sorted(set(runtime["revisions"]) - set(advertised["revisions"]))
    added_operations = [{"operation": operation, "target": target} for operation, target in sorted(live.keys() - before.keys())]
    relaxed_requirements = []
    for operation, target in sorted(live.keys() & before.keys()):
        removed = before[operation, target] - live[operation, target]
        if removed:
            relaxed_requirements.append({"operation": operation, "target": target, "removedHostFeatures": sorted(removed)})
    return {"compatible": not (added_revisions or added_operations or relaxed_requirements),
            "addedRevisions": added_revisions, "addedOperations": added_operations,
            "relaxedRequirements": relaxed_requirements}


def preflight(host_description, tool_description, *, operation, target, features, runtime_description=None,
              check_runtime_subset=False):
    if check_runtime_subset and runtime_description is None:
        raise ValueError("--check-runtime-subset requires --runtime-description.")
    host = read_description(host_description)
    advertised = read_description(tool_description)
    declared = _evaluate(host, advertised, operation, target, features)
    result = {"operation": operation, "target": target, "prelaunch": declared}
    if runtime_description is not None:
        runtime = read_description(runtime_description)
        live = _evaluate(host, runtime, operation, target, features)
        result.update(runtime=live, descriptionChanged=advertised != runtime, agreementChanged=declared != live)
        if check_runtime_subset:
            subset = check_description_subset(advertised, runtime)
            result.update(runtimeSubset=subset, requestEligible=subset["compatible"] and live["status"] == "eligible")
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("host_description", type=Path)
    parser.add_argument("tool_description", type=Path)
    parser.add_argument("--operation", required=True)
    parser.add_argument("--target", required=True)
    parser.add_argument("--host-feature", action="append", default=[], help="Repeat for each available host feature.")
    parser.add_argument("--runtime-description", type=Path, help="Optionally compare a captured describe reply.")
    parser.add_argument("--check-runtime-subset", action="store_true",
                        help="Evaluate the proposed rule that runtime capabilities may only narrow the prelaunch offer.")
    args = parser.parse_args()
    try:
        result = preflight(
            args.host_description, args.tool_description, operation=args.operation, target=args.target,
            features=set(args.host_feature), runtime_description=args.runtime_description,
            check_runtime_subset=args.check_runtime_subset,
        )
    except (OSError, SdkError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
