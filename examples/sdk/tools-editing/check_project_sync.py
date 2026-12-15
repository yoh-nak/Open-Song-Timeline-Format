"""Check the Project Sync trace and OSTFP files exported by a DAW adapter."""

import argparse
from decimal import Decimal
import hashlib
from io import BytesIO
import json
from pathlib import Path
from re import fullmatch
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from adapter_evidence import file_fingerprints, reference_packages
from preflight_editing_profile import sdk
from ostf_sdk._json import _equal_json, _parse_exact_json, parse_json
from ostf_sdk.tools import negotiate_draft_tool, parse_draft_tool_description, parse_draft_tool_proposal_request

FIXTURE = Path(__file__).resolve().parent.parent / "mixer-sends" / "two-sends.ostfp"
SYNC_EXPORT_LIMITS = sdk.OstfpLimits(1_000_000, 64, 1_000_000)
EVIDENCE_KIND = "OSTF-Tools-Project-Sync-Adapter-Trace"
PACKAGES = ("saved.ostfp", "reopened.ostfp")
EXPORTS = (*PACKAGES, "project-sync.json")
HISTORY_PACKAGES = ("undone.ostfp", "denied.ostfp", "redone.ostfp")
STALE_PACKAGE = "stale.ostfp"
RETIRED_PACKAGE = "retired.ostfp"
TRACK_ID, CLIP_ID, NOTE_ID = "lite.melody", "lite.clip.2", "lite.note.2.1"
NOTE_IDS = (NOTE_ID, "lite.note.2.2")
VST3_WIRE = ("vst3-descriptor.json", "vst3-request.json", "vst3-proposal.json")
SLOTS = ("editor", "observer")
STAGES = (
    ("open", 1), ("edit", 2), ("narrow", 2), ("late", 2), ("save", 2),
    ("undo", 3), ("denied", 3), ("redo", 4), ("reopen", 1),
)
VELOCITY_PROPOSAL = [{"noteId": NOTE_ID, "before": 100, "after": 90}]
REOPEN_PROPOSAL = [{"noteId": NOTE_ID, "before": 90, "after": 80}]


def sha256(content):
    return hashlib.sha256(content).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_evidence_json(source, name):
    try:
        parse_json(source, require_number_round_trip=True)
    except sdk.SdkError as error:
        raise ValueError(f"{name}: invalid evidence JSON ({error.diagnostic.code})") from error
    # Preserve integer tokens for the trace version and revision checks.
    return json.loads(source)


def equal_observation(actual, expected):
    return _equal_json(_parse_exact_json(json.dumps(actual).encode()), _parse_exact_json(json.dumps(expected).encode()))


def selected_clip(score):
    track = next(track for track in score["tracks"] if track["id"] == TRACK_ID)
    return next(clip for clip in track["clips"] if clip["id"] == CLIP_ID)


def selected_note(score):
    return next(note for note in selected_clip(score)["notes"] if note["id"] == NOTE_ID)


def trace_version(trace, *, require_history=False, require_stale=False, require_reopen_isolation=False,
                  require_storage_revisions=False):
    version = trace.get("traceVersion") if isinstance(trace, dict) else None
    require(type(version) is int and version in (1, 2, 3, 4, 5), "Unsupported Project Sync trace version")
    require(not require_history or version >= 2, "Persistent Undo and Redo require Project Sync trace version 2 or newer")
    require(not require_stale or version >= 3, "Stale proposal verification requires Project Sync trace version 3 or newer")
    require(not require_reopen_isolation or version >= 4, "Reopen isolation requires Project Sync trace version 4 or newer")
    require(not require_storage_revisions or version == 5, "Storage revision verification requires Project Sync trace version 5")
    return version


