# SPDX-License-Identifier: MIT
"""Run the Project Sync acceptance scenario with a DAW-owned project and history.

The adapter supplies open(source, notes), read(), commit(revision, candidate,
changes), undo(revision), redo(revision), save(name), saved(), and reopen(). Mutations return
readbacks from the native project. Save, saved, and reopen also return the
native checkpoint token. Each open instance has a distinct identity.
"""

from dataclasses import dataclass
from io import BytesIO
import json
from pathlib import Path
import subprocess
from zipfile import ZipFile

from check_project_sync import GRANT_REPLACEMENT, SYNC_EXPORT_LIMITS, check_exports, read_exports, require, selected_clip, sha256
from preflight_editing_profile import sdk, SdkError
from ostf_sdk.tools import ProjectSyncClient, ProjectSyncHost


@dataclass(frozen=True)
class NativeSnapshot:
    instance: str
    revision: str
    archive: bytes
    notes: tuple[tuple[int, int], ...]


@dataclass(frozen=True)
class NativeCheckpoint:
    revision: str
    project: NativeSnapshot


def encode(value):
    return json.dumps(value, separators=(",", ":")).encode()


def notes_from_archive(archive, ids):
    with ZipFile(BytesIO(archive)) as package:
        manifest = json.loads(package.read("manifest.json"))
        score = json.loads(package.read(manifest["score"]["path"]))
    notes = {note["id"]: note for note in selected_clip(score)["notes"]}
    return [notes[note_id] for note_id in ids]


def checked_native_notes(snapshot, expected_archive, ids):
    require(snapshot.archive == expected_archive, "The native archive differs from the expected project.")
    notes = notes_from_archive(snapshot.archive, ids)
    require(snapshot.notes == tuple((note["pitch"], note["velocity"]) for note in notes),
            "Native notes and the embedded Score differ.")
    return notes


def velocity_rows(changes):
    return [{"noteId": change.note_id, "before": change.before, "after": change.after} for change in changes]


def stage_velocities(source, target, ids, changes):
    identity = sdk.ByteSequence.capture(source, SYNC_EXPORT_LIMITS.max_archive_bytes).identify()
    return sdk.write_ostfp_note_velocities(
        source, identity, SYNC_EXPORT_LIMITS, track_id=target["trackId"], clip_id=target["clipId"],
        selected_note_ids=ids, changes=changes, candidate=True,
    ).copy_bytes()


def native_tool(native, directory, selection, notes):
    loader, module = native
    command = [loader, module]
    state = selection.get("vst3State")
    if state:
        command += ["--class-id", state["classId"], "--state", state["path"]]

    def invoke(arguments, label):
        output = subprocess.check_output([*command, *arguments], timeout=15)
        matches = [line.removeprefix(label) for line in output.splitlines() if line.startswith(label)]
        require(len(matches) == 1, "The native Tool did not produce exactly one expected message.")
        return matches[0]

    descriptor = invoke([], b"OSTF Tools descriptor: ")
    operation, target = selection["operation"], "note-selection"
    offer = {"revisions": [1], "operations": [
        {"operation": operation, "target": target, "requiredHostFeatures": []},
    ]}
    request = sdk.encode_draft_tool_proposal_request(
        offer, sdk.parse_draft_tool_description(descriptor), target, {"edit-transaction"}, operation,
        encode([{"noteId": note["id"], "before": note.get("velocity")} for note in notes]),
    )
    request_path = directory / "vst3-request.json"
    request_path.write_bytes(request)
    proposal = invoke(["--proposal-request", str(request_path)], b"OSTF Tools shared proposal: ")
    (directory / "vst3-descriptor.json").write_bytes(descriptor)
    (directory / "vst3-proposal.json").write_bytes(proposal)
    return sdk.parse_draft_velocity_changes(proposal)


