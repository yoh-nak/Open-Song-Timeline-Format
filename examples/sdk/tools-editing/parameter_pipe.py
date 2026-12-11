"""Local request/reply transport over a host-owned pair of binary pipes."""

import json

from ostf_sdk import MAX_SAFE_INTEGER, SdkError
from ostf_sdk._tool_global_batch import _BATCH_OPERATION, _BATCH_TARGET

from effect_chain_insert import EFFECT_INSERT_OPERATION, EFFECT_INSERT_TARGET
from effect_chain_reorder import EFFECT_REORDER_OPERATION, EFFECT_REORDER_TARGET
from parameter_reply_schema import (
    effect_chain_output_schema, effect_chain_preview_output_schema, effect_chain_transaction_output_schema,
    effect_insert_output_schemas, effect_insert_transaction_output_schema, effect_removal_preview_output_schema,
    effect_removal_transaction_output_schema,
    global_batch_preview_output_schema,
    global_batch_transaction_output_schema,
    global_inventory_output_schema, parameter_output_schemas,
)
from plugin_parameter_host import TARGET, TYPED_OPERATION
from timed_audio_result import AUDIO_CHUNK_BYTES
from timed_parameter_schema import timed_output_schemas


MAX_FRAME_BYTES = 128 * 1024
FIELDS = {
    "describe": set(),
    "list-instances": set(),
    "read-catalog": {"instanceId"},
    "preview-change": {"instanceId", "proposal"},
    "apply-change": {"instanceId", "proposal", "requestId"},
    "read-change-receipt": {"instanceId", "requestId"},
    "undo-change": {"instanceId"},
}
UNDO_RECEIPT_FIELDS = {"requestId", "projectRevision"}
TIMED_FIELDS = {
    "read-timed-offer": {"instanceId"},
    "preview-timed-render": {"instanceId", "proposal"},
    "render-timed": {"instanceId", "proposal"},
    "read-timed-audio": {"instanceId", "artifactId", "byteOffset", "byteLength"},
    "read-timed-audio-result": {"instanceId", "blockId"},
}
BYTE_RANGE_FIELDS = {"byteOffset", "byteLength"}
GLOBAL_INVENTORY_METHOD = "read-global-plugin-inventory"
EFFECT_CHAIN_METHOD = "read-effect-chain"
EFFECT_CHAIN_PREVIEW_METHOD = "preview-effect-chain"
EFFECT_CHAIN_APPLY_METHOD = "apply-effect-chain"
EFFECT_CHAIN_UNDO_METHOD = "undo-effect-chain"
EFFECT_CHAIN_RECEIPT_METHOD = "read-effect-chain-receipt"
EFFECT_INSERT_CANDIDATES_METHOD = "list-effect-insert-candidates"
EFFECT_INSERT_PREVIEW_METHOD = "preview-effect-insert"
EFFECT_INSERT_APPLY_METHOD = "apply-effect-insert"
EFFECT_INSERT_UNDO_METHOD = "undo-effect-insert"
EFFECT_INSERT_RECEIPT_METHOD = "read-effect-insert-receipt"
EFFECT_REMOVAL_PREVIEW_METHOD = "preview-effect-remove"
EFFECT_REMOVAL_APPLY_METHOD = "apply-effect-remove"
EFFECT_REMOVAL_UNDO_METHOD = "undo-effect-remove"
EFFECT_REMOVAL_RECEIPT_METHOD = "read-effect-remove-receipt"
GLOBAL_BATCH_PREVIEW_METHOD = "preview-global-mix-batch"
GLOBAL_BATCH_APPLY_METHOD = "apply-global-mix-batch"
GLOBAL_BATCH_UNDO_METHOD = "undo-global-mix-batch"
GLOBAL_BATCH_RECEIPT_METHOD = "read-global-mix-batch-receipt"
GLOBAL_FIELDS = {
    GLOBAL_INVENTORY_METHOD: set(), GLOBAL_BATCH_PREVIEW_METHOD: {"proposal"},
    EFFECT_CHAIN_METHOD: {"trackId", "projectRevision"},
    EFFECT_CHAIN_PREVIEW_METHOD: {"proposal"},
}
GLOBAL_TRANSACTION_FIELDS = {
    GLOBAL_BATCH_APPLY_METHOD: {"proposal", "requestId"},
    GLOBAL_BATCH_UNDO_METHOD: {"requestId", "projectRevision"},
    GLOBAL_BATCH_RECEIPT_METHOD: {"requestId"},
}
EFFECT_TRANSACTION_FIELDS = {
    EFFECT_CHAIN_APPLY_METHOD: {"proposal", "requestId"},
    EFFECT_CHAIN_UNDO_METHOD: {"projectRevision", "requestId"},
    EFFECT_CHAIN_RECEIPT_METHOD: {"requestId"},
}
EFFECT_INSERT_FIELDS = {
    EFFECT_INSERT_CANDIDATES_METHOD: {"trackId", "projectRevision"},
    EFFECT_INSERT_PREVIEW_METHOD: {"proposal"},
}
EFFECT_INSERT_TRANSACTION_FIELDS = {
    EFFECT_INSERT_APPLY_METHOD: {"proposal", "requestId"},
    EFFECT_INSERT_UNDO_METHOD: {"projectRevision", "requestId"},
    EFFECT_INSERT_RECEIPT_METHOD: {"requestId"},
}
EFFECT_REMOVAL_TRANSACTION_FIELDS = {
    EFFECT_REMOVAL_APPLY_METHOD: {"proposal", "requestId"},
    EFFECT_REMOVAL_UNDO_METHOD: {"projectRevision", "requestId"},
    EFFECT_REMOVAL_RECEIPT_METHOD: {"requestId"},
}
REQUIRED_REVISION_METHODS = {
    GLOBAL_BATCH_UNDO_METHOD, EFFECT_CHAIN_METHOD, EFFECT_CHAIN_UNDO_METHOD, EFFECT_INSERT_CANDIDATES_METHOD,
    EFFECT_INSERT_UNDO_METHOD, EFFECT_REMOVAL_UNDO_METHOD,
}
REVISION_SCHEMA = {"type": "integer", "minimum": 1, "maximum": MAX_SAFE_INTEGER}


