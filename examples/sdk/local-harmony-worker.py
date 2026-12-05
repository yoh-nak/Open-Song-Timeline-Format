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
    fields = {"key", "mode", "ending", "ppq", "startTick", "ticksPerBar"}
    if (not isinstance(context, dict)
            or context.keys() not in (fields, fields | {"seed"})
            or context["mode"] not in ("major", "minor", "harmonic-minor")
            or context["ending"] not in (None, "tonic", "dominant", "plagal")):
        raise ValueError("Unsupported Harmony context.")
    seed = context.get("seed")
    if "seed" in context and (type(seed) is not int or not 0 <= seed <= 0xffffffff):
        raise ValueError("Expected an unsigned 32-bit Harmony seed.")

    degrees = {"dominant": [1, 4, 2, 5], "plagal": [1, 2, 4, 1]}.get(context["ending"], [1, 4, 2, 1])
    if seed is not None and seed % 2:
        degrees = {"dominant": [1, 2, 4, 5], "plagal": [1, 3, 4, 1]}.get(context["ending"], [1, 6, 2, 1])
    version = "1" if seed is None else "2"
    if context["mode"] == "harmonic-minor" and context["ending"] == "dominant":
        degrees[2] = 7
        version = "3"
    print(json.dumps({"version": 1, "requestId": request["requestId"], "result": {
        "engineId": "org.ostf.example.local-harmony", "engineVersion": version, "degrees": degrees,
    }}))


if __name__ == "__main__":
    main()
