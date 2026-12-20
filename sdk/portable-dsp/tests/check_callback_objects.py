# SPDX-License-Identifier: MIT
"""Static check for Windows x64 LLVM-MinGW Release callback objects, not a scheduler test."""
from pathlib import Path
import re
import subprocess
import sys


def output(*args):
    return subprocess.check_output(args, text=True)


def audit(symbols, code):
    unknown = symbols - {"log10", "memcpy", "memset"}
    if unknown:
        raise ValueError(f"Unreviewed external calls: {sorted(unknown)}")
    if re.search(r"\b(?:callq?|jmpq?)\s+\*|\b(?:pause|syscall|sysenter|lock|mwait)\b", code):
        raise ValueError("Indirect transfer, syscall or synchronization instruction")


if __name__ == "__main__":
    for symbols, code in [({"Sleep"}, ""), ({"malloc"}, ""), (set(), "callq *%rax")]:
        try:
            audit(symbols, code)
        except ValueError:
            continue
        raise RuntimeError("Negative control escaped audit")
    root = Path(sys.argv[1]) / "CMakeFiles"
    objects = [root / "portable_dsp.dir/src/gain.cpp.obj",
               root / "portable_dsp_prepared_heap_tests.dir/tests/playback_callbacks.cpp.obj"]
    undefined, defined = set(), set()
    for obj in objects:
        for line in output("llvm-nm", obj).splitlines():
            fields = line.split()
            if len(fields) >= 2 and fields[-2] == "U":
                undefined.add(fields[-1])
            if len(fields) >= 2 and fields[-2] == "T":
                defined.add(fields[-1])
        code = output("llvm-objdump", "-d", obj)
        if "coff-x86-64" not in code:
            raise ValueError("Expected LLVM-MinGW x64 COFF")
        audit(set(), code)
    if not all(any(name in s for s in defined) for name in ("gain_callback", "meter_callback", "GainSmoother")):
        raise ValueError("Missing callback code")
    audit(undefined - defined, "")
    print("Reviewed callback externals:", sorted(undefined - defined))
