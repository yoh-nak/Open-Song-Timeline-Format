# SPDX-License-Identifier: MIT
"""Run the same independent acceptance against an instantiated Mac VST3 Tool."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

import consumer
from session import EDIT, LISTEN, Session


class NativeTool:
    def __init__(self, test):
        self.host = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        test.addCleanup(self.close)
        self.description = self.read()

    def read(self):
        line = self.host.stdout.readline(65538)
        if not line.endswith(b"\n") or len(line) > 65537:
            raise ValueError("missing or oversized VST3 response")
        return line[:-1]

    def describe(self):
        return self.description

    def propose(self, wire):
        if b"\n" in wire or len(wire) > 65536:
            raise ValueError("expected compact Tools request")
        self.host.stdin.write(wire + b"\n")
        self.host.stdin.flush()
        return self.read()

    def close(self):
        try:
            self.host.stdin.write(b"quit\n")
            self.host.stdin.close()
            if self.host.wait(timeout=10):
                raise RuntimeError("VST3 termination failed")
        finally:
            if self.host.poll() is None:
                self.host.kill()
                self.host.wait()
            self.host.stdout.close()


class NativeAcceptance(consumer.Acceptance):
    def setUp(self):
        super().setUp()
        self.tool = NativeTool(self)
        self.session = Session(self.host, self.tool)

    def test_native_refusal(self):
        context = dict(trackId="melody", revision=7, startTick=0, endTick=961)
        request = dict(operation=LISTEN, target="track-tick-range", revision=1, input=context)
        for change in (dict(revision=True), dict(target="other"), dict(operation=EDIT),
                       dict(input=dict(context, startTick=960)), dict(input=dict(context, endTick=False))):
            self.assertEqual(self.tool.propose(json.dumps(dict(request, **change)).encode()), b"declined")
        proposal = json.loads(self.tool.propose(json.dumps(request).encode()))
        self.assertEqual([note["duration"] for note in proposal["notes"]], [480, 481])


if __name__ == "__main__":
    root = Path(sys.argv[1]).resolve()
    prefix = ["arch", "-x86_64"] if sys.argv[2:] == ["--intel"] else []
    command = [*prefix, root / "ostf_mac_host", root / "plugins/ToolsGain.vst3", "--midi-session"]
    unittest.main(argv=sys.argv[:1], verbosity=2)
