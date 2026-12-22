"""Check save, restart and connection scope at an external host adapter boundary."""

from argparse import ArgumentParser, REMAINDER
from hashlib import sha256
import json
from math import isfinite
from pathlib import Path
from re import fullmatch
from shutil import which
import subprocess
from tempfile import TemporaryDirectory, TemporaryFile
from threading import Timer

from check_parameter_pipe import make_typed_request
from ostf_sdk import OstfpLimits, SdkError, inspect_edition_ostfp, parse_draft_tool_parameter_catalog
from parameter_pipe import decode_parameter_json


HOST = Path(__file__).with_name("parameter-pipe-host.mjs")
PROJECT = "javascript-gain-project"
DEVICES = ("lead", "backing")
TRACE_KIND = "OSTF-Tools-Parameter-Checkpoint-Trace"
COMMIT_PATTERN = "[0-9a-f]{40}"
DIRECT_CHECKPOINT_LIMITS = OstfpLimits(max_archive_bytes=16 * 1024 * 1024, max_members=1000,
                                      max_expanded_bytes=64 * 1024 * 1024)
STAGES = ("discover", "save-failure", "apply-and-retry", "reopen-apply-and-undo", "reopen-after-undo")
REOPEN_STAGES = ("reopen-unchanged-preview", "reopen-unchanged-retry")
ISOLATION_OBSERVATIONS = {"apply-and-retry": "open", "reopen-apply-and-undo": "apply-change"}
ORIGINAL = {"lead": [0.375, -0.1875, 0.09375, 0], "backing": [-0.25, 0.0625, 0, 0.125]}
LEAD_LOWERED = {**ORIGINAL, "lead": [0.125, -0.0625, 0.03125, 0]}
BOTH_LOWERED = {**LEAD_LOWERED, "backing": [-0.125, 0.03125, 0, 0.0625]}
AU_ORIGINAL = {"lead": [0.375, -0.1875, 0.09375, -0.375], "backing": [0.25, -0.125, 0.0625, -0.25]}
AU_LEAD_LOWERED = {**AU_ORIGINAL, "lead": [0.125, -0.0625, 0.03125, -0.125]}
AU_BOTH_LOWERED = {**AU_LEAD_LOWERED, "backing": AU_LEAD_LOWERED["lead"]}
VST3_CLAP_ORIGINAL = {"lead": [[0.75, -0.375, 0.1875, 0]], "backing": [[0.5, -0.25, 0.125, 0], [-0.5, 0.25, -0.125, 0]]}
VST3_CLAP_LEAD_LOWERED = {**VST3_CLAP_ORIGINAL, "lead": [[0.25, -0.125, 0.0625, 0]]}
VST3_CLAP_BOTH_LOWERED = {**VST3_CLAP_LEAD_LOWERED, "backing": [[0.25, -0.125, 0.0625, 0], [-0.25, 0.125, -0.0625, 0]]}
AU_CLAP_ORIGINAL = {"lead": [AU_ORIGINAL["lead"]], "backing": VST3_CLAP_ORIGINAL["backing"]}
AU_CLAP_LEAD_LOWERED = {**AU_CLAP_ORIGINAL, "lead": [AU_LEAD_LOWERED["lead"]]}
AU_CLAP_BOTH_LOWERED = {**AU_CLAP_LEAD_LOWERED, "backing": VST3_CLAP_BOTH_LOWERED["backing"]}
FIXTURE_PCM = {
    "javascript": (ORIGINAL, LEAD_LOWERED, BOTH_LOWERED),
    "au": (AU_ORIGINAL, AU_LEAD_LOWERED, AU_BOTH_LOWERED),
    "vst3-clap": (VST3_CLAP_ORIGINAL, VST3_CLAP_LEAD_LOWERED, VST3_CLAP_BOTH_LOWERED),
    "vst3-pair": tuple({"lead": state["lead"], "backing": state["backing"][:1]}
                       for state in (VST3_CLAP_ORIGINAL, VST3_CLAP_LEAD_LOWERED, VST3_CLAP_BOTH_LOWERED)),
    "clap-pair": tuple({"lead": [state["lead"][0], [-sample for sample in state["lead"][0]]],
                        "backing": state["backing"]}
                       for state in (VST3_CLAP_ORIGINAL, VST3_CLAP_LEAD_LOWERED, VST3_CLAP_BOTH_LOWERED)),
    "au-clap": (AU_CLAP_ORIGINAL, AU_CLAP_LEAD_LOWERED, AU_CLAP_BOTH_LOWERED),
}


def frame(method, **fields):
    return {"method": method, **fields}


def edit(catalog, request_id):
    proposal = make_typed_request(catalog, 25).decode()
    return frame("apply-change", instanceId=catalog["instanceId"], requestId=request_id, proposal=proposal)


def gain_catalog(catalog, parameter_id=None):
    if parameter_id is None:
        matches = [row for row in catalog["parameters"] if row.get("semantic", {}).get("id") == "gain.linearMultiplier"]
    else:
        matches = [row for row in catalog["parameters"] if row["id"] == parameter_id]
    assert len(matches) == 1, f"expected one selected gain for {catalog['instanceId']}"
    selected, = matches
    assert selected["type"] == "number" and selected["unit"] == "percent", "gain must be numeric percent"
    assert selected["access"]["read"] and selected["access"]["write"], "gain must be readable and writable"
    assert selected["minimum"] <= 25 <= selected["maximum"], "gain must accept 25 percent"
    return {**catalog, "parameters": [selected]}


