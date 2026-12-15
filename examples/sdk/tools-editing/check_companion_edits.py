# SPDX-License-Identifier: MIT
"""Run OSTFP companion edit acceptance with the JavaScript and Python reference hosts."""

from argparse import ArgumentParser
import json
from io import BytesIO
from pathlib import Path
import platform
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import tomllib
from zipfile import BadZipFile, ZipFile

from adapter_evidence import file_fingerprints, reference_packages, runtime_fingerprint
from check import (
    ARTIFACT_LIMIT, HERE, HOSTS, STDIO_TOOLS, check_edited_score, check_wire, expected_wire,
    fixture_selection, read_artifact, read_wire, same_wire_value, sha256,
)
from companion_edit_fixtures import write_expression_package, write_routing_package
from preflight_project_edit import check_project


FEATURES = {"edit-transaction"}
FRAMED_PYTHON = (sys.executable, HERE / "host-framed-adapter.py", "--sqlite")
SAVED = "committed-and-undone"
DEPENDENCY_REFUSAL = "dependency-review-required"
SOURCE_REFUSAL = "source-review-required"
SOURCES = ("instrumental.ostfp", "vocal.ostfp", "concurrent.ostfp", "expression.ostfp")
CASES = {
    "velocity": ("vocal.ostfp", "edit-note-velocity", SAVED),
    "scale": ("instrumental.ostfp", "edit-scale", SAVED),
    "split": ("instrumental.ostfp", "split-notes", SAVED),
    "lyrics-split": ("vocal.ostfp", "split-notes", SOURCE_REFUSAL),
    "expression-velocity": ("expression.ostfp", "edit-note-velocity", DEPENDENCY_REFUSAL),
    "expression-scale": ("expression.ostfp", "edit-scale", DEPENDENCY_REFUSAL),
    "expression-split": ("expression.ostfp", "split-notes", DEPENDENCY_REFUSAL),
    "concurrent-save": ("instrumental.ostfp", "edit-scale", "stale"),
}


def check_archive(saved, source, reopened):
    with ZipFile(BytesIO(saved)) as after, ZipFile(BytesIO(source)) as before:
        for bundle in (before, after):
            assert len(bundle.infolist()) <= 64
            assert sum(member.file_size for member in bundle.infolist()) <= ARTIFACT_LIMIT
            assert len(set(bundle.namelist())) == len(bundle.infolist())
        old_manifest = json.loads(before.read("manifest.json"))
        score_path = old_manifest["score"]["path"]
        production_path = old_manifest["documents"][0]["path"]
        assert sorted(after.namelist()) == sorted(before.namelist())
        assert reopened == after.read(score_path)

        previous_score = before.read(score_path)
        production = after.read(production_path)
        old_production = json.loads(before.read(production_path))
        assert old_production["score"]["sha256"] == sha256(previous_score)
        new_score_sha = sha256(reopened)
        assert new_score_sha != old_production["score"]["sha256"]
        old_production["score"]["sha256"] = new_score_sha
        assert json.loads(production) == old_production
        old_manifest["score"]["sha256"] = new_score_sha
        old_manifest["documents"][0]["sha256"] = sha256(production)
        assert json.loads(after.read("manifest.json")) == old_manifest
        for name in set(before.namelist()) - {"manifest.json", score_path, production_path}:
            assert before.read(name) == after.read(name), name
        return json.loads(previous_score)


def case_setup(root, name):
    source_name, operation, status = CASES[name]
    competitor = root / "concurrent.ostfp" if status == "stale" else None
    mode = "stale" if competitor else "preview-apply"
    blocked = status in {DEPENDENCY_REFUSAL, SOURCE_REFUSAL}
    hosts = {**HOSTS, "python-framed-sqlite": FRAMED_PYTHON} if blocked else HOSTS
    return root / source_name, operation, status, competitor, mode, blocked, hosts


def capture_case(root, name, descriptor):
    source, operation, _, competitor, mode, blocked, hosts = case_setup(root, name)
    directory = root / name
    directory.mkdir()
    configuration = fixture_selection(operation, mode, native=False)
    configuration["recordDescription"] = True
    if blocked:
        configuration["stdioToolCommand"] = [sys.executable, str(directory / "must-not-start.py")]
        configuration["framedTool"] = {}
    if competitor:
        configuration["concurrent"] = str(competitor)
    selection = directory / "selection.json"
    selection.write_text(json.dumps(configuration), encoding="utf-8")
    original = read_artifact(source)
    original_hash = sha256(original)
    preflights = {"preflight.json": source}
    if competitor:
        preflights["stale-preflight.json"] = competitor
    for filename, project in preflights.items():
        result = check_project(project, selection, original_hash, descriptor, descriptor, FEATURES, descriptor)
        (directory / filename).write_text(json.dumps(result, indent=2), encoding="utf-8")
    for host, command in hosts.items():
        outputs = directory / host
        outputs.mkdir()
        working = outputs / "working.ostfp"
        working.write_bytes(original)
        result = read_wire(subprocess.check_output([*command, working, selection, outputs], timeout=35))
        (outputs / "result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")