def check_trace(trace, note):
    version = trace_version(trace)
    expected_stages = (*STAGES[:6], ("stale", 3), *STAGES[6:]) if version >= 3 else STAGES
    if version >= 4:
        expected_stages = (*expected_stages, ("retired", 1))
    stages = trace["stages"]
    require([row["stage"] for row in stages] == [name for name, _ in expected_stages], "Unexpected stage sequence")
    subscriptions = {}
    retired = None
    accepted_proposal_id = None
    stale_proposal_id = None
    denied_id = None
    previous_editor = None
    seen = set()
    for row, (stage, revision) in zip(stages, expected_stages, strict=True):
        def check(condition, detail):
            require(condition, f"{stage}: {detail}")

        current = row["subscriptions"]
        check(type(row["revision"]) is int and row["revision"] == revision, "wrong project revision")
        check(set(current) == set(SLOTS), "expected editor and observer")
        check(all(isinstance(value, str) and value for value in current.values()), "invalid subscription ID")
        check(len(set(current.values())) == 2, "editor and observer share an ID")
        if stage in {"open", "reopen"}:
            check(seen.isdisjoint(current.values()), "attachment reused an old ID")
            if stage == "reopen":
                previous_editor = subscriptions["editor"]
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
            check(equal_observation(read["view"], grant), "wrong view or data outside the grant")
        if stage == "edit":
            attempt = row["attempt"]
            accepted_proposal_id = attempt["proposalId"]
            check(isinstance(accepted_proposal_id, str) and accepted_proposal_id, "missing proposal ID")
            check(attempt == {"subscriptionId": current["editor"], "proposalId": accepted_proposal_id,
                              "outcome": "committed", "proposal": VELOCITY_PROPOSAL}, "wrong committed proposal")
        elif stage == "stale":
            attempt = row["attempt"]
            stale_proposal_id = attempt["proposalId"]
            check(isinstance(stale_proposal_id, str) and stale_proposal_id and stale_proposal_id != accepted_proposal_id,
                  "stale probe must use a fresh proposal ID")
            check(type(attempt["baseRevision"]) is int and attempt == {
                "subscriptionId": current["editor"], "proposalId": stale_proposal_id, "baseRevision": 1,
                "outcome": "stale-revision", "proposal": VELOCITY_PROPOSAL,
            }, "wrong stale proposal or result")
        elif stage == "denied":
            attempt = row["attempt"]
            # A fresh proposal ID isolates missing permission from duplicate-ID refusal.
            denied_id = attempt["proposalId"]
            check(isinstance(denied_id, str) and denied_id and denied_id not in (accepted_proposal_id, stale_proposal_id),
                  "invalid refusal probe ID")
            check(attempt == {"subscriptionId": current["observer"], "proposalId": denied_id,
                              "outcome": "not-authorized", "proposal": VELOCITY_PROPOSAL}, "wrong refused proposal")
        elif stage == "retired":
            attempt = row["attempt"]
            proposal_id = attempt["proposalId"]
            check(isinstance(proposal_id, str) and proposal_id and proposal_id not in
                  (accepted_proposal_id, stale_proposal_id, denied_id), "retired probe must use a fresh proposal ID")
            check(type(attempt["baseRevision"]) is int and attempt == {
                "subscriptionId": previous_editor, "proposalId": proposal_id, "baseRevision": 1,
                "outcome": "stale-subscription", "proposal": REOPEN_PROPOSAL,
            }, "wrong retired subscription proposal or result")
        if stage == "late":
            retired_update = {"subscriptionId": retired, "projectRevision": 2}
            check(equal_observation(row.get("replayed"), {"notice": retired_update,
                                                         "reply": {**retired_update, "view": {"notes": [value]}}}),
                  "missing replay of the retired observer's notice and reply")


def check_package(name, content, original, *, edited=False):
    try:
        saved = sdk.inspect_edition_ostfp(content, SYNC_EXPORT_LIMITS)
    except sdk.SdkError as error:
        raise ValueError(f"{name}: export cannot be reopened as OSTFP ({error.diagnostic.code})") from error
    manifest = _parse_exact_json(original.read("manifest.json"))
    score_path = manifest["score"]["path"]
    production = next(item for item in manifest["documents"] if item["role"] == "productionSession")
    production_path = production["path"]
    require(set(saved.member_paths) == set(original.namelist()), f"{name}: ZIP members changed")
    for member in set(original.namelist()) - {"manifest.json", score_path, production_path}:
        require(saved.read_member(member).copy_bytes() == original.read(member), f"{name}: changed member {member}")
    score = saved.read_member(score_path).copy_bytes()
    expected_score = _parse_exact_json(original.read(score_path))
    if edited:
        selected_note(expected_score)["velocity"] = Decimal(VELOCITY_PROPOSAL[0]["after"])
    require(_equal_json(_parse_exact_json(score), expected_score), f"{name}: unexpected Score edit")
    manifest["score"]["sha256"] = sha256(score)
    expected_production = _parse_exact_json(original.read(production_path))
    expected_production["score"]["sha256"] = sha256(score)
    production_bytes = saved.read_member(production_path).copy_bytes()
    require(_equal_json(_parse_exact_json(production_bytes), expected_production), f"{name}: Production changed")
    production["sha256"] = sha256(production_bytes)
    require(_equal_json(_parse_exact_json(saved.read_member("manifest.json").copy_bytes()), manifest),
            f"{name}: Manifest changed")


