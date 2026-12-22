"""Run one built Rust consumer against distinct Package C DLL builds."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("consumer", type=Path)
    parser.add_argument("archive", type=Path, help="portable-linear-required-preset.ostfp")
    parser.add_argument("preset", type=Path, help="external-preset.bin")
    parser.add_argument("libraries", type=Path, nargs="+")
    parser.add_argument("--wrong-abi", type=Path, help="test DLL returning ABI 2")
    parser.add_argument("--missing-export", type=Path, help="older ABI 1 DLL without a required export")
    args = parser.parse_args()
    if len({digest(path) for path in args.libraries}) < 2:
        parser.error("Provide at least two distinct ABI 1 DLL builds.")

    executable = args.consumer.resolve()
    original_exe = digest(executable)
    archive_pin = digest(args.archive)
    identity = {"sha256": archive_pin, "byteLength": args.archive.stat().st_size}
    preset_identity = {"sha256": digest(args.preset), "byteLength": args.preset.stat().st_size}

    def run(library, pin, *assets, check=True):
        result = subprocess.run([executable, library.resolve(), args.archive.resolve(), pin, *assets],
                                capture_output=True, timeout=30)
        if check and result.returncode:
            raise AssertionError(f"{library}: {result.stderr.decode(errors='replace')}")
        return result

    for library in args.libraries:
        missing = json.loads(run(library, archive_pin).stdout)
        assert missing["version"] == missing["packageAbiVersion"] == 1
        assert missing["originalIdentity"] == identity
        assert missing["operations"]["read"]["status"] == "blocked"
        assert any(row.get("targetId") == "required-preset" for row in missing["findings"])

        recovered = json.loads(run(library, archive_pin, "required-preset", args.preset.resolve()).stdout)
        assert recovered["originalIdentity"] == identity
        assert recovered["operations"]["readScore"] == {
            "status": "ready", "reason": "bounded-score-overview",
        }
        assert recovered["operations"]["read"] == {
            "status": "requires-check", "reason": "edition-companion-validation-required",
        }
        preset, = recovered["verifiedExternalAssets"]
        assert (preset["id"], preset["identity"]) == ("required-preset", preset_identity)

        # The nonexistent path proves a stale pin is refused before host asset I/O.
        wrong_pin = "f" * 64 if archive_pin == "0" * 64 else "0" * 64
        stale = json.loads(run(library, wrong_pin, "required-preset", Path("absent.preset")).stdout)
        assert stale["originalIdentity"] == identity
        assert stale["operations"]["preserve"]["status"] == "ready"
        assert stale["operations"]["read"]["reason"] == "archive-review-required"
        assert stale["findings"][0]["code"] == "SDK.STALE_ARTIFACT"
        assert "verifiedExternalAssets" not in stale
        assert digest(executable) == original_exe
        print(f"{library.name} {digest(library)}: missing, recovered and stale passed")

    if args.wrong_abi:
        refused = run(args.wrong_abi, archive_pin, check=False)
        assert refused.returncode == 1 and not refused.stdout
        assert b"expected Package C ABI 1, found 2" in refused.stderr
        print("ABI 2 refused before v1 symbol lookup")
    if args.missing_export:
        refused = run(args.missing_export, archive_pin, check=False)
        assert refused.returncode == 1 and not refused.stdout
        assert b"Package C export ostf_package_" in refused.stderr
        print("ABI 1 DLL missing a required export refused")
    assert digest(args.archive) == archive_pin and digest(args.preset) == preset_identity["sha256"]


if __name__ == "__main__":
    main()
