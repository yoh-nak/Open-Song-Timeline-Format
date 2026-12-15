# SPDX-License-Identifier: MIT
"""Exercise two edit grants against one DAW native velocity transaction boundary."""

from argparse import ArgumentParser
import json
from pathlib import Path

from check_project_sync import NOTE_IDS, equal_observation, load_evidence_json, require, sha256
from native_project_conflict import (
    COMPETING, FIXTURE, OPERATION, TARGET, capture as capture_conflict, observed, read, verify as verify_conflict,
)
from native_project_sync import SdkError, checked_native_notes, encode, notes_from_archive, sdk, stage_velocities, velocity_rows
from ostf_sdk.tools import ProjectSyncHost, negotiate_draft_tool, parse_draft_tool_description
from preflight_editing_profile import preflight_archive_edit
from project_sync_pitch_observer import ToolClientProcess, wire_snapshot


FORMAT = "OSTF-Two-Native-Editors-Evidence-1"
NATIVE_INSTANCE_GUARD = "native-project-instance-guard"
NOTE = NOTE_IDS[0]
HOST_OFFER = {"revisions": [1], "operations": [
    {"operation": OPERATION, "target": "note-selection", "requiredHostFeatures": []},
]}
TOOL_DESCRIPTION = {"revisions": [1], "operations": [
    {"operation": OPERATION, "target": "note-selection", "requiredHostFeatures": ["edit-transaction"]},
]}


def proposal(view, proposal_id, changes):
    return {"subscriptionId": view["subscriptionId"], "baseRevision": view["projectRevision"],
            "operation": OPERATION, "proposalId": proposal_id, "changes": changes}


