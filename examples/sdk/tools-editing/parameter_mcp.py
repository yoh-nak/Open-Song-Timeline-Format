"""Optional MCP stdio adapter for a host-granted OSTF Tools reference client."""

import asyncio
import json
from threading import Event

from anyio import CancelScope, from_thread, to_thread
from anyio.lowlevel import checkpoint
from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server

from parameter_pipe import (
    EFFECT_CHAIN_APPLY_METHOD, EFFECT_CHAIN_METHOD, EFFECT_CHAIN_PREVIEW_METHOD, EFFECT_CHAIN_RECEIPT_METHOD,
    EFFECT_CHAIN_UNDO_METHOD, GLOBAL_BATCH_APPLY_METHOD, GLOBAL_BATCH_PREVIEW_METHOD,
    EFFECT_INSERT_APPLY_METHOD, EFFECT_INSERT_CANDIDATES_METHOD, EFFECT_INSERT_PREVIEW_METHOD,
    EFFECT_INSERT_RECEIPT_METHOD, EFFECT_INSERT_UNDO_METHOD,
    EFFECT_REMOVAL_APPLY_METHOD, EFFECT_REMOVAL_PREVIEW_METHOD, EFFECT_REMOVAL_RECEIPT_METHOD, EFFECT_REMOVAL_UNDO_METHOD,
    GLOBAL_BATCH_RECEIPT_METHOD,
    GLOBAL_BATCH_UNDO_METHOD, GLOBAL_INVENTORY_METHOD, describe_parameter_pipe, dispatch_parameter_frame,
    encode_parameter_reply,
)


DESCRIPTIONS = {
    "describe": "Describe the local OSTF Tools protocol and proposal contract.",
    "list-instances": "List the plug-in instances visible to this connection.",
    "read-catalog": "Read the current authorized parameter catalog for an instance.",
    GLOBAL_INVENTORY_METHOD: "Read the authorized mix inventory at one project revision.",
    EFFECT_CHAIN_METHOD: "Read the authorized effects on a track and its supported chain operations.",
    EFFECT_CHAIN_PREVIEW_METHOD: "Check a reorder proposal against the complete authorized effect chain.",
    EFFECT_CHAIN_APPLY_METHOD: "Request a chain reorder subject to host confirmation.",
    EFFECT_CHAIN_UNDO_METHOD: "Request Undo of a chain reorder subject to host confirmation.",
    EFFECT_CHAIN_RECEIPT_METHOD: "Read this connection's committed reorder or Undo result.",
    EFFECT_INSERT_CANDIDATES_METHOD: "List host-offered effect identities for the authorized track.",
    EFFECT_INSERT_PREVIEW_METHOD: "Preview an offered effect at a position in the authorized chain.",
    EFFECT_INSERT_APPLY_METHOD: "Request effect insertion subject to host confirmation.",
    EFFECT_INSERT_UNDO_METHOD: "Request Undo of insertion subject to host confirmation.",
    EFFECT_INSERT_RECEIPT_METHOD: "Read this connection's committed insertion or Undo result.",
    EFFECT_REMOVAL_PREVIEW_METHOD: "Check a proposed effect removal and report saved dependencies.",
    EFFECT_REMOVAL_APPLY_METHOD: "Request removal of an existing effect subject to host confirmation.",
    EFFECT_REMOVAL_UNDO_METHOD: "Request Undo of effect removal subject to host confirmation.",
    EFFECT_REMOVAL_RECEIPT_METHOD: "Read this connection's committed removal or Undo result.",
    GLOBAL_BATCH_PREVIEW_METHOD: "Preview explicit parameter changes against the authorized mix snapshot.",
    GLOBAL_BATCH_APPLY_METHOD: "Request a batch change subject to host confirmation.",
    GLOBAL_BATCH_UNDO_METHOD: "Request Undo of the latest eligible batch subject to host confirmation.",
    GLOBAL_BATCH_RECEIPT_METHOD: "Read a committed batch result within this connection without making an edit.",
    "read-timed-offer": "Read the current host-issued offline automation offer for an instance.",
    "preview-timed-render": "Check a timed proposal against the current host-issued block.",
    "render-timed": "Request an offline render of a host-issued block, subject to host confirmation.",
    "read-timed-audio": "Read a bounded byte range from a timed render on this connection.",
    "read-timed-audio-result": "Recover an existing timed audio descriptor using the original block ID.",
    "preview-change": "Check an OSTF parameter proposal without applying it.",
    "apply-change": "Request an edit. The host decides whether to confirm and apply it.",
    "read-change-receipt": "Read a committed Apply result from this connection without applying it again.",
    "undo-change": "Request Undo of this connection's latest eligible edit, subject to host confirmation.",
}