def check_case(root, name, descriptor, *, replay=False):
    source, operation, status, competitor, mode, blocked, hosts = case_setup(root, name)
    directory = root / name
    selection = directory / "selection.json"
    config = read_wire(read_artifact(selection))
    assert all(config[key] == expected for key, expected in fixture_selection(operation, mode, native=False).items())
    original = read_artifact(source)
    original_hash = sha256(original)
    observed = read_wire(read_artifact(directory / "preflight.json"))
    assert observed == check_project(source, selection, original_hash, descriptor, descriptor, FEATURES, descriptor)
    assert observed["proposal"] == ("blocked" if blocked else "eligible-for-request"), observed
    project_files = {"selection.json", "preflight.json"}
    if competitor:
        stale = read_wire(read_artifact(directory / "stale-preflight.json"))
        assert stale == check_project(competitor, selection, original_hash, descriptor, descriptor, FEATURES, descriptor)
        assert stale["findings"][0]["code"] == "SDK.STALE_ARTIFACT"
        assert stale["proposal"] == "blocked" and "requestIdentity" not in stale
        project_files.add("stale-preflight.json")
    assert set(path.name for path in directory.iterdir()) == project_files | set(hosts)

    report = {}
    expected_final = read_artifact(competitor) if competitor else original
    for host in hosts:
        outputs = directory / host
        working = read_artifact(outputs / "working.ostfp")
        assert working == expected_final, (name, host, "working project differs")
        result = read_wire(read_artifact(outputs / "result.json"))
        assert result["status"] == status, (name, host, result)
        assert same_wire_value(result["undoDepth"], [0, 1, 0] if status == SAVED else [0, 0, 0]), (name, host)
        files = {"working.ostfp", "result.json"}
        if not blocked:
            files.update(("description.json", "request.json", "proposal.json"))
            assert read_artifact(outputs / "description.json") == read_artifact(descriptor)
        derived = {"workingSha256": sha256(working)}
        if status == SAVED:
            files.update(("preview.ostfp", "preview-working.ostfp", "saved.ostfp", "reopened.ostf"))
            assert same_wire_value(result["previewUndoDepth"], 0)
            saved = read_artifact(outputs / "saved.ostfp")
            score = read_artifact(outputs / "reopened.ostf")
            assert read_artifact(outputs / "preview.ostfp") == saved
            assert read_artifact(outputs / "preview-working.ostfp") == original
            core = check_archive(saved, original, score)
            check_edited_score(json.loads(score), core, ".ostfp", operation, host)
            derived["savedSha256"] = sha256(saved)
        elif blocked:
            assert "requestIdentity" not in observed
            finding = observed["findings"][0]
            assert result["diagnostic"] == finding["code"]
            if status == DEPENDENCY_REFUSAL:
                assert result["packageDependencies"] == observed["packageDependencies"]
                assert result["packageDependencies"]["reviews"] == [
                    {"memberPath": "expression.json", "role": "expression", "reasons": ["expression-state"]},
                ]
            else:
                assert result["targetId"] == finding["targetId"] == "lite.clip.2"
                assert result["pointer"] == finding["pointer"] == "/project/score"
        else:
            with ZipFile(BytesIO(original)) as archive:
                score = archive.read("score.ostf")
            core = json.loads(score)
        if not blocked:
            request = read_artifact(outputs / "request.json")
            response = read_artifact(outputs / "proposal.json")
            check_wire((read_wire(request), read_wire(response)), expected_wire(core, operation, mode, native=False),
                       host, ".ostfp", operation, mode)
            if host == "py":
                assert sha256(request) == observed["requestIdentity"]["sha256"]
            derived.update(requestSha256=sha256(request), proposalSha256=sha256(response))
        assert set(path.name for path in outputs.iterdir()) == files, (name, host, "unexpected or missing outputs")
        if replay:
            assert all(result.get(key) == value for key, value in derived.items()), (name, host, "receipt digests differ")
        else:
            result.update(derived)
            (outputs / "result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
        report[host] = result
    return report


def check(root, source_commit=None):
    instrumental, vocal, concurrent, expression = (root / name for name in SOURCES)
    write_routing_package(instrumental, instrumental=True)
    write_routing_package(vocal)
    write_routing_package(concurrent, instrumental=True, title_suffix=" (concurrent edit)")
    write_expression_package(expression)
    descriptor = root / "tool.json"
    tool = STDIO_TOOLS["javascript"]
    descriptor.write_bytes(subprocess.check_output(["node", tool, "describe"], timeout=15))
    results = {}
    for name in CASES:
        capture_case(root, name, descriptor)
        results[name] = check_case(root, name, descriptor)
    sdk_dir = HERE.parents[2] / "sdk"
    packages = reference_packages()
    for language, path, version in (
        ("javascript", sdk_dir / "typescript/dist", json.loads((sdk_dir / "typescript/package.json").read_bytes())["version"]),
        ("python", sdk_dir / "python/src/ostf_sdk",
         tomllib.loads((sdk_dir / "python/pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]),
    ):
        if packages[language]["mode"] == "checkout":
            packages[language].update(version=version, runtimeSha256=runtime_fingerprint(path, path.rglob("*")))
    report = {
        "format": "OSTF-ToolsCompanionAcceptance-2",
        "sourceCommit": source_commit,
        "platform": {"os": platform.system(), "architecture": platform.machine(), "python": platform.python_version(),
                     "node": subprocess.check_output(["node", "--version"], text=True, timeout=10).strip()},
        "referencePackages": packages,
        "hosts": file_fingerprints(javascript=HERE / "host.mjs", python=HERE / "host.py",
                                   pythonFramed=HERE / "host-framed-adapter.py"),
        "toolSha256": sha256(tool.read_bytes()),
        "descriptorSha256": sha256(read_artifact(descriptor)),
        "sources": {path.name: sha256(path.read_bytes()) for path in (instrumental, vocal, concurrent, expression)},
        "cases": results,
    }
    (root / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"{len(results)} companion edit cases, {sum(map(len, results.values()))} host outcomes")


def verify(root, *, source_commit=None, capture_platform=None):
    report_bytes = read_artifact(root / "report.json")
    report = read_wire(report_bytes)
    assert report["format"] == "OSTF-ToolsCompanionAcceptance-2", "Unsupported companion acceptance report format"
    if source_commit:
        assert report["sourceCommit"] == source_commit, "Capture source commit differs"
    if capture_platform:
        assert report["platform"]["os"] == capture_platform, "Capture platform differs"
    assert set(report["sources"]) == set(SOURCES) and set(report["cases"]) == set(CASES)
    descriptor = root / "tool.json"
    assert sha256(read_artifact(descriptor)) == report["descriptorSha256"], "Tool descriptor digest differs"
    for name in SOURCES:
        assert sha256(read_artifact(root / name)) == report["sources"][name], (name, "source digest differs")
    for name in CASES:
        checked = check_case(root, name, descriptor, replay=True)
        assert same_wire_value(checked, report["cases"][name]), (name, "host report differs")
    return {"format": "OSTF-ToolsCompanionReplay-1", "sourceCommit": report.get("sourceCommit"),
            "capturePlatform": report["platform"], "replayPlatform": platform.system(),
            "captureSha256": sha256(report_bytes), "cases": len(CASES),
            "hostOutcomes": sum(map(len, report["cases"].values()))}


def main():
    parser = ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--artifacts", type=Path, help="Retain results in a new directory")
    modes.add_argument("--verify", type=Path, help="Replay saved evidence without starting a Tool or a host")
    parser.add_argument("--source-commit", help="Record the source commit at capture or require it on replay")
    parser.add_argument("--capture-platform", choices=("Darwin", "Linux", "Windows"),
                        help="Require the named capture OS during replay")
    parser.add_argument("--summary", action="store_true", help="Print a machine-readable replay summary")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run the acceptance suite without Python optimization.")
    if args.source_commit and not re.fullmatch("[0-9a-f]{40}", args.source_commit):
        parser.error("--source-commit requires a 40-digit lowercase Git SHA.")
    if (args.capture_platform or args.summary) and not args.verify:
        parser.error("--capture-platform and --summary require --verify.")
    try:
        if args.verify:
            summary = verify(args.verify.resolve(strict=True), source_commit=args.source_commit,
                             capture_platform=args.capture_platform)
            if args.summary:
                print(json.dumps(summary))
            else:
                print(f"Verified retained artifacts for {summary['cases']} companion edit cases, "
                      f"{summary['hostOutcomes']} host outcomes")
        elif args.artifacts:
            args.artifacts.mkdir(parents=True)
            check(args.artifacts.resolve(), args.source_commit)
        else:
            with TemporaryDirectory() as directory:
                check(Path(directory), args.source_commit)
    except (AssertionError, BadZipFile, KeyError, OSError, TypeError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"{error or 'Companion edit evidence verification failed.'}\n")


if __name__ == "__main__":
    main()