class TwoEditors:
    """A serialized DAW adapter. The callers supply authenticated channel identities."""

    def __init__(self, native, client, directory, *, require_instance_guard=False):
        self.native = native
        self.client = client
        self.directory = directory
        self.events = []
        self.require_instance_guard = require_instance_guard

    def require_native_guard(self):
        features = getattr(self.native, "archive_edit_features", [])
        result = preflight_archive_edit(
            "embedded-project", features,
            "two-editors", require_native_revision_guard=True,
        )
        if result["status"] != "eligible":
            diagnostic = result["diagnostic"]
            raise SdkError(diagnostic["code"], "Missing host features: " + ", ".join(diagnostic["missingHostFeatures"]),
                           pointer=diagnostic["pointer"])
        if self.require_instance_guard or NATIVE_INSTANCE_GUARD in features:
            if NATIVE_INSTANCE_GUARD not in features or not callable(getattr(self.native, "mutate_project", None)):
                raise SdkError("TOOLS.ARCHIVE_HOST_FEATURE_UNAVAILABLE",
                               "The adapter needs a native mutation that checks both project instance and revision.",
                               pointer="/archiveEditFeatures")

    def mutate_native(self, operation, legacy, expected_revision, *payload):
        self.require_native_guard()
        if NATIVE_INSTANCE_GUARD in self.native.archive_edit_features:
            return self.native.mutate_project(operation, self.instance, expected_revision, *payload)
        return legacy(expected_revision, *payload)

    @staticmethod
    def views(notes):
        return {name: sdk.ByteSequence.capture(encode(value), 65_536)
                for name, value in (("clip", {"notes": notes}), ("note", {"notes": notes[:1]}),
                                    ("pitch", {"pitch": notes[0]["pitch"]}))}

    def attach(self, snapshot, stage):
        notes = checked_native_notes(snapshot, snapshot.archive, NOTE_IDS)
        self.instance = snapshot.instance
        self.host = ProjectSyncHost(snapshot.instance, self.views(notes))
        self.grants = {
            key: (wire_snapshot(self.host.subscribe(scope)), allow)
            for key, scope, allow in (("vst", "clip", NOTE_IDS), ("js", "note", (NOTE,)), ("reader", "pitch", ()))
        }
        self.committed_ids = set()
        view, _ = self.grants["js"]
        self.client.exchange(stage, "attach", view, {"accepted": True, "revision": 1, "velocity": notes[0]["velocity"]})
        self.events.append({"stage": stage, "grants": {key: snapshot for key, (snapshot, _) in self.grants.items()}})

    def publish(self, stage, snapshot, archive):
        self.require_instance(snapshot)
        notes = checked_native_notes(snapshot, archive, NOTE_IDS)
        revision = self.host.publish_committed(self.host.project_revision, self.views(notes))
        initial, _ = self.grants["js"]
        notice = self.host.notice(initial["subscriptionId"], revision - 1)
        require(notice is not None, "A successful native edit must notify the second editor.")
        self.client.exchange(stage, "notice", notice, {"accepted": True, "request": notice})
        reply = wire_snapshot(self.host.read(notice["subscriptionId"], revision))
        self.client.exchange(stage, "reply", reply,
                             {"accepted": True, "revision": revision, "velocity": notes[0]["velocity"]})

    def require_instance(self, snapshot):
        if snapshot.instance != self.instance:
            raise SdkError("SDK.STALE_ARTIFACT", "The native project instance changed.",
                           pointer="/project/instance")

    def require_native_revision(self, expected_revision):
        current = self.native.read()
        self.require_instance(current)
        if current.revision != expected_revision:
            raise SdkError("SDK.STALE_ARTIFACT", "The native project changed after the authorized read.",
                           pointer="/project/revision")
        return current

    def submit(self, channel, envelope, expected_revision, apply, *, operation="commit"):
        initial, allowed = self.grants[channel]
        self.host.read(envelope["subscriptionId"], self.host.project_revision)
        if envelope["subscriptionId"] != initial["subscriptionId"] or not allowed:
            raise SdkError("SDK.INVALID_ARGUMENT", "The channel has no write grant for the subscription.")
        base = envelope["baseRevision"]
        if type(base) is not int or not 1 <= base <= self.host.project_revision:
            raise SdkError("SDK.INVALID_ARGUMENT", "The proposal revision is outside the project history.")
        if base != self.host.project_revision:
            raise SdkError("SDK.STALE_ARTIFACT", "The editor must read the current project before submitting.")
        proposal_id = envelope["proposalId"]
        if not isinstance(proposal_id, str) or not proposal_id:
            raise SdkError("SDK.INVALID_ARGUMENT", "The channel must supply a proposal ID.")
        if proposal_id in self.committed_ids:
            raise SdkError("SDK.IDEMPOTENCY_CONFLICT", "The proposal ID was already applied in this project instance.")
        changes = sdk.parse_draft_velocity_changes(encode(envelope["changes"]))
        if envelope["operation"] != OPERATION or not changes or any(change.note_id not in allowed for change in changes):
            raise SdkError("SDK.INVALID_ARGUMENT", "The proposal exceeds the channel's operation or note grant.")
        self.require_native_guard()
        current = self.require_native_revision(expected_revision)
        archive = stage_velocities(current.archive, TARGET, list(allowed), changes)
        if all(change.before == change.after for change in changes):
            raise SdkError("SDK.INVALID_ARGUMENT", "The proposal leaves all selected notes unchanged.",
                           pointer="/proposal")
        result = self.mutate_native(operation, apply, expected_revision, archive, velocity_rows(changes))
        self.committed_ids.add(proposal_id)
        self.publish(proposal_id, result, archive)
        self.events.append({"stage": "committed", "channel": channel, "proposal": envelope,
                            "hostRevision": self.host.project_revision, "native": observed(result)})
        return result

    def refuse(self, channel, envelope, reason, stage):
        before = self.native.read()
        history = self.native.history()
        host_revision = self.host.project_revision
        try:
            self.submit(channel, envelope, before.revision, self.native.commit)
        except SdkError as error:
            require(error.diagnostic.code == reason, f"{stage}: the edit returned the wrong diagnostic.")
        else:
            raise ValueError(f"{stage}: the disallowed proposal committed.")
        require(self.native.read() == before and self.native.history() == history
                and self.host.project_revision == host_revision, f"{stage}: refusal changed the project or history.")
        self.events.append({"stage": stage, "channel": channel, "proposal": envelope, "code": reason,
                            "hostRevision": host_revision, "native": observed(before)})

    def open(self, source, notes):
        self.require_native_guard()
        initial = self.native.open(source, notes)
        self.attach(initial, "open")
        return initial

    def commit_competing(self, revision, candidate, changes):
        a, _ = self.grants["vst"]
        b, _ = self.grants["js"]
        reader, _ = self.grants["reader"]
        first_wire = read(self.directory / "preview", "vst3-proposal.json", 65_536)
        self.delayed = proposal(a, "initial-vst", velocity_rows(sdk.parse_draft_velocity_changes(first_wire)))
        description = self.client.exchange("open", "describe", {}, TOOL_DESCRIPTION)
        capabilities = parse_draft_tool_description(encode(description))
        agreement = negotiate_draft_tool(HOST_OFFER, capabilities, "note-selection", {"edit-transaction"})
        require(agreement is not None and OPERATION in agreement["operations"], "The JavaScript Tool did not negotiate the edit.")
        b_request = {"subscriptionId": b["subscriptionId"], "baseRevision": b["projectRevision"],
                     "operation": OPERATION, "proposalId": "js-edit", "noteId": NOTE}
        envelope = self.client.exchange("open", "propose", b_request)
        require(equal_observation(envelope, proposal(b, "js-edit", changes)), "Unexpected JavaScript Tool proposal.")
        self.events.append({"stage": "prepared", "vst": self.delayed, "js": envelope})
        self.refuse("reader", envelope, "SDK.INVALID_ARGUMENT", "wrong-channel")
        self.refuse("reader", proposal(reader, "reader-write", changes), "SDK.INVALID_ARGUMENT", "read-only")
        outside = [{"noteId": NOTE_IDS[1], "before": 96, "after": 70}]
        self.refuse("js", proposal(b, "outside-note", outside), "SDK.INVALID_ARGUMENT", "outside-note")
        applied = self.submit("js", envelope, revision, self.native.commit_competing, operation="compete")
        require(applied.archive == candidate, "The second editor did not produce the expected native checkpoint.")
        current_a = wire_snapshot(self.host.read(a["subscriptionId"], self.host.project_revision))
        duplicate = proposal(current_a, envelope["proposalId"], [{"noteId": NOTE, "before": 75, "after": 80}])
        self.refuse("vst", duplicate, "SDK.IDEMPOTENCY_CONFLICT", "duplicate-id")
        return applied

    def commit(self, revision, candidate, changes):
        a, _ = self.grants["vst"]
        current = self.native.read()
        self.require_instance(current)
        if revision != current.revision:
            self.refuse("vst", self.delayed, "SDK.STALE_ARTIFACT", "stale-editor")
            # A request already in transit must also fail at the DAW's native revision guard.
            return self.mutate_native("commit", self.native.commit, revision, candidate, changes)
        refreshed = wire_snapshot(self.host.read(a["subscriptionId"], self.host.project_revision))
        envelope = proposal(refreshed, "refreshed-vst", changes)
        applied = self.submit("vst", envelope, revision, self.native.commit)
        require(applied.archive == candidate, "The refreshed Tool proposal produced an unexpected archive.")
        return applied

    def read(self):
        return self.native.read()

    def history(self):
        return self.native.history()

    def undo(self, revision):
        self.require_native_revision(revision)
        result = self.mutate_native("undo", self.native.undo, revision)
        self.publish("undo", result, result.archive)
        return result

    def redo(self, revision):
        self.require_native_revision(revision)
        result = self.mutate_native("redo", self.native.redo, revision)
        self.publish("redo", result, result.archive)
        return result

    def save(self, name):
        return self.native.save(name)

    def saved(self):
        return self.native.saved()

    def reopen(self):
        old, _ = self.grants["js"]
        self.host.close()
        self.client.exchange("reopen", "disconnect", {}, {"accepted": True})
        checkpoint = self.native.reopen()
        self.attach(checkpoint.project, "reopen")
        self.refuse("js", proposal(old, "old-instance", COMPETING), "SDK.STALE_ARTIFACT", "old-instance")
        return checkpoint


