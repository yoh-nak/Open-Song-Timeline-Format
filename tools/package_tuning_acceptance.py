#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Package a verified Score Tuning capture with its offline replay tools."""

from argparse import ArgumentParser
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from package_source import ROOT, write_verified_source_zip

SCRIPTS = (
    "check-clap-score-tuning.py",
    "prepare-vst3-score-tuning.py",
    "replay-vst3-score-tuning.py",
    "tools-editing/check_stacked_note_daw.py",
    "tools-editing/check_vst3_address_fallback.py",
    "tools-editing/check_vst3_native_identity.py",
    "tools-editing/check_vst3_note_trace.py",
    "tools-editing/check_sidechain_daw_wave.py",
    "tools-editing/check_clap_sidechain_evidence.py",
    "tools-editing/preflight_editing_profile.py",
    "tools-editing/native_plugin_state_package.py",
)
STEM = "OSTF-Tuning-Acceptance"


def package(pair, clap, wheel, receipt, output):
    scripts = ROOT / "examples/sdk"
    receipt_bytes = receipt.read_bytes()
    record = json.loads(receipt_bytes)
    wheel_bytes = wheel.read_bytes()
    asset = record["assets"][wheel.name]
    if (wheel.suffix != ".whl" or len(wheel_bytes) != asset["byteLength"]
            or sha256(wheel_bytes).hexdigest() != asset["sha256"]):
        raise ValueError("The wheel differs from its published release receipt.")

    with TemporaryDirectory(prefix="ostf-tuning-", dir=output.parent) as temporary:
        work = Path(temporary)
        python_site = work / "python-site"
        # Install the exact bytes checked above, even if the original input changes.
        pinned_wheel = work / wheel.name
        pinned_wheel.write_bytes(wheel_bytes)
        subprocess.run([sys.executable, "-m", "pip", "--isolated", "--disable-pip-version-check", "install",
                        "--no-index", "--no-deps", "--no-compile", "--target", str(python_site), str(pinned_wheel)],
                       check=True, timeout=120, stdout=subprocess.PIPE)
        env = dict(os.environ, PYTHONPATH=str(python_site), OSTF_TEST_INSTALLED_PYTHON=str(python_site))
        inputs = work / "evidence"
        inputs.mkdir()
        # The two checkers retain only their known capture inputs.
        subprocess.run([sys.executable, "-B", str(scripts / "replay-vst3-score-tuning.py"), str(pair),
                        "--pair", "--retain", str(inputs / "pair")],
                       check=True, env=env, timeout=30, stdout=subprocess.PIPE)
        replay = subprocess.run([sys.executable, "-B", str(scripts / "check-clap-score-tuning.py"),
                                 str(inputs / "pair"), "--verify", str(clap), "--retain", str(inputs / "clap")],
                                check=True, env=env, timeout=30, stdout=subprocess.PIPE)
        report = json.loads(replay.stdout)
        if report["sdkVersion"] != record["sdkVersion"]:
            raise ValueError("The replay did not use the SDK version recorded in the release receipt.")
        members = {path.relative_to(work).as_posix(): path.read_bytes()
                   for path in inputs.rglob("*") if path.is_file()}
    members.update({f"examples/sdk/{name}": (scripts / name).read_bytes() for name in SCRIPTS})
    members.update({"LICENSE": (ROOT / "LICENSE").read_bytes(),
                    "LICENSE-CODE": (ROOT / "LICENSE-CODE").read_bytes(),
                    "sdk-release-receipt.json": receipt_bytes,
                    f"wheels/{wheel.name}": wheel_bytes,
                    "verified-result.json": (json.dumps(report, indent=2) + "\n").encode("utf-8")})
    members["README.md"] = f"""# OSTF Tuning acceptance example

This is a development evidence bundle for SDK {record["sdkVersion"]} and OSTF {record["specificationVersion"]}.
It includes the published Python wheel and the saved captures and replay scripts used to verify this example.
The saved projects are test inputs. Replay reads their bytes and traces without loading the DAWs or plug-ins.

From this directory, activate a clean Python virtual environment and run:

```sh
python -m pip install --no-index --no-deps wheels/{wheel.name}
python -B examples/sdk/replay-vst3-score-tuning.py evidence/pair --pair
python -B examples/sdk/check-clap-score-tuning.py evidence/pair --verify evidence/clap
```

The final command rechecks the retained comparison. The bundled `verified-result.json` records the expected result.
The capture covers a shared reference adapter's Tuning and its PCM. The project files are retained for provenance.
`SHA256SUMS.txt` lists the files and wheel included in the archive.
See the wheel's license notices and the included OSTF document and code licenses.
""".encode("utf-8")
    members["SHA256SUMS.txt"] = "".join(f"{sha256(data).hexdigest()}  {name}\n"
                                         for name, data in sorted(members.items())).encode("utf-8")
    write_verified_source_zip(output, STEM, members, dict.fromkeys(members, 0o100644), sorted(members))
    return {"files": len(members), "sdkVersion": record["sdkVersion"], "specificationVersion": record["specificationVersion"],
            "filename": output.name, "sha256": sha256(output.read_bytes()).hexdigest()}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("pair", type=Path, help="Paired saved Score Tuning evidence")
    parser.add_argument("clap", type=Path, help="Direct CLAP score comparison")
    parser.add_argument("wheel", type=Path, help="Official SDK wheel for offline replay")
    parser.add_argument("receipt", type=Path, help="Published SDK release receipt")
    parser.add_argument("output", type=Path, help="New ZIP to write")
    args = parser.parse_args()
    try:
        result = package(args.pair.resolve(strict=True), args.clap.resolve(strict=True), args.wheel, args.receipt,
                         args.output.resolve())
    except (KeyError, OSError, TypeError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Could not package Tuning evidence: {error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
