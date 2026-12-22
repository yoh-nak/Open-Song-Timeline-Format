# SPDX-License-Identifier: MIT
"""Capture and independently replay the native Mac gain configurations."""
from pathlib import Path
import subprocess
import sys


def verify(build, destination, commit):
    here = Path(__file__).resolve().parent
    checker = [sys.executable, here / "check_parameter_checkpoint.py"]
    vst = [build / "ostf_mac_host", build / "plugins/ToolsGain.vst3"]
    clap = [build / "clap/portable_dsp_clap_test", build / "plugins/PortableGain.clap"]
    destination.mkdir(parents=True, exist_ok=False)
    for fixture, devices in (("vst3-pair", [vst]), ("vst3-clap", [vst, clap]), ("clap-pair", [clap])):
        adapter = here / (fixture.replace("-", "_") + "_checkpoint_adapter.py")
        evidence = destination / (fixture + ".json")
        checks = ["--require-saved-ostfp", "--require-device-bindings", "--require-instance-scope",
                  "--require-device-isolation", "--source-commit", commit, "--artifacts", destination / fixture]
        for probe, bundle in devices:
            kind = bundle.suffix[1:]
            checks.extend(["--identify", kind + "-probe", probe,
                           "--identify", kind + "-module", bundle / "Contents/MacOS" / bundle.stem,
                           "--identify", kind + "-plist", bundle / "Contents/Info.plist"])
        subprocess.run([*checker, "--" + fixture + "-fixture", *checks, "--evidence", evidence,
                        "--host-build", "macOS Universal 2 reference " + fixture,
                        "--host-adapter", sys.executable, adapter, *[p for pair in devices for p in pair]],
                       check=True, timeout=120)
        subprocess.run([*checker, "--verify-evidence", evidence, "--expect-fixture", fixture, *checks],
                       check=True, timeout=60)
        print(f"{fixture}: verified saved OSTFP, bindings, per-instance PCM and device isolation", flush=True)


if __name__ == "__main__":
    verify(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3])
