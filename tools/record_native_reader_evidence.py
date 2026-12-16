"""Record native reader checks independently of SDK distribution and DAW evidence."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import platform
import re
from shutil import copyfile
import subprocess


FORMAT = "OSTF-Native-Reader-Evidence-1"
READER_BINARIES = {
    "cpp": ("check_recording", "selection_frames", "inspect_ostfp_read_only"),
    "rust": ("check_recording", "selection_time", "song_summary"),
}
INSTALLED_CONSUMER_LOG = "cpp-installed.log"
INSTALLED_CONSUMER_RESULT = "Installed C++ reader matched the expected OSTFP and Core versions and title."
RUST_PACKAGE_LOG = "rust-package.log"
RUST_PACKAGE_RESULT = "Detached Rust consumer read the expected title and track from the local Cargo package."
STANDALONE_CONSUMER_RESULT = "Standalone consumer matched exact sample frames and the saved resource identity."
PACKAGE_C_REPORT = "package-c-replay.json"
PACKAGE_C_TOOLS_REPORT = "package-c-tools-recovery.json"
PACKAGE_C_REVIEWED_OPENING_REPORT = "package-c-reviewed-opening.json"
PACKAGE_C_FIXTURES = {"required-assets.ostfp", "handoff.ostfp", "external-preset.bin", "external-audio.wav"}


def identity(source):
    return {"byteLength": len(source), "sha256": sha256(source).hexdigest()}


def successful_tests(log, filename):
    results = re.findall(r"^test result: ok\. (\d+) passed; 0 failed; (\d+) ignored;", log, re.MULTILINE)
    if not results or "test result: FAILED" in log or sum(int(passed) for passed, _ in results) == 0:
        raise ValueError(f"{filename}: expected successful Rust tests")
    return {"passed": sum(int(passed) for passed, _ in results),
            "ignored": sum(int(ignored) for _, ignored in results)}


def shared_cases(log, filename):
    counts = {}
    for name, pattern in (
        ("resourceCases", r"^Standalone resource checks passed: (\d+) cases\.$"),
        ("sourceFrameCases", r"^\S+?: (\d+) source-clock selections and refusals passed$"),
    ):
        matches = re.findall(pattern, log, re.MULTILINE)
        if len(matches) != 1 or int(matches[0]) == 0:
            raise ValueError(f"{filename}: expected one positive result for {name}")
        counts[name] = int(matches[0])
    return counts


def measure(directory, paths, system, *, require_installed_consumer=False, require_rust_crate=False,
            require_package_c=False):
    logs = {}

    def read(name):
        source = (directory / name).read_bytes()
        logs[name] = identity(source)
        return source.decode("utf-8-sig").replace("\r\n", "\n")

    rust_unit = successful_tests(read("rust-unit.log"), "rust-unit.log")
    rust_fixtures = successful_tests(read("rust-fixtures.log"), "rust-fixtures.log")
    if rust_fixtures["ignored"] or rust_unit["ignored"] != rust_fixtures["passed"]:
        raise ValueError("The Rust fixture run did not exercise every ignored test.")
    rust_reader_log = read("rust-readers.log")
    rust_cases = shared_cases(rust_reader_log, "rust-readers.log")
    cpp_cases = shared_cases(read("cpp-readers.log"), "cpp-readers.log")
    if cpp_cases != rust_cases:
        raise ValueError("C++ and Rust did not run the same shared case counts.")
    if "Rust song summary: Core 5.4 and 6.0 retain the same title" not in rust_reader_log:
        raise ValueError("Missing the Rust song summary result.")
    cpp_package_log = read("cpp-package.log")
    for conclusion in (
        "C++ candidate overview matched the source Score for stored and Deflate OSTFP.",
        "C++ reader rejected a ZIP-valid Score whose bytes did not match the Manifest pin.",
        "C++ overview rejected unresolved primary melody, lyric and Chorus member references.",
    ):
        if conclusion not in cpp_package_log.splitlines():
            raise ValueError(f"Missing C++ result: {conclusion}")

    suffix = ".exe" if system == "Windows" else ""
    installed_consumer = directory / ("cpp-installed-consumer" + suffix)
    has_installed_consumer = (
        require_installed_consumer or (directory / INSTALLED_CONSUMER_LOG).exists() or installed_consumer.exists()
    )
    standalone_consumers = []
    if has_installed_consumer:
        installed_lines = read(INSTALLED_CONSUMER_LOG).splitlines()
        if installed_lines == [INSTALLED_CONSUMER_RESULT, STANDALONE_CONSUMER_RESULT]:
            standalone_consumers.append("cpp")
        elif installed_lines != [INSTALLED_CONSUMER_RESULT]:
            raise ValueError("Missing the installed C++ reader result.")

    binaries = {
        language: {name: identity((paths[language] / (name + suffix)).read_bytes()) for name in names}
        for language, names in READER_BINARIES.items()
    }
    if has_installed_consumer:
        binaries["cpp"]["installedConsumer"] = identity(installed_consumer.read_bytes())
    result = {
        "sharedCasesPerReader": cpp_cases,
        "rustUnitTests": rust_unit,
        "rustFixtureTests": rust_fixtures,
        "logs": logs,
        "binaries": binaries,
    }
    crate = directory / "rust-preview.crate"
    if require_rust_crate or crate.exists() or (directory / RUST_PACKAGE_LOG).exists():
        rust_lines = read(RUST_PACKAGE_LOG).splitlines()
        if rust_lines == [RUST_PACKAGE_RESULT, STANDALONE_CONSUMER_RESULT]:
            standalone_consumers.append("rust")
        elif rust_lines != [RUST_PACKAGE_RESULT]:
            raise ValueError("Missing the detached Rust consumer result.")
        result["rustCrate"] = identity(crate.read_bytes())
    if standalone_consumers:
        result["standaloneConsumers"] = standalone_consumers
    if require_package_c or (directory / PACKAGE_C_REPORT).exists():
        receipt = json.loads(read(PACKAGE_C_REPORT))
        consumer = identity((directory / ("package-c-consumer" + suffix)).read_bytes())
        fixtures = receipt.get("fixtures", {})
        if (receipt.get("status") != "matched" or receipt.get("abiVersion") != 1
                or receipt.get("cases") != 5 or receipt.get("controls") != 2
                or ("overlapControls" in receipt and (type(receipt["overlapControls"]) is not int
                                                      or receipt["overlapControls"] != 2))
                or receipt.get("platform") != system or not receipt.get("architecture")
                or receipt.get("consumer") != consumer or fixtures.keys() != PACKAGE_C_FIXTURES
                or any(type(value.get("byteLength")) is not int or value["byteLength"] <= 0
                       or not re.fullmatch("[a-f0-9]{64}", value.get("sha256", "")) for value in fixtures.values())):
            raise ValueError("Package C receipt differs from the recorded platform, binary, cases or fixture identities.")
        result["packageC"] = receipt
    if (directory / PACKAGE_C_TOOLS_REPORT).exists():
        recovery = json.loads(read(PACKAGE_C_TOOLS_REPORT))
        package_c = result.get("packageC", {})
        if (not package_c or recovery["platform"] != system
                or recovery["architecture"] != package_c["architecture"]
                or recovery["abiVersion"] != package_c["abiVersion"]
                or recovery["consumerSha256"] != package_c["consumer"]["sha256"]):
            raise ValueError("Package C and Tools recovery evidence refers to a different reader.")
        result["packageCToolsRecovery"] = recovery
    if (directory / PACKAGE_C_REVIEWED_OPENING_REPORT).exists():
        opening = json.loads(read(PACKAGE_C_REVIEWED_OPENING_REPORT))
        case = result.get("packageCToolsRecovery", {}).get("cases", {}).get("portablePresetRecovery")
        operations = opening["staleOperations"]
        blocked = {"status": "blocked", "reason": "archive-review-required"}
        finding = opening["staleFinding"]
        if (case is None or opening["status"] != "matched"
                or opening["abiVersion"] != result["packageC"]["abiVersion"]
                or opening["matchedArchive"] != case["verified"]["nativeOpening"]["originalIdentity"]
                or opening["staleArchive"] == opening["matchedArchive"]
                or finding["code"] != "SDK.STALE_ARTIFACT" or finding["targetId"] != "archive"
                or finding["pointer"] != "/originalIdentity/sha256"
                or operations != {
                    "preserve": {"status": "ready", "reason": "exact-original-bytes"},
                    **dict.fromkeys(("read", "readScore", "edit", "preview", "offlineRender", "realTime"), blocked),
                }
                or opening["noWriteControls"] != ["invalid-pin", "pin-overlap"]):
            raise ValueError("Invalid Package C reviewed opening evidence.")
        if "crossLanguage" in opening:
            parity = opening["crossLanguage"]
            cases = parity["cases"]
            expected_findings = {
                "recovered": [],
                "missing": [{"code": "SDK.UNRESOLVED_RESOURCE", "targetId": "required-preset",
                             "memberPath": "manifest.json", "pointer": "/externalAssets/0"}],
                "mismatch": [{"code": "SDK.STALE_ARTIFACT", "targetId": "required-preset",
                              "memberPath": "manifest.json", "pointer": "/externalAssets/0/sha256"}],
                "stale": [{key: finding[key] for key in ("code", "targetId", "pointer")}],
                "damaged": [{"code": "SDK.INVALID_PACKAGE_HEADER"}],
            }
            if (parity["runtimes"] != ["C", "Python", "JavaScript"]
                    or {key: row["findings"] for key, row in cases.items()} != expected_findings
                    or parity["recoveredScriptRead"] != {"status": "ready", "reason": "bounded-edition-read"}
                    or cases["recovered"]["operations"]["read"] != {
                        "status": "requires-check", "reason": "edition-companion-validation-required",
                    }
                    or cases["stale"]["operations"] != operations
                    or any(row["originalIdentity"] != opening[
                        "staleArchive" if key in {"stale", "damaged"} else "matchedArchive"
                    ] or row["operations"]["preserve"] != operations["preserve"] for key, row in cases.items())):
                raise ValueError("Invalid cross-language reviewed opening evidence.")
        result["packageCReviewedOpening"] = opening
    return result


def record(directory, paths, *, require_installed_consumer=False, require_rust_crate=False,
           require_package_c=False):
    system = platform.system()
    result = measure(directory, paths, system, require_installed_consumer=require_installed_consumer,
                     require_rust_crate=require_rust_crate, require_package_c=require_package_c)
    if "packageC" in result and result["packageC"]["architecture"] != platform.machine():
        raise ValueError("Package C receipt architecture differs from the runner.")
    git = ("git", "--no-optional-locks", "-C", str(Path(__file__).resolve().parents[1]))
    return {
        "format": FORMAT,
        "sourceCommit": subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip(),
        "worktreeCleanAtReport": not subprocess.check_output([*git, "status", "--porcelain"], text=True).strip(),
        "platform": {"system": system, "architecture": platform.machine()},
        **result,
    }


def bundled_paths(directory):
    return {language: directory / "binaries" / language for language in READER_BINARIES}


def retain_binaries(directory, paths):
    retained = bundled_paths(directory)
    suffix = ".exe" if platform.system() == "Windows" else ""
    for language, names in READER_BINARIES.items():
        retained[language].mkdir(parents=True)
        for name in names:
            filename = name + suffix
            copyfile(paths[language] / filename, retained[language] / filename)
    return retained


def verify(directory, paths, source_commit, *, require_installed_consumer=False, require_rust_crate=False,
           require_standalone_consumers=False, require_package_c=False):
    report_bytes = (directory / "native-reader-evidence.json").read_bytes()
    report = json.loads(report_bytes)
    commit = report.get("sourceCommit")
    if report.get("format") != FORMAT or not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", commit):
        raise ValueError("Invalid native reader evidence format or source commit.")
    clean = report.get("worktreeCleanAtReport")
    if type(clean) is not bool or (source_commit is not None and (commit != source_commit or not clean)):
        raise ValueError("Native evidence does not record the required clean source commit.")
    platform_info = report.get("platform", {})
    system = platform_info.get("system")
    architecture = platform_info.get("architecture")
    if system not in {"Windows", "Linux", "Darwin"} or not isinstance(architecture, str) or not architecture:
        raise ValueError("Invalid recorded native reader platform.")
    result = measure(directory, paths, system, require_installed_consumer=require_installed_consumer,
                     require_rust_crate=require_rust_crate or "rustCrate" in report,
                     require_package_c=require_package_c or "packageC" in report)
    if "packageC" in result and result["packageC"]["architecture"] != architecture:
        raise ValueError("Package C receipt architecture differs from the report.")
    if report.get("standaloneConsumers") != result.get("standaloneConsumers"):
        raise ValueError("Native reader evidence mismatch: standaloneConsumers")
    if report.get("packageCToolsRecovery") != result.get("packageCToolsRecovery"):
        raise ValueError("Native reader evidence mismatch: packageCToolsRecovery")
    if report.get("packageCReviewedOpening") != result.get("packageCReviewedOpening"):
        raise ValueError("Native reader evidence mismatch: packageCReviewedOpening")
    if require_standalone_consumers and result.get("standaloneConsumers") != ["cpp", "rust"]:
        raise ValueError("Standalone score checks are required for both installed consumers.")
    for field, value in result.items():
        if report.get(field) != value:
            raise ValueError(f"Native reader evidence mismatch: {field}")
    print(f"Verified native reader logs and binaries for {system}/{architecture} at {commit}.")
    return report, identity(report_bytes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="directory holding the native test logs")
    parser.add_argument("cpp", nargs="?", type=Path, help="C++ example build directory")
    parser.add_argument("rust", nargs="?", type=Path, help="Rust example build directory")
    parser.add_argument("--retain-binaries", action="store_true", help="copy the measured executables into the evidence directory")
    parser.add_argument("--verify", action="store_true", help="verify the report against its logs and executables")
    parser.add_argument("--source-commit", help="require a clean report for this commit when verifying")
    parser.add_argument("--require-installed-consumer", action="store_true",
                        help="require the installed C++ reader smoke result")
    parser.add_argument("--require-rust-crate", action="store_true", help="require the Rust package and consumer smoke result")
    parser.add_argument("--require-package-c", action="store_true", help="require the installed Package C consumer receipt")
    parser.add_argument("--require-standalone-consumers", action="store_true",
                        help="require standalone score checks from both installed consumers when verifying")
    args = parser.parse_args()
    if (args.cpp is None) != (args.rust is None) or (not args.verify and args.cpp is None):
        parser.error("provide both build directories when recording or verifying external binaries")
    if (args.verify and args.retain_binaries) or (not args.verify and args.source_commit is not None):
        parser.error("use --retain-binaries when recording and --source-commit when verifying")
    if args.require_standalone_consumers and not args.verify:
        parser.error("use --require-standalone-consumers when verifying")
    paths = {"cpp": args.cpp, "rust": args.rust} if args.cpp is not None else bundled_paths(args.directory)
    if args.verify:
        verify(args.directory, paths, args.source_commit, require_installed_consumer=args.require_installed_consumer,
               require_rust_crate=args.require_rust_crate, require_standalone_consumers=args.require_standalone_consumers,
               require_package_c=args.require_package_c)
        return
    if args.retain_binaries:
        paths = retain_binaries(args.directory, paths)
    result = record(args.directory, paths, require_installed_consumer=args.require_installed_consumer,
                    require_rust_crate=args.require_rust_crate, require_package_c=args.require_package_c)
    with (args.directory / "native-reader-evidence.json").open("x", encoding="utf-8", newline="\n") as output:
        json.dump(result, output, indent=2)
        output.write("\n")


if __name__ == "__main__":
    main()
