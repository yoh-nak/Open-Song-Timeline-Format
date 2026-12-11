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


def main(mode, marker=None):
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
    explicit_shutdown = mode in {"ack-propose", "decline", "wrong-shutdown-id", "rejected-shutdown", "stall-shutdown"}
    if explicit_shutdown:
        payload["shutdownAcknowledgement"] = True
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
    if marker is not None:
        marker.with_name("initialize.json").write_text(
            json.dumps({"request": request, "response": response}), encoding="utf-8",
        )
    send_message(outgoing, response)

    if explicit_shutdown or mode in {"propose", "wrong-proposal-id", "exit-proposal",
                                     "truncate-proposal", "exit-after-proposal"}:
        message = read_message(incoming)
        assert message.keys() == {"id", "method", "params"} and message["method"] == "propose"
        proposal = message["params"]["request"]
        settings = message["params"]["settings"]
        assert settings["schema"] == "velocity-style/1" and settings["value"]["delta"] == 10
        assert proposal.keys() == {"revision", "operation", "target", "input"}
        assert (proposal["revision"], proposal["operation"], proposal["target"]) == (1, "edit-note-velocity", "note-selection")
        assert [row["noteId"] for row in proposal["input"]] == ["lite.note.2.1", "lite.note.2.2"]
        note = proposal["input"][0]
        if mode == "exit-proposal":
            return 7
        if mode == "truncate-proposal":
            outgoing.write((128).to_bytes(4, "big") + b'{"id":"r2"')
            outgoing.flush()
            return 7
        reply = {"id": message["id"], "status": "declined"} if mode == "decline" else {
            "id": "another-request" if mode == "wrong-proposal-id" else message["id"],
            "status": "proposal",
            "result": [{**note, "after": note["before"] - settings["value"]["delta"]}],
        }
        send_message(outgoing, reply)
    if explicit_shutdown:
        request = read_message(incoming)
        assert isinstance(request["id"], str) and request["id"]
        assert request == {"id": request["id"], "method": "shutdown", "params": {}}
        if mode == "stall-shutdown":
            time.sleep(30)
        response = {
            "id": request["id"] + "-wrong" if mode == "wrong-shutdown-id" else request["id"],
            "status": "error" if mode == "rejected-shutdown" else "ok",
        }
        if marker is not None:
            marker.with_name("shutdown.json").write_text(
                json.dumps({"request": request, "response": response}), encoding="utf-8",
            )
        send_message(outgoing, response)
    assert incoming.read(1) == b"", "fixture received another unexpected request"
    return 7 if mode == "exit-after-proposal" else 0


if __name__ == "__main__":
    launch_marker = Path(sys.argv[2]) if len(sys.argv) == 3 else None
    if launch_marker is not None:
        launch_marker.touch()
    sys.exit(main(sys.argv[1], launch_marker))