def file_identity(path):
    digest = sha256()
    length = 0
    with path.open("rb") as source:
        for block in iter(lambda: source.read(65536), b""):
            digest.update(block)
            length += len(block)
    return {"sha256": digest.hexdigest(), "byteLength": length}


def check_identity(artifact):
    assert fullmatch("[0-9a-f]{64}", artifact["sha256"]) is not None, "invalid SHA-256"
    assert type(artifact["byteLength"]) is int and artifact["byteLength"] >= 0, "invalid artifact byte length"


def saved_observations(rows, pcm):
    normalized = []
    for row, audio in zip(rows, pcm, strict=True):
        assert row["phase"] == audio["phase"] and row["medium"] in ("memory", "sqlite", "file")
        assert type(row["storageRevision"]) is int and row["storageRevision"] > 0
        artifact = row["ostfp"]
        check_identity(artifact)
        assert artifact["byteLength"] > 0
        normalized.append({"phase": row["phase"], "medium": row["medium"], "storageRevision": row["storageRevision"],
                           "ostfp": {"sha256": artifact["sha256"], "byteLength": artifact["byteLength"]}})
    return normalized


def check_saved_trace(stages, *, require_saved_ostfp=False):
    observations = {stage["stage"]: stage.get("adapterSavedObservations") for stage in stages}
    if require_saved_ostfp:
        for record in stages:
            stage = record["stage"]
            rows = observations[stage]
            assert rows, f"missing saved OSTFP observations at {stage}"
            if stage == "save-failure":
                assert "checkpointFile" not in record, "failed save left a checkpoint file"
                continue
            medium = rows[0]["medium"]
            assert medium in ("sqlite", "file") and all(row["medium"] == medium for row in rows), (
                f"missing consistent durable storage at {stage}")
            artifact = record.get("checkpointFile")
            assert artifact is not None, f"missing checkpoint file identity at {stage}"
            check_identity(artifact)
            assert artifact["byteLength"] > 0, f"empty checkpoint file at {stage}"
            if medium == "file":
                assert artifact == rows[-1]["ostfp"], f"checkpoint file does not match the final OSTFP at {stage}"
    if not any(observations.values()):
        return
    opening, first = observations["apply-and-retry"]
    reopened, changed, undone = observations["reopen-apply-and-undo"]
    final, = observations["reopen-after-undo"]
    assert reopened["ostfp"] == first["ostfp"] == undone["ostfp"] == final["ostfp"], "reopened or undone OSTFP differs"
    assert changed["ostfp"] != first["ostfp"], "the second Apply did not change the saved OSTFP"
    if require_saved_ostfp:
        assert opening["ostfp"] != first["ostfp"], "the first Apply did not change the saved OSTFP"
        assert first["storageRevision"] == opening["storageRevision"] + 1, "the first Apply did not advance storage once"
    assert [row["storageRevision"] for row in (reopened, changed, undone, final)] == [
        first["storageRevision"], first["storageRevision"] + 1,
        first["storageRevision"] + 2, first["storageRevision"] + 2,
    ], "saved OSTFP revision sequence differs"
    for stage in REOPEN_STAGES:
        if stage in observations:
            assert observations[stage] == [final], "same-checkpoint reopen changed the saved OSTFP or its revision"


def check_reply(request, reply):
    assert isinstance(reply, dict), "invalid adapter reply"
    if request["method"] == "read-catalog":
        assert reply.keys() == {"catalog"} and isinstance(reply["catalog"], dict), "missing parameter catalog"
        source = json.dumps(reply["catalog"], ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        catalog = parse_draft_tool_parameter_catalog(source)
        assert catalog["instanceId"] == request["instanceId"], "catalog names a different instance"


def run(adapter, path, requests, *, reopen=False, timeout=60, record=None, export=None, observation_export=None):
    command = [*adapter, "--checkpoint", str(path)]
    if reopen:
        command.append("--reopen")
    if export is not None:
        command.extend(("--export-ostfp", str(export)))
    if observation_export is not None:
        phase, destination = observation_export
        command.extend(("--export-ostfp-observation", phase, str(destination)))
    replies = []
    sent = []
    with TemporaryFile() as observations, subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                                            stderr=observations) as child:
        deadline = Timer(timeout, child.kill)
        deadline.start()
        try:
            for entry in requests:
                request = entry(replies) if callable(entry) else entry
                sent.append(request)
                child.stdin.write(json.dumps(request).encode("utf-8") + b"\n")
                child.stdin.flush()
                line = child.stdout.readline(128 * 1024 + 1)
                if not line.endswith(b"\n") or len(line) > 128 * 1024:
                    observations.seek(0)
                    detail = observations.read().decode("utf-8", errors="replace")
                    raise AssertionError(f"no complete reply to {request['method']}\n{detail}")
                reply = decode_parameter_json(line)
                check_reply(request, reply)
                replies.append(reply)
            child.stdin.close()
            assert child.wait(timeout=5) == 0, "adapter failed after end of input"
        finally:
            deadline.cancel()
            if child.poll() is None:
                child.kill()
        observations.seek(0)
        stderr = observations.read().decode("utf-8")
    def records(prefix):
        return [json.loads(line[len(prefix):]) for line in stderr.splitlines() if line.startswith(prefix)]

    pcm = records("OSTF_PCM ")
    if record is not None:
        record.update(requests=sent, replies=replies, pcm=pcm)
        if not path.is_symlink() and path.is_file():
            record["checkpointFile"] = file_identity(path)
        saved = records("OSTF_SAVED ")
        if saved:
            record["adapterSavedObservations"] = saved_observations(saved, pcm)
    return replies, pcm


