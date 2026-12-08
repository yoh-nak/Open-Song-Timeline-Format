"""Independent child Tool fixture for the draft initialization exchange."""

import json
from pathlib import Path
import sys
import time


def read_message(incoming):
    size = int.from_bytes(incoming.read(4), "big")
    assert 0 < size < 65536
    return json.loads(incoming.read(size))


def send_message(outgoing, response):
    body = json.dumps(response).encode("utf-8")
    frame = len(body).to_bytes(4, "big") + body
    for part in (frame[:2], frame[2:7], frame[7:]):
        outgoing.write(part)
        outgoing.flush()
        time.sleep(0.01)


def main(mode):
    incoming, outgoing = sys.stdin.buffer, sys.stdout.buffer
    request = read_message(incoming)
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
    send_message(outgoing, response)

    if mode in {"propose", "decline", "wrong-proposal-id"}:
        message = read_message(incoming)
        assert message.keys() == {"id", "method", "params"} and message["method"] == "propose"
        proposal = message["params"]["request"]
        settings = message["params"]["settings"]
        assert settings["schema"] == "velocity-style/1" and settings["value"]["delta"] == 10
        assert proposal.keys() == {"revision", "operation", "target", "input"}
        assert (proposal["revision"], proposal["operation"], proposal["target"]) == (1, "edit-note-velocity", "note-selection")
        assert [row["noteId"] for row in proposal["input"]] == ["lite.note.2.1", "lite.note.2.2"]
        note = proposal["input"][0]
        reply = {"id": message["id"], "status": "declined"} if mode == "decline" else {
            "id": message["id"] if mode == "propose" else "another-request",
            "status": "proposal",
            "result": [{**note, "after": note["before"] - settings["value"]["delta"]}],
        }
        send_message(outgoing, reply)
    assert incoming.read(1) == b"", "fixture received another unexpected request"


if __name__ == "__main__":
    if len(sys.argv) == 3:
        Path(sys.argv[2]).touch()
    main(sys.argv[1])