def run_adapter(command, native, directory, fixture, *, native_state=None, single_note=False, require_native_wire=False,
                require_history=False, require_stale=False,
                require_reopen_isolation=False, require_storage_revisions=False, host_transactions=None):
    version = max(
        1, 2 if require_history else 1, 3 if require_stale else 1,
        4 if require_reopen_isolation else 1, 5 if require_storage_revisions else 1,
    )
    working = directory / "work.ostfp"
    working.write_bytes(fixture)
    case = directory / "case.json"
    selection = {
        "mode": "project-sync", "traceVersion": version,
        "native": [str(path) for path in native],
        "operation": "edit-note-velocity", "target": {"trackId": TRACK_ID, "clipId": CLIP_ID},
        "noteIds": [NOTE_ID] if single_note else NOTE_IDS,
    }
    if require_native_wire:
        selection["captureVst3Wire"] = True
    if host_transactions is not None:
        selection["hostTransactions"] = host_transactions
    if native_state is not None:
        class_id, state_path = native_state
        selection["vst3State"] = {"classId": class_id, "path": str(state_path)}
    case.write_text(json.dumps(selection), encoding="utf-8")
    subprocess.run([*command, working, case, directory], timeout=120, check=True)


def package_names(version):
    names = (*PACKAGES, *HISTORY_PACKAGES) if version >= 2 else PACKAGES
    if version >= 3:
        names = (*names, STALE_PACKAGE)
    if version >= 4:
        names = (*names, RETIRED_PACKAGE)
    return names


GRANT_REPLACEMENT = "project-sync-grant-replacement.json"


def read_exports(directory, *, require_native_wire=False, **checks):
    def read_package(name):
        limit = SYNC_EXPORT_LIMITS.max_archive_bytes
        with (directory / name).open("rb") as package:
            content = package.read(limit + 1)
        require(len(content) <= limit, f"{name}: export exceeds the OSTFP archive limit")
        return content

    exports = {name: read_package(name) for name in PACKAGES}
    with (directory / "project-sync.json").open("rb") as trace:
        trace_bytes = trace.read(1_000_001)
    require(len(trace_bytes) <= 1_000_000, "Project Sync trace exceeds the export limit")
    version = trace_version(load_evidence_json(trace_bytes, "project-sync.json"), **checks)
    exports["project-sync.json"] = trace_bytes
    exports.update((name, read_package(name)) for name in package_names(version) if name not in exports)
    grant_path = directory / GRANT_REPLACEMENT
    if grant_path.exists():
        with grant_path.open("rb") as report:
            data = report.read(4097)
        require(len(data) <= 4096, "Grant replacement evidence exceeds 4096 bytes")
        exports[GRANT_REPLACEMENT] = data
    if require_native_wire or any((directory / name).exists() for name in VST3_WIRE):
        for name in VST3_WIRE:
            path = directory / name
            require(path.is_file(), f"Missing native wire export {name}")
            with path.open("rb") as file:
                content = file.read(65_537)
            require(len(content) <= 65_536, f"{name}: native wire export exceeds 65536 bytes")
            exports[name] = content
    return exports


def check_storage_revisions(trace, exports, names):
    checkpoints = trace.get("checkpoints")
    require(isinstance(checkpoints, dict) and set(checkpoints) == set(names),
            "Expected one storage observation for every OSTFP export")
    revisions = {}
    for name in names:
        record = checkpoints[name]
        require(isinstance(record, dict) and set(record) == {"revision", "sha256"},
                f"{name}: invalid storage observation")
        revision = record["revision"]
        require(isinstance(revision, str) and 0 < len(revision) <= 256 and revision.strip() == revision,
                f"{name}: invalid storage revision token")
        require(record["sha256"] == sha256(exports[name]), f"{name}: observed checkpoint digest differs from the export")
        revisions[name] = revision
    require(len({revisions[name] for name in ("saved.ostfp", "undone.ostfp", "redone.ostfp")}) == 3,
            "Save, Undo save and Redo save must have distinct storage revisions")
    for name, expected in ((STALE_PACKAGE, "undone.ostfp"), ("denied.ostfp", "undone.ostfp"),
                           ("reopened.ostfp", "redone.ostfp"), (RETIRED_PACKAGE, "reopened.ostfp")):
        require(revisions[name] == revisions[expected], f"{name}: storage revision differs from {expected}")
    require(exports["reopened.ostfp"] == exports["redone.ostfp"],
            "reopened.ostfp: reopened checkpoint bytes differ from redone.ostfp")