def applied(revision, value):
    return {"status": "applied", "revision": revision, "value": value}


def observation(phase, revision, pcm):
    return {"phase": phase, "revision": revision, "pcm": pcm}


def check_catalogs(replies, original, revision, lead, backing):
    for reply, key, value in zip(replies, DEVICES, (lead, backing), strict=True):
        catalog = reply["catalog"]
        initial = original[key]
        assert (catalog["projectId"], catalog["instanceId"], catalog["projectRevision"]) == (
            initial["projectId"], initial["instanceId"], revision), f"{key} catalog has an unexpected project, instance or revision"
        initial_parameter, = initial["parameters"]
        parameter, = [row for row in catalog["parameters"] if row["id"] == initial_parameter["id"]]
        assert parameter["value"] == value, f"{key} catalog has an unexpected value"


def read_catalog_requests(instance_ids):
    return [frame("read-catalog", instanceId=instance_id) for instance_id in instance_ids]


def plugin_identity(plugin):
    identity = (plugin["format"], plugin["pluginId"])
    assert all(isinstance(value, str) and value.strip() for value in identity), "invalid plug-in identity"
    return identity


def check_direct_checkpoint_bindings(checkpoint, row, instance_ids, *, phase=None):
    assert not checkpoint.is_symlink(), "direct OSTFP checkpoint is a symbolic link"
    with checkpoint.open("rb") as file:
        source = file.read(DIRECT_CHECKPOINT_LIMITS.max_archive_bytes + 1)
    package = inspect_edition_ostfp(source, DIRECT_CHECKPOINT_LIMITS)
    observations = row["adapterSavedObservations"]
    if phase is None:
        expected = observations[-1]
    else:
        matches = [item for item in observations if item["phase"] == phase]
        assert len(matches) == 1, f"expected one saved OSTFP observation for {phase}"
        expected, = matches
    assert package.original.identify().as_dict() == expected["ostfp"], (
        "inspected checkpoint bytes differ from the reported OSTFP")
    listed = row["replies"][0]["instances"]
    identities = {}
    for instance_id in instance_ids:
        entry, = (item for item in listed if item["instanceId"] == instance_id)
        binding = entry["savedDevice"]
        chain = package.inspect_production_device_chain(binding["channelId"])
        slot = next((item for item in chain if item.device_id == binding["deviceId"]), None)
        assert slot is not None and slot.plugin is not None, f"saved device missing from its channel: {instance_id}"
        assert plugin_identity(slot.plugin) == plugin_identity(entry["plugin"]), (
            f"saved device product differs from the listed plug-in: {instance_id}")
        assert slot.state is not None and slot.state.status == "bound" and slot.state_bytes is not None, (
            f"saved device has no bound native state: {instance_id}")
        identities[instance_id] = slot.state_bytes.identify()
    return identities


def check_discovery(replies, instance_ids, previous, *, require_device_bindings, require_instance_scope,
                    pair_format=None):
    entries = {}
    for entry in replies[0]["instances"]:
        instance_id = entry["instanceId"]
        assert isinstance(instance_id, str) and instance_id.strip(), "invalid listed instance ID"
        assert instance_id not in entries, "duplicate listed instance ID"
        entries[instance_id] = entry
    if require_instance_scope:
        assert entries.keys() == set(instance_ids), "instance listing exceeds or differs from the fixture scope"
    identities = {}
    for instance_id, reply in zip(instance_ids, replies[1:], strict=True):
        catalog = reply["catalog"]
        assert catalog["instanceId"] == instance_id, "catalog lists a different instance"
        identity = plugin_identity(catalog["plugin"])
        entry = entries.get(instance_id)
        assert entry is not None and plugin_identity(entry["plugin"]) == identity, \
            "instance listing and catalog disagree about the plug-in"
        binding = None
        if "savedDevice" in entry:
            saved = entry["savedDevice"]
            assert isinstance(saved, dict) and saved.keys() == {"channelId", "deviceId"}, "invalid saved device binding"
            binding = (saved["channelId"], saved["deviceId"])
            assert all(isinstance(value, str) and value.strip() for value in binding), "invalid saved device binding"
        identities[instance_id] = (identity, binding)
    saved_ids = [binding[1] for _, binding in identities.values() if binding is not None]
    if require_device_bindings or saved_ids:
        assert len(saved_ids) == len(instance_ids), "missing saved device binding"
    assert len(saved_ids) == len(set(saved_ids)), "fixture instances alias the same saved device"
    if pair_format:
        products = {identity for identity, _ in identities.values()}
        assert len(identities) == 2 and len(products) == 1 and next(iter(products))[0] == pair_format, \
            "expected two instances of one product in the requested format"
        if saved_ids:
            assert len({binding[0] for _, binding in identities.values()}) == 1, "expected one shared channel"
    if previous is not None:
        for instance_id, (identity, binding) in identities.items():
            old_identity, old_binding = previous[instance_id]
            assert identity == old_identity, "a fixture instance changed plug-in identity after restart"
            assert binding == old_binding, "a fixture instance changed saved device binding after restart"
    return identities


