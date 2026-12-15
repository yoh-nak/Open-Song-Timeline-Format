# SPDX-License-Identifier: MIT
"""Reference precondition for a native clip replacement that allocates a new ID."""

from argparse import ArgumentParser
import json
from pathlib import Path

from check import read_artifact, read_wire


IDENTITY = ("projectId", "stateToken", "trackId", "clipId")
MAX_REFERENCES = 256


def small_id(value):
    return isinstance(value, str) and 0 < len(value) <= 256


def check_replacement(selected, current):
    """Inspect host-owned identities and dependencies before a single native write."""
    def findings(code, pointer, cause, **details):
        return {"decision": "blocked", "diagnostic": {"code": code, "pointer": pointer, "cause": cause, **details}}

    for name, snapshot in (("selection", selected), ("current", current)):
        if not isinstance(snapshot, dict):
            return findings("TOOLS.PREFLIGHT_INPUT_INVALID", f"/{name}", "Expected a host snapshot.")
        for key in IDENTITY:
            if not small_id(snapshot.get(key)):
                return findings("TOOLS.PREFLIGHT_INPUT_INVALID", f"/{name}/{key}", "Expected a bounded host identifier.")

    target = {"targetId": selected["clipId"]}
    for key in IDENTITY:
        if selected[key] != current[key]:
            return findings("SDK.STALE_ARTIFACT", f"/current/{key}", "The selected native state changed.", **target)

    scope = current.get("referenceCoverage")
    references = current.get("references")
    if scope not in ("complete", "partial", "unavailable") or not isinstance(references, list):
        return findings("TOOLS.PREFLIGHT_INPUT_INVALID", "/current/references", "Expected reference coverage and a list.",
                        **target)
    if len(references) > MAX_REFERENCES:
        return findings("SDK.RESOURCE_LIMIT", "/current/references", "The reference list exceeds its bound.", **target)
    seen = set()
    for index, reference in enumerate(references):
        if (not isinstance(reference, dict) or set(reference) != {"kind", "id"}
                or not all(small_id(reference[key]) for key in ("kind", "id"))):
            return findings("TOOLS.PREFLIGHT_INPUT_INVALID", f"/current/references/{index}",
                            "Expected a reference kind and ID.", **target)
        key = reference["kind"], reference["id"]
        if key in seen:
            return findings("TOOLS.PREFLIGHT_INPUT_INVALID", f"/current/references/{index}",
                            "The native reference appears more than once.", **target)
        seen.add(key)

    if references:
        return findings("TOOLS.PROJECT_DEPENDENCIES_REQUIRE_CHECK", "/current/references",
                        "Replacing the native ID requires preserving its dependent references.",
                        references=references, **target)
    if scope != "complete":
        return findings("TOOLS.PROJECT_DEPENDENCIES_REQUIRE_CHECK", "/current/referenceCoverage",
                        "The host could not account for all references to the native clip.", **target)
    return {"decision": "eligible-for-replacement", **target}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("selection", type=Path)
    parser.add_argument("current", type=Path)
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization.")
    for name, path in vars(args).items():
        try:
            setattr(args, name, read_wire(read_artifact(path)))
        except (AssertionError, OSError, ValueError) as error:
            print(json.dumps({"decision": "blocked", "diagnostic": {
                "code": "TOOLS.PREFLIGHT_INPUT_INVALID", "pointer": f"/{name}", "cause": str(error),
            }}, indent=2))
            return 1
    result = check_replacement(args.selection, args.current)
    print(json.dumps(result, indent=2))
    return int(result["decision"] == "blocked")


if __name__ == "__main__":
    raise SystemExit(main())
