"""Host-independent OSTF Tools capability negotiation."""

from collections.abc import Collection, Sequence
import json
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


class ToolProposalRequest(TypedDict):
    revision: int
    operation: str
    target: str
    input: object


def parse_draft_tool_proposal_request(source: bytes) -> ToolProposalRequest:
    """Validate the common request envelope. Operation adapters validate input."""
    if len(source) > 65536:
        raise SdkError("SDK.RESOURCE_LIMIT", "OSTF Tools request exceeds 65536 bytes.")
    value = parse_json(source, require_number_round_trip=True)
    if (not isinstance(value, dict) or value.keys() != {"revision", "operation", "target", "input"}
            or type(value["revision"]) not in (int, float) or not 0 < value["revision"] <= MAX_SAFE_INTEGER
            or value["revision"] != int(value["revision"]) or not isinstance(value["operation"], str)
            or not value["operation"] or not isinstance(value["target"], str) or not value["target"]):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid OSTF Tools proposal request.")
    return {"revision": int(value["revision"]), "operation": value["operation"],
            "target": value["target"], "input": value["input"]}


def encode_draft_tool_proposal_request(host: ToolCapabilities, tool: ToolCapabilities, target: str,
                                      features: Collection[str], operation: str, input_json: bytes) -> bytes:
    """Encode an agreed operation with the caller's original JSON input bytes."""
    agreement = negotiate_draft_tool(host, tool, target, features)
    if agreement is None or operation not in agreement["operations"]:
        raise SdkError("SDK.INVALID_ARGUMENT", "OSTF Tools operation was not negotiated for this target.")
    prefix = json.dumps({"revision": agreement["revision"], "operation": operation, "target": target},
                        ensure_ascii=True, separators=(",", ":"))[:-1].encode() + b',"input":'
    if len(prefix) + len(input_json) + 1 > 65536:
        raise SdkError("SDK.RESOURCE_LIMIT", "OSTF Tools request exceeds 65536 bytes.")
    request = prefix + input_json + b"}"
    parse_draft_tool_proposal_request(request)
    return request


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
    # A single string would perform substring membership ("stop" in "nonstop").
    if not isinstance(target, str) or not target or isinstance(features, (str, bytes, bytearray)):
        return None

    def revisions(values: Sequence[int]) -> set[int]:
        # Reject bool even though True compares equal to revision 1.
        return {int(n) for n in values if type(n) in (int, float)
                and 0 < n <= MAX_SAFE_INTEGER and n == int(n)}

    common = revisions(host["revisions"]) & revisions(tool["revisions"])
    if not common:
        return None
    supported = {row["operation"] for row in host["operations"]
                 if row["target"] == target and isinstance(row["operation"], str) and row["operation"]}
    available = {name for name in features if isinstance(name, str) and name}
    eligible: dict[str, None] = {}
    for row in tool["operations"]:
        name = row["operation"]
        if (row["target"] != target or not isinstance(name, str)
                or name not in supported or name in eligible):
            continue
        required = row.get("requiredHostFeatures")
        if (isinstance(required, Sequence) and not isinstance(required, (str, bytes, bytearray))
                and all(isinstance(feature, str) and feature in available for feature in required)):
            eligible[name] = None
    return {"revision": max(common), "operations": list(eligible)} if eligible else None