def with_session_discovery(replay, instance_ids, *, require_device_bindings, require_instance_scope,
                           discover_before_initial_edit=False, fixture=None):
    pair_format = {"clap-pair": "clap", "vst3-pair": "vst3"}.get(fixture)
    identities = None

    def discover_session(stage, requests):
        nonlocal identities
        initial_edit = discover_before_initial_edit and stage in ("save-failure", "apply-and-retry")
        if stage != "discover" and not stage.startswith("reopen-") and not initial_edit:
            return replay(stage, requests)
        catalogs = len(instance_ids)
        prefix = [frame("list-instances"), *requests[:catalogs]]
        tail = requests[catalogs:]
        if not tail:
            replies, pcm = replay(stage, prefix)
            identities = check_discovery(replies, instance_ids, identities, require_device_bindings=require_device_bindings,
                                         require_instance_scope=require_instance_scope, pair_format=pair_format)
            return replies[1:], pcm

        def checked_next(replies):
            # Validate the reopened target before the first receipt or edit request.
            check_discovery(replies, instance_ids, identities, require_device_bindings=require_device_bindings,
                                         require_instance_scope=require_instance_scope, pair_format=pair_format)
            first = tail[0]
            return first(replies[1:]) if callable(first) else first

        def without_listing(entry):
            if not callable(entry):
                return entry
            return lambda replies: entry(replies[1:])

        replies, pcm = replay(stage, [*prefix, checked_next, *map(without_listing, tail[1:])])
        return replies[1:], pcm

    return discover_session


def discover(replay, initial_pcm, instance_ids, gain_ids):
    read_catalogs = read_catalog_requests(instance_ids)
    replies, pcm = replay("discover", read_catalogs)
    catalogs = {}
    for reply, key, instance_id, value in zip(replies, DEVICES, instance_ids, (75, 50), strict=True):
        catalog = reply["catalog"]
        assert catalog["instanceId"] == instance_id, f"catalog does not match the requested {key} instance"
        catalogs[key] = gain_catalog(catalog, gain_ids.get(instance_id))
        selected, = catalogs[key]["parameters"]
        assert selected["value"] == value
    first_revision = catalogs["lead"]["projectRevision"]
    assert catalogs["backing"]["projectRevision"] == first_revision
    assert catalogs["lead"]["projectId"] == catalogs["backing"]["projectId"]
    assert pcm == [observation("open", first_revision, initial_pcm)]
    return catalogs


def check(replay, fixture, instance_ids, gain_ids, *, independent_openings=False):
    initial_pcm, lead_pcm, both_pcm = FIXTURE_PCM[fixture]
    fresh_sessions = fixture != "javascript"
    lead_id, backing_id = instance_ids
    original = discover(replay, initial_pcm, instance_ids, gain_ids)
    start = original["lead"]["projectRevision"]
    after_lead = start + 1
    read_catalogs = read_catalog_requests(instance_ids)
    original_edit = edit(original["lead"], "lead-apply")
    original_receipt = frame("read-change-receipt", instanceId=lead_id, requestId="lead-apply")
    missing = {"status": "not-found"}

    def initial_edit(stage, before_receipt):
        if not independent_openings:
            replies, pcm = replay(stage, [*([original_edit] * before_receipt), original_receipt, *read_catalogs])
            return replies, pcm, original

        def current_edit(replies):
            catalog = replies[0]["catalog"]
            current = {key: {**row, "projectId": catalog["projectId"]} for key, row in original.items()}
            check_catalogs(replies[:2], current, start, 75, 50)
            parameter_id = original["lead"]["parameters"][0]["id"]
            return edit(gain_catalog(catalog, parameter_id), "lead-apply")

        requests = [*read_catalogs, *([current_edit] * before_receipt), original_receipt, *read_catalogs]
        replies, pcm = replay(stage, requests)
        current = {key: {**row, "projectId": replies[0]["catalog"]["projectId"]} for key, row in original.items()}
        return replies[2:], pcm, current

    replies, pcm, failed_open = initial_edit("save-failure", 1)
    assert replies[:2] == [{"status": "checkpoint-failed"}, missing]
    check_catalogs(replies[2:], failed_open, start, 75, 50)
    assert pcm == [observation("open", start, initial_pcm)]

    replies, pcm, original = initial_edit("apply-and-retry", 2)
    original_edit = edit(original["lead"], "lead-apply")
    assert replies[:3] == [applied(after_lead, 25)] * 3
    check_catalogs(replies[3:], original, after_lead, 25, 50)
    assert pcm == [observation("open", start, initial_pcm), observation("apply-change", after_lead, lead_pcm)]

    def check_reopened(replies, previous_projects, expected_revision):
        catalog = replies[0]["catalog"]
        project_id = catalog["projectId"]
        if fresh_sessions:
            assert project_id not in previous_projects, "reopened host reused a previous project identity"
            revision = 1
        else:
            assert project_id == previous_projects[-1], "project identity changed during reopen"
            revision = expected_revision
        rebound = {key: {**row, "projectId": project_id} for key, row in original.items()}
        check_catalogs(replies[:2], rebound, revision, 25, 50)

    original_project = original["lead"]["projectId"]

    def receipt_after_reopen(replies):
        check_reopened(replies, (original_project,), after_lead)
        return original_receipt

    def backing_edit(reopened):
        backing = reopened[1]["catalog"]
        assert backing["instanceId"] == backing_id, "reopened catalog names a different backing instance"
        parameter_id = original["backing"]["parameters"][0]["id"]
        return edit(gain_catalog(backing, parameter_id), "backing-apply")

    def backing_undo(applied_replies):
        return frame("undo-change", instanceId=backing_id, projectRevision=applied_replies[4]["revision"],
                     requestId="backing-undo")

    replies, pcm = replay("reopen-apply-and-undo", [*read_catalogs, receipt_after_reopen, original_edit, backing_edit,
                                                   backing_undo, backing_undo])
    reopened_project = replies[0]["catalog"]["projectId"]
    reopened_revision = replies[0]["catalog"]["projectRevision"]
    after_backing, after_undo = reopened_revision + 1, reopened_revision + 2
    assert replies[2:] == [missing, {"status": "wrong-target" if fresh_sessions else "stale"},
                           applied(after_backing, 25), applied(after_undo, 50),
                           applied(after_undo, 50)]
    assert pcm == [observation("open", reopened_revision, lead_pcm), observation("apply-change", after_backing, both_pcm),
                   observation("undo-change", after_undo, lead_pcm)]

    undo_receipt = frame("read-change-receipt", instanceId=backing_id, requestId="backing-undo")

    def receipt_after_undo(replies):
        check_reopened(replies, (original_project, reopened_project), after_undo)
        return undo_receipt

    replies, pcm = replay("reopen-after-undo", [*read_catalogs, receipt_after_undo, frame("undo-change", instanceId=backing_id)])
    final = replies[0]["catalog"]
    assert replies[2:] == [missing, {"status": "no-undo"}]
    assert pcm == [observation("open", final["projectRevision"], lead_pcm)]
    return {catalog["instanceId"]: catalog["parameters"][0]["id"] for catalog in original.values()}


