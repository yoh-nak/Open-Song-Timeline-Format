"""Check the Project Sync trace and OSTFP files exported by a DAW adapter."""

import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path
from re import fullmatch
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from adapter_evidence import file_fingerprints

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk/python/src"))
from ostf_sdk import OstfpLimits, SdkError, inspect_edition_ostfp

FIXTURE = Path(__file__).resolve().parent.parent / "mixer-sends" / "two-sends.ostfp"
SYNC_EXPORT_LIMITS = OstfpLimits(1_000_000, 64, 1_000_000)
EVIDENCE_KIND = "OSTF-Tools-Project-Sync-Adapter-Trace"
PACKAGES = ("saved.ostfp", "reopened.ostfp")
EXPORTS = (*PACKAGES, "project-sync.json")
TRACK_ID, CLIP_ID, NOTE_ID = "lite.melody", "lite.clip.2", "lite.note.2.1"
SLOTS = ("editor", "observer")
STAGES = (
    ("open", 1), ("edit", 2), ("narrow", 2), ("late", 2), ("save", 2),
    ("undo", 3), ("denied", 3), ("redo", 4), ("reopen", 1),
)
VELOCITY_PROPOSAL = [{"noteId": NOTE_ID, "before": 100, "after": 90}]


def sha256(content):
    return hashlib.sha256(content).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def selected_note(score):
    track = next(track for track in score["tracks"] if track["id"] == TRACK_ID)
    clip = next(clip for clip in track["clips"] if clip["id"] == CLIP_ID)
    return next(note for note in clip["notes"] if note["id"] == NOTE_ID)


def check_trace(trace, note):
    require(type(trace["traceVersion"]) is int and trace["traceVersion"] == 1, "Unsupported Project Sync trace version")
    stages = trace["stages"]
    require([row["stage"] for row in stages] == [name for name, _ in STAGES], "Unexpected stage sequence")
    subscriptions = {}
    retired = None
    accepted_proposal_id = None
    seen = set()
    for row, (stage, revision) in zip(stages, STAGES, strict=True):
        def check(condition, detail):
            require(condition, f"{stage}: {detail}")

        current = row["subscriptions"]
        check(type(row["revision"]) is int and row["revision"] == revision, "wrong project revision")
        check(set(current) == set(SLOTS), "expected editor and observer")
        check(all(isinstance(value, str) and value for value in current.values()), "invalid subscription ID")
        check(len(set(current.values())) == 2, "editor and observer share an ID")
        if stage in {"open", "reopen"}:
            check(seen.isdisjoint(current.values()), "attachment reused an old ID")
        elif stage == "narrow":
            check(current["editor"] == subscriptions["editor"], "editor attachment changed")
            check(current["observer"] not in seen, "narrowed observer reused an ID")
            retired = subscriptions["observer"]
        else:
            check(current == subscriptions, "unexpected attachment change")
        subscriptions = current
        seen.update(current.values())

        commits = stage in {"edit", "undo", "redo"}
        notified = sorted((event["subscriptionId"], event["projectRevision"]) for event in row["notices"])
        expected = sorted((identifier, revision) for identifier in current.values()) if commits else []
        check(notified == expected and all(type(event["projectRevision"]) is int for event in row["notices"]),
              "unexpected notification recipients or revision")
        # The test drives a refresh after each action before advancing to the next stage.
        readers = SLOTS if commits or stage in {"open", "reopen"} else ("observer",) if stage == "narrow" else ()
        read_ids = sorted(read["subscriptionId"] for read in row["reads"])
        check(read_ids == sorted(current[slot] for slot in readers), "wrong reads or duplicate capture")
        value = note if stage in {"open", "undo"} else {**note, "velocity": 90}
        for read in row["reads"]:
            pitch_only = stage not in {"open", "edit"} and read["subscriptionId"] == current["observer"]
            grant = {"pitch": note["pitch"]} if pitch_only else {"notes": [value]}
            check(all(type(read[key]) is int and read[key] == revision
                      for key in ("minimumRevision", "projectRevision")),
                  "unexpected requested or captured revision")
            check(read["view"] == grant, "wrong view or data outside the grant")
        if stage == "edit":
            attempt = row["attempt"]
            accepted_proposal_id = attempt["proposalId"]
            check(isinstance(accepted_proposal_id, str) and accepted_proposal_id, "missing proposal ID")
            check(attempt == {"subscriptionId": current["editor"], "proposalId": accepted_proposal_id,
                              "outcome": "committed", "proposal": VELOCITY_PROPOSAL}, "wrong committed proposal")
        elif stage == "denied":
            attempt = row["attempt"]
            # A fresh proposal ID isolates missing permission from duplicate-ID refusal.
            denied_id = attempt["proposalId"]
            check(isinstance(denied_id, str) and denied_id and denied_id != accepted_proposal_id, "invalid refusal probe ID")
            check(attempt == {"subscriptionId": current["observer"], "proposalId": denied_id,
                              "outcome": "not-authorized", "proposal": VELOCITY_PROPOSAL}, "wrong refused proposal")
        if stage == "late":
            retired_update = {"subscriptionId": retired, "projectRevision": 2}
            check(row.get("replayed") == {"notice": retired_update,
                                         "reply": {**retired_update, "view": {"notes": [value]}}},
                  "missing replay of the retired observer's notice and reply")


