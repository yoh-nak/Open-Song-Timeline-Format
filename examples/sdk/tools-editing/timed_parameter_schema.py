"""Describe structured replies for the optional reference timing methods."""

from ostf_sdk import MAX_SAFE_INTEGER

from block_automation_host import AUTOMATION, LINEAR_RAMP, TARGET


def _object(properties, *, closed=True):
    return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": not closed}


def timed_output_schemas():
    text = {"type": "string", "minLength": 1}
    positive = {"type": "integer", "minimum": 1, "maximum": MAX_SAFE_INTEGER}
    audio = _object({
        "sampleRate": positive, "frameCount": positive, "channelCount": positive,
        "layout": {"enum": ["planar", "interleaved"]},
    })
    offer = _object({
        "operation": {"enum": [AUTOMATION, LINEAR_RAMP]},
        "target": {"const": TARGET},
        "revision": {"const": 1},
        "requiredHostFeatures": {"type": "array", "items": text, "minItems": 1},
        "projectId": text, "instanceId": text, "projectRevision": positive, "catalogRevision": positive,
        "block": _object({"id": text, "frameCount": positive, "sampleRate": positive}),
        "audioFormat": audio,
        "parameterIds": {"type": "array", "items": text, "minItems": 1, "uniqueItems": True},
        "maxPoints": positive,
    })
    # A native adapter may add observations such as the held gain to a render reply.
    rendered = _object({
        "status": {"const": "rendered"}, "audioFormat": audio,
        "samples": {"type": "array", "items": {"type": "number"}, "minItems": 1},
    }, closed=False)
    failure = _object({"status": {**text, "not": {"const": "rendered"}}}, closed=False)
    found = _object({"offer": {"oneOf": [{"type": "null"}, offer]}})
    return {
        "read-timed-offer": {"type": "object", "oneOf": [found, failure]},
        "preview-timed-render": failure,
        "render-timed": {"type": "object", "oneOf": [rendered, failure]},
    }
