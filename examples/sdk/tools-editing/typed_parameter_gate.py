"""Validate typed edit proposals against a current authorized catalog."""

import json
import math
import sys

from ostf_sdk import parse_draft_tool_parameter_catalog, parse_draft_tool_proposal_request


_FIELDS = {"projectId", "instanceId", "projectRevision", "catalogRevision", "parameterId", "before"}
_IMMEDIATE_FIELDS = _FIELDS | {"after"}
_AUTOMATION_FIELDS = _FIELDS | {"blockId", "points"}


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


def check_typed_edit(catalog, request, block=None):
    """Check before confirmation and an adapter-side compare-and-set."""
    fields = request["input"]
    automation = request["operation"] == "automate-typed-plugin-parameter"
    required = _AUTOMATION_FIELDS if automation else _IMMEDIATE_FIELDS
    if (request["revision"] != 1 or (not automation and request["operation"] != "set-typed-plugin-parameter")
            or request["target"] != "plugin-parameter" or not isinstance(fields, dict)
            or not required <= fields.keys() <= required | {"unit"}
            or not all(isinstance(fields[key], str) and fields[key]
                       for key in ("projectId", "instanceId", "parameterId"))
            or not all(_positive_safe_integer(fields[key]) for key in ("projectRevision", "catalogRevision"))
            or (automation and (not isinstance(fields["blockId"], str) or not fields["blockId"]
                                or not isinstance(fields["points"], list) or not fields["points"]))):
        return "invalid-proposal"
    if any(fields[key] != catalog[key] for key in ("projectId", "instanceId")):
        return "wrong-target"
    parameter = next((row for row in catalog["parameters"] if row["id"] == fields["parameterId"]), None)
    grant = "automate" if automation else "write"
    if parameter is None or not parameter["access"]["read"] or not parameter["access"][grant]:
        return "denied"
    if fields["projectRevision"] != catalog["projectRevision"]:
        return "stale"
    if fields["catalogRevision"] != catalog["catalogRevision"]:
        return "catalog-changed"
    has_wrong_unit = (fields.get("unit") != parameter["unit"] if parameter["type"] == "number" else "unit" in fields)
    if has_wrong_unit or not _valid_value(parameter, fields["before"]):
        return "invalid-value"
    if automation:
        if (not isinstance(block, dict) or block.get("id") != fields["blockId"]
                or not _positive_safe_integer(block.get("frameCount")) or block["frameCount"] > 0xffff_ffff):
            return "stale-block"
        previous = -1
        for point in fields["points"]:
            if not isinstance(point, dict) or point.keys() != {"frameOffset", "value"}:
                return "invalid-point"
            frame = point["frameOffset"]
            if type(frame) not in (int, float) or not previous < frame < block["frameCount"] or int(frame) != frame:
                return "invalid-point"
            if not _valid_value(parameter, point["value"]):
                return "invalid-value"
            previous = frame
        return "checked" if fields["before"] == parameter["value"] else "stale"
    if not _valid_value(parameter, fields["after"]):
        return "invalid-value"
    if fields["before"] != parameter["value"]:
        return "stale"
    return "unchanged" if fields["before"] == fields["after"] else "checked"


if __name__ == "__main__":
    def parse(reader, value):
        return reader(json.dumps(value, allow_nan=False).encode())

    json.dump([
        check_typed_edit(parse(parse_draft_tool_parameter_catalog, case["catalog"]),
                         parse(parse_draft_tool_proposal_request, case["request"]), case.get("block"))
        for case in json.load(sys.stdin)["cases"]
    ], sys.stdout)
