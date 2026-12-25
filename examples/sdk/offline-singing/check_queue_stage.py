"""Test only. Lose the stage reply after validating and storing all planes."""
import json
import runpy
import sys
from pathlib import Path

receiver = runpy.run_path(str(Path(__file__).with_name("receive_queued.py")))["QueuedReceiver"]
stream = sys.stdin.buffer
command = json.loads(stream.readline())
if command["op"] == "stage":
    receiver(sys.argv[2:]).stage(stream.read(command["bytes"]))
    raise SystemExit(75)
raise SystemExit(1)