def capture(native, selection, directory, client, *, require_instance_guard=False):
    adapter = TwoEditors(native, client, directory, require_instance_guard=require_instance_guard)
    conflict = capture_conflict(adapter, selection, directory)
    transcript = encode(client.transcript)
    (directory / "editor-client.json").write_bytes(transcript)
    report = {"format": FORMAT, "conflictSha256": sha256(read(directory, "conflict.json")),
              "clientSha256": sha256(transcript), "events": adapter.events}
    (directory / "two-editors.json").write_bytes(encode(report))
    verify(directory, expected_conflict=conflict)
    return report


def verify(directory, command=None, *, expected_conflict=None):
    conflict = expected_conflict if expected_conflict is not None else verify_conflict(directory)
    report = load_evidence_json(read(directory, "two-editors.json"), "two-editors.json")
    wire = read(directory, "editor-client.json", 65_536)
    require(report["format"] == FORMAT and report["conflictSha256"] == sha256(read(directory, "conflict.json"))
            and report["clientSha256"] == sha256(wire), "The two-editor evidence does not match its captures.")
    sequence = ["open", "prepared", "wrong-channel", "read-only", "outside-note",
                "committed", "duplicate-id", "stale-editor", "committed", "reopen", "old-instance"]
    require([row["stage"] for row in report["events"]] == sequence, "The two-editor event order differs.")
    opened, prepared, wrong, reader, outside, winner, duplicate, stale, fresh, reopened, retired = report["events"]
    a, b, monitor = (opened["grants"][key] for key in ("vst", "js", "reader"))
    def expected_grants(state, archive):
        instance = conflict[state]["instance"]
        notes = notes_from_archive(archive, NOTE_IDS)
        views = ({"notes": notes}, {"notes": notes[:1]}, {"pitch": notes[0]["pitch"]})
        return {channel: {"subscriptionId": f"{instance}:{index}", "projectRevision": 1, "view": view}
                for index, (channel, view) in enumerate(zip(("vst", "js", "reader"), views, strict=True), 1)}

    require(equal_observation(opened["grants"], expected_grants("open", FIXTURE.read_bytes())),
            "The starting edit grants differ.")
    require(equal_observation(prepared["vst"], proposal(a, "initial-vst", [
        {"noteId": NOTE, "before": 100, "after": 90}]))
        and equal_observation(prepared["js"], proposal(b, "js-edit", COMPETING)), "The shared-base proposals differ.")
    require(equal_observation(winner, {"stage": "committed", "channel": "js", "proposal": prepared["js"],
                                     "hostRevision": 2, "native": conflict["competing"]}),
            "The second editor did not win exactly one native commit.")
    refreshed = {**a, "projectRevision": 2}
    require(equal_observation(fresh, {"stage": "committed", "channel": "vst",
        "proposal": proposal(refreshed, "refreshed-vst", [{"noteId": NOTE, "before": 75, "after": 65}]),
        "hostRevision": 3, "native": conflict["refreshed"]}), "The refreshed editor did not commit its new proposal.")
    reopened_b = reopened["grants"]["js"]
    require(equal_observation(reopened["grants"], expected_grants("reopen", read(directory, "reopened.ostfp"))),
            "The reopened Tool grants do not match storage.")
    rejected = (
        (wrong, "reader", prepared["js"], "SDK.INVALID_ARGUMENT", 1, "open"),
        (reader, "reader", proposal(monitor, "reader-write", COMPETING), "SDK.INVALID_ARGUMENT", 1, "open"),
        (outside, "js", proposal(b, "outside-note", [{"noteId": NOTE_IDS[1], "before": 96, "after": 70}]),
         "SDK.INVALID_ARGUMENT", 1, "open"),
        (duplicate, "vst", proposal(refreshed, "js-edit", [{"noteId": NOTE, "before": 75, "after": 80}]),
         "SDK.IDEMPOTENCY_CONFLICT", 2, "competing"),
        (stale, "vst", prepared["vst"], "SDK.STALE_ARTIFACT", 2, "competing"),
        (retired, "js", proposal(b, "old-instance", COMPETING), "SDK.STALE_ARTIFACT", 1, "reopen"),
    )
    for row, channel, expected, code, revision, state in rejected:
        require(equal_observation(row, {"stage": row["stage"], "channel": channel, "proposal": expected, "code": code,
                                       "hostRevision": revision, "native": conflict[state]}),
                f"{row['stage']}: the refusal or preserved state differs.")
    check_client(load_evidence_json(wire, "editor-client.json"), b, reopened_b, prepared["js"], command)
    return report