def check_package(name, content, expected_score, original):
    try:
        saved = inspect_edition_ostfp(content, SYNC_EXPORT_LIMITS)
    except SdkError as error:
        raise ValueError(f"{name}: export cannot be reopened as OSTFP ({error.diagnostic.code})") from error
    manifest = json.loads(original.read("manifest.json"))
    score_path = manifest["score"]["path"]
    production = next(item for item in manifest["documents"] if item["role"] == "productionSession")
    production_path = production["path"]
    require(set(saved.member_paths) == set(original.namelist()), f"{name}: ZIP members changed")
    for member in set(original.namelist()) - {"manifest.json", score_path, production_path}:
        require(saved.read_member(member).copy_bytes() == original.read(member), f"{name}: changed member {member}")
    score = saved.read_member(score_path).copy_bytes()
    require(json.loads(score) == expected_score, f"{name}: unexpected Score edit")
    manifest["score"]["sha256"] = sha256(score)
    expected_production = json.loads(original.read(production_path))
    expected_production["score"]["sha256"] = sha256(score)
    production_bytes = saved.read_member(production_path).copy_bytes()
    require(json.loads(production_bytes) == expected_production, f"{name}: Production changed")
    production["sha256"] = sha256(production_bytes)
    require(json.loads(saved.read_member("manifest.json").copy_bytes()) == manifest, f"{name}: Manifest changed")


def run_adapter(command, native, directory, fixture):
    working = directory / "work.ostfp"
    working.write_bytes(fixture)
    case = directory / "case.json"
    case.write_text(json.dumps({
        "mode": "project-sync", "traceVersion": 1, "native": [str(path) for path in native],
        "operation": "edit-note-velocity", "target": {"trackId": TRACK_ID, "clipId": CLIP_ID},
        "noteIds": [NOTE_ID, "lite.note.2.2"],
    }), encoding="utf-8")
    subprocess.run([*command, working, case, directory], timeout=120, check=True)
    return read_exports(directory)


def read_exports(directory):
    exports = {}
    for name in PACKAGES:
        limit = SYNC_EXPORT_LIMITS.max_archive_bytes
        with (directory / name).open("rb") as package:
            content = package.read(limit + 1)
        require(len(content) <= limit, f"{name}: export exceeds the OSTFP archive limit")
        exports[name] = content
    exports["project-sync.json"] = (directory / "project-sync.json").read_bytes()
    return exports


def check_exports(exports, fixture):
    trace = json.loads(exports["project-sync.json"])
    with ZipFile(BytesIO(fixture)) as original:
        score_path = json.loads(original.read("manifest.json"))["score"]["path"]
        score = json.loads(original.read(score_path))
        note = selected_note(score)
        check_trace(trace, note)
        note["velocity"] = 90
        for name in PACKAGES:
            check_package(name, exports[name], score, original)
    return trace


def export_hashes(exports):
    return {name: sha256(exports[name]) for name in EXPORTS}


