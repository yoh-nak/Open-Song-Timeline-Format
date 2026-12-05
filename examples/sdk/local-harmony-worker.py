# SPDX-License-Identifier: MIT
"""Return one four-bar Harmony suggestion to the local provider example."""

import json
import sys


def main():
    wire_limit = 4096
    message = sys.stdin.buffer.read(wire_limit + 1)
    if len(message) > wire_limit:
        raise ValueError("Harmony request exceeds its byte limit.")
    request = json.loads(message.decode("utf-8"))
    if (not isinstance(request, dict) or request.keys() != {"version", "operation", "requestId", "context"}
            or type(request["version"]) is not int or request["version"] != 1
            or request["operation"] != "harmony-degrees" or not isinstance(request["requestId"], str)):
        raise ValueError("Unsupported Harmony request.")
    context = request["context"]
    if (not isinstance(context, dict)
            or context.keys() != {"key", "mode", "ending", "ppq", "startTick", "ticksPerBar"}
            or context["mode"] not in ("major", "minor")
            or context["ending"] not in (None, "tonic", "dominant", "plagal")):
        raise ValueError("Unsupported Harmony context.")

    degrees = {"dominant": [1, 4, 2, 5], "plagal": [1, 2, 4, 1]}.get(context["ending"], [1, 4, 2, 1])
    print(json.dumps({"version": 1, "requestId": request["requestId"], "result": {
        "engineId": "org.ostf.example.local-harmony", "engineVersion": "1", "degrees": degrees,
    }}))


if __name__ == "__main__":
    main()