def check_reopen_same_checkpoint(replay, fixture, instance_ids, selected_ids, *, discover_before_retry=False):
    _, backing_id = instance_ids
    reads = read_catalog_requests(instance_ids)
    parameter_id = selected_ids[backing_id]

    def check_opening(replies):
        project_id = replies[0]["catalog"]["projectId"]
        original = {key: {**gain_catalog(reply["catalog"], selected_ids[instance_id]),
                          "projectId": project_id, "instanceId": instance_id}
                    for key, instance_id, reply in zip(DEVICES, instance_ids, replies[:2], strict=True)}
        check_catalogs(replies[:2], original, 1, 25, 50)
        return project_id

    def preview(replies):
        check_opening(replies)
        proposal = edit(gain_catalog(replies[1]["catalog"], parameter_id), "previous-host")["proposal"]
        return frame("preview-change", instanceId=backing_id, proposal=proposal)

    first, first_pcm = replay(REOPEN_STAGES[0], [*reads, preview])
    assert first[2] == {"status": "checked"}, "proposal was not eligible in its original host"
    old_edit = edit(gain_catalog(first[1]["catalog"], parameter_id), "previous-host")
    receipt = frame("read-change-receipt", instanceId=backing_id, requestId="previous-host")

    def check_new_session(replies):
        project_id = check_opening(replies)
        assert project_id != first[0]["catalog"]["projectId"], "reopened host reused the previous project identity"

    if discover_before_retry:
        def retry(replies):
            check_new_session(replies)
            return old_edit

        second, second_pcm = replay(REOPEN_STAGES[1], [*reads, retry, receipt])
        second = second[2:] + second[:2]
    else:
        second, second_pcm = replay(REOPEN_STAGES[1], [old_edit, receipt, *reads])
        check_new_session(second[2:])
    assert second[:2] == [{"status": "wrong-target"}, {"status": "not-found"}], (
        "reopening the same saved revision accepted a previous host's proposal", second[:2])
    assert first_pcm == second_pcm == [observation("open", 1, FIXTURE_PCM[fixture][1])]


def checkpoint_export(artifacts, stage):
    return None if artifacts is None or stage == "save-failure" else artifacts / f"{stage}.ostfp"


def isolation_export(artifacts, stage):
    phase = ISOLATION_OBSERVATIONS.get(stage)
    return (phase, artifacts / f"{stage}-{phase}.ostfp") if phase else None


def check_exported_device_isolation(stages, artifacts, instance_ids):
    lead, backing = instance_ids
    rows = {row["stage"]: row for row in stages}
    first_stage, second_stage = "apply-and-retry", "reopen-apply-and-undo"
    first, second = rows[first_stage], rows[second_stage]
    first_phase, first_open = isolation_export(artifacts, first_stage)
    second_phase, second_apply = isolation_export(artifacts, second_stage)
    before = check_direct_checkpoint_bindings(first_open, first, instance_ids, phase=first_phase)
    after_lead = check_direct_checkpoint_bindings(checkpoint_export(artifacts, first_stage), first, instance_ids)
    after_backing = check_direct_checkpoint_bindings(second_apply, second, instance_ids, phase=second_phase)
    assert after_lead[backing] == before[backing], "editing the lead changed the saved backing state"
    assert after_lead[lead] != before[lead], "editing the lead did not change its saved state"
    assert after_backing[lead] == after_lead[lead], "editing the backing changed the saved lead state"
    assert after_backing[backing] != after_lead[backing], "editing the backing did not change its saved state"