def _call_result(result):
    text = encode_parameter_reply(result)
    value = json.loads(text)
    return types.CallToolResult(
        content=[types.TextContent(type="text", text=text)], structuredContent=value,
        isError=value.get("status") not in {None, "ok", "checked", "applied", "unchanged", "rendered", "read"},
    )


def _tools(**capabilities):
    for entry in describe_parameter_pipe(**capabilities)["methods"]:
        method = entry["name"]
        schema = entry["inputSchema"]
        schema["properties"].pop("method")
        schema["required"].remove("method")
        read_only = not entry["hostConfirmation"]
        yield method, types.Tool(
            name="ostf_" + method.replace("-", "_"), description=DESCRIPTIONS[method], inputSchema=schema,
            outputSchema=entry.get("outputSchema"),
            annotations=types.ToolAnnotations(
                readOnlyHint=read_only, destructiveHint=not read_only, idempotentHint=read_only, openWorldHint=False,
            ),
        )


class _HostCallCancelled(Exception):
    pass


async def _dispatch_on_host(run_on_host, client, frame):
    cancelled = Event()

    def check_cancelled():
        if cancelled.is_set():
            raise _HostCallCancelled

    def operation():
        check_cancelled()
        return dispatch_parameter_frame(client, frame, check_cancelled)

    completion = asyncio.get_running_loop().run_in_executor(None, run_on_host, operation, cancelled.is_set)
    try:
        return await asyncio.shield(completion)
    except asyncio.CancelledError:
        cancelled.set()
        # Let the host finish or skip the operation before releasing its place in the queue.
        with CancelScope(shield=True):
            try:
                await asyncio.shield(completion)
            except _HostCallCancelled:
                pass
        raise


async def serve_parameter_mcp(client, *, run_on_host=None):
    """Serve one MCP session. A host runner accepts (operation, is_cancelled) and waits for completion."""
    entries = {tool.name: (method, tool) for method, tool in _tools(
        timed_discovery=getattr(client, "supports_timed_discovery", False),
        global_inventory=getattr(client, "supports_global_inventory", False),
        global_mix_transactions=getattr(client, "supports_global_mix_transactions", False),
        effect_transactions=getattr(client, "supports_effect_reorder", False),
        effect_insert_preview=getattr(client, "supports_effect_insert_preview", False),
        effect_insert_transactions=getattr(client, "supports_effect_insert_transactions", False),
        effect_removal_preview=getattr(client, "supports_effect_removal_preview", False),
        effect_removal_transactions=getattr(client, "supports_effect_removal_transactions", False),
    )}
    server = Server("ostf-tools-parameter-reference")
    gate = asyncio.Lock()

    @server.list_tools()
    async def list_tools():
        return [tool for _, tool in entries.values()]

    @server.call_tool(validate_input=False)
    async def call_tool(name, arguments):
        if name not in entries:
            return _call_result({"status": "unknown-tool"})
        if not isinstance(arguments, dict) or "method" in arguments:
            return _call_result({"status": "invalid-request"})
        method, _ = entries[name]
        try:
            frame = json.dumps({"method": method, **arguments}, ensure_ascii=False, allow_nan=False).encode("utf-8") + b"\n"
        except (ValueError, RecursionError):
            return _call_result({"status": "invalid-request"})
        async with gate:
            if run_on_host is None:
                result = await to_thread.run_sync(dispatch_parameter_frame, client, frame, from_thread.check_cancelled)
            else:
                result = await _dispatch_on_host(run_on_host, client, frame)
            # The worker finishes a committed edit, but a cancelled MCP call must not send a second response.
            await checkpoint()
        return _call_result(result)

    try:
        async with stdio_server() as (requests, replies):
            await server.run(requests, replies, server.create_initialization_options())
    finally:
        if run_on_host is None:
            client.close()
        else:
            with CancelScope(shield=True):
                await to_thread.run_sync(run_on_host, client.close, lambda: False)