def check_native_wire(exports, score, trace, note_ids):
    descriptor, request, response = (exports[name] for name in VST3_WIRE)
    operation, target = "edit-note-velocity", "note-selection"
    host = {"revisions": [1], "operations": [
        {"operation": operation, "target": target, "requiredHostFeatures": []},
    ]}
    try:
        agreement = negotiate_draft_tool(host, parse_draft_tool_description(descriptor), target, {"edit-transaction"})
        envelope = parse_draft_tool_proposal_request(request)
        changes = sdk.parse_draft_velocity_changes(response)
    except sdk.SdkError as error:
        raise ValueError(f"Invalid native wire export ({error.diagnostic.code})") from error
    require(agreement is not None and operation in agreement["operations"], "Native descriptor does not agree to velocity editing")
    notes = {note["id"]: note for note in selected_clip(score)["notes"]}
    require(note_ids in (list(NOTE_IDS), [NOTE_ID]), "Unexpected native wire note selection")
    require(envelope == {"revision": agreement["revision"], "operation": operation, "target": target,
                         "input": [{"noteId": note_id, "before": notes[note_id].get("velocity")} for note_id in note_ids]},
            "Native request differs from the fixture selection")
    proposed = [{"noteId": change.note_id, "before": change.before, "after": change.after} for change in changes]
    edit = next(row for row in trace["stages"] if row["stage"] == "edit")
    require(proposed == edit["attempt"]["proposal"], "Native response differs from the committed proposal")


def check_grant_replacement(exports, trace):
    report = load_evidence_json(exports[GRANT_REPLACEMENT], GRANT_REPLACEMENT)
    require(report == {
        "projectRevision": next(row["revision"] for row in trace["stages"] if row["stage"] == "undo"),
        "retiredWrite": "SDK.STALE_ARTIFACT", "readOnlyWrite": "SDK.INVALID_ARGUMENT",
        "undoArchiveSha256": sha256(exports["undone.ostfp"]),
        "redoArchiveSha256": sha256(exports["redone.ostfp"]),
        "reopenArchiveSha256": sha256(exports["reopened.ostfp"]),
    }, "Grant replacement results differ from the native Project Sync checkpoints")


def check_exports(exports, fixture, *, require_native_wire=False, selected_note_ids=None, **checks):
    trace = load_evidence_json(exports["project-sync.json"], "project-sync.json")
    version = trace_version(trace, **checks)
    names = package_names(version)
    wire = VST3_WIRE if require_native_wire or any(name in exports for name in VST3_WIRE) else ()
    grant = (GRANT_REPLACEMENT,) if GRANT_REPLACEMENT in exports else ()
    require(set(exports) == {*names, "project-sync.json", *wire, *grant}, "Project Sync export set differs from trace version")
    if version == 5:
        check_storage_revisions(trace, exports, names)
    with ZipFile(BytesIO(fixture)) as original:
        score_path = json.loads(original.read("manifest.json"))["score"]["path"]
        score = json.loads(original.read(score_path))
        note = selected_note(score)
        check_trace(trace, note)
        if grant:
            require(version == 5, "Grant replacement evidence requires saved checkpoint tokens")
            check_grant_replacement(exports, trace)
        if wire:
            check_native_wire(exports, score, trace, list(NOTE_IDS) if selected_note_ids is None else selected_note_ids)
        if version >= 2:
            check_package("undone.ostfp", exports["undone.ostfp"], original)
            require(exports["denied.ostfp"] == exports["undone.ostfp"],
                    "denied.ostfp: rejected edit changed the saved checkpoint")
        if version >= 3:
            require(exports[STALE_PACKAGE] == exports["undone.ostfp"],
                    "stale.ostfp: stale proposal changed the saved checkpoint")
        if version >= 4:
            require(exports[RETIRED_PACKAGE] == exports["reopened.ostfp"],
                    "retired.ostfp: retired subscription changed the saved checkpoint")
        packages = (*PACKAGES, "redone.ostfp") if version >= 2 else PACKAGES
        for name in packages:
            check_package(name, exports[name], original, edited=True)
    return trace