def describe_parameter_pipe(*, timed_discovery=False, global_inventory=False, global_mix_transactions=False,
                            effect_transactions=False, effect_insert_preview=False, effect_insert_transactions=False,
                            effect_removal_preview=False, effect_removal_transactions=False):
    methods = []
    fields_by_method = {**FIELDS, **TIMED_FIELDS} if timed_discovery else FIELDS
    operations = [{"operation": TYPED_OPERATION, "target": TARGET, "requiredHostFeatures": []}]
    if global_inventory:
        fields_by_method = {**fields_by_method, **GLOBAL_FIELDS}
        operations.append({"operation": _BATCH_OPERATION, "target": _BATCH_TARGET, "requiredHostFeatures": []})
    output_schemas = parameter_output_schemas()
    if global_inventory:
        output_schemas[GLOBAL_INVENTORY_METHOD] = global_inventory_output_schema()
        output_schemas[EFFECT_CHAIN_METHOD] = effect_chain_output_schema()
        output_schemas[EFFECT_CHAIN_PREVIEW_METHOD] = effect_chain_preview_output_schema()
        output_schemas[GLOBAL_BATCH_PREVIEW_METHOD] = global_batch_preview_output_schema()
        if effect_removal_preview:
            fields_by_method[EFFECT_REMOVAL_PREVIEW_METHOD] = {"proposal"}
            output_schemas[EFFECT_REMOVAL_PREVIEW_METHOD] = effect_removal_preview_output_schema()
            if effect_removal_transactions:
                fields_by_method.update(EFFECT_REMOVAL_TRANSACTION_FIELDS)
                output_schemas.update((method, effect_removal_transaction_output_schema())
                                      for method in EFFECT_REMOVAL_TRANSACTION_FIELDS)
                operations.append({"operation": "remove-effect", "target": "effect-chain", "requiredHostFeatures": []})
        if effect_insert_preview:
            fields_by_method.update(EFFECT_INSERT_FIELDS)
            output_schemas.update(zip(EFFECT_INSERT_FIELDS, effect_insert_output_schemas(), strict=True))
            if effect_insert_transactions:
                fields_by_method.update(EFFECT_INSERT_TRANSACTION_FIELDS)
                output_schemas.update((method, effect_insert_transaction_output_schema())
                                      for method in EFFECT_INSERT_TRANSACTION_FIELDS)
                operations.append({"operation": EFFECT_INSERT_OPERATION, "target": EFFECT_INSERT_TARGET,
                                   "requiredHostFeatures": []})
        if effect_transactions:
            fields_by_method.update(EFFECT_TRANSACTION_FIELDS)
            output_schemas.update((method, effect_chain_transaction_output_schema()) for method in EFFECT_TRANSACTION_FIELDS)
            operations.append({"operation": EFFECT_REORDER_OPERATION, "target": EFFECT_REORDER_TARGET,
                               "requiredHostFeatures": []})
        if global_mix_transactions:
            fields_by_method.update(GLOBAL_TRANSACTION_FIELDS)
            output_schemas.update(
                (method, global_batch_transaction_output_schema()) for method in GLOBAL_TRANSACTION_FIELDS
            )
    if timed_discovery:
        output_schemas.update(timed_output_schemas())
    for method, fields in fields_by_method.items():
        properties = {"method": {"const": method}}
        for field in sorted(fields):
            properties[field] = {"type": "string", "minLength": 1}
        if method in REQUIRED_REVISION_METHODS:
            properties["projectRevision"] = dict(REVISION_SCHEMA)
        if method == "read-timed-audio":
            properties["byteOffset"] = {"type": "integer", "minimum": 0, "maximum": MAX_SAFE_INTEGER}
            properties["byteLength"] = {"type": "integer", "minimum": 1, "maximum": AUDIO_CHUNK_BYTES}
        if "proposal" in properties:
            properties["proposal"]["contentMediaType"] = "application/json"
        schema = {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}
        if method == "undo-change":
            properties["requestId"] = {"type": "string", "minLength": 1}
            properties["projectRevision"] = dict(REVISION_SCHEMA)
            schema["dependentRequired"] = {"requestId": ["projectRevision"], "projectRevision": ["requestId"]}
        entry = {
            "name": method,
            "hostConfirmation": method in {
                "apply-change", "undo-change", "render-timed", GLOBAL_BATCH_APPLY_METHOD, GLOBAL_BATCH_UNDO_METHOD,
                EFFECT_CHAIN_APPLY_METHOD, EFFECT_CHAIN_UNDO_METHOD,
                EFFECT_INSERT_APPLY_METHOD, EFFECT_INSERT_UNDO_METHOD,
                EFFECT_REMOVAL_APPLY_METHOD, EFFECT_REMOVAL_UNDO_METHOD,
            },
            "inputSchema": schema,
        }
        if method in output_schemas:
            entry["outputSchema"] = output_schemas[method]
        methods.append(entry)
    return {
        "protocol": "ostf-tools-parameter-pipe", "revision": 1, "maxFrameBytes": MAX_FRAME_BYTES,
        "proposalCapabilities": {
            "revisions": [1],
            "operations": operations,
        },
        "methods": methods,
    }


