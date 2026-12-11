"""Load the language-independent schemas used by the reference transports."""

from copy import deepcopy
import json
from pathlib import Path

from ostf_sdk import MAX_SAFE_INTEGER

from effect_chain_insert import FORMATS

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


def effect_removal_preview_output_schema():
    identifier = {"type": "string", "minLength": 1}
    order = {"type": "array", "maxItems": 256, "uniqueItems": True, "items": identifier}
    return {"$schema": "https://json-schema.org/draft/2020-12/schema", "oneOf": [
        _transaction_reply({"const": "checked"}, required={
            "trackId": identifier, "instanceId": identifier,
            "projectRevision": {"type": "integer", "minimum": 1, "maximum": MAX_SAFE_INTEGER},
            "before": {**order, "minItems": 1}, "after": order,
        }),
        _transaction_reply({"const": "blocked"}, required={"dependencyKinds": {
            "type": "array", "minItems": 1, "uniqueItems": True, "items": {"enum": ["automation", "sidechain"]},
        }}),
        _transaction_reply({"const": "sdk-error"}, required={"code": identifier}),
        _transaction_reply({"enum": ["unsupported", "denied", "inventory-unavailable", "stale", "wrong-target",
                                     "invalid-proposal", "invalid-request", "response-too-large"]}),
    ]}


def effect_removal_transaction_output_schema():
    schema = effect_removal_preview_output_schema()
    schema["oneOf"][3]["properties"]["status"]["enum"].extend([
        "invalid-request-id", "invalid-revision", "no-undo", "confirmation-declined",
        "not-found", "request-id-conflict", "revision-exhausted", "rollback-incomplete",
    ])
    revision = {"type": "integer", "minimum": 1, "maximum": MAX_SAFE_INTEGER}
    schema["oneOf"].extend([
        _transaction_reply({"const": "applied"}, required={"revision": revision},
                           optional={"instanceId": {"type": "string", "minLength": 1}, "sync": {"const": "pending"}}),
        _transaction_reply({"const": "sync-pending"}, required={"revision": revision}),
        _transaction_reply({"const": "rolled-back"}, required={"cause": {"enum": ["topology-readback", "save-unresolved"]}}),
    ])
    return schema


def effect_insert_output_schemas():
    common = {
        "trackId": {"$ref": "#/$defs/id"},
        "projectRevision": {"$ref": "#/$defs/revision"},
        "catalogRevision": {"$ref": "#/$defs/revision"},
    }
    definitions = {
        "id": {"type": "string", "minLength": 1},
        "revision": {"type": "integer", "minimum": 1, "maximum": MAX_SAFE_INTEGER},
        "plugin": {"type": "object", "additionalProperties": False, "required": ["format", "pluginId", "displayName"],
                   "properties": {"format": {"enum": sorted(FORMATS)}, "pluginId": {"$ref": "#/$defs/id"},
                                  "displayName": {"$ref": "#/$defs/id"}}},
    }
    errors = [
        _transaction_reply({"enum": ["unsupported", "denied", "inventory-unavailable", "catalog-unavailable",
                                     "stale", "wrong-target", "invalid-proposal", "unavailable",
                                     "invalid-request", "response-too-large"]}),
        _transaction_reply({"const": "sdk-error"}, required={"code": {"$ref": "#/$defs/id"}}),
    ]
    base = {"$schema": "https://json-schema.org/draft/2020-12/schema", "$defs": definitions}
    return (
        {**base, "oneOf": [_transaction_reply({"const": "ok"}, required={
            **common, "effects": {"type": "array", "maxItems": 256, "items": {"$ref": "#/$defs/plugin"}},
        }), *errors]},
        {**base, "oneOf": [_transaction_reply({"const": "checked"}, required={
            **common, "plugin": {"$ref": "#/$defs/plugin"},
            "afterInstanceId": {"anyOf": [{"type": "null"}, {"$ref": "#/$defs/id"}]},
            "effectIndex": {"type": "integer", "minimum": 0, "maximum": 255},
        }), *errors]},
    )


def effect_insert_transaction_output_schema():
    revision = {"type": "integer", "minimum": 1, "maximum": MAX_SAFE_INTEGER}
    return {"$schema": "https://json-schema.org/draft/2020-12/schema", "oneOf": [
        _transaction_reply({"const": "applied"}, required={"revision": revision},
                           optional={"instanceId": {"type": "string", "minLength": 1}, "sync": {"const": "pending"}}),
        _transaction_reply({"const": "sync-pending"}, required={"revision": revision}),
        _transaction_reply({"const": "rolled-back"}, required={"cause": {"enum": ["topology-readback", "save-unresolved"]}}),
        _transaction_reply({"const": "sdk-error"}, required={"code": {"type": "string", "minLength": 1}}),
        _transaction_reply({"enum": [
            "unsupported", "denied", "inventory-unavailable", "catalog-unavailable", "factory-unavailable",
            "stale", "wrong-target", "invalid-proposal", "invalid-request", "invalid-request-id",
            "invalid-revision", "unavailable", "response-too-large", "no-undo", "confirmation-declined",
            "not-found", "request-id-conflict", "revision-exhausted", "rollback-incomplete",
        ]}),
    ]}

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
