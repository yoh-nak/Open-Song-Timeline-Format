"""Describe the structure of an authorized catalog reply for tool clients."""

from ostf_sdk import MAX_SAFE_INTEGER


def _object(required, optional=None):
    return {
        "type": "object", "properties": {**required, **(optional or {})},
        "required": list(required), "additionalProperties": False,
    }


def catalog_output_schema():
    text = {"type": "string", "minLength": 1}
    number = {"type": "number"}
    boolean = {"type": "boolean"}
    revision = {"type": "integer", "minimum": 1, "maximum": MAX_SAFE_INTEGER}
    common = {"id": text, "name": text,
              "access": _object(dict.fromkeys(("read", "write", "automate", "modulate"), boolean))}
    optional = {"description": text, "semantic": _object({
        "id": text, "source": {"enum": ["vendor", "adapter", "host"]},
    })}
    variants = []
    for kind, value, fields, extra in (
        ("number", number, {"unit": text, "minimum": number, "maximum": number}, {"conversion": _object({
            "kind": {"const": "linear"}, "nativeUnit": text, "nativeMinimum": number, "nativeMaximum": number,
        })}),
        ("boolean", boolean, {}, {}),
        ("choice", text, {"choices": {"type": "array", "minItems": 1,
                                      "items": _object({"id": text, "label": text})}}, {}),
    ):
        variants.append({
            **_object({**common, "type": {"const": kind}, **fields}, {**optional, "value": value, **extra}),
            "if": {"properties": {"access": {"properties": {"read": {"const": True}}}}},
            "then": {"required": ["value"]},
            "else": {"not": {"required": ["value"]}},
        })
    catalog = _object({
        "revision": {"const": 1}, "projectId": text, "instanceId": text,
        "projectRevision": revision, "catalogRevision": revision,
        "plugin": _object({"format": text, "pluginId": text}),
        "parameters": {"type": "array", "items": {"oneOf": variants}},
    })
    return {"type": "object", "oneOf": [
        _object({"catalog": {"oneOf": [catalog, {"type": "null"}]}}),
        {"properties": {"status": text}, "required": ["status"], "not": {"required": ["catalog"]}},
    ]}
