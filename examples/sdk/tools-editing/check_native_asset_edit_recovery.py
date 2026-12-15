# SPDX-License-Identifier: MIT
"""Compare the relocated Package C consumer with the Tools reference host."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess
import sysconfig
from tempfile import TemporaryDirectory

from companion_edit_fixtures import PACKAGE_NOTE_SELECTION, write_required_preset_package
from host import SqliteProject, run, sdk


def check(consumer, directory):
    project = directory / "working.ostfp"
    output = directory / "output"
    output.mkdir()
    preset = directory / "preset.bin"
    wrong = directory / "wrong.bin"
    preset.write_bytes(b"synthetic preset")
    wrong.write_bytes(b"wrong preset")
    write_required_preset_package(project, preset.read_bytes())
    original = project.read_bytes()
    identity = {"byteLength": len(original), "sha256": sha256(original).hexdigest()}
    selection = {**PACKAGE_NOTE_SELECTION, "mode": "preview-apply"}
    results = {}

    def unexpected_exchange(*args):
        raise ValueError("The Tools host contacted a Tool before dependency review.")

    for label, file, code, pointer in (
        ("missing", None, "SDK.UNRESOLVED_RESOURCE", "/externalAssets/0"),
        ("mismatched", wrong, "SDK.STALE_ARTIFACT", "/externalAssets/0/sha256"),
        ("verified", preset, None, None),
    ):
        assets = {} if file is None else {"required-preset": file}
        args = [] if file is None else ["required-preset", file]
        native = json.loads(subprocess.check_output(
            [consumer, project, "--external-assets", *args], cwd=consumer.parent, timeout=30,
        ))
        host = {}
        decision = run(project, selection, output, host, SqliteProject(output),
                       exchange=unexpected_exchange, expected_sha256=identity["sha256"], asset_paths=assets)
        opening = host["opening"]
        fields = ("code", "targetId", "pointer", "cause")
        findings = [{field: entry[field] for field in fields} for entry in opening["findings"]]
        read_status = opening["operations"]["read"]["status"]
        if (native["originalIdentity"] != identity or opening["originalIdentity"] != identity
                or native["findings"] != findings or native["unresolvedOptionalAssetIds"]):
            raise ValueError(f"{label}: native and Tools findings or archive identities differ.")
        if code is None:
            if (findings or read_status != "ready" or decision != "dependency-review-required"
                    or host["diagnostic"] != "TOOLS.PROJECT_DEPENDENCIES_REQUIRE_CHECK"
                    or not host["packageDependencies"]["packageReviewRequired"]):
                raise ValueError("Verified asset did not leave the expected package review.")
        elif (len(findings) != 1 or (findings[0]["code"], findings[0]["targetId"], findings[0]["pointer"])
              != (code, "required-preset", pointer) or read_status != "blocked"
              or decision != "asset-recovery-required"):
            raise ValueError(f"{label}: expected a blocking asset diagnostic.")
        if host["undoDepth"] != [0, 0, 0] or project.read_bytes() != original or any(output.iterdir()):
            raise ValueError(f"{label}: the source, Undo history or output was modified.")
        results[label] = {"findings": findings, "read": read_status, "edit": decision}

    return {
        "platform": platform.system(), "architecture": platform.machine() or sysconfig.get_platform(),
        "sdkVersion": sdk.SDK_VERSION, "abiVersion": 1,
        "consumerSha256": sha256(consumer.read_bytes()).hexdigest(),
        "originalIdentity": identity, "cases": results,
    }


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("consumer", type=Path, help="Path to the installed Package C consumer executable.")
    args = parser.parse_args()
    with TemporaryDirectory() as directory:
        print(json.dumps(check(args.consumer.resolve(strict=True), Path(directory)), indent=2))
