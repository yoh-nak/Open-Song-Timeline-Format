"""Local request/reply transport over a host-owned pair of binary pipes."""

import json

from ostf_sdk import SdkError

from plugin_parameter_host import TARGET, TYPED_OPERATION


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


def _describe():
    methods = []
    for method, fields in FIELDS.items():
        properties = {"method": {"const": method}}
        for field in sorted(fields):
            properties[field] = {"type": "string", "minLength": 1}
        if "proposal" in properties:
            properties["proposal"]["contentMediaType"] = "application/json"
        methods.append({
            "name": method,
            "hostConfirmation": method in {"apply-change", "undo-change"},
            "inputSchema": {
                "type": "object", "properties": properties,
                "required": list(properties), "additionalProperties": False,
            },
        })
    return {
        "protocol": "ostf-tools-parameter-pipe", "revision": 1, "maxFrameBytes": MAX_FRAME_BYTES,
        "proposalCapabilities": {
            "revisions": [1],
            "operations": [{"operation": TYPED_OPERATION, "target": TARGET, "requiredHostFeatures": []}],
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


def _decode(frame):
    request = json.loads(frame.decode("utf-8"), object_pairs_hook=_object, parse_constant=_reject_constant)
    if not isinstance(request, dict) or not isinstance(request.get("method"), str):
        raise ValueError("Invalid request")
    fields = FIELDS.get(request["method"])
    if fields is None or request.keys() != fields | {"method"}:
        raise ValueError("Invalid request fields")
    if any(not isinstance(request[key], str) or not request[key] for key in fields):
        raise ValueError("All arguments must be nonempty strings")
    for key in fields:
        request[key].encode("utf-8")
    return request


def _dispatch(client, request):
    method = request["method"]
    if method == "describe":
        return _describe()
    if method == "list-instances":
        return {"instances": client.list_instances()}
    instance = request["instanceId"]
    if method == "read-catalog":
        return {"catalog": client.read_catalog(instance)}
    if method == "read-change-receipt":
        return client.read_change_receipt(instance, request["requestId"])
    if method == "undo-change":
        return client.undo_change(instance)
    proposal = request["proposal"].encode("utf-8")
    if method == "preview-change":
        return client.preview_change(instance, proposal)
    return client.apply_change(instance, proposal, request_id=request["requestId"])


def _reply(output, result):
    encoded = json.dumps(result, separators=(",", ":"), allow_nan=False).encode("ascii") + b"\n"
    if len(encoded) > MAX_FRAME_BYTES:
        encoded = b'{"status":"response-too-large"}\n'
    output.write(encoded)
    output.flush()


def serve_parameter_pipe(client, requests, replies):
    """Serve a grant-bound client on blocking, buffered binary streams."""
    try:
        while frame := requests.readline(MAX_FRAME_BYTES + 1):
            if len(frame) > MAX_FRAME_BYTES or not frame.endswith(b"\n"):
                _reply(replies, {"status": "invalid-frame"})
                return
            try:
                request = _decode(frame)
            except (ValueError, RecursionError):
                _reply(replies, {"status": "invalid-request"})
                continue
            try:
                result = _dispatch(client, request)
            except SdkError as error:
                result = {"status": "sdk-error", "code": error.diagnostic.code}
            _reply(replies, result)
    finally:
        client.close()
