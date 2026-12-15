# SPDX-License-Identifier: MIT
"""Run the draft archive-edit acceptance vector without a DAW or prior captures."""

from argparse import ArgumentParser
from contextlib import closing
import json
from pathlib import Path
import platform
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory

from archive_edit_profile import profile_for_host
from check import HERE, fixture_selection, read_artifact, read_wire, sha256
from check_discovered_tool_approval import APPROVAL_BOUNDS, identify_selected_tool
from check_embedded_archive_velocity import export_archive
from check_native_velocity_edit import projected_notes
from check_ostfp_reference import open_reference_package, prepare_reference_member, select_package_reference, verify_prepared_companion
from check_split_package_audio import source_wave
from companion_edit_fixtures import write_routing_package
from host import LIMIT, sdk
from prepare_discovered_velocity import compare_portable_candidate, prepare
from scan_discovery_layout import STDIO_TRANSPORT, scan_roots
from stage_ostfp_reference_velocity import package_bytes
from verify_archive_edit_apply import verify_apply


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8", newline="\n")


def install_fixture(root, reference):
    descriptor = read_wire((HERE / "ostf-tool.example.json").read_bytes())
    machine = {"amd64": "x86_64", "aarch64": "arm64"}.get(platform.machine().lower(), platform.machine().lower())
    system = {"Windows": "windows", "Linux": "linux", "Darwin": "macos"}.get(platform.system())
    package = root / reference["toolId"] / descriptor["version"]
    entry = "bin/velocity-tool.py"
    target = system, machine, STDIO_TRANSPORT
    descriptor["entryPoints"] = [{"os": system, "arch": machine, "transport": STDIO_TRANSPORT, "executable": entry}]
    (package / "bin").mkdir(parents=True)
    shutil.copyfile(HERE / "tool-framed-initialize.py", package / entry)
    write_json(package / "ostf-tool.json", descriptor)
    inventory = scan_roots([root], target=target)
    if len(inventory["candidates"]) != 1:
        raise ValueError(f"Could not scan the reference Tool on this platform: {inventory['diagnostics']}")
    approval = identify_selected_tool(inventory["candidates"][0], **APPROVAL_BOUNDS)
    return {"approval": approval, "toolDiscovery": {"target": target, "roots": [str(root)]}}


def create_source(output, reference):
    clean = output / "clean.ostfp"
    write_routing_package(clean, instrumental=True, audio=source_wave(0))
    original = clean.read_bytes()
    project, manifest = open_reference_package(original)
    prepared = prepare_reference_member(original, [reference])
    declaration = prepared["declaration"]
    manifest["documents"].append(declaration)
    complete = package_bytes(project, manifest, declaration["path"], prepared["memberUtf8"].encode())
    verify_prepared_companion(original, prepared, complete)
    return complete


def publish_and_verify(output, mode, original, candidate):
    """Exercise the storage boundary of the reference host and return persisted bytes."""
    if mode == "standalone-export":
        path = output / "standalone.ostfp"
        export_archive(path, candidate)
        try:
            export_archive(path, original)
        except FileExistsError:
            assert path.read_bytes() == candidate
        else:
            raise ValueError("An existing standalone destination was replaced.")
        return path.read_bytes()

    checkpoint = output / "project.sqlite"
    with closing(sdk.SqliteEfficientCheckpointStorage(checkpoint, LIMIT)) as storage:
        first = storage.replace("project", None, sdk.ByteSequence.capture(original, LIMIT))
        saved = storage.replace("project", first.revision, sdk.ByteSequence.capture(candidate, LIMIT))
        assert first.state == saved.state == "saved"
    with closing(sdk.SqliteEfficientCheckpointStorage(checkpoint, LIMIT)) as storage:
        observed = storage.read("project")
        persisted = observed.bytes.copy_bytes()
        assert observed.revision == saved.revision and persisted == candidate
        assert storage.replace("project", first.revision, sdk.ByteSequence.capture(original, LIMIT)).state == "conflict"
        assert storage.read("project").bytes.copy_bytes() == candidate
        assert storage.replace("project", saved.revision, sdk.ByteSequence.capture(original, LIMIT)).state == "saved"
    with closing(sdk.SqliteEfficientCheckpointStorage(checkpoint, LIMIT)) as storage:
        assert storage.read("project").bytes.copy_bytes() == original
    return persisted


VECTOR = HERE / "archive-edit-acceptance.json"