def _object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON member")
    return result


def _reject_constant(_):
    raise ValueError("Non-JSON number")


def decode_parameter_json(frame):
    return json.loads(frame.decode("utf-8"), object_pairs_hook=_object, parse_constant=_reject_constant)


def _decode(frame, *, timed_discovery, global_inventory, global_mix_transactions, effect_transactions,
            effect_insert_preview, effect_insert_transactions, effect_removal_preview=False,
            effect_removal_transactions=False):
    request = decode_parameter_json(frame)
    if not isinstance(request, dict) or not isinstance(request.get("method"), str):
        raise ValueError("Invalid request")
    fields = FIELDS.get(request["method"])
    if fields is None and timed_discovery:
        fields = TIMED_FIELDS.get(request["method"])
    if fields is None and global_inventory:
        fields = GLOBAL_FIELDS.get(request["method"])
        if fields is None and effect_removal_preview and request["method"] == EFFECT_REMOVAL_PREVIEW_METHOD:
            fields = {"proposal"}
        if fields is None and effect_removal_preview and effect_removal_transactions:
            fields = EFFECT_REMOVAL_TRANSACTION_FIELDS.get(request["method"])
        if fields is None and global_mix_transactions:
            fields = GLOBAL_TRANSACTION_FIELDS.get(request["method"])
        if fields is None and effect_transactions:
            fields = EFFECT_TRANSACTION_FIELDS.get(request["method"])
        if fields is None and effect_insert_preview:
            fields = EFFECT_INSERT_FIELDS.get(request["method"])
            if fields is None and effect_insert_transactions:
                fields = EFFECT_INSERT_TRANSACTION_FIELDS.get(request["method"])
    if request["method"] == "undo-change" and request.keys() & UNDO_RECEIPT_FIELDS:
        revision = request.get("projectRevision")
        if type(revision) is not int or not 0 < revision <= MAX_SAFE_INTEGER:
            raise ValueError("Invalid Undo revision")
        fields = fields | {"requestId"}
        if request.keys() != fields | {"method", "projectRevision"}:
            raise ValueError("Invalid Undo fields")
    elif fields is None or request.keys() != fields | {"method"}:
        raise ValueError("Invalid request fields")
    if request["method"] in REQUIRED_REVISION_METHODS:
        revision = request["projectRevision"]
        if type(revision) is not int or not 0 < revision <= MAX_SAFE_INTEGER:
            raise ValueError("Invalid project revision")
        fields = fields - {"projectRevision"}
    if request["method"] == "read-timed-audio":
        offset, length = request["byteOffset"], request["byteLength"]
        if type(offset) is not int or not 0 <= offset <= MAX_SAFE_INTEGER or type(length) is not int:
            raise ValueError("Invalid audio byte range")
        fields = fields - BYTE_RANGE_FIELDS
    if any(not isinstance(request[key], str) or not request[key] for key in fields):
        raise ValueError("All arguments must be nonempty strings")
    for key in fields:
        request[key].encode("utf-8")
    return request


