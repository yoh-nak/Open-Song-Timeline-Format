# SPDX-License-Identifier: MIT
"""Exercise the public Python package independently of the repository."""
import inspect
import sys
from pathlib import Path

import ostf_sdk
from ostf_sdk.tools import negotiate_draft_tool


def check():
    if negotiate_draft_tool is not ostf_sdk.negotiate_draft_tool:
        raise AssertionError("root and tools imports differ")
    if tuple(inspect.signature(negotiate_draft_tool).parameters) != ("host", "tool", "target", "features"):
        raise AssertionError("incompatible keyword signature")
    if len(sys.argv) == 2 and not Path(ostf_sdk.__file__).resolve().is_relative_to(Path(sys.argv[1]).resolve()):
        raise AssertionError("expected an isolated wheel installation")

    def row(name, *required, target="track-range"):
        return dict(operation=name, target=target, requiredHostFeatures=required)

    names = ("start", "stop", "track-output", "apply", "undo")
    offered = [row("foreign"), row("listen", "missing"), row("add-take", "apply", "undo"),
               row("listen", *names[:3]), row("add-take", "apply", "undo"), row("unknown")]
    supported = [row("listen"), row("add-take"), row("foreign", target="clip")]
    cases = 0
    for h in range(8):
        host = dict(revisions=[n for n in (1, 3, 2) if h & (1 << (n - 1))], operations=supported)
        for t in range(8):
            tool = dict(revisions=[n for n in (3, 2, 1, 2) if t & (1 << (n - 1))], operations=offered)
            for mask in range(32):
                revision = (h & t).bit_length()
                ops = []
                if mask & 24 == 24:
                    ops.append("add-take")
                if mask & 7 == 7:
                    ops.append("listen")
                expected = dict(revision=revision, operations=ops) if revision and ops else None
                available = [n for i, n in enumerate(names) if mask & (1 << i)]
                result = negotiate_draft_tool(host=host, tool=tool, target="track-range", features=available)
                if result != expected:
                    raise AssertionError((h, t, mask, result, expected))
                if result is not None:
                    result["operations"].clear()
                    if negotiate_draft_tool(host, tool, "track-range", frozenset(available)) != expected:
                        raise AssertionError("shared result or mutated input")
                cases += 1
    print(f"{cases} Python negotiation combinations passed")


if __name__ == "__main__":
    check()
