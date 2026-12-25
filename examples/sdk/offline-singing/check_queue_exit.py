"""Test-only receiver. Exit after applying commit but before its acknowledgement."""
import runpy
import sys
from pathlib import Path

module = runpy.run_path(str(Path(__file__).with_name("receive_queued.py")))
receiver = module["QueuedReceiver"]
decide = receiver.decide


def interrupt(self, op, ticket):
    decide(self, op, ticket)
    if op == "commit" and self.current()["token"] == ticket["token"]:
        raise SystemExit(73)


receiver.decide = interrupt
module["serve"](sys.stdin.buffer, sys.argv[2:])
