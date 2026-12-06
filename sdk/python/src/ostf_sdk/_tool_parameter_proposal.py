"""Check typed edit proposals against the host's current authorized catalog."""

from math import isfinite
from typing import Literal, NotRequired, TypedDict

from . import MAX_SAFE_INTEGER
from ._tool_negotiation import ToolProposalRequest
from ._tool_parameter_catalog import DraftToolParameter, DraftToolParameterCatalog


class DraftToolParameterBlock(TypedDict):
    """An automation block issued by the host, with a positive uint32 frame count."""

    id: str
    frameCount: int
    linearParameterIds: NotRequired[list[str]]


DraftToolParameterDecision = Literal[
    "checked", "unchanged", "invalid-proposal", "wrong-target", "denied",
    "stale", "catalog-changed", "invalid-value", "stale-block", "invalid-point",
]

_COMMON_FIELDS = {"projectId", "instanceId", "projectRevision", "catalogRevision", "parameterId", "before"}
_IMMEDIATE_FIELDS = _COMMON_FIELDS | {"after"}
_AUTOMATION_FIELDS = _COMMON_FIELDS | {"blockId", "points"}


def _valid_value(parameter: DraftToolParameter, value: object) -> bool:
    match parameter["type"]:
        case "number":
            return (type(value) in (int, float) and parameter["minimum"] <= value <= parameter["maximum"]
                    and isfinite(value))
        case "boolean":
            return type(value) is bool
        case "choice":
            return any(choice["id"] == value for choice in parameter["choices"])
    return False


def _positive_safe_integer(value: object) -> bool:
    return type(value) in (int, float) and 0 < value <= MAX_SAFE_INTEGER and int(value) == value


def check_draft_tool_parameter_proposal(
    catalog: DraftToolParameterCatalog, request: ToolProposalRequest, block: DraftToolParameterBlock | None = None,
) -> DraftToolParameterDecision:
    """Check an immediate or block-scoped proposal before confirmation and native dispatch."""
    revision = request["revision"]
    fields = request["input"]
    linear = request["operation"] == "ramp-typed-plugin-parameter"
    automation = linear or request["operation"] == "automate-typed-plugin-parameter"
    required = _AUTOMATION_FIELDS if automation else _IMMEDIATE_FIELDS
    if (type(revision) not in (int, float) or revision != 1
            or (not automation and request["operation"] != "set-typed-plugin-parameter")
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
        if linear:
            allowed = block.get("linearParameterIds")
            if parameter["type"] != "number" or not isinstance(allowed, list) or parameter["id"] not in allowed:
                return "denied"
        previous = -1
        end = 0
        point_fields = {"frameOffset", "value", "durationFrames"} if linear else {"frameOffset", "value"}
        for point in fields["points"]:
            if not isinstance(point, dict) or point.keys() != point_fields:
                return "invalid-point"
            frame = point["frameOffset"]
            if type(frame) not in (int, float) or not previous < frame < block["frameCount"] or int(frame) != frame:
                return "invalid-point"
            if linear:
                duration = point["durationFrames"]
                if not _positive_safe_integer(duration) or duration > block["frameCount"] or frame < end:
                    return "invalid-point"
                end = frame + duration
            if not _valid_value(parameter, point["value"]):
                return "invalid-value"
            previous = frame
        return "checked" if fields["before"] == parameter["value"] else "stale"
    if not _valid_value(parameter, fields["after"]):
        return "invalid-value"
    if fields["before"] != parameter["value"]:
        return "stale"
    return "unchanged" if fields["before"] == fields["after"] else "checked"
