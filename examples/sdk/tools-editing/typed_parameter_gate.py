"""Run the SDK's typed parameter proposal checks against a JSON case list."""

import json
import sys

from ostf_sdk.plugin import check_draft_tool_parameter_proposal, parse_draft_tool_parameter_catalog
from ostf_sdk.tools import parse_draft_tool_proposal_request


if __name__ == "__main__":
    def parse(reader, value):
        return reader(json.dumps(value, allow_nan=False).encode())

    json.dump([
        check_draft_tool_parameter_proposal(
            parse(parse_draft_tool_parameter_catalog, case["catalog"]),
            case["request"] if case.get("direct") else parse(parse_draft_tool_proposal_request, case["request"]),
            case.get("block"),
        )
        for case in json.load(sys.stdin)["cases"]
    ], sys.stdout)