def check_live(directory, adapter, timeout, *, reference, fixture, evidence, instance_ids, gain_ids, require_device_bindings,
               require_saved_ostfp, require_instance_scope, artifacts=None, require_device_isolation=False):
    path = directory / "project.state"
    locations = {"discover": directory / "discovery", "save-failure": directory / "missing" / "project.state"}
    stages = [] if evidence is None else evidence

    def replay(stage, requests):
        row = {"stage": stage}
        stages.append(row)
        checkpoint = locations.get(stage, path)
        export = checkpoint_export(artifacts, stage)
        observation_export = isolation_export(artifacts, stage) if require_device_isolation else None
        replies, pcm = run(adapter, checkpoint, requests, reopen=stage.startswith("reopen-"), timeout=timeout,
                           record=row, export=export, observation_export=observation_export)
        saved = row.get("adapterSavedObservations")
        if export is not None:
            assert saved, f"missing saved OSTFP observations at {stage}"
            check_direct_checkpoint_bindings(export, row, instance_ids)
        if require_saved_ostfp and require_device_bindings and saved and saved[-1]["medium"] == "file":
            check_direct_checkpoint_bindings(checkpoint, row, instance_ids)
        if stage == "save-failure" and require_saved_ostfp:
            assert not checkpoint.exists() and not checkpoint.is_symlink(), "failed save left a checkpoint path"
        if stage == "apply-and-retry":
            assert path.exists(), "the adapter did not create the checkpoint at the supplied path"
        if reference and stage in ("apply-and-retry", "reopen-after-undo"):
            revision = 2 if stage == "apply-and-retry" else 4
            assert json.loads(path.read_bytes()) == {"projectId": PROJECT, "revision": revision,
                                                    "gains": {"lead": 25, "backing": 50}}
        return replies, pcm

    scoped_replay = with_session_discovery(replay, instance_ids, require_device_bindings=require_device_bindings,
                                           require_instance_scope=require_instance_scope,
                                           discover_before_initial_edit=fixture != "javascript", fixture=fixture)
    selected_ids = check(scoped_replay, fixture, instance_ids, gain_ids, independent_openings=fixture != "javascript")
    if fixture != "javascript":
        check_reopen_same_checkpoint(scoped_replay, fixture, instance_ids, selected_ids, discover_before_retry=True)
    check_saved_trace(stages, require_saved_ostfp=require_saved_ostfp)
    if require_device_isolation:
        check_exported_device_isolation(stages, artifacts, instance_ids)
    if reference:
        assert list(directory.iterdir()) == [path]


def check_pcm_values(samples):
    if isinstance(samples, list):
        for sample in samples:
            check_pcm_values(sample)
    else:
        assert type(samples) in (int, float) and isfinite(samples), "invalid PCM sample"


def valid_instance_ids(ids):
    return (len(ids) == 2 and all(isinstance(value, str) and value.strip() for value in ids)
            and ids[0] != ids[1])


def valid_gain_ids(gain_ids, instance_ids):
    return (isinstance(gain_ids, dict) and gain_ids.keys() <= set(instance_ids)
            and all(isinstance(value, str) and value.strip() for value in gain_ids.values()))