def verify_evidence(report, exports, fixture, *, source_commit=None):
    require(report.get("kind") == EVIDENCE_KIND, "Unsupported Project Sync evidence kind")
    if source_commit is not None:
        require(report.get("sourceCommit") == source_commit, "Recorded source commit differs from the expected commit")
        require(report.get("checkerSha256") == sha256(Path(__file__).read_bytes()),
                "Recorded checker differs from this checkout")
    require(report.get("fixtureSha256") == sha256(fixture), "Original fixture SHA-256 differs from the report")
    require(report.get("outputs") == export_hashes(exports),
            "Saved package, reopened package or trace SHA-256 differs from the report")
    observed = check_exports(exports, fixture)
    require(json.dumps(report.get("trace"), sort_keys=True) == json.dumps(observed, sort_keys=True),
            "Embedded trace differs from project-sync.json")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vst3", nargs=2, type=Path, metavar=("LOADER", "MODULE"))
    parser.add_argument("--host-adapter", type=Path)
    parser.add_argument("--adapter-script", type=Path, help="Script passed to the adapter or checked during offline replay")
    parser.add_argument("--verify-adapter-executable", type=Path, help="Check the recorded adapter executable on replay")
    parser.add_argument("--verify-native", nargs=2, type=Path, metavar=("LOADER", "MODULE"),
                        help="Check the recorded native loader and Tool files on replay")
    parser.add_argument("--adapter-arg", action="append", default=[])
    parser.add_argument("--host-build")
    parser.add_argument("--source-commit", help="Record a full Git SHA, or require it and the same checker on replay")
    evidence = parser.add_mutually_exclusive_group(required=True)
    evidence.add_argument("--evidence", type=Path)
    evidence.add_argument("--verify-evidence", type=Path)
    parser.add_argument("--artifacts", type=Path, help="New export directory for a live run, or existing directory for verification")
    args = parser.parse_args()
    if args.source_commit is not None and not fullmatch(r"[0-9a-f]{40}", args.source_commit):
        parser.error("--source-commit requires a 40-digit lowercase Git SHA.")
    fixture = FIXTURE.read_bytes()
    if args.verify_evidence is not None:
        if args.artifacts is None or any((args.vst3, args.host_adapter, args.adapter_arg, args.host_build)):
            parser.error("Offline verification requires --artifacts and does not launch a host adapter.")
        report = json.loads(args.verify_evidence.read_bytes())
        loader, module = args.verify_native or (None, None)
        fingerprints = file_fingerprints(adapterSha256=args.verify_adapter_executable, adapterScriptSha256=args.adapter_script,
                                         loaderSha256=loader, toolSha256=module)
        for field, digest in fingerprints.items():
            require(report.get(field) == digest, f"The supplied file differs from recorded {field}.")
        verify_evidence(report, read_exports(args.artifacts), fixture, source_commit=args.source_commit)
        print(f"{len(STAGES)} Project Sync stages and both OSTFP exports verified offline")
        return
    if not (args.vst3 and args.host_adapter and args.host_build and args.host_build.strip()):
        parser.error("A live run requires --vst3, --host-adapter and --host-build.")
    if args.verify_adapter_executable is not None or args.verify_native is not None:
        parser.error("Binary verification options require --verify-evidence.")
    if args.evidence.exists():
        parser.error("The evidence file must not already exist.")
    if args.artifacts is not None and (args.artifacts.exists() or args.artifacts.is_symlink()):
        parser.error("The artifact directory must not already exist.")
    adapter = args.host_adapter.resolve(strict=True)
    script = args.adapter_script.resolve(strict=True) if args.adapter_script else None
    native = tuple(path.resolve(strict=True) for path in args.vst3)
    files = {"adapterSha256": adapter, "adapterScriptSha256": script, "loaderSha256": native[0], "toolSha256": native[1]}
    fingerprints = file_fingerprints(**files)
    with TemporaryDirectory(prefix="ostf-tools-project-sync-") as directory:
        command = [adapter, *([script] if script else []), *args.adapter_arg]
        exports = run_adapter(command, native, Path(directory), fixture)
    require(file_fingerprints(**files) == fingerprints, "The adapter, loader or Tool changed during Project Sync verification.")
    trace = check_exports(exports, fixture)
    if args.artifacts is not None:
        args.artifacts.mkdir()
        for name, content in exports.items():
            with (args.artifacts / name).open("xb") as file:
                file.write(content)
    with args.evidence.open("x", encoding="utf-8") as output:
        report = {
            "kind": EVIDENCE_KIND,
            "hostBuild": args.host_build,
            **fingerprints,
            "checkerSha256": sha256(Path(__file__).read_bytes()),
            "fixtureSha256": sha256(fixture),
            "outputs": export_hashes(exports),
            "trace": trace,
        }
        if args.source_commit is not None:
            report["sourceCommit"] = args.source_commit
        json.dump(report, output, ensure_ascii=False, indent=2)
        output.write("\n")
    print(f"{len(STAGES)} Project Sync stages and both OSTFP exports checked")


if __name__ == "__main__":
    main()
