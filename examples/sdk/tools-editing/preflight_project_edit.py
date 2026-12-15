# SPDX-License-Identifier: MIT
"""Check a captured project and selection against OSTF Tools Editing Profile capabilities."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import re

from host import HOST, LIMIT, LIMITS, OPERATIONS, capture_proposal_input, check_split_source, package_edit_dependencies
from preflight_editing_profile import preflight, sdk


def read_bounded(path, limit):
    with path.open("rb") as stream:
        captured = stream.read(limit + 1)
    return sdk.ByteSequence.capture(captured, limit)


def check_project(project_path, selection_path, expected_sha256, host, tool, features, runtime=None):
    result = {"format": "OSTF-EditingProfileProjectPreflight-1", "proposalRevision": 1,
              "source": None, "proposal": "blocked", "findings": []}

    def refuse(code, pointer, cause, target_id=None):
        finding = {"code": code, "pointer": pointer, "cause": cause}
        if target_id is not None:
            finding["targetId"] = target_id
        result["findings"].append(finding)
        return result

    location = "/project"
    try:
        captured = read_bounded(project_path, LIMIT)
        identity = captured.identify().as_dict()
        result["source"] = identity
        if identity["sha256"] != expected_sha256:
            return refuse("SDK.STALE_ARTIFACT", "/project/sha256", "The project differs from the captured selection's source.")
        location = "/selection"
        captured_selection = read_bounded(selection_path, 65536)
        selection = json.loads(captured_selection.copy_bytes())
        if not isinstance(selection, dict) or not isinstance(selection.get("operation"), str):
            return refuse("TOOLS.INVALID_SELECTION", "/selection/operation", "Expected an Editing Profile operation name.")
        operation = selection["operation"]
        target = OPERATIONS.get(operation)
        if target is None:
            return refuse("TOOLS.OPERATION_UNAVAILABLE", "/selection/operation", "The reference host has no adapter for this operation.", operation)
        result.update(operation=operation, target=target, selectionIdentity=captured_selection.identify().as_dict())

        location = "/project"
        if project_path.suffix == ".ostfp":
            package = sdk.inspect_native_ostfp_candidate(captured.copy_bytes(), LIMITS)
            manifest = json.loads(package.read_member("manifest.json").copy_bytes())
            score = package.score.original.copy_bytes()
            result.update(packageVersion=manifest["packageVersion"], scoreMemberPath=package.score_path,
                          scoreVersion=json.loads(score)["version"])
            dependencies = package_edit_dependencies(captured.copy_bytes())
            result["packageDependencies"] = dependencies
            if dependencies["packageReviewRequired"] or dependencies["reviews"]:
                return refuse("TOOLS.PROJECT_DEPENDENCIES_REQUIRE_CHECK", "/project/manifest",
                              "The SDK requires review of the listed package dependencies.", operation)
        elif project_path.suffix == ".ostf":
            score = sdk.inspect_native_core_candidate(captured.copy_bytes(), LIMIT).original.copy_bytes()
            result["scoreVersion"] = json.loads(score)["version"]
        else:
            return refuse("SDK.UNSUPPORTED_FORMAT", location, "Use a Core score or an OSTFP package.")

        location = "/selection"
        if target == "note-selection":
            ids = selection.get("noteIds")
            if (not isinstance(ids, list) or not ids or not all(isinstance(note, str) and note for note in ids)
                    or len(ids) != len(set(ids))):
                return refuse("TOOLS.INVALID_SELECTION", "/selection/noteIds", "Supply distinct, nonempty note IDs.")
        try:
            ids, payload = capture_proposal_input(score, selection)
        except (KeyError, StopIteration, TypeError, ValueError) as error:
            cause = str(error) or "One of the selected track, clip or note IDs is unresolved."
            return refuse("TOOLS.INVALID_SELECTION", location, cause, target)
        if operation == "split-notes":
            try:
                check_split_source(score, selection)
            except sdk.SdkError as error:
                return refuse(error.diagnostic.code, "/project/score" + (error.pointer or ""),
                              error.diagnostic.message, selection["target"]["clipId"])
        result["input"] = {"sha256": sha256(payload).hexdigest(), "byteLength": len(payload), "selectedNoteIds": ids}
        if len(payload) > 65536:
            return refuse("SDK.RESOURCE_LIMIT", location, "The captured proposal input exceeds its byte limit.", target)

        location = "/capabilities"
        agreement = preflight(host, tool, operation=operation, target=target, features=features,
                              runtime_description=runtime, check_runtime_subset=runtime is not None)
        result["capabilities"] = agreement
        if agreement["prelaunch"]["status"] != "eligible":
            return refuse("TOOLS.PRELAUNCH_UNAVAILABLE", "/capabilities/prelaunch/status",
                          agreement["prelaunch"]["status"], operation)
        # Build only the already negotiated operation's envelope, including its byte bound.
        agreed_descriptor = {"revisions": [1], "operations": [{"operation": operation, "target": target,
                                                               "requiredHostFeatures": []}]}
        location = "/selection"
        request = sdk.encode_draft_tool_proposal_request(HOST, agreed_descriptor, target, features, operation, payload)
        result["requestIdentity"] = {"sha256": sha256(request).hexdigest(), "byteLength": len(request)}
        if runtime is None:
            result["proposal"] = "requires-live-negotiation"
        elif not agreement["requestEligible"]:
            return refuse("TOOLS.RUNTIME_UNAVAILABLE", "/capabilities/requestEligible",
                          "The captured live descriptor does not authorize this request under the prelaunch offer.", operation)
        else:
            result["proposal"] = "eligible-for-request"
        return result
    except sdk.SdkError as error:
        return refuse(error.diagnostic.code, location, error.diagnostic.message)
    except (OSError, KeyError, TypeError, ValueError) as error:
        return refuse("TOOLS.PREFLIGHT_INPUT_INVALID", location, str(error))


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("project", "selection", "host_description", "tool_description"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--project-sha256", required=True, help="Exact project SHA-256 recorded when the host selected the target")
    parser.add_argument("--host-feature", action="append", default=[])
    parser.add_argument("--runtime-description", type=Path)
    args = parser.parse_args()
    if re.fullmatch(r"[a-f0-9]{64}", args.project_sha256) is None:
        parser.error("--project-sha256 must be a lowercase SHA-256 digest.")
    result = check_project(args.project, args.selection, args.project_sha256, args.host_description,
                           args.tool_description, set(args.host_feature), args.runtime_description)
    print(json.dumps(result, indent=2))
    return int(result["proposal"] == "blocked")


if __name__ == "__main__":
    raise SystemExit(main())