def capture(native, source, selection, directory):
    require(selection["traceVersion"] == 5 and selection["operation"] == "edit-note-velocity",
            "The native scenario requires Project Sync version 5 and velocity editing.")
    ids = selection["noteIds"]
    start = native.open(source, notes_from_archive(source, ids))
    native_head = start
    notes = checked_native_notes(start, source, ids)
    changes = native_tool(selection["native"], directory, selection, notes)
    candidate = stage_velocities(source, selection["target"], ids, changes)
    accepted = velocity_rows(changes)
    trace = {"traceVersion": 5, "stages": [], "checkpoints": {}}
    journal = []
    clients = {}
    write_grants = set()

    def views(snapshot, expected_archive):
        note = checked_native_notes(snapshot, expected_archive, ids)[0]
        return {key: sdk.ByteSequence.capture(encode(value), 65_536)
                for key, value in (("note", {"notes": [note]}), ("pitch", {"pitch": note["pitch"]}))}

    def wire(reply, minimum=None):
        return {"subscriptionId": reply.subscription_id,
                "minimumRevision": reply.project_revision if minimum is None else minimum,
                "projectRevision": reply.project_revision, "view": json.loads(reply.view.copy_bytes())}

    def attach(slot, initial):
        clients[slot] = ProjectSyncClient(initial)
        return wire(initial)

    def record(stage, reads=(), **details):
        observations = list(reads)
        notices = []
        subscriptions = {}
        for slot, client in clients.items():
            previous = client.snapshot
            subscriptions[slot] = previous.subscription_id
            notice = host.notice(previous.subscription_id, previous.project_revision)
            if notice is not None:
                notices.append(notice)
                require(client.notify(notice), "Tool rejected a new notice.")
                request = client.read_request()
                reply = host.read(request["subscriptionId"], request["projectRevision"])
                require(client.accept(reply), "Tool rejected the refreshed snapshot.")
                observations.append(wire(reply, request["projectRevision"]))
        trace["stages"].append({"stage": stage, "revision": host.project_revision, "subscriptions": subscriptions,
                                "notices": notices, "reads": observations, **details})

    def export(stage, name, checkpoint, expected_archive, attempt=None):
        views(checkpoint.project, expected_archive)
        raw = checkpoint.project.archive
        with (directory / name).open("xb") as output:
            output.write(raw)
        digest = sha256(raw)
        trace["checkpoints"][name] = {"revision": checkpoint.revision, "sha256": digest}
        journal.append({"stage": stage, "projectRevision": host.project_revision, "export": name,
                        "storageRevision": checkpoint.revision, "sha256": digest,
                        **({key: attempt[key] for key in ("proposalId", "outcome")} if attempt else {})})

    def submit(subscription, base, changes_to_apply):
        host.read(subscription, host.project_revision)
        if subscription not in write_grants:
            raise SdkError("SDK.INVALID_ARGUMENT", "The subscription has no edit grant.")
        if base != host.project_revision:
            raise SdkError("SDK.STALE_ARTIFACT", "The proposal revision is stale.")
        require(changes_to_apply == accepted, "The proposal differs from the negotiated Tool response.")
        return native.commit(native_head.revision, candidate, accepted)

    def refuse(stage, name, subscription, base, proposal_id, expected_code, outcome, proposed, checkpoint):
        before = native.read()
        try:
            submit(subscription, base, proposed)
        except SdkError as error:
            require(error.diagnostic.code == expected_code, f"{stage}: unexpected refusal code.")
        else:
            raise ValueError(f"{stage}: the disallowed edit committed.")
        require(native.read() == before and native.saved() == checkpoint, f"{stage}: refusal changed the native project.")
        attempt = {"subscriptionId": subscription, "proposalId": proposal_id, "outcome": outcome, "proposal": proposed}
        if stage != "denied":
            attempt["baseRevision"] = base
        record(stage, attempt=attempt)
        export(stage, name, native.saved(), before.archive, attempt)

    host = ProjectSyncHost(start.instance, views(start, source))
    editor = host.subscribe("note")
    write_grants.add(editor.subscription_id)
    observer = host.subscribe("note")
    record("open", [attach("editor", editor), attach("observer", observer)])
    committed = submit(editor.subscription_id, 1, accepted)
    native_head = committed
    host.publish_committed(1, views(committed, candidate))
    edit = {"proposalId": "velocity-edit", "outcome": "committed"}
    journal.append({"stage": "edit", "projectRevision": host.project_revision, **edit})
    record("edit", attempt={**edit, "subscriptionId": editor.subscription_id, "proposal": accepted})
    old_notice = host.notice(observer.subscription_id, observer.project_revision)
    old_reply = host.read(observer.subscription_id, old_notice["projectRevision"])
    clients["observer"].disconnect()
    observer = host.replace_subscription(observer.subscription_id, "pitch")
    record("narrow", [attach("observer", observer)])
    require(not clients["observer"].notify(old_notice) and not clients["observer"].accept(old_reply),
            "The new observer accepted a retired grant's reply.")
    late = wire(old_reply)
    del late["minimumRevision"]
    record("late", replayed={"notice": old_notice, "reply": late})
    saved = native.save("saved")
    native_head = saved.project
    export("save", "saved.ostfp", saved, candidate)
    record("save")
    host.publish_committed(2, views(native.undo(native_head.revision), source))
    undone = native.save("undone")
    native_head = undone.project
    export("undo", "undone.ostfp", undone, source)
    record("undo")
    refuse("stale", "stale.ostfp", editor.subscription_id, 1, "stale-velocity-edit",
           "SDK.STALE_ARTIFACT", "stale-revision", accepted, undone)
    refuse("denied", "denied.ostfp", observer.subscription_id, 3, "ungranted-velocity-edit",
           "SDK.INVALID_ARGUMENT", "not-authorized", accepted, undone)

    queued_editor = host.subscribe("note")
    write_grants.add(queued_editor.subscription_id)
    queued_client = ProjectSyncClient(queued_editor)
    queued_revision = queued_editor.project_revision
    queued_client.disconnect()
    narrowed = host.replace_subscription(queued_editor.subscription_id, "pitch")
    write_grants.remove(queued_editor.subscription_id)
    narrowed_client = ProjectSyncClient(narrowed)
    require(not narrowed_client.accept(queued_editor), "The narrowed client accepted a retired snapshot.")
    before = native.read()
    refusals = {}
    for label, subscription_id, expected_code in (
        ("retiredWrite", queued_editor.subscription_id, "SDK.STALE_ARTIFACT"),
        ("readOnlyWrite", narrowed.subscription_id, "SDK.INVALID_ARGUMENT"),
    ):
        try:
            submit(subscription_id, queued_revision, accepted)
        except SdkError as error:
            require(error.diagnostic.code == expected_code, f"{label}: unexpected refusal code.")
            refusals[label] = error.diagnostic.code
        else:
            raise ValueError(f"{label}: the disallowed edit reached the native project.")
        require(native.read() == before and native.saved() == undone,
                f"{label}: refusal changed the native project or saved checkpoint.")
        require(host.project_revision == queued_revision and all(
            host.notice(sub.subscription_id, queued_revision) is None for sub in (editor, observer, narrowed)
        ), f"{label}: refusal published a project revision.")

    host.publish_committed(3, views(native.redo(native_head.revision), candidate))
    redone = native.save("redone")
    native_head = redone.project
    export("redo", "redone.ostfp", redone, candidate)
    record("redo")
    retired = editor.subscription_id
    host.close()
    write_grants.clear()
    for client in clients.values():
        client.disconnect()
    reopened = native.reopen()
    native_head = reopened.project
    require(reopened.project.instance != redone.project.instance and reopened.revision == redone.revision,
            "Native reopen must use a new instance of the same persisted checkpoint.")
    host = ProjectSyncHost(reopened.project.instance, views(reopened.project, candidate))
    editor = host.subscribe("note")
    write_grants.add(editor.subscription_id)
    observer = host.subscribe("pitch")
    record("reopen", [attach("editor", editor), attach("observer", observer)])
    export("reopen", "reopened.ostfp", reopened, candidate)
    refuse("retired", "retired.ostfp", retired, 1, "previous-instance-edit", "SDK.STALE_ARTIFACT",
           "stale-subscription", [{"noteId": ids[0], "before": accepted[0]["after"], "after": 80}], reopened)
    (directory / "project-sync.json").write_bytes(encode(trace))
    (directory / GRANT_REPLACEMENT).write_bytes(encode({
        "projectRevision": queued_revision, **refusals,
        "undoArchiveSha256": sha256(undone.project.archive),
        "redoArchiveSha256": sha256(redone.project.archive),
        "reopenArchiveSha256": sha256(reopened.project.archive),
    }))
    exports = read_exports(directory, require_native_wire=True, require_storage_revisions=True)
    check_exports(exports, source, require_native_wire=True, require_storage_revisions=True, selected_note_ids=ids)
    if observed := selection.get("hostTransactions"):
        Path(observed["path"]).write_bytes(encode({
            "format": "OSTF-Tools-Project-Sync-Host-Transactions", "version": 1,
            "hostBuild": observed["hostBuild"], "events": journal,
        }))