def capture(output, source_commit=None):
    output.mkdir()
    vector_bytes = VECTOR.read_bytes()
    vector = read_wire(vector_bytes)
    reference = read_wire((HERE / "ostf-tool-reference.example.json").read_bytes())
    instance = vector["instanceId"]
    original = create_source(output, reference)
    source = output / "source.ostfp"
    source.write_bytes(original)
    _, score, source_binding = select_package_reference(original, instance)
    before, _ = open_reference_package(original)
    install = install_fixture(output / "installed", reference)
    authored_selection = fixture_selection(vector["operation"], "preview", False)
    rows = projected_notes(score, authored_selection)
    assert [row[4] for row in rows] == vector["beforeVelocities"]
    notes = output / "selection.csv"
    notes.write_bytes(("reference-take\n" + "".join(",".join(map(str, row)) + "\n" for row in rows)).encode())
    summaries = {}
    peer_runtime = None
    for mode, features in vector["modes"].items():
        folder = output / mode
        folder.mkdir()
        hosting = folder / "host.json"
        write_json(hosting, {**install, "archiveEditFeatures": features})
        profile = folder / "profile.json"
        write_json(profile, profile_for_host(
            {"id": "org.example.archive-host", "name": "Archive reference host", "version": "1.0.0"}, features,
        ))
        result = prepare(folder, hosting, notes, ostfp_reference=(source, instance), archive_edit_mode=mode,
                         profile_offer=(profile, mode), native_project_id=mode, native_revision="fixture:1")
        assert result["status"] == "previewed" and result["undoDepth"] == [0, 0, 0]
        assert result["archiveProfileAssessment"]["profileStatus"] == "unknown"
        tool = folder / "tool-preview"
        binding = read_wire(read_artifact(tool / "archive-apply-binding.json"))
        candidate = read_artifact(tool / "staged.ostfp")
        selection = read_wire(read_artifact(tool / "selection.json"))

        def guard(profile_bytes, revision="fixture:1"):
            return verify_apply(binding, mode, features, mode, revision, notes.read_bytes(), original,
                                candidate, profile=profile_bytes)

        profile_bytes = profile.read_bytes()
        assert guard(profile_bytes)["status"] == "eligible"
        stale = guard(profile_bytes + b"\n")
        assert stale["status"] == "refused" and stale["diagnostic"]["pointer"] == vector["refusals"]["staleProfile"]
        revision = guard(profile_bytes, "fixture:2")
        assert revision["status"] == "refused" and revision["diagnostic"]["pointer"] == vector["refusals"]["staleRevision"]

        peer = folder / "javascript.ostfp"
        peer_report = read_wire(subprocess.check_output(
            ["node", str(HERE / "stage-ostfp-reference-velocity.mjs"), str(source),
             str(tool / "selection.json"), str(folder / "proposal.json"), str(peer),
             "--instance-id", instance, "--expected-sha256", sha256(original)], timeout=30,
        ))
        runtime = {key: peer_report[key] for key in ("sdkVersion", "nodeVersion")}
        assert runtime["sdkVersion"] == sdk.SDK_VERSION and (peer_runtime is None or runtime == peer_runtime)
        peer_runtime = runtime
        assert peer_report["candidate"]["packageSha256"] == sha256(peer.read_bytes())
        peer_bytes = peer.read_bytes()
        compare_portable_candidate(original, peer_bytes, instance, source_binding, selection,
                                   read_artifact(folder / "proposal.json"), read_artifact(folder / "preview.ostf"))
        persisted = publish_and_verify(folder, mode, original, candidate)
        reopened, manifest = open_reference_package(persisted)
        _, after_score, _ = select_package_reference(persisted, instance)
        after = [row[4] for row in projected_notes(after_score, selection)]
        assert after == vector["afterVelocities"]
        assert manifest["score"]["sha256"] == sha256(after_score)
        retained = {}
        for name in vector["retainedMembers"]:
            data = reopened.read_member(name).copy_bytes()
            assert data == before.read_member(name).copy_bytes()
            retained[name] = sha256(data)
        snapshot = folder / "reopened.ostfp"
        snapshot.write_bytes(persisted)
        member = source_binding["memberPath"]
        independent_reference = subprocess.check_output(
            ["node", str(HERE / "reference-project-writer.mjs"), "read-member", str(snapshot), member], timeout=30,
        )
        assert sha256(independent_reference) == retained[member]
        summaries[mode] = {"velocities": after, "scoreSha256": sha256(after_score), "retainedMembers": retained,
                           "profileStatus": result["archiveProfileAssessment"]["profileStatus"],
                           "refusals": [stale["diagnostic"]["pointer"], revision["diagnostic"]["pointer"]]}

    refused = output / "refused"
    refused.mkdir()
    embedded = output / "embedded-project"
    standalone = output / "standalone-export"
    bad_offer = prepare(refused, embedded / "host.json", notes, ostfp_reference=(source, instance),
                        archive_edit_mode="embedded-project",
                        profile_offer=(standalone / "profile.json", "standalone-export"))
    bad_host = prepare(refused, standalone / "host.json", notes, ostfp_reference=(source, instance),
                       archive_edit_mode="embedded-project")
    assert bad_offer["toolLaunched"] is bad_host["toolLaunched"] is False and not any(refused.iterdir())
    assert bad_offer["findings"][0]["code"] == vector["refusals"]["wrongOffer"]
    assert bad_host["diagnostic"]["code"] == vector["refusals"]["missingHostFeature"]
    assert source.read_bytes() == original
    result = {"version": vector["version"], "scope": "reference-hosts-without-daw", "sdkVersion": sdk.SDK_VERSION,
              "sourceSha256": sha256(original), "modes": summaries,
              "prelaunchRefusals": [bad_offer["findings"][0]["code"], bad_host["diagnostic"]["code"]]}
    write_json(output / "report.json", result)
    write_json(output / "environment.json", {
        "version": 1, "sourceCommit": source_commit, "os": platform.system(), "architecture": platform.machine(),
        "pythonVersion": platform.python_version(), "pythonSdkVersion": sdk.SDK_VERSION,
        "javascriptSdkVersion": peer_runtime["sdkVersion"], "nodeVersion": peer_runtime["nodeVersion"],
        "reportSha256": sha256((output / "report.json").read_bytes()), "vectorSha256": sha256(vector_bytes),
    })
    return result


