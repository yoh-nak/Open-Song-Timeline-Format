"""Framed initialization helpers for the draft Tools reference example."""

import asyncio
import json

from preflight_editing_profile import check_description_subset, parse_draft_tool_description
from ostf_sdk import parse_draft_tool_proposal_request
from scan_discovery_layout import reject_constant, unique_object
from select_discovered_tool import select_tool


FRAME_LIMIT = 1024 * 1024
INITIALIZE_TIMEOUT = 5
PROPOSAL_TIMEOUT = 30
PROPOSAL_LIMIT = 65536
SHUTDOWN_TIMEOUT = 2


def json_bytes(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")


def frame_body(body):
    if not 0 < len(body) <= FRAME_LIMIT:
        raise ValueError("frame size out of bounds")
    return len(body).to_bytes(4, "big") + body


def encode_frame(message):
    return frame_body(json_bytes(message))


async def read_frame(reader):
    try:
        size = int.from_bytes(await reader.readexactly(4), "big")
        if not 0 < size <= FRAME_LIMIT:
            raise ValueError("frame size out of bounds")
        body = await reader.readexactly(size)
    except asyncio.IncompleteReadError as error:
        raise ValueError("incomplete frame") from error
    message = json.loads(body.decode("utf-8"), object_pairs_hook=unique_object, parse_constant=reject_constant)
    if not isinstance(message, dict):
        raise ValueError("expected a frame containing a JSON object")
    return message


async def initialize_tool(reader, writer, candidate, reference, host, features, *, timeout=INITIALIZE_TIMEOUT):
    """Verify one startup response on a connection already opened by the caller."""
    if select_tool([candidate], reference, host, features)["status"] != "selected":
        raise ValueError("candidate does not match the reference before initialization")
    request = {
        "id": "r1", "method": "initialize", "params": {
            "transportVersion": 1,
            "hostRevisions": host["revisions"],
            "hostOperations": [
                {"operation": row["operation"], "target": row["target"]} for row in host["operations"]
            ],
            "hostFeatures": sorted(features),
        },
    }

    response = await exchange(reader, writer, encode_frame(request), request["id"], timeout)
    payload = response.get("result")
    if response.get("status") != "ok" or not isinstance(payload, dict):
        raise ValueError("initialization rejected")
    transport = payload.get("transportVersion")
    if type(transport) is not int or transport != 1:
        raise ValueError("transport version mismatch")
    if (payload.get("toolId"), payload.get("version")) != (candidate["toolId"], candidate["version"]):
        raise ValueError("runtime tool identity differs from the selected descriptor")
    actual = parse_draft_tool_description(
        json.dumps(payload.get("capabilities"), ensure_ascii=False, allow_nan=False).encode("utf-8")
    )
    if not check_description_subset(candidate["capabilities"], actual)["compatible"]:
        raise ValueError("runtime capabilities exceed the selected descriptor")
    schemas = payload.get("settingsSchemas")
    if not isinstance(schemas, list) or any(
        not isinstance(schema, str) or schema not in candidate["settingsSchemas"] for schema in schemas
    ):
        raise ValueError("runtime settings schemas exceed the selected descriptor")
    acknowledge_shutdown = payload.get("shutdownAcknowledgement", False)
    if type(acknowledge_shutdown) is not bool:
        raise ValueError("invalid shutdown acknowledgement capability")
    live = candidate | {"capabilities": actual, "settingsSchemas": schemas}
    if select_tool([live], reference, host, features)["status"] != "selected":
        raise ValueError("runtime capabilities or settings do not satisfy the saved reference")
    return live | {"shutdownAcknowledgement": acknowledge_shutdown}


async def exchange(reader, writer, frame, request_id, timeout):
    async def send_and_read():
        writer.write(frame)
        await writer.drain()
        return await read_frame(reader)

    response = await asyncio.wait_for(send_and_read(), timeout)
    if response.get("id") != request_id:
        raise ValueError("unexpected response ID")
    return response


async def propose_edit(reader, writer, request, settings=None, *, timeout=PROPOSAL_TIMEOUT):
    """Send SDK-encoded request bytes on an initialized reference connection."""
    parse_draft_tool_proposal_request(request)
    body = b'{"id":"r2","method":"propose","params":{"request":' + request
    if settings is not None:
        body += b',"settings":' + json_bytes(settings)
    response = await exchange(reader, writer, frame_body(body + b"}}"), "r2", timeout)
    if response.get("status") == "declined":
        return b""
    if response.get("status") != "proposal" or not isinstance(response.get("result"), list):
        raise ValueError("invalid proposal response")
    reply = json_bytes(response["result"])
    if len(reply) > PROPOSAL_LIMIT:
        raise ValueError("proposal exceeds the Editing Profile byte limit")
    return reply


async def close_tool(child, acknowledge_shutdown, *, timeout=SHUTDOWN_TIMEOUT):
    """Close an initialized reference connection before applying its proposal."""
    async def close_connection():
        if acknowledge_shutdown:
            request = {"id": "r3", "method": "shutdown", "params": {}}
            child.stdin.write(encode_frame(request))
            await child.stdin.drain()
            response = await read_frame(child.stdout)
            if response.get("id") != request["id"]:
                raise ValueError("unexpected response ID")
            if response.get("status") != "ok":
                raise ValueError("shutdown rejected")
        child.stdin.close()
        if await child.wait() != 0:
            raise ValueError("Tool process returned an error")

    try:
        await asyncio.wait_for(close_connection(), timeout)
    except TimeoutError as error:
        raise TimeoutError("framed connection timed out") from error