def check_evidence(path, files, *, require_saved_ostfp=False, expected_fixture=None, source_commit=None,
                   require_device_bindings=False, require_instance_scope=False, artifacts=None,
                   require_device_isolation=False):
    report = decode_parameter_json(path.read_bytes())
    version = report["version"]
    assert report["kind"] == TRACE_KIND and type(version) is int and version in (1, 2, 3, 4, 5, 6), "unsupported trace"
    assert not require_device_bindings or version >= 2, "saved device binding evidence needs trace revision 2 or later"
    assert not require_instance_scope or version >= 2, "instance scope evidence needs trace revision 2 or later"
    fixture = report["fixture"]
    assert fixture in FIXTURE_PCM, "unknown fixture"
    assert artifacts is None or version >= 6 and fixture != "javascript", "export checks need native trace revision 6 or later"
    assert version < 4 or fixture != "javascript", "reopen isolation evidence requires a native fixture"
    assert expected_fixture is None or fixture == expected_fixture, f"expected fixture {expected_fixture}, got {fixture}"
    mapping = report.get("instanceIds", dict(zip(DEVICES, DEVICES, strict=True)))
    assert isinstance(mapping, dict) and mapping.keys() == set(DEVICES), "invalid instance mapping"
    instance_ids = tuple(mapping[role] for role in DEVICES)
    assert valid_instance_ids(instance_ids), "instance IDs must be distinct nonempty strings"
    gain_ids = report.get("gainParameterIds", {})
    assert valid_gain_ids(gain_ids, instance_ids), "invalid gain parameter mapping"
    assert isinstance(report["hostBuild"], str) and report["hostBuild"].strip(), "missing host build"
    for artifact in (report["checker"], report["adapterExecutable"], *report["inputs"].values()):
        check_identity(artifact)
    if "sourceCommit" in report:
        assert fullmatch(COMMIT_PATTERN, report["sourceCommit"]), "invalid recorded source commit"
    if source_commit is not None:
        assert report.get("sourceCommit") == source_commit, "recorded source commit differs"
        assert report["checker"] == file_identity(Path(__file__)), "recorded checker differs from this checkout"
    for label, path in files.items():
        assert report["inputs"].get(label) == file_identity(path), f"input identity differs: {label}"
    stages = report["stages"]
    expected_stages = (*STAGES, *REOPEN_STAGES) if version >= 4 else STAGES
    assert tuple(row["stage"] for row in stages) == expected_stages, "missing or out-of-order stages"

    def replay(stage, requests):
        row = stages[expected_stages.index(stage)]
        recorded = row["replies"]
        replies = []
        for expected, supplied, reply in zip(requests, row["requests"], recorded, strict=True):
            request = expected(replies) if callable(expected) else expected
            assert json.dumps(request, sort_keys=True) == json.dumps(supplied, sort_keys=True), f"request differs at {stage}"
            check_reply(request, reply)
            replies.append(reply)
        for audio in row["pcm"]:
            assert type(audio["revision"]) is int and audio["revision"] > 0, "invalid PCM revision"
            for samples in audio["pcm"].values():
                check_pcm_values(samples)
        if "checkpointFile" in row:
            check_identity(row["checkpointFile"])
        if "adapterSavedObservations" in row:
            saved_observations(row["adapterSavedObservations"], row["pcm"])
        return replies, row["pcm"]

    main_replay = (with_session_discovery(replay, instance_ids, require_device_bindings=require_device_bindings,
                                          require_instance_scope=require_instance_scope,
                                          discover_before_initial_edit=version >= 6, fixture=fixture)
                   if version >= 2 else replay)
    selected_ids = check(main_replay, fixture, instance_ids, gain_ids, independent_openings=version >= 3)
    if version >= 4:
        check_reopen_same_checkpoint(main_replay if version >= 5 else replay, fixture, instance_ids, selected_ids,
                                     discover_before_retry=version >= 5)
    check_saved_trace(stages, require_saved_ostfp=require_saved_ostfp)
    if artifacts is not None:
        for row in stages:
            export = checkpoint_export(artifacts, row["stage"])
            if export is not None:
                check_direct_checkpoint_bindings(export, row, instance_ids)
    if require_device_isolation:
        check_exported_device_isolation(stages, artifacts, instance_ids)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run the checker without Python optimization")
    parser = ArgumentParser(description=__doc__)
    fixture_args = parser.add_mutually_exclusive_group()
    fixture_args.add_argument("--au-fixture", dest="fixture", action="store_const", const="au",
                              help="Use the AUv3 test signal and fresh Project Sync sessions")
    fixture_args.add_argument("--vst3-clap-fixture", dest="fixture", action="store_const", const="vst3-clap",
                              help="Use measured mono VST3 and stereo CLAP with fresh Project Sync sessions")
    fixture_args.add_argument("--vst3-pair-fixture", dest="fixture", action="store_const", const="vst3-pair",
                              help="Use two mono VST3 gains with fresh Project Sync sessions")
    fixture_args.add_argument("--clap-pair-fixture", dest="fixture", action="store_const", const="clap-pair",
                              help="Use two stereo CLAP gains on one channel with fresh Project Sync sessions")
    fixture_args.add_argument("--au-clap-fixture", dest="fixture", action="store_const", const="au-clap",
                              help="Use mono AUv3 and stereo CLAP with fresh Project Sync sessions")
    parser.set_defaults(fixture="javascript")
    parser.add_argument("--timeout", type=int, default=60, help="Deadline per host process in seconds")
    evidence_args = parser.add_mutually_exclusive_group()
    evidence_args.add_argument("--evidence", type=Path, help="Write a JSON trace to a new file after all checks pass")
    evidence_args.add_argument("--verify-evidence", type=Path, help="Recheck a JSON trace without running the host")
    parser.add_argument("--require-saved-ostfp", action="store_true",
                        help="Require OSTFP observations and durable checkpoint file identities in the evidence trace")
    parser.add_argument("--require-device-bindings", action="store_true",
                        help="Require distinct stable saved channel and device IDs in instance listings")
    parser.add_argument("--require-instance-scope", action="store_true",
                        help="Require instance listings to contain exactly the two authorized fixture IDs")
    parser.add_argument("--artifacts", type=Path, help="New OSTFP export directory, or existing directory on offline replay")
    parser.add_argument("--require-device-isolation", action="store_true",
                        help="Verify that each edit changes only the targeted native state; requires --artifacts")
    parser.add_argument("--expect-fixture", choices=FIXTURE_PCM,
                        help="Require the named fixture when rechecking evidence without running the host")
    parser.add_argument("--host-build", help="Host build to record with the evidence")
    parser.add_argument("--source-commit", help="Record the source Git SHA, or require it and the same checker on replay")
    parser.add_argument("--identify", nargs=2, action="append", default=[], metavar=("LABEL", "FILE"),
                        help="Record an input file identity without embedding its path; may be repeated")
    parser.add_argument("--instance-ids", nargs=2, metavar=("LEAD", "BACKING"),
                        help="Map fixture roles to the two opaque instance IDs exposed by an external host")
    parser.add_argument("--gain-id", action="append", nargs=2, metavar=("INSTANCE", "PARAMETER"), default=[],
                        help="Select a published gain by its exact parameter ID instead of the semantic tag")
    parser.add_argument("--host-adapter", nargs=REMAINDER, metavar="ARG", help="Host executable and arguments. Put this option last.")
    options = parser.parse_args()
    inputs = dict(options.identify)
    if options.require_saved_ostfp and options.evidence is None and options.verify_evidence is None:
        parser.error("--require-saved-ostfp requires --evidence or --verify-evidence")
    if options.artifacts is not None and not (options.require_saved_ostfp and options.require_device_bindings):
        parser.error("--artifacts requires --require-saved-ostfp and --require-device-bindings")
    if options.require_device_isolation and options.artifacts is None:
        parser.error("--require-device-isolation requires --artifacts")
    if options.expect_fixture is not None and options.verify_evidence is None:
        parser.error("--expect-fixture requires --verify-evidence")
    if options.source_commit is not None and (
            not fullmatch(COMMIT_PATTERN, options.source_commit)
            or (options.evidence is None and options.verify_evidence is None)):
        parser.error("--source-commit needs a 40-digit lowercase Git SHA and --evidence or --verify-evidence")
    if len(inputs) != len(options.identify) or any(not label for label in inputs):
        parser.error("each --identify needs a distinct, nonempty label")
    if options.verify_evidence is not None:
        if (options.host_adapter is not None or options.host_build is not None or options.fixture != "javascript"
                or options.instance_ids is not None or options.gain_id):
            parser.error("evidence verification reads the fixture from the report and does not start a host")
        try:
            check_evidence(options.verify_evidence, {label: Path(path) for label, path in inputs.items()},
                           require_saved_ostfp=options.require_saved_ostfp, expected_fixture=options.expect_fixture,
                           source_commit=options.source_commit, require_device_bindings=options.require_device_bindings,
                           require_instance_scope=options.require_instance_scope, artifacts=options.artifacts,
                           require_device_isolation=options.require_device_isolation)
        except (AssertionError, AttributeError, KeyError, IndexError, OSError, SdkError, TypeError, ValueError) as error:
            parser.exit(1, f"Checkpoint evidence verification failed: {error or 'recorded checkpoint behavior differs'}\n")
        print("Checkpoint evidence matches the fixture's protocol, PCM and recorded checkpoint identities.")
        raise SystemExit(0)
    if options.host_adapter == [] or options.timeout <= 0 or (options.fixture != "javascript" and options.host_adapter is None):
        parser.error("supply a host command and a positive timeout")
    if options.instance_ids is not None and (options.host_adapter is None or not valid_instance_ids(options.instance_ids)):
        parser.error("--instance-ids requires an external host and two distinct nonempty IDs")
    instance_ids = options.instance_ids or DEVICES
    gain_ids = dict(options.gain_id)
    if options.gain_id and (options.host_adapter is None or len(gain_ids) != len(options.gain_id)
                            or not valid_gain_ids(gain_ids, instance_ids)):
        parser.error("--gain-id requires an external host and one nonempty parameter ID per selected instance")
    if (options.evidence is None and (options.host_build is not None or options.identify)) or (
            options.evidence is not None and (not options.host_build or options.evidence.exists())):
        parser.error("evidence needs --host-build and a new output file; --identify requires --evidence")
    reference = options.host_adapter is None
    if options.artifacts is not None:
        if reference or options.fixture == "javascript" or options.artifacts.exists() or options.artifacts.is_symlink():
            parser.error("live --artifacts requires a native fixture and a new directory")
        options.artifacts.mkdir()
    adapter = ["node", str(HOST)] if reference else options.host_adapter
    evidence = None
    if options.evidence is not None:
        executable = which(adapter[0])
        if executable is None:
            parser.error("cannot identify the host adapter executable")
        evidence = {
            "kind": TRACE_KIND,
            "version": 2 if options.fixture == "javascript" else 6,
            "fixture": options.fixture,
            "hostBuild": options.host_build,
            "checker": file_identity(Path(__file__)),
            "adapterExecutable": file_identity(Path(executable)),
            "inputs": {label: file_identity(Path(path)) for label, path in inputs.items()},
            "stages": [],
        }
        if options.instance_ids is not None:
            evidence["instanceIds"] = dict(zip(DEVICES, instance_ids, strict=True))
        if gain_ids:
            evidence["gainParameterIds"] = gain_ids
        if options.source_commit is not None:
            evidence["sourceCommit"] = options.source_commit
    with TemporaryDirectory(prefix="ostf-gain-checkpoint-") as temporary:
        check_live(Path(temporary), adapter, options.timeout, reference=reference, fixture=options.fixture,
                   evidence=evidence["stages"] if evidence is not None else None, instance_ids=instance_ids, gain_ids=gain_ids,
                   require_device_bindings=options.require_device_bindings, require_saved_ostfp=options.require_saved_ostfp,
                   require_instance_scope=options.require_instance_scope, artifacts=options.artifacts,
                   require_device_isolation=options.require_device_isolation)
    if evidence is not None:
        with options.evidence.open("x", encoding="utf-8") as output:
            json.dump(evidence, output, ensure_ascii=False, indent=2)
            output.write("\n")
    print("Checkpoint replay preserved both PCM streams across restart, rejected stale edits and restored Undo.")
