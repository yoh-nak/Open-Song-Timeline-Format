"""Host-independent OSTF Tools capability negotiation."""

from collections.abc import Collection, Sequence
from typing import TypedDict

from . import MAX_SAFE_INTEGER, SdkError
from ._json import parse_json

DRAFT_VST3_TOOL_DISCOVERY_ID = "20fda269-4a56-44e5-9749-5ef691965433"


class ToolOperation(TypedDict):
    operation: str
    target: str
    requiredHostFeatures: Sequence[str]


class ToolCapabilities(TypedDict):
    revisions: Sequence[int]
    operations: Sequence[ToolOperation]


class ToolAgreement(TypedDict):
    revision: int
    operations: list[str]


def parse_draft_tool_description(source: bytes) -> ToolCapabilities:
    """Decode the bounded UTF-8 descriptor before attempting negotiation."""
    if len(source) > 65536:
        raise SdkError("SDK.RESOURCE_LIMIT", "OSTF Tools descriptor exceeds 65536 bytes.")
    value = parse_json(source, require_number_round_trip=True)
    if (not isinstance(value, dict) or not isinstance(value.get("revisions"), list)
            or not isinstance(value.get("operations"), list)
            or not all(type(revision) in (int, float) and 0 < revision <= MAX_SAFE_INTEGER
                       and revision == int(revision) for revision in value["revisions"])):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid OSTF Tools capability declaration.")
    operations: list[ToolOperation] = []
    for row in value["operations"]:
        if (not isinstance(row, dict) or not isinstance(row.get("operation"), str) or not row["operation"]
                or not isinstance(row.get("target"), str) or not row["target"]
                or not isinstance(row.get("requiredHostFeatures"), list)
                or not all(isinstance(feature, str) and feature for feature in row["requiredHostFeatures"])):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid OSTF Tools operation declaration.")
        operations.append({"operation": row["operation"], "target": row["target"],
                           "requiredHostFeatures": tuple(row["requiredHostFeatures"])})
    return {"revisions": tuple(int(revision) for revision in value["revisions"]), "operations": tuple(operations)}


def negotiate_draft_tool(
    host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str],
) -> ToolAgreement | None:
    """Select the highest shared revision and eligible operations in declaration order."""
    tool_revisions = {value for value in tool["revisions"] if type(value) in (int, float)}
    common = [
        int(value) for value in host["revisions"]
        if type(value) in (int, float) and 0 < value <= MAX_SAFE_INTEGER
        and value == int(value) and value in tool_revisions
    ]
    if not common:
        return None
    supported = {row["operation"] for row in host["operations"] if row["target"] == target}
    operations = list(dict.fromkeys(
        row["operation"] for row in tool["operations"]
        if row["target"] == target and row["operation"] in supported
        and all(feature in features for feature in row["requiredHostFeatures"])
    ))
    return {"revision": max(common), "operations": operations} if operations else None
