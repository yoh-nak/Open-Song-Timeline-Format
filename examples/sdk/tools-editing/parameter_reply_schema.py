"""Load the language-independent schemas used by the reference transports."""

from copy import deepcopy
import json
from pathlib import Path


_REPLY_SCHEMAS = json.loads(Path(__file__).with_name("parameter-replies.schema.json").read_text(encoding="utf-8"))


def parameter_output_schemas():
    return deepcopy({
        "list-instances": _REPLY_SCHEMAS["instances"],
        "read-catalog": _REPLY_SCHEMAS["catalog"],
        "preview-change": _REPLY_SCHEMAS["preview"],
        "apply-change": _REPLY_SCHEMAS["commit"],
        "read-change-receipt": _REPLY_SCHEMAS["commit"],
        "undo-change": _REPLY_SCHEMAS["commit"],
    })