def check_client(transcript, opening, reopened, competed, command):
    expected = [
        ("open", "attach", opening, {"accepted": True, "revision": 1, "velocity": 100}),
        ("open", "describe", {}, TOOL_DESCRIPTION),
        ("open", "propose", {key: competed[key] for key in ("subscriptionId", "baseRevision", "operation", "proposalId")}
         | {"noteId": NOTE}, competed),
    ]
    for revision, (stage, velocity) in enumerate((("js-edit", 75), ("refreshed-vst", 65), ("undo", 75), ("redo", 65)), 2):
        notice = {"subscriptionId": opening["subscriptionId"], "projectRevision": revision}
        note = {**opening["view"]["notes"][0], "velocity": velocity}
        expected.extend(((stage, "notice", notice, {"accepted": True, "request": notice}),
                         (stage, "reply", {**notice, "view": {"notes": [note]}},
                          {"accepted": True, "revision": revision, "velocity": velocity})))
    expected.extend((("reopen", "disconnect", {}, {"accepted": True}),
                     ("reopen", "attach", reopened, {"accepted": True, "revision": 1, "velocity": 65})))
    require(equal_observation(transcript, [{"stage": stage, "request": {"type": type_, "message": message},
                                           "response": response} for stage, type_, message, response in expected]),
            "The independent editor transcript differs from the granted views and applied edits.")
    if command:
        with ToolClientProcess(command) as client:
            for args in expected:
                client.exchange(*args)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--editor", nargs=2, metavar=("RUNTIME", "CLIENT"))
    arguments = parser.parse_args()
    try:
        print(json.dumps(verify(arguments.directory, arguments.editor), indent=2))
    except (KeyError, OSError, ValueError, SdkError) as error:
        parser.exit(1, f"Could not replay the two-editor capture: {error}\n")