def read_capture_environment(output, report_bytes, source_commit=None):
    environment = read_wire(read_artifact(output / "environment.json"))
    if (environment["version"] != 1 or environment["reportSha256"] != sha256(report_bytes)
            or environment["vectorSha256"] != sha256(VECTOR.read_bytes())):
        raise ValueError("The environment receipt does not match the retained report and acceptance vector.")
    if source_commit is not None and environment["sourceCommit"] != source_commit:
        raise ValueError("The archive-edit capture has a different source commit.")
    return environment


def verify_capture(output, result):
    """Check the retained bytes without opening the recorded database for writing."""
    source = read_artifact(output / "source.ostfp")
    notes = read_artifact(output / "selection.csv")
    assert sha256(source) == result["sourceSha256"]
    for mode, expected in result["modes"].items():
        folder = output / mode
        candidate = read_artifact(folder / "reopened.ostfp")
        assert candidate == read_artifact(folder / "tool-preview" / "staged.ostfp")
        if mode == "standalone-export":
            assert candidate == read_artifact(folder / "standalone.ostfp")
        profile = read_artifact(folder / "profile.json")
        config = read_wire(read_artifact(folder / "host.json"))
        binding = read_wire(read_artifact(folder / "tool-preview" / "archive-apply-binding.json"))
        checked = verify_apply(binding, mode, config["archiveEditFeatures"], mode, "fixture:1", notes,
                               source, candidate, profile=profile)
        assert checked["status"] == "eligible", checked
        reopened, manifest = open_reference_package(candidate)
        peer, peer_manifest = open_reference_package(read_artifact(folder / "javascript.ostfp"))
        assert reopened.score.original.identify().sha256 == expected["scoreSha256"]
        assert manifest == peer_manifest and set(reopened.member_paths) == set(peer.member_paths)
        for name in reopened.member_paths:
            if name != "manifest.json":
                assert reopened.read_member(name).copy_bytes() == peer.read_member(name).copy_bytes(), name
        for name, digest in expected["retainedMembers"].items():
            assert reopened.read_member(name).identify().sha256 == digest, name


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--verify", action="store_true", help="Replay into a temporary directory and compare the saved report")
    parser.add_argument("--source-commit", help="Record or require the producer's 40-digit Git commit")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization.")
    if args.source_commit is not None and not re.fullmatch("[a-f0-9]{40}", args.source_commit):
        parser.error("--source-commit requires a 40-digit lowercase Git SHA.")
    output = args.output.resolve()
    if args.verify:
        report_bytes = read_artifact(output / "report.json")
        recorded = read_wire(report_bytes)
        if args.source_commit is not None or (output / "environment.json").exists():
            read_capture_environment(output, report_bytes, args.source_commit)
        verify_capture(output, recorded)
        with TemporaryDirectory() as temporary:
            result = capture(Path(temporary).resolve(strict=True) / "replay", args.source_commit)
        assert result == recorded, "The reference replay differs from the saved report."
    else:
        result = capture(output, args.source_commit)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