def _dispatch(client, request, before_write, **capabilities):
    method = request["method"]
    if method == "describe":
        return describe_parameter_pipe(**capabilities)
    if method == GLOBAL_INVENTORY_METHOD:
        return client.read_global_inventory()
    if method == EFFECT_CHAIN_METHOD:
        return client.read_effect_chain(request["trackId"], request["projectRevision"])
    if method == EFFECT_CHAIN_PREVIEW_METHOD:
        return client.preview_effect_chain(request["proposal"].encode("utf-8"))
    if method == EFFECT_INSERT_CANDIDATES_METHOD:
        return client.list_effect_insert_candidates(request["trackId"], request["projectRevision"])
    if method == EFFECT_INSERT_PREVIEW_METHOD:
        return client.preview_effect_insertion(request["proposal"].encode("utf-8"))
    if method == EFFECT_REMOVAL_PREVIEW_METHOD:
        return client.preview_effect_removal(request["proposal"].encode("utf-8"))
    if method == EFFECT_REMOVAL_APPLY_METHOD:
        return client.apply_effect_removal(request["proposal"].encode("utf-8"), request_id=request["requestId"],
                                           before_write=before_write)
    if method == EFFECT_REMOVAL_UNDO_METHOD:
        return client.undo_effect_removal(request["projectRevision"], request_id=request["requestId"],
                                          before_write=before_write)
    if method == EFFECT_REMOVAL_RECEIPT_METHOD:
        return client.read_effect_removal_receipt(request["requestId"])
    if method == EFFECT_INSERT_APPLY_METHOD:
        return client.apply_effect_insertion(request["proposal"].encode("utf-8"), request_id=request["requestId"],
                                             before_write=before_write)
    if method == EFFECT_INSERT_UNDO_METHOD:
        return client.undo_effect_insertion(request["projectRevision"], request_id=request["requestId"],
                                            before_write=before_write)
    if method == EFFECT_INSERT_RECEIPT_METHOD:
        return client.read_effect_insert_receipt(request["requestId"])
    if method == EFFECT_CHAIN_APPLY_METHOD:
        return client.apply_effect_chain(request["proposal"].encode("utf-8"), request_id=request["requestId"],
                                         before_write=before_write)
    if method == EFFECT_CHAIN_UNDO_METHOD:
        return client.undo_effect_chain(request["projectRevision"], request_id=request["requestId"],
                                        before_write=before_write)
    if method == EFFECT_CHAIN_RECEIPT_METHOD:
        return client.read_effect_chain_receipt(request["requestId"])
    if method == GLOBAL_BATCH_PREVIEW_METHOD:
        return client.preview_global_mix_batch(request["proposal"].encode("utf-8"))
    if method == GLOBAL_BATCH_APPLY_METHOD:
        return client.apply_global_mix_batch(
            request["proposal"].encode("utf-8"), request_id=request["requestId"], before_write=before_write,
        )
    if method == GLOBAL_BATCH_UNDO_METHOD:
        return client.undo_global_mix_batch(
            request["projectRevision"], request_id=request["requestId"], before_write=before_write,
        )
    if method == GLOBAL_BATCH_RECEIPT_METHOD:
        return client.read_global_mix_batch_receipt(request["requestId"])
    if method == "list-instances":
        return {"instances": client.list_instances()}
    instance = request["instanceId"]
    if method == "read-catalog":
        return {"catalog": client.read_catalog(instance)}
    if method == "read-timed-offer":
        return {"offer": client.read_timed_offer(instance)}
    if method == "read-timed-audio":
        return client.read_timed_audio(instance, request["artifactId"], request["byteOffset"], request["byteLength"])
    if method == "read-timed-audio-result":
        return client.describe_timed_audio(instance, request["blockId"])
    if method == "read-change-receipt":
        return client.read_change_receipt(instance, request["requestId"])
    if method == "undo-change":
        return client.undo_change(instance, request_id=request.get("requestId"),
                                  expected_revision=request.get("projectRevision"), before_write=before_write)
    proposal = request["proposal"].encode("utf-8")
    if method == "preview-timed-render":
        return client.preview_timed_render(instance, proposal)
    if method == "render-timed":
        result = client.render_timed(instance, proposal, before_render=before_write)
        if result["status"] == "rendered" and (
            len(result["samples"]) * 2 >= MAX_FRAME_BYTES or len(_encode_reply(result)) >= MAX_FRAME_BYTES
        ):
            return client.retain_timed_audio(instance, proposal, result)
        return result
    if method == "preview-change":
        return client.preview_change(instance, proposal)
    return client.apply_change(instance, proposal, request_id=request["requestId"], before_write=before_write)


