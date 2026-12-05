"""Validate typed edit proposals against a current authorized catalog."""

import json
import math
import sys

from ostf_sdk import parse_draft_tool_parameter_catalog, parse_draft_tool_proposal_request


_FIELDS = {"projectId", "instanceId", "projectRevision", "catalogRevision", "parameterId", "before", "after"}


def _valid_value(parameter, value):
    match parameter["type"]:
        case "number":
            return (type(value) in (int, float) and math.isfinite(value)
                    and parameter["minimum"] <= value <= parameter["maximum"])
        case "boolean":
            return type(value) is bool
        case "choice":
            return any(choice["id"] == value for choice in parameter["choices"])
    return False


def _positive_safe_integer(value):
    return type(value) in (int, float) and 0 < value < 2**53 and int(value) == value


def check_typed_edit(catalog, request):
    """Check before confirmation and an adapter-side compare-and-set."""
    fields = request["input"]
    if (request["revision"] != 1 or request["operation"] != "set-typed-plugin-parameter"
            or request["target"] != "plugin-parameter" or not isinstance(fields, dict)
            or not _FIELDS <= fields.keys() <= _FIELDS | {"unit"}
            or not all(isinstance(fields[key], str) and fields[key]
                       for key in ("projectId", "instanceId", "parameterId"))
            or not all(_positive_safe_integer(fields[key]) for key in ("projectRevision", "catalogRevision"))):
        return "invalid-proposal"
    if any(fields[key] != catalog[key] for key in ("projectId", "instanceId")):
        return "wrong-target"
    parameter = next((row for row in catalog["parameters"] if row["id"] == fields["parameterId"]), None)
    if parameter is None or not parameter["access"]["read"] or not parameter["access"]["write"]:
        return "denied"
    if fields["projectRevision"] != catalog["projectRevision"]:
        return "stale"
    if fields["catalogRevision"] != catalog["catalogRevision"]:
        return "catalog-changed"
    has_wrong_unit = (fields.get("unit") != parameter["unit"] if parameter["type"] == "number" else "unit" in fields)
    if has_wrong_unit or not all(_valid_value(parameter, fields[key]) for key in ("before", "after")):
        return "invalid-value"
    if fields["before"] != parameter["value"]:
        return "stale"
    return "unchanged" if fields["before"] == fields["after"] else "checked"


if __name__ == "__main__":
    def parse(reader, value):
        return reader(json.dumps(value, allow_nan=False).encode())

    json.dump([
        check_typed_edit(parse(parse_draft_tool_parameter_catalog, case["catalog"]),
                         parse(parse_draft_tool_proposal_request, case["request"]))
        for case in json.load(sys.stdin)["cases"]
    ], sys.stdout)
