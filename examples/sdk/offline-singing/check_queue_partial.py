"""Test only. Leave half of the PCM unread on the pipe."""
import json
import sys

stream = sys.stdin.buffer
command = json.loads(stream.readline())
line = stream.readline()
remaining = command["bytes"] - len(line)
if command["op"] == "stage" and remaining > 1 and len(stream.read(remaining // 2)) == remaining // 2:
    raise SystemExit(74)
raise SystemExit(1)