def export_hashes(exports):
    return {name: sha256(content) for name, content in exports.items()}


def host_log_fingerprint(path):
    if path is None:
        return {}
    require(path.is_file() and path.stat().st_size > 0, "Expected a nonempty DAW transaction log.")
    return file_fingerprints(hostTransactionLogSha256=path)


def check_host_transactions(path, host_build, trace, expected_digest):
    require(path is not None, "Host transaction audit requires the original DAW log and executable.")
    trace_version(trace, require_storage_revisions=True)
    with path.open("rb") as file:
        data = file.read(65_537)
    require(len(data) <= 65_536, "DAW transaction log exceeds 65536 bytes.")
    require(sha256(data) == expected_digest, "The DAW transaction log changed during verification.")
    log = load_evidence_json(data, "DAW transaction log")
    require(isinstance(log, dict) and log.get("format") == "OSTF-Tools-Project-Sync-Host-Transactions"
            and type(log.get("version")) is int and log["version"] == 1,
            "Unsupported DAW transaction log format.")
    require(log.get("hostBuild") == host_build, "DAW transaction log identifies a different host build.")
    checkpoint_names = {"edit": None, "save": "saved.ostfp", "undo": "undone.ostfp", "stale": STALE_PACKAGE,
                        "denied": "denied.ostfp", "redo": "redone.ostfp", "reopen": "reopened.ostfp",
                        "retired": RETIRED_PACKAGE}
    stages = [stage for stage in trace["stages"] if stage["stage"] in checkpoint_names]
    events = log.get("events")
    require(isinstance(events, list) and len(events) == len(stages), "Unexpected DAW transaction event count.")
    for captured, stage in zip(events, stages, strict=True):
        name = stage["stage"]
        attempt = stage.get("attempt", {})
        export = checkpoint_names[name]
        expected = {"stage": name, "projectRevision": stage["revision"],
                    **{key: attempt[key] for key in ("proposalId", "outcome") if key in attempt}}
        if export is not None:
            checkpoint = trace["checkpoints"][export]
            expected.update(export=export, storageRevision=checkpoint["revision"], sha256=checkpoint["sha256"])
        require(isinstance(captured, dict) and type(captured.get("projectRevision")) is int and captured == expected,
                f"{name}: DAW transaction differs from the checked trace or checkpoint.")
    return {"formatVersion": 1, "eventsChecked": len(events)}


def verify_evidence(report, exports, fixture, *, source_commit=None, **checks):
    require(report.get("kind") == EVIDENCE_KIND, "Unsupported Project Sync evidence kind")
    if source_commit is not None:
        require(report.get("sourceCommit") == source_commit, "Recorded source commit differs from the expected commit")
        require(report.get("checkerSha256") == sha256(Path(__file__).read_bytes()),
                "Recorded checker differs from this checkout")
    require(report.get("fixtureSha256") == sha256(fixture), "Original fixture SHA-256 differs from the report")
    require(report.get("outputs") == export_hashes(exports),
            "Saved package, reopened package or trace SHA-256 differs from the report")
    observed = check_exports(exports, fixture, selected_note_ids=report.get("selectedNoteIds"), **checks)
    require(json.dumps(report.get("trace"), sort_keys=True) == json.dumps(observed, sort_keys=True),
            "Embedded trace differs from project-sync.json")


