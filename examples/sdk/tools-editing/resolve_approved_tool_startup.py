"""Resolve a draft Tool launch from a locally selected candidate and approval."""

import json
from pathlib import Path
import sys

from check_discovered_tool_approval import check_local_approval
from select_discovered_tool import select_tool


APPROVAL_BOUNDS = {"max_members": 32, "max_bytes": 65536}


def resolve_approved_entry_point(candidate, reference, host, features, approval):
    if select_tool([candidate], reference, host, features)["status"] != "selected":
        raise ValueError("selected package no longer satisfies the saved reference")
    if check_local_approval(candidate, approval, **APPROVAL_BOUNDS)["status"] != "matched":
        raise ValueError("selected package requires local approval")
    return Path(candidate["descriptor"]).parent / candidate["entryPoint"]


def main():
    try:
        request = json.load(sys.stdin)
        entry = resolve_approved_entry_point(
            request["candidate"], request["reference"], request["host"],
            set(request["features"]), request.get("approval"),
        )
        result = {"entryPoint": str(entry)}
    except (KeyError, OSError, TypeError, ValueError) as error:
        result = {"reason": str(error)}
    print(json.dumps(result))


if __name__ == "__main__":
    main()
