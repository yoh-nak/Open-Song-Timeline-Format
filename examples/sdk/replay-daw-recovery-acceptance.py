# SPDX-License-Identifier: MIT
"""Replay a detached capture of Package C recovery and two saved DAW sessions."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from adoption_bundle_inventory import check_archive, check_inventory, file_identity


STEM = "OSTF-DAW-Recovery-Acceptance"
SCRIPTS = (
    "adoption_bundle_inventory.py", "replay-daw-recovery-acceptance.py", "check-retained-effect-reopen.py",
    "receive-retained-effect.py", "ostfp_handoff_preview.py", "preset_map_inputs.py",
    "check-retained-dawproject-capture.py", "check-instrument-preset-map-fallback.py",
    "check-instrument-preset-map-audio.py", "check-midi-patch-map.py",
)
NAMES = ("capture.ostfp", "capture-receipt.json", "recovery.ostfp", "recovery-receipt.json",
         "external-preset.bin", "native-recovery.json")


def python_site_for(wheel, temporary):
    site = temporary / "python-site"
    subprocess.run([
        sys.executable, "-I", "-m", "pip", "--isolated", "--disable-pip-version-check", "install",
        "--no-index", "--no-deps", "--no-compile", "--target", site, wheel,
    ], check=True, capture_output=True, timeout=120)
    return site


def measure(scripts, evidence, python_site, *, capture_paths=None, retain=None):
    capture, receipt, recovered, review, preset, native = (evidence / name for name in NAMES)
    reaper, transit = capture_paths if capture_paths is not None else (evidence / "reaper", evidence / "transit")
    env = {**os.environ, "PYTHONPATH": str(python_site), "PYTHONNOUSERSITE": "1", "PYTHONDONTWRITEBYTECODE": "1"}
    retention = ["--retain", retain] if retain is not None else []
    process = subprocess.run([
        sys.executable, "-B", scripts / "check-retained-effect-reopen.py",
        capture, receipt, reaper, transit, "--receipt-sha256", file_identity(receipt)["sha256"],
        "--required-preset-recovery", recovered, file_identity(recovered)["sha256"], review,
        file_identity(review)["sha256"], preset, "--native-recovery-report", native, file_identity(native)["sha256"],
        *retention,
    ], env=env, capture_output=True, timeout=60)
    if process.returncode:
        raise ValueError((process.stderr or process.stdout).decode("utf-8", errors="replace").strip())
    return json.loads(process.stdout)


def replay(root, archive=None, scratch=None):
    names = check_inventory(root)
    archive_identity = check_archive(archive, root, names, bundle_root=STEM + "/") if archive else None
    release = json.loads((root / "sdk-release-receipt.json").read_bytes())
    wheel_name = f"ostf_sdk_development-{release['sdkVersion']}-py3-none-any.whl"
    wheel_path = f"wheels/{wheel_name}"
    asset = release["assets"][wheel_name]
    if wheel_path not in names or file_identity(root / wheel_path) != {
        key: asset[key] for key in ("byteLength", "sha256")
    }:
        raise ValueError("The bundled wheel differs from the published release receipt.")
    expected = json.loads((root / "verified-result.json").read_bytes())
    with TemporaryDirectory(prefix="ostf-daw-recovery-replay-", dir=scratch) as temporary:
        site = python_site_for(root / wheel_path, Path(temporary))
        observed = measure(root / "examples/sdk", root / "evidence", site)
    if observed != expected or observed["nativeRecoveryEvidence"]["sdkVersion"] != release["sdkVersion"]:
        raise ValueError("The detached recovery does not reproduce the verified result.")
    result = {"filesVerified": len(names), "sdkVersion": release["sdkVersion"], "recovery": observed}
    if archive_identity is not None:
        result["archive"] = archive_identity
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="The original ZIP to compare against these extracted bytes")
    parser.add_argument("--archive-sha256", help="Previously reviewed SHA-256 of the ZIP")
    parser.add_argument("--scratch", type=Path, help="Directory for the temporary offline SDK installation")
    args = parser.parse_args()
    if (args.archive is None) != (args.archive_sha256 is None):
        parser.error("Pass the original ZIP together with its reviewed SHA-256.")
    if args.archive and (not re.fullmatch("[a-f0-9]{64}", args.archive_sha256)
                         or file_identity(args.archive)["sha256"] != args.archive_sha256):
        parser.error("The original ZIP differs from the reviewed SHA-256.")
    try:
        result = replay(Path(__file__).resolve().parents[2], args.archive, args.scratch)
    except (KeyError, OSError, TypeError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Could not replay DAW recovery evidence: {error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