def write_evidence(path, host_build, exports, fixture, trace, *, fingerprints,
                   source_commit=None, native_state=None, single_note=False, imported=False, packages=None):
    report = {
        "kind": EVIDENCE_KIND,
        "hostBuild": host_build,
        **fingerprints,
        "checkerSha256": sha256(Path(__file__).read_bytes()),
        "fixtureSha256": sha256(fixture),
        "outputs": export_hashes(exports),
        "trace": trace,
    }
    if source_commit is not None:
        report["sourceCommit"] = source_commit
    if native_state is not None:
        report["vst3ClassId"] = native_state[0]
    if single_note:
        report["selectedNoteIds"] = [NOTE_ID]
    if imported:
        report["captureMode"] = "imported-exports"
    if packages is not None:
        report["referencePackages"] = packages
    with path.open("x", encoding="utf-8") as output:
        json.dump(report, output, ensure_ascii=False, indent=2)
        output.write("\n")
    print(f"{len(trace['stages'])} Project Sync stages and {len(package_names(trace['traceVersion']))} OSTFP exports checked")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vst3", nargs=2, type=Path, metavar=("LOADER", "MODULE"))
    parser.add_argument("--vst3-state", nargs=2, metavar=("CLASS_ID", "FILE"),
                        help="Restore a class's component state in a live run or verify its identity on replay")
    parser.add_argument("--single-note", action="store_true",
                        help="Use only the edited note for live capture or import")
    parser.add_argument("--host-adapter", type=Path)
    parser.add_argument("--adapter-script", type=Path, help="Script passed to the adapter or checked during offline replay")
    parser.add_argument("--verify-adapter-executable", type=Path, help="Check the recorded adapter executable on replay")
    parser.add_argument("--verify-native", nargs=2, type=Path, metavar=("LOADER", "MODULE"),
                        help="Check the recorded native loader and Tool files on replay")
    parser.add_argument("--verify-reference-packages", action="store_true",
                        help="Compare the configured reference SDK runtime files with the recorded packages")
    parser.add_argument("--adapter-arg", action="append", default=[])
    parser.add_argument("--host-build")
    parser.add_argument("--host-evidence", nargs=2, type=Path, metavar=("HOST_EXECUTABLE", "TRANSACTION_LOG"),
                        help="Record or verify the DAW executable and transaction log as exact files")
    parser.add_argument("--require-host-transactions", action="store_true",
                        help="Match a structured DAW transaction log to the version 5 trace and checkpoints")
    parser.add_argument("--source-commit", help="Record a full Git SHA, or require it and the same checker on replay")
    parser.add_argument("--require-history", action="store_true", help="Require persisted Undo and Redo OSTFP exports")
    parser.add_argument("--require-stale", action="store_true", help="Require persisted history and stale proposal rejection")
    parser.add_argument("--require-reopen-isolation", action="store_true",
                        help="Require rejection of a prior project instance's subscription after reopening")
    parser.add_argument("--require-storage-revisions", action="store_true",
                        help="Require unchanged storage revision tokens across refusal and reopen")
    parser.add_argument("--require-native-wire", action="store_true",
                        help="Require the VST3 descriptor, request and response and compare them to the committed edit")
    evidence = parser.add_mutually_exclusive_group(required=True)
    evidence.add_argument("--evidence", type=Path)
    evidence.add_argument("--verify-evidence", type=Path)
    parser.add_argument("--from-exports", action="store_true",
                        help="Check DAW exports and write a report without launching an adapter")
    parser.add_argument("--artifacts", type=Path, help="New export directory for a live run, or existing directory for verification")
    args = parser.parse_args()
    if args.verify_reference_packages and args.verify_evidence is None:
        parser.error("--verify-reference-packages requires --verify-evidence.")
    if args.source_commit is not None and not fullmatch(r"[0-9a-f]{40}", args.source_commit):
        parser.error("--source-commit requires a 40-digit lowercase Git SHA.")
    native_state = None
    if args.vst3_state is not None:
        class_id, state_file = args.vst3_state
        if not fullmatch(r"[0-9a-fA-F]{32}", class_id):
            parser.error("--vst3-state requires a 32-digit hexadecimal class ID.")
        native_state = (class_id.upper(), Path(state_file).resolve(strict=True))
    fixture = FIXTURE.read_bytes()
    checks = {"require_history": args.require_history, "require_stale": args.require_stale,
              "require_native_wire": args.require_native_wire,
              "require_reopen_isolation": args.require_reopen_isolation,
              "require_storage_revisions": args.require_storage_revisions}
    host_executable, host_log = args.host_evidence or (None, None)
    if args.require_host_transactions and host_log is None:
        parser.error("--require-host-transactions requires --host-evidence.")
    if args.require_host_transactions:
        checks["require_storage_revisions"] = True
    if args.verify_evidence is not None:
        if args.artifacts is None or any((args.from_exports, args.vst3, args.host_adapter, args.adapter_arg,
                                          args.host_build, args.single_note)):
            parser.error("Offline verification requires --artifacts and does not launch a host adapter.")
        report = load_evidence_json(args.verify_evidence.read_bytes(), "Project Sync report")
        loader, module = args.verify_native or (None, None)
        fingerprints = file_fingerprints(adapterSha256=args.verify_adapter_executable, adapterScriptSha256=args.adapter_script,
                                         loaderSha256=loader, toolSha256=module,
                                         hostExecutableSha256=host_executable)
        fingerprints.update(host_log_fingerprint(host_log))
        if native_state is not None:
            class_id, state_path = native_state
            require(report.get("vst3ClassId") == class_id, "The supplied class ID differs from recorded vst3ClassId.")
            fingerprints.update(file_fingerprints(vst3StateSha256=state_path))
        for field, digest in fingerprints.items():
            require(report.get(field) == digest, f"The supplied file differs from recorded {field}.")
        if args.verify_reference_packages:
            require(report.get("referencePackages") == reference_packages(include_sqlite=True),
                    "The reference SDK packages differ from the report or were not recorded.")
        exports = read_exports(args.artifacts, **checks)
        verify_evidence(report, exports, fixture, source_commit=args.source_commit, **checks)
        if args.require_host_transactions or "hostTransactionAudit" in report:
            audit = check_host_transactions(host_log, report["hostBuild"], report["trace"],
                                            fingerprints.get("hostTransactionLogSha256"))
            require(report.get("hostTransactionAudit") == audit, "DAW transaction audit differs from the recorded report.")
        print(f"{len(report['trace']['stages'])} Project Sync stages and {len(package_names(report['trace']['traceVersion']))} OSTFP exports verified offline")
        return
    if args.from_exports:
        if args.artifacts is None or not args.host_build or not args.host_build.strip():
            parser.error("Import requires --artifacts and --host-build.")
        if any((args.vst3, args.vst3_state, args.host_adapter, args.adapter_script, args.adapter_arg,
                args.verify_adapter_executable, args.verify_native)):
            parser.error("Import cannot use adapter, native binary or state options.")
        if args.evidence.exists():
            parser.error("The evidence file must not already exist.")
        exports = read_exports(args.artifacts, **checks)
        trace = check_exports(exports, fixture, selected_note_ids=[NOTE_ID] if args.single_note else None, **checks)
        fingerprints = file_fingerprints(hostExecutableSha256=host_executable)
        fingerprints.update(host_log_fingerprint(host_log))
        if args.require_host_transactions:
            fingerprints["hostTransactionAudit"] = check_host_transactions(
                host_log, args.host_build, trace, fingerprints["hostTransactionLogSha256"])
        write_evidence(args.evidence, args.host_build, exports, fixture, trace, fingerprints=fingerprints,
                       source_commit=args.source_commit, single_note=args.single_note, imported=True)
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
    files["hostExecutableSha256"] = host_executable
    if native_state is not None:
        files["vst3StateSha256"] = native_state[1]
    fingerprints = file_fingerprints(**files)
    previous_log = file_fingerprints(hostTransactionLogSha256=host_log if host_log and host_log.is_file() else None)
    packages = reference_packages(include_sqlite=True)
    with TemporaryDirectory(prefix="ostf-tools-project-sync-") as directory:
        command = [adapter, *([script] if script else []), *args.adapter_arg]
        folder = Path(directory)
        host_transactions = ({"path": str(host_log.resolve()), "hostBuild": args.host_build}
                             if args.require_host_transactions else None)
        run_adapter(command, native, folder, fixture, native_state=native_state, single_note=args.single_note,
                    host_transactions=host_transactions, **checks)
        require(file_fingerprints(**files) == fingerprints,
                "The adapter, loader, Tool, host executable or component state changed during Project Sync verification.")
        exports = read_exports(folder, **checks)
    trace = check_exports(exports, fixture, selected_note_ids=[NOTE_ID] if args.single_note else None, **checks)
    require(reference_packages(include_sqlite=True) == packages,
            "The configured reference SDK packages changed during Project Sync verification.")
    captured_log = host_log_fingerprint(host_log)
    if host_log is not None:
        require(captured_log != previous_log, "The DAW transaction log did not change during Project Sync verification.")
    fingerprints.update(captured_log)
    if args.require_host_transactions:
        fingerprints["hostTransactionAudit"] = check_host_transactions(
            host_log, args.host_build, trace, captured_log["hostTransactionLogSha256"])
    if args.artifacts is not None:
        args.artifacts.mkdir()
        for name, content in exports.items():
            with (args.artifacts / name).open("xb") as file:
                file.write(content)
    write_evidence(args.evidence, args.host_build, exports, fixture, trace, fingerprints=fingerprints,
                   source_commit=args.source_commit, native_state=native_state, single_note=args.single_note,
                   packages=packages)


if __name__ == "__main__":
    main()
