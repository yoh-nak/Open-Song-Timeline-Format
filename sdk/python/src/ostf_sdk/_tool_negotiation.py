"""Host-independent OSTF Tools capability negotiation."""

from collections.abc import Collection, Sequence
from typing import TypedDict

from . import MAX_SAFE_INTEGER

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
