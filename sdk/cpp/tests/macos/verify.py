# SPDX-License-Identifier: MIT
"""Exercise each installed layout through the host, then restore in a new process."""
from pathlib import Path
import math
import subprocess
import sys


def session(args, commands):
    result = subprocess.run(args, input=commands + "quit\n", text=True, stdout=subprocess.PIPE,
                            check=True, timeout=15)
    print(result.stdout, flush=True)
    lines = [line.split() for line in result.stdout.splitlines() if line.startswith("parameter ")]
    if not lines or lines[0][:2] != ["parameter", "ready"]:
        raise ValueError("missing descriptor")
    return lines[1:]


def value(row, verb, expected):
    if (row[:2] != ["parameter", verb] or float(row[2]) != expected
            or not math.isclose(float(row[3]), expected / 100, abs_tol=1e-6)):
        raise ValueError(f"parameter/audio mismatch: {row}")


def check(args, initial):
    before, original, edit, state, stale, undo, recovered = session(
        args, f"read\nstate\nset {initial} 25\nstate\nset {initial} 50\nset 25 {initial}\nstate\n")
    value(before, "value", initial)
    value(edit, "applied", 25)
    value(undo, "applied", initial)
    if (stale != ["parameter", "stale"] or original != recovered or original == state
            or state[:2] != ["parameter", "state"] or original[:2] != ["parameter", "state"]):
        raise ValueError("stale update, state capture or Undo failed")
    restored, edited, saved = session(args, f"restore {state[2]}\nread\nstate\n")
    if restored != ["parameter", "restored"] or saved != state:
        raise ValueError("fresh host did not recover edited state")
    value(edited, "value", 25)


if __name__ == "__main__":
    root, vst, clap = map(Path, sys.argv[1:4])
    prefix = ["arch", "-x86_64"] if sys.argv[4:] == ["--intel"] else []
    check([*prefix, vst, root / "ToolsGain.vst3"], 35)
    check([*prefix, clap, root / "PortableGain.clap", "--parameter-session"], 100)
    subprocess.run([*prefix, vst, root / "NoteInstrument.vst3", "--instrument"], check=True)
    subprocess.run([*prefix, clap, root / "SineInstrument.clap", "--sine-native"], check=True)
