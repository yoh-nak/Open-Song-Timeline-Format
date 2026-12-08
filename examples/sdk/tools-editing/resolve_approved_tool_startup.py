"""Resolve a draft Tool launch from a locally selected candidate and approval."""

import json
from pathlib import Path
import sys

from check_discovered_tool_approval import StaleToolDescriptor, check_local_approval
from select_discovered_tool import select_tool


APPROVAL_BOUNDS = {"max_members": 32, "max_bytes": 65536}


class ToolStartupError(ValueError):
    def __init__(self, diagnostic, reason):
        super().__init__(reason)
        self.diagnostic = diagnostic


def resolve_approved_entry_point(candidate, reference, host, features, approval):
    status = select_tool([candidate], reference, host, features)["status"]
    if status == "host-feature-unavailable":
        raise ToolStartupError(status, "host cannot commit edits")
    if status != "selected":
        raise ToolStartupError("reference-incompatible", "selected package no longer satisfies the saved reference")
    try:
        checked = check_local_approval(candidate, approval, **APPROVAL_BOUNDS)
    except StaleToolDescriptor as error:
        raise ToolStartupError("rescan-required", str(error)) from error
    except (OSError, ValueError) as error:
        raise ToolStartupError("package-unavailable", "selected package could not be verified") from error
    if checked["status"] != "matched":
        raise ToolStartupError("approval-required", "selected package requires local approval")
    return Path(candidate["descriptor"]).parent / candidate["entryPoint"]


def main():
    try:
        request = json.load(sys.stdin)
        entry = resolve_approved_entry_point(
            request["candidate"], request["reference"], request["host"],
            set(request["features"]), request.get("approval"),
        )
        result = {"entryPoint": str(entry)}
    except ToolStartupError as error:
        result = {"diagnostic": error.diagnostic, "reason": str(error)}
    except (KeyError, OSError, TypeError, ValueError):
        result = {"diagnostic": "invalid-startup-input", "reason": "invalid local Tool startup input"}
    print(json.dumps(result))


if __name__ == "__main__":
    main()