def dispatch_parameter_frame(client, frame, before_write=None):
    if len(frame) > MAX_FRAME_BYTES or not frame.endswith(b"\n"):
        return {"status": "invalid-frame"}
    capabilities = {
        "timed_discovery": getattr(client, "supports_timed_discovery", False),
        "global_inventory": getattr(client, "supports_global_inventory", False),
        "global_mix_transactions": getattr(client, "supports_global_mix_transactions", False),
        "effect_transactions": getattr(client, "supports_effect_reorder", False),
        "effect_insert_preview": getattr(client, "supports_effect_insert_preview", False),
        "effect_insert_transactions": getattr(client, "supports_effect_insert_transactions", False),
        "effect_removal_preview": getattr(client, "supports_effect_removal_preview", False),
        "effect_removal_transactions": getattr(client, "supports_effect_removal_transactions", False),
    }
    try:
        request = _decode(frame, **capabilities)
    except (ValueError, RecursionError):
        return {"status": "invalid-request"}
    try:
        return _dispatch(client, request, before_write, **capabilities)
    except SdkError as error:
        return {"status": "sdk-error", "code": error.diagnostic.code}


def _encode_reply(result):
    return json.dumps(result, separators=(",", ":"), allow_nan=False)


def encode_parameter_reply(result):
    encoded = _encode_reply(result)
    return encoded if len(encoded) < MAX_FRAME_BYTES else '{"status":"response-too-large"}'


class _PipeDisconnected(Exception):
    pass


def serve_parameter_pipe(client, requests, replies, *, connection_open=None):
    """Serve a grant-bound client on blocking, buffered binary streams."""
    def require_connection():
        if connection_open is not None and not connection_open():
            raise _PipeDisconnected

    before_write = require_connection if connection_open is not None else None
    try:
        while True:
            require_connection()
            frame = requests.readline(MAX_FRAME_BYTES + 1)
            if not frame:
                return
            require_connection()
            result = dispatch_parameter_frame(client, frame, before_write)
            require_connection()
            replies.write(encode_parameter_reply(result).encode("ascii") + b"\n")
            replies.flush()
            if result.get("status") == "invalid-frame":
                return
    except _PipeDisconnected:
        return
    finally:
        client.close()
