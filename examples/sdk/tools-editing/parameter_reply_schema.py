"""Load the language-independent schemas used by the reference transports."""

from copy import deepcopy
import json
from pathlib import Path

from ostf_sdk import MAX_SAFE_INTEGER


_REPLY_SCHEMAS = json.loads(Path(__file__).with_name("parameter-replies.schema.json").read_text(encoding="utf-8"))
_INVENTORY_SCHEMA = json.loads(
    Path(__file__).with_name("global-mix-inventory-reply.schema.json").read_text(encoding="utf-8")
)
_BATCH_PREVIEW_SCHEMA = json.loads(
    Path(__file__).with_name("global-mix-batch-preview.schema.json").read_text(encoding="utf-8")
)
_EFFECT_CHAIN_SCHEMA = json.loads(
    Path(__file__).with_name("effect-chain-reply.schema.json").read_text(encoding="utf-8")
)
_EFFECT_CHAIN_PREVIEW_SCHEMA = json.loads(
    Path(__file__).with_name("effect-chain-preview.schema.json").read_text(encoding="utf-8")
)


def effect_chain_output_schema():
    return deepcopy(_EFFECT_CHAIN_SCHEMA)


def effect_chain_preview_output_schema():
    return deepcopy(_EFFECT_CHAIN_PREVIEW_SCHEMA)


def global_batch_preview_output_schema():
    return deepcopy(_BATCH_PREVIEW_SCHEMA)


def _transaction_reply(status, *, required=None, optional=None):
    required = required or {}
    return {
        "type": "object",
        "properties": {"status": status, **required, **(optional or {})},
        "required": ["status", *required],
        "additionalProperties": False,
    }


def effect_chain_transaction_output_schema():
    schema = effect_chain_preview_output_schema()
    schema["title"] = "Draft effect-chain reorder transaction reply"
    schema["oneOf"][1]["properties"]["status"]["enum"].extend([
        "confirmation-declined", "invalid-request-id", "invalid-revision", "no-undo",
        "not-found", "request-id-conflict", "revision-exhausted", "rollback-incomplete",
    ])
    revision = {"type": "integer", "minimum": 1, "maximum": MAX_SAFE_INTEGER}
    schema["oneOf"].extend([
        _transaction_reply({"const": "applied"}, required={"revision": revision},
                           optional={"sync": {"const": "pending"}}),
        _transaction_reply({"const": "sync-pending"}, required={"revision": revision}),
        _transaction_reply({"const": "rolled-back"}, required={"cause": {"enum": ["topology-readback", "save-unresolved"]}}),
    ])
    return schema


def global_batch_transaction_output_schema():
    schema = global_batch_preview_output_schema()
    schema["title"] = "Draft Global Mix batch transaction reply"
    preview, status_only, sdk_error = schema["oneOf"]
    # The transaction path may deny a write at a specific instance.
    statuses = set(status_only["properties"]["status"]["enum"]) - {"denied"}
    statuses.update({
        "unsupported", "not-found", "request-id-conflict", "confirmation-declined", "no-undo",
        "revision-exhausted", "invalid-request-id", "invalid-revision", "device-state-unavailable",
    })
    status_only["properties"]["status"]["enum"] = sorted(statuses)
    revision = {"type": "integer", "minimum": 1, "maximum": MAX_SAFE_INTEGER}
    instance = {"instanceId": {"$ref": "#/$defs/id"}}
    schema["oneOf"] = [
        preview, status_only, sdk_error,
        _transaction_reply(
            {"const": "applied"},
            required={"revision": revision, "changed": {"type": "integer", "minimum": 1, "maximum": 256}},
            optional={"sync": {"const": "pending"}},
        ),
        _transaction_reply({"const": "sync-pending"}, required={"revision": revision}),
        _transaction_reply({"enum": ["denied", "device-error"]}, optional=instance),
        _transaction_reply(
            {"const": "rolled-back"}, required={"cause": {"$ref": "#/$defs/id"}}, optional=instance,
        ),
        _transaction_reply(
            {"const": "rollback-incomplete"},
            required={"unrestoredInstances": {"type": "array", "minItems": 1, "items": {"$ref": "#/$defs/id"}}},
        ),
    ]
    return schema


def global_inventory_output_schema():
    """Inline the existing catalog shape so clients need only the advertised schema."""
    schema = deepcopy(_INVENTORY_SCHEMA)
    schema["$defs"]["catalog"] = deepcopy(_REPLY_SCHEMAS["catalog"]["oneOf"][0]["properties"]["catalog"])
    return schema


def parameter_output_schemas():
    return deepcopy({
        "list-instances": _REPLY_SCHEMAS["instances"],
        "read-catalog": _REPLY_SCHEMAS["catalog"],
        "preview-change": _REPLY_SCHEMAS["preview"],
        "apply-change": _REPLY_SCHEMAS["commit"],
        "read-change-receipt": _REPLY_SCHEMAS["commit"],
        "undo-change": _REPLY_SCHEMAS["commit"],
    })
