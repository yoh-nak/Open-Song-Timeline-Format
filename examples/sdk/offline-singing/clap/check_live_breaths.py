"""Pipe two dry SDK breaths to the independent CLAP host, without file I/O."""
from pathlib import Path
import runpy
import struct
import subprocess
import sys


def check(host, plugin, legacy_plugin=None):
    root = Path(__file__).resolve().parents[4]
    texture = runpy.run_path(str(root / "sdk/python/src/ostf_sdk/_breath.py"))["texture"]
    header = struct.pack("<8sIIQ", b"OSTFPCM1", 48000, 3840, 0)
    packets = b"".join(header + texture(b"air-test", 3840, .8, kind)
                       for kind in ("inhale", "exhale"))
    packets += header + texture(b"second-A", 3840, .8, "inhale")
    subprocess.run([host, plugin, "--breaths"], input=packets, check=True)
    if legacy_plugin:
        subprocess.run([host, legacy_plugin, "--legacy-breaths"], input=packets, check=True)


if __name__ == "__main__":
    check(*sys.argv[1:])
