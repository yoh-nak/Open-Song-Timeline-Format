"""Load the language-independent schemas used by the reference transports."""

from copy import deepcopy
import json
from pathlib import Path


_REPLY_SCHEMAS = json.loads(Path(__file__).with_name("parameter-replies.schema.json").read_text(encoding="utf-8"))
_INVENTORY_SCHEMA = json.loads(
    Path(__file__).with_name("global-mix-inventory-reply.schema.json").read_text(encoding="utf-8")
)
_BATCH_PREVIEW_SCHEMA = json.loads(
    Path(__file__).with_name("global-mix-batch-preview.schema.json").read_text(encoding="utf-8")
)


def global_batch_preview_output_schema():
    return deepcopy(_BATCH_PREVIEW_SCHEMA)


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
