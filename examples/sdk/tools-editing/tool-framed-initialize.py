"""Independent child Tool fixture for the draft initialization exchange."""

import json
import sys
import time


def main(mode):
    incoming, outgoing = sys.stdin.buffer, sys.stdout.buffer
    size = int.from_bytes(incoming.read(4), "big")
    assert 0 < size < 65536
    request = json.loads(incoming.read(size))
    assert request.keys() == {"id", "method", "params"} and request["method"] == "initialize"
    params = request["params"]
    assert params.keys() == {"transportVersion", "hostRevisions", "hostOperations", "hostFeatures"}
    assert params["transportVersion"] == 1 and 1 in params["hostRevisions"]
    assert {"operation": "edit-note-velocity", "target": "note-selection"} in params["hostOperations"]
    assert "edit-transaction" in params["hostFeatures"]

    payload = {
        "transportVersion": 1, "toolId": "org.example.velocity", "version": "1.2.0",
        "capabilities": {
            "revisions": [1], "operations": [
                {"operation": "edit-note-velocity", "target": "note-selection",
                 "requiredHostFeatures": ["edit-transaction"]},
            ],
        },
        "settingsSchemas": ["velocity-style/1"],
    }
    response = {"id": request["id"], "status": "ok", "result": payload}
    if mode == "wrong-id":
        response["id"] = "another-request"
    elif mode == "wrong-tool":
        payload["toolId"] = "org.example.other"
    elif mode == "wrong-package":
        payload["version"] = "1.2.0+different"
    elif mode == "wrong-transport":
        payload["transportVersion"] = 2
    elif mode == "expanded-capabilities":
        payload["capabilities"]["revisions"] = [1, 99]
    elif mode == "withdrawn-operation":
        payload["capabilities"]["operations"] = []
    elif mode == "unknown-settings-schema":
        payload["settingsSchemas"].append("velocity-style/2")
    elif mode == "missing-settings-schema":
        payload["settingsSchemas"] = []
    elif mode == "rejected":
        response = {"id": request["id"], "status": "error", "error": {"code": "host-unavailable"}}
    elif mode == "stall":
        time.sleep(30)
    body = json.dumps(response).encode("utf-8")
    frame = len(body).to_bytes(4, "big") + body
    for part in (frame[:2], frame[2:7], frame[7:]):
        outgoing.write(part)
        outgoing.flush()
        time.sleep(0.01)
    assert incoming.read(1) == b"", "initialization test must not send project data or a proposal"


if __name__ == "__main__":
    main(sys.argv[1])
