# SPDX-License-Identifier: MIT
"""Retain and replay an audited Project Sync capture without executing its binaries."""

from argparse import ArgumentParser
import json
from pathlib import Path
from re import fullmatch

from check import is_regular_evidence_file
from check_project_sync import (
    FIXTURE, VST3_WIRE, check_host_transactions, load_evidence_json, package_names,
    read_exports, require, sha256, verify_evidence,
)

REPORT = "report.json"
EXPORTS = "exports"
HOST_LOG = "host-transactions.json"


def read_report(path):
    with path.open("rb") as source:
        content = source.read(1_000_001)
    require(len(content) <= 1_000_000, "Project Sync report exceeds the evidence limit")
    return content


def replay(report_path, directory, log_path, *, retain=None, source_commit=None):
    content = read_report(report_path)
    report = load_evidence_json(content, "Project Sync report")
    require(isinstance(report, dict), "Expected a Project Sync report object")
    host = report.get("hostBuild")
    require(isinstance(host, str) and bool(host.strip()), "Expected the recorded host build")
    for key in ("hostExecutableSha256", "hostTransactionLogSha256"):
        value = report.get(key)
        require(isinstance(value, str) and fullmatch(r"[0-9a-f]{64}", value),
                f"Expected recorded {key}")

    checks = {"require_native_wire": True, "require_storage_revisions": True}
    for name in ("project-sync.json", *package_names(5), *VST3_WIRE):
        path = directory / name
        require(is_regular_evidence_file(path),
                f"Expected an ordinary evidence file for {name}.")
    exports = read_exports(directory, **checks)
    verify_evidence(report, exports, FIXTURE.read_bytes(), source_commit=source_commit, **checks)
    trace = report["trace"]
    audit = check_host_transactions(log_path, host, trace, report["hostTransactionLogSha256"])
    require(report.get("hostTransactionAudit") == audit, "DAW transaction audit differs from the recorded report")
    if retain is not None:
        # Copy exactly the exports already checked. Recheck the log snapshot before writing.
        with log_path.open("rb") as source:
            log = source.read(65_537)
        require(sha256(log) == report["hostTransactionLogSha256"], "The transaction log changed during retention")
        retain.mkdir(parents=True)
        (retain / EXPORTS).mkdir()
        (retain / REPORT).write_bytes(content)
        (retain / HOST_LOG).write_bytes(log)
        for name, data in exports.items():
            (retain / EXPORTS / name).write_bytes(data)
    return {
        "evidenceScope": "recorded-project-sync-wire-and-host-transactions",
        "hostBuild": host,
        "recordedHostExecutableSha256": report["hostExecutableSha256"],
        "captureMode": report.get("captureMode", "adapter-run"),
        "sourceCommit": report.get("sourceCommit"),
        "traceVersion": trace["traceVersion"],
        "stages": len(trace["stages"]),
        "packages": len(package_names(trace["traceVersion"])),
        "hostTransactionEvents": audit["eventsChecked"],
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("exports", type=Path)
    parser.add_argument("host_log", type=Path)
    parser.add_argument("--retain", type=Path, help="New directory for the checked files")
    parser.add_argument("--source-commit", help="Require the recorded Git commit and Project Sync checker SHA-256")
    args = parser.parse_args()
    if args.source_commit is not None and not fullmatch(r"[0-9a-f]{40}", args.source_commit):
        parser.error("--source-commit requires a 40-digit lowercase Git SHA.")
    try:
        if args.retain is not None:
            require(not args.retain.exists(), "Expected a new retention directory")
        result = replay(args.report.resolve(strict=True), args.exports.resolve(strict=True),
                        args.host_log.resolve(strict=True), retain=args.retain, source_commit=args.source_commit)
    except (ValueError, KeyError, OSError) as error:
        parser.exit(1, f"Could not replay the Project Sync capture: {error}\n")
    print(json.dumps(result, ensure_ascii=True))


if __name__ == "__main__":
    main()
