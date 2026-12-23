"""Verify the package writer and durable Undo with real native fixture states."""

import argparse
from contextlib import closing
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from preflight_editing_profile import SdkError
from check_native_automation import automation_command, encode_plan, rendered_blocks
from check_native_parameter import HERE, open_native, require
from check_saved_automation import FORMATS, build_fixture, read_plan
from native_plugin_state_package import LIMITS, PRODUCTION, NativeState, read_states
from native_state_checkpoint import PROJECT, _prepare, _restart_undo, _store
from ostf_sdk import (
    ByteSequence, encode_draft_tool_proposal_request, insert_ostfp_device_automation_point,
    inspect_edition_ostfp, parse_draft_tool_description,
    remove_ostfp_device_automation_point, replace_ostfp_device_automation_point,
)
from saved_automation_proposal import (
    CAPABILITIES, FEATURES, INSERT_FEATURES, INSERT_OPERATION, OPERATION, REMOVE_FEATURES, REMOVE_OPERATION,
    TARGET, encode_request,
    handle_request, matches_context,
)
from saved_automation_sync import check_saved_automation_sync, check_saved_insertion_sync, check_saved_removal_sync


def render(pair, plan, *, vst3):
    result = subprocess.run(automation_command(*pair, vst3=vst3), input=encode_plan(plan), text=True,
                            capture_output=True, check=True, timeout=10)
    return rendered_blocks(result.stdout, vst3=vst3)


def request_native_proposal(directory, native_tool, fields, reference, *, operation=OPERATION):
    command = [*native_tool, "--fixture"]

    def run(*options, check=True):
        return subprocess.run([*command, *options], capture_output=True, check=check, timeout=15)

    result = run()
    descriptors = [line for line in result.stdout.splitlines() if line.startswith(b"OSTF Tools descriptor: ")]
    require(len(descriptors) == 1, "expected one native Tool descriptor")
    tool = parse_draft_tool_description(descriptors[0].split(b": ", 1)[1])
    context = {key: value for key, value in fields.items() if key != "after"}
    features = {OPERATION: FEATURES, INSERT_OPERATION: INSERT_FEATURES, REMOVE_OPERATION: REMOVE_FEATURES}[operation]

    def payload(selection):
        data = json.dumps(selection, separators=(",", ":"), allow_nan=False).encode()
        return encode_draft_tool_proposal_request(CAPABILITIES, tool, TARGET, features, operation, data)

    path = directory / "saved-automation-context.json"
    path.write_bytes(payload(context))
    result = run("--proposal-request", str(path))
    prefix = b"OSTF Tools shared proposal: "
    offers = [line[len(prefix):] for line in result.stdout.splitlines() if line.startswith(prefix)]
    require(len(offers) == 1 and matches_context(offers[0], context, operation=operation),
            "native Tool did not keep the requested context")
    require(offers[0] == reference, "native Tool proposal differs from the two SDK encodings")
    other_revision = "2" if fields["baseRevision"] == "1" else "1"
    require(not matches_context(encode_request({**fields, "baseRevision": other_revision}, operation=operation),
                                context, operation=operation),
            "a substituted proposal passed the context check")

    path.write_bytes(payload({**context, "laneId": "clap-gain-lane"}))
    declined = run("--proposal-request", str(path), "--allow-proposal-decline")
    require(b"OSTF Tools shared proposal declined" in declined.stdout and prefix not in declined.stdout,
            "fixed-scope Tool accepted a different lane")
    if operation != OPERATION:
        path.write_bytes(payload({**context, "before": 0.5 if operation == INSERT_OPERATION else None}))
        declined = run("--proposal-request", str(path), "--allow-proposal-decline")
        require(b"OSTF Tools shared proposal declined" in declined.stdout and prefix not in declined.stdout,
                "the Tool accepted a context for the opposite point occupancy")
    return offers[0]


def verify_proposal(directory, original, edited, sync_probe, native_tool):
    operation = "edit-vst3-automation"
    lane = "vst3-gain-lane"
    database = directory / "automation.sqlite"
    fields = {"projectId": PROJECT, "baseRevision": "1", "baseSha256": original.identify().sha256,
              "laneId": lane, "atTick": 4, "before": .25, "after": .125}

    def allow(lane_id, tick):
        return lane_id == lane and tick == 4

    command = ["node", str(HERE / "saved-automation-request.mjs")]

    def wire_for(selection):
        data = json.dumps(selection, separators=(",", ":")).encode()
        wire = subprocess.run(command, input=data, capture_output=True, check=True, timeout=10).stdout
        require(wire == encode_request(selection), "the request encoders disagree")
        return request_native_proposal(directory, native_tool, selection, wire) if native_tool else wire

    raw = json.dumps(fields, separators=(",", ":")).encode()
    unsupported = subprocess.run([*command, "--playback-only"], input=raw, capture_output=True, timeout=10)
    require(unsupported.returncode != 0 and not unsupported.stdout and b"SDK.INVALID_ARGUMENT" in unsupported.stderr,
            "block automation support unexpectedly negotiated a persisted edit")
    wire = wire_for(fields)
    with closing(_store(database)) as store:
        require(store.replace(PROJECT, None, original, "seed").state == "saved", "could not seed original")
        checkpoints = {"open": store.read(PROJECT)}
        require(handle_request(store, wire, allow, operation_id=operation) == {"state": "checked"},
                "preview refused")
        checkpoints["preview"] = store.read(PROJECT)
        rejected = [
            ({"projectId": "other"}, "wrong-target"), ({"laneId": "clap-gain-lane"}, "denied"),
            ({"atTick": 1}, "denied"), ({"baseRevision": "2"}, "stale"),
            ({"baseSha256": "0" * 64}, "stale"), ({"before": .5}, "stale"),
            ({"after": True}, "invalid-proposal"), ({"after": .25}, "unchanged"),
        ]
        for changes, status in rejected:
            result = handle_request(store, encode_request({**fields, **changes}), allow, confirmed=True,
                                    operation_id=operation)
            require(result == {"state": status}, f"expected {status}; got {result}")
        grants = iter((True, False))
        result = handle_request(store, wire, lambda _lane, _tick: next(grants), confirmed=True,
                                operation_id="revoked-after-stage")
        require(result == {"state": "denied"}, "grant revoked after staging was accepted")
        require(store.read(PROJECT).revision == "1" and store.read(PROJECT).bytes.identify() == original.identify(),
                "preview or rejected edit changed the active checkpoint")
        checkpoints["denied"] = store.read(PROJECT)
        require(handle_request(store, wire, allow, confirmed=True, operation_id=operation) ==
                {"state": "saved", "revision": "2"}, "could not commit authorized lane edit")
        require(store.read(PROJECT).bytes.copy_bytes() == edited.copy_bytes(), "saved edit did not reopen")
        checkpoints["apply"] = store.read(PROJECT)
        checkpoints["narrow"] = checkpoints["apply"]
        require(handle_request(store, wire, allow, confirmed=True, operation_id="stale-replay") == {"state": "stale"},
                "replayed request applied again")
        checkpoints["stale"] = store.read(PROJECT)
    require(_restart_undo(database, operation) == {"state": "saved", "revision": "3"}, "Undo failed")
    require(_restart_undo(database, "revoked-after-stage") == {"state": "uncommitted"},
            "revoked grant unexpectedly acquired an Undo receipt")
    with closing(_store(database)) as reopened:
        checkpoints["undo"] = reopened.read(PROJECT)
        restored = checkpoints["undo"].bytes.copy_bytes()
        require(restored == original.copy_bytes(), "Undo did not restore the request's base archive")
        require(handle_request(reopened, wire, allow, confirmed=True, operation_id="replay-after-exact-undo") ==
                {"state": "stale"}, "Undo made an old revision eligible again")
    check_saved_automation_sync(directory / "saved-automation-sync", checkpoints, native=sync_probe)

    race_db = directory / "automation-race.sqlite"
    winning = replace_ostfp_device_automation_point(original.copy_bytes(), original.identify(), LIMITS,
                                                     "clap-gain-lane", 4, .0625)
    race = {}
    checked = 0

    def allow_with_competing_commit(lane_id, tick):
        nonlocal checked
        checked += 1
        if checked == 2:
            with closing(_store(race_db)) as competitor:
                require(competitor.replace(PROJECT, "1", winning, "other-lane").state == "saved",
                        "competing edit failed to commit")
                race["winner"] = competitor.read(PROJECT)
        return allow(lane_id, tick)

    with closing(_store(race_db)) as store:
        require(store.replace(PROJECT, None, original, "seed").state == "saved", "could not seed race")
        race["open"] = store.read(PROJECT)
        require(handle_request(store, wire, allow_with_competing_commit, confirmed=True, operation_id="lost-race") ==
                {"state": "conflict"}, "conditional save did not detect the competing edit")
    require(_restart_undo(race_db, "lost-race") == {"state": "uncommitted"}, "rejected proposal acquired Undo")
    with closing(_store(race_db)) as reopened:
        race["conflict"] = base = reopened.read(PROJECT)
        require(base.bytes.identify() == winning.identify(), "the winning edit was lost")
        require(handle_request(reopened, wire, allow, confirmed=True, operation_id="old-after-other-save") ==
                {"state": "stale"}, "the old request survived the external edit")
        rebased_fields = {**fields, "baseRevision": base.revision, "baseSha256": base.bytes.identify().sha256}
        rebased_wire = wire_for(rebased_fields)
        require(handle_request(reopened, rebased_wire, allow, confirmed=True, operation_id="rebased-vst3") ==
                {"state": "saved", "revision": "3"}, "the refreshed proposal did not commit")
        race["rebased"] = reopened.read(PROJECT)
        merged = race["rebased"].bytes.copy_bytes()
    require(_restart_undo(race_db, "rebased-vst3") == {"state": "saved", "revision": "4"},
            "Undo of refreshed proposal failed")
    with closing(_store(race_db)) as reopened:
        race["undo"] = base = reopened.read(PROJECT)
        undo_merged = base.bytes.copy_bytes()
        require(undo_merged == winning.copy_bytes(), "Undo discarded the competing CLAP save")
        require(handle_request(reopened, rebased_wire, allow, confirmed=True, operation_id="old-after-rebased-undo") ==
                {"state": "stale"}, "Undo made the refreshed request eligible again")
        race["stale-after-undo"] = reopened.read(PROJECT)
        latest_fields = {**rebased_fields, "baseRevision": base.revision}
        latest_wire = wire_for(latest_fields)
        require(handle_request(reopened, latest_wire, allow, confirmed=True, operation_id="fresh-after-undo") ==
                {"state": "saved", "revision": "5"}, "a fresh proposal after Undo did not commit")
        race["fresh"] = reopened.read(PROJECT)
        require(race["fresh"].bytes.copy_bytes() == merged, "fresh proposal changed the expected archive")
    check_saved_automation_sync(directory / "saved-automation-race-sync", race, competing=True, native=sync_probe)
    return restored, merged, undo_merged


def verify_insert(directory, source, inserted, identity, linear, parameters, pairs, native_tool, sync_probe):
    lane = "vst3-gain-lane"
    opened = inspect_edition_ostfp(source, LIMITS)
    edited = inspect_edition_ostfp(inserted.copy_bytes(), LIMITS)
    require(edited.member_paths == opened.member_paths, "inserting a point changed archive member paths")
    for member in opened.member_paths:
        if member not in ("manifest.json", PRODUCTION):
            require(opened.read_member(member).copy_bytes() == edited.read_member(member).copy_bytes(),
                    f"inserting a point changed {member}")
    before_bytes = opened.read_member(PRODUCTION).copy_bytes()
    next_point = b'{"atTick":4,"value":0.25}'
    require(before_bytes.count(next_point) == 1 and edited.read_member(PRODUCTION).copy_bytes() ==
            before_bytes.replace(next_point, b'{"atTick":2,"value":0.125},' + next_point, 1),
            "insertion rewrote neighboring Production tokens")
    tail = insert_ostfp_device_automation_point(source, identity, LIMITS, lane, 8, .5)
    tail_rows = inspect_edition_ostfp(tail.copy_bytes(), LIMITS).inspect_production_automation(8)
    require(any(row.lane_id == lane and row.source == "point" and row.value == .5 for row in tail_rows),
            "append did not reopen as a point")
    guards = ((source, identity, 4, .25, "SDK.INVALID_ARGUMENT"),
              (inserted.copy_bytes(), identity, 3, .125, "SDK.STALE_ARTIFACT"),
              (linear, ByteSequence.capture(linear, LIMITS.max_archive_bytes).identify(), 2, .125, "SDK.UNSUPPORTED_FORMAT"))
    for data, expected, tick, value, code in guards:
        try:
            insert_ostfp_device_automation_point(data, expected, LIMITS, lane, tick, value)
        except SdkError as error:
            require(error.diagnostic.code == code, f"expected {code} for insertion, got {error.diagnostic.code}")
        else:
            raise AssertionError(f"{code} was not raised")

    before = read_plan(source, parameters)
    after = read_plan(inserted.copy_bytes(), parameters)
    require([2, "2", "1", 2] in after["vst3"]["frames"] and after["clap"] == before["clap"],
            "the inserted Source Tick did not target frame 2 exclusively")
    require(render(pairs[0], after["vst3"]["input"], vst3=True) == [[1, .5, .125, .25, 25]],
            "VST3 did not render the inserted point at frame 2")
    require(render(pairs[1], after["clap"]["input"], vst3=False) == [[1, .5, .5, .25, -1, -.5, -.5, -.25, 25]],
            "inserting a VST3 point changed the CLAP output")

    verify_insert_proposal(directory, source, inserted, identity, parameters, pairs, native_tool, sync_probe)


def verify_insert_proposal(directory, source, inserted, identity, parameters, pairs, native_tool, sync_probe):
    lane = "vst3-gain-lane"
    database = directory / "insert.sqlite"
    original = ByteSequence.capture(source, LIMITS.max_archive_bytes)
    other = replace_ostfp_device_automation_point(source, identity, LIMITS, "clap-gain-lane", 4, .0625)
    checkpoints = {}

    def insertion_fields(revision, base, **changes):
        return {"projectId": PROJECT, "baseRevision": revision, "baseSha256": base.sha256,
                "laneId": lane, "atTick": 2, "before": None, "after": .125, **changes}

    def insertion_wire(fields):
        payload = json.dumps(fields, separators=(",", ":")).encode()
        command = ["node", str(HERE / "saved-automation-request.mjs"), "--insert"]
        wire = subprocess.run(command, input=payload, stdout=subprocess.PIPE, check=True, timeout=10).stdout
        require(wire == encode_request(fields, operation=INSERT_OPERATION), "insertion encoders disagree")
        if native_tool:
            return request_native_proposal(directory, native_tool, fields, wire, operation=INSERT_OPERATION)
        return wire

    def allows(candidate, tick):
        return candidate == lane and tick == 2

    fields = insertion_fields("1", identity)
    wire = insertion_wire(fields)
    context = {key: value for key, value in fields.items() if key != "after"}
    require(matches_context(wire, context, operation=INSERT_OPERATION) and not matches_context(wire, context),
            "insertion context matched the wrong operation")
    changed_context = encode_request({**fields, "atTick": 3}, operation=INSERT_OPERATION)
    require(not matches_context(changed_context, context, operation=INSERT_OPERATION),
            "the Tool could substitute a different insertion tick")
    unsupported = subprocess.run(["node", str(HERE / "saved-automation-request.mjs"), "--insert", "--replace-only"],
                                 input=json.dumps(fields).encode(), capture_output=True, timeout=10)
    require(unsupported.returncode != 0 and not unsupported.stdout and b"SDK.INVALID_ARGUMENT" in unsupported.stderr,
            "replace-only host features unexpectedly negotiated insertion")
    try:
        encode_draft_tool_proposal_request(CAPABILITIES, CAPABILITIES, TARGET, FEATURES, INSERT_OPERATION,
                                           json.dumps(fields).encode())
    except SdkError as error:
        require(error.diagnostic.code == "SDK.INVALID_ARGUMENT", "unexpected insertion negotiation error")
    else:
        raise AssertionError("Python negotiated insertion with replace-only features")

    with closing(_store(database)) as store:
        require(store.replace(PROJECT, None, original, "seed").revision == "1", "seed revision differs")
        checkpoints["open"] = store.read(PROJECT)
        require(handle_request(store, wire, allows, operation_id="preview-insert") == {"state": "checked"},
                "preview did not check the empty position")
        checkpoints["preview"] = store.read(PROJECT)
        for changes, expected in (({"before": .5}, "invalid-proposal"), ({"atTick": 3}, "denied"),
                                  ({"baseSha256": "0" * 64}, "stale")):
            rejected = encode_request({**fields, **changes}, operation=INSERT_OPERATION)
            require(handle_request(store, rejected, allows, confirmed=True, operation_id="invalid-insert") ==
                    {"state": expected}, f"expected {expected} from insertion")
        grants = iter((True, False))
        require(handle_request(store, wire, lambda _lane, _tick: next(grants), confirmed=True,
                               operation_id="revoked-insert") == {"state": "denied"},
                "revoked insertion grant still saved")
        unchanged = store.read(PROJECT)
        require(unchanged.revision == "1" and unchanged.bytes.identify() == identity,
                "preview or refusal saved an insertion")
        checkpoints["denied"] = unchanged
        require(handle_request(store, wire, allows, confirmed=True, operation_id="insert") ==
                {"state": "saved", "revision": "2"}, "authorized insertion did not save")
        checkpoints["insert"] = store.read(PROJECT)
        require(checkpoints["insert"].bytes.copy_bytes() == inserted.copy_bytes(),
                "authorized insertion differs from the staged SDK archive")
    require(_restart_undo(database, "insert") == {"state": "saved", "revision": "3"}, "insert Undo did not save")
    with closing(_store(database)) as store:
        restored = store.read(PROJECT)
        checkpoints["undo"] = restored
        require(restored.bytes.copy_bytes() == source, "insert Undo did not restore the exact initial ZIP")
        require(render(pairs[0], read_plan(restored.bytes.copy_bytes(), parameters)["vst3"]["input"], vst3=True) ==
                [[1, .5, .5, .25, 25]], "insert Undo did not restore the original audio")
        with closing(_store(database)) as competing:
            require(competing.replace(PROJECT, "3", other, "other-lane").revision == "4",
                    "the other lane did not commit")
            checkpoints["other-lane"] = competing.read(PROJECT)
        require(store.replace(PROJECT, "3", inserted, "stale-insert").state == "conflict",
                "stale insertion overwrote the other lane")
        winner = store.read(PROJECT)
        checkpoints["stale-insert"] = winner
        require(winner.bytes.copy_bytes() == other.copy_bytes(), "the winning archive changed")
        revised = insertion_wire(insertion_fields(winner.revision, winner.bytes.identify()))
        require(handle_request(store, revised, allows, confirmed=True, operation_id="rebased-insert") ==
                {"state": "saved", "revision": "5"}, "rebased insertion did not save")
        checkpoints["rebased-insert"] = store.read(PROJECT)
        rebased = checkpoints["rebased-insert"].bytes
        require(read_plan(rebased.copy_bytes(), parameters)["clap"] == read_plan(other.copy_bytes(), parameters)["clap"],
                "rebased insertion lost the other lane")
    require(_restart_undo(database, "rebased-insert") == {"state": "saved", "revision": "6"},
            "rebased insertion could not be undone")
    with closing(_store(database)) as store:
        restored = store.read(PROJECT)
        checkpoints["rebased-undo"] = restored
        require(restored.bytes.copy_bytes() == other.copy_bytes(), "rebased Undo lost the competing lane")
        competing_point = insert_ostfp_device_automation_point(restored.bytes.copy_bytes(), restored.bytes.identify(),
                                                               LIMITS, lane, 2, .375)
        counts = 0

        def allow_with_same_tick_commit(candidate, tick):
            nonlocal counts
            counts += 1
            if counts == 2:
                with closing(_store(database)) as competing:
                    require(competing.replace(PROJECT, restored.revision, competing_point, "same-tick").revision == "7",
                            "the competing point did not commit")
                    checkpoints["same-tick-winner"] = competing.read(PROJECT)
            return allows(candidate, tick)

        offered = insertion_wire(insertion_fields(restored.revision, restored.bytes.identify()))
        require(handle_request(store, offered, allow_with_same_tick_commit, confirmed=True,
                               operation_id="lost-insert") == {"state": "conflict"} and counts == 2,
                "concurrent insertion did not defeat the old proposal")
        committed = store.read(PROJECT)
        checkpoints["conflict"] = committed
        require(committed.bytes.copy_bytes() == competing_point.copy_bytes(), "the first point was overwritten")
        require(handle_request(store, offered, allows, confirmed=True,
                               operation_id="retry-lost-insert") == {"state": "stale"},
                "a proposal for the retired revision could still insert")
        checkpoints["stale"] = store.read(PROJECT)
        occupied = insertion_wire(insertion_fields(committed.revision, committed.bytes.identify()))
        require(handle_request(store, occupied, allows, confirmed=True,
                               operation_id="occupied-insert") == {"state": "occupied-point"},
                "a current insertion proposal could overwrite an occupied tick")
        checkpoints["occupied"] = store.read(PROJECT)
    require(_restart_undo(database, "lost-insert") == {"state": "uncommitted"},
            "the losing insertion acquired an Undo")
    check_saved_insertion_sync(directory / "saved-automation-insertion-sync", checkpoints, native=sync_probe)


def verify_removal(directory, source, removed, parameters, pairs, native_tool, sync_probe):
    lane = "vst3-gain-lane"
    original = ByteSequence.capture(source, LIMITS.max_archive_bytes)
    opened = inspect_edition_ostfp(source, LIMITS)
    edited = inspect_edition_ostfp(removed.copy_bytes(), LIMITS)
    require(edited.member_paths == opened.member_paths, "removing one point changed archive member paths")
    for member in opened.member_paths:
        if member not in ("manifest.json", PRODUCTION):
            require(opened.read_member(member).copy_bytes() == edited.read_member(member).copy_bytes(),
                    f"removing one point changed {member}")
    before_bytes = opened.read_member(PRODUCTION).copy_bytes()
    point = b'{"atTick":1,"value":0.5},'
    require(before_bytes.count(point) == 1 and edited.read_member(PRODUCTION).copy_bytes() ==
            before_bytes.replace(point, b"", 1), "removal rewrote surrounding Production tokens")

    def remove(archive, tick):
        return remove_ostfp_device_automation_point(archive.copy_bytes(), archive.identify(), LIMITS, lane, tick)

    head = remove(original, 0)
    head_view = inspect_edition_ostfp(head.copy_bytes(), LIMITS)
    first = next(row for row in head_view.inspect_production_automation(0) if row.lane_id == lane)
    require(first.source == "unresolved-baseline" and first.value is None,
            "deleting the first point supplied a fabricated baseline")
    tail = remove(head, 6)
    single = remove(tail, 4)
    for archive, tick, code in ((single, 1, "SDK.INVALID_ARGUMENT"), (original, 2, "SDK.UNRESOLVED_RESOURCE")):
        try:
            remove(archive, tick)
        except SdkError as error:
            require(error.diagnostic.code == code, f"expected {code} for removal, got {error.diagnostic.code}")
        else:
            raise AssertionError(f"{code} was not raised")

    before = read_plan(source, parameters)
    after = read_plan(removed.copy_bytes(), parameters)
    require(after["clap"] == before["clap"] and all(point[0] != 1 for point in after["vst3"]["frames"]),
            "removal altered another lane or left the deleted event in place")
    require(render(pairs[0], after["vst3"]["input"], vst3=True) == [[1, 1, 1, .25, 25]],
            "VST3 did not hold the previous value after deletion")
    clap = remove_ostfp_device_automation_point(source, original.identify(), LIMITS, "clap-gain-lane", 1)
    clap_plan = read_plan(clap.copy_bytes(), parameters)
    require(clap_plan["vst3"] == before["vst3"] and
            render(pairs[1], clap_plan["clap"]["input"], vst3=False) == [[1, 1, 1, .25, -1, -1, -1, -.25, 25]],
            "CLAP did not hold the previous value or rewrote the VST3 lane")

    verify_removal_proposal(directory, original, removed, single, parameters, pairs, native_tool, sync_probe)


def verify_removal_proposal(directory, original, removed, single, parameters, pairs, native_tool, sync_probe):
    lane = "vst3-gain-lane"
    database = directory / "remove.sqlite"
    identity = original.identify()
    source = original.copy_bytes()
    command = ["node", str(HERE / "saved-automation-request.mjs"), "--remove"]
    checkpoints = {}

    def fields(revision, archive, before):
        return {"projectId": PROJECT, "baseRevision": revision, "baseSha256": archive.sha256,
                "laneId": lane, "atTick": 1, "before": before, "after": None}

    def wire(selection):
        body = json.dumps(selection, separators=(",", ":")).encode()
        proposal = subprocess.run(command, input=body, stdout=subprocess.PIPE, check=True, timeout=10).stdout
        require(proposal == encode_request(selection, operation=REMOVE_OPERATION), "removal encoders disagree")
        if native_tool:
            return request_native_proposal(directory, native_tool, selection, proposal, operation=REMOVE_OPERATION)
        return proposal

    def allows(candidate, tick):
        return candidate == lane and tick == 1

    reviewed = fields("1", identity, .5)
    request = wire(reviewed)
    context = {key: value for key, value in reviewed.items() if key != "after"}
    require(matches_context(request, context, operation=REMOVE_OPERATION)
            and not matches_context(request, {**context, "before": .75}, operation=REMOVE_OPERATION),
            "removal proposal is not bound to the reviewed value")
    unsupported = subprocess.run([*command, "--replace-only"], input=json.dumps(reviewed).encode(),
                                 capture_output=True, timeout=10)
    require(unsupported.returncode != 0 and not unsupported.stdout and b"SDK.INVALID_ARGUMENT" in unsupported.stderr,
            "replace-only host features unexpectedly negotiated removal")
    with closing(_store(database)) as store:
        require(store.replace(PROJECT, None, original, "seed").revision == "1", "seed revision differs")
        checkpoints["open"] = store.read(PROJECT)
        require(handle_request(store, request, allows, operation_id="preview-remove") == {"state": "checked"},
                "removal preview did not check the reviewed point")
        checkpoints["preview"] = store.read(PROJECT)
        for changes, expected in (({"before": .75}, "stale"), ({"after": 0}, "invalid-proposal")):
            different = encode_request({**reviewed, **changes}, operation=REMOVE_OPERATION)
            require(handle_request(store, different, allows, confirmed=True, operation_id="invalid-remove") ==
                    {"state": expected}, f"expected {expected} from removal")
        grants = iter((True, False))
        require(handle_request(store, request, lambda _lane, _tick: next(grants), confirmed=True,
                               operation_id="revoked-remove") == {"state": "denied"},
                "revoked removal grant still saved")
        require(store.read(PROJECT).revision == "1" and store.read(PROJECT).bytes.identify() == identity,
                "preview or refusal saved a removal")
        checkpoints["denied"] = store.read(PROJECT)
        require(handle_request(store, request, allows, confirmed=True, operation_id="remove") ==
                {"state": "saved", "revision": "2"}, "authorized removal did not save")
        require(store.read(PROJECT).bytes.copy_bytes() == removed.copy_bytes(), "removal differs from the SDK archive")
        checkpoints["remove"] = store.read(PROJECT)
    require(_restart_undo(database, "remove") == {"state": "saved", "revision": "3"}, "removal Undo failed")
    with closing(_store(database)) as store:
        checkpoints["undo"] = store.read(PROJECT)
        restored = store.read(PROJECT).bytes.copy_bytes()
        require(restored == source and render(pairs[0], read_plan(restored, parameters)["vst3"]["input"], vst3=True) ==
                [[1, .5, .5, .25, 25]], "removal Undo did not recover the exact ZIP and audio")
        winner = replace_ostfp_device_automation_point(source, identity, LIMITS, lane, 1, .75)
        retry = wire(fields("3", identity, .5))
        count = 0

        def competing_writer(candidate, tick):
            nonlocal count
            count += 1
            if count == 2:
                with closing(_store(database)) as competing:
                    require(competing.replace(PROJECT, "3", winner, "changed-point").revision == "4",
                            "the competing point change did not commit")
                    checkpoints["winner"] = competing.read(PROJECT)
            return allows(candidate, tick)

        require(handle_request(store, retry, competing_writer, confirmed=True, operation_id="lost-remove") ==
                {"state": "conflict"} and count == 2 and store.read(PROJECT).bytes.copy_bytes() == winner.copy_bytes(),
                "concurrent modification was overwritten by removal")
        checkpoints["conflict"] = store.read(PROJECT)
        stale_value = encode_request(fields("4", winner.identify(), .5), operation=REMOVE_OPERATION)
        require(handle_request(store, stale_value, allows, confirmed=True, operation_id="stale-remove") ==
                {"state": "stale"}, "the previous value still passed against the winning checkpoint")
        checkpoints["stale"] = store.read(PROJECT)
        fresh = wire(fields("4", winner.identify(), .75))
        require(handle_request(store, fresh, allows, confirmed=True, operation_id="rebased-remove") ==
                {"state": "saved", "revision": "5"}, "freshly reviewed removal did not save")
        checkpoints["fresh"] = store.read(PROJECT)
    require(_restart_undo(database, "lost-remove") == {"state": "uncommitted"}, "the losing removal acquired an Undo")
    require(_restart_undo(database, "rebased-remove") == {"state": "saved", "revision": "6"},
            "rebased removal Undo failed")
    with closing(_store(database)) as store:
        require(store.read(PROJECT).bytes.copy_bytes() == winner.copy_bytes(), "Undo lost the winning point value")
        checkpoints["fresh-undo"] = store.read(PROJECT)
        require(store.replace(PROJECT, "6", single, "single-point").revision == "7", "could not seed final-point case")
        checkpoints["single-point"] = store.read(PROJECT)
        last = wire(fields("7", single.identify(), .5))
        require(handle_request(store, last, allows, confirmed=True, operation_id="last-remove") == {"state": "last-point"}
                and store.read(PROJECT).revision == "7", "removing the final point was accepted")
        checkpoints["last-point"] = store.read(PROJECT)
    check_saved_removal_sync(directory / "saved-automation-removal-sync", checkpoints, native=sync_probe)


def verify(paths, sync_probe=None, native_tool=None):
    parameters, states = {}, []
    pairs = (paths[:2], paths[2:])
    for format_name, pair in zip(FORMATS, pairs, strict=True):
        with open_native(pair, clap=format_name == "clap") as native:
            states.append(NativeState(format_name, native.plugin_id, native.capture_state()))
            parameters[format_name] = native.native_parameter_id
    source = build_fixture(tuple(states), parameters)
    original = ByteSequence.capture(source, LIMITS.max_archive_bytes)
    identity = original.identify()
    lane = "vst3-gain-lane"
    stage = replace_ostfp_device_automation_point
    edited = stage(source, identity, LIMITS, lane, 4, .125)
    inserted = insert_ostfp_device_automation_point(source, identity, LIMITS, lane, 2, .125)
    removed = remove_ostfp_device_automation_point(source, identity, LIMITS, lane, 1)
    require(stage(source, identity, LIMITS, lane, 4, .25).copy_bytes() == source, "no-op changed the archive")
    linear = build_fixture(tuple(states), parameters, interpolation="linear")
    try:
        stage(linear, ByteSequence.capture(linear, LIMITS.max_archive_bytes).identify(), LIMITS, lane, 4, .125)
    except SdkError as error:
        require(error.diagnostic.code == "SDK.UNSUPPORTED_FORMAT", "expected linear lane rejection")
    else:
        raise AssertionError("linear lane accepted")
    guards = [(edited.copy_bytes(), lane, 4, .125, "SDK.STALE_ARTIFACT"),
              (source, "missing", 4, .125, "SDK.UNRESOLVED_RESOURCE"),
              (source, lane, 3, .125, "SDK.UNRESOLVED_RESOURCE"),
              (source, lane, 4, True, "SDK.INVALID_ARGUMENT"),
              (source, lane, 4, 1.01, "SDK.INVALID_ARGUMENT")]
    for data, candidate, tick, value, code in guards:
        try:
            stage(data, identity, LIMITS, candidate, tick, value)
        except SdkError as error:
            require(error.diagnostic.code == code, f"expected {code}, got {error.diagnostic.code}")
        else:
            raise AssertionError(f"{code} was not raised")

    opened = inspect_edition_ostfp(source, LIMITS)
    changed = inspect_edition_ostfp(edited.copy_bytes(), LIMITS)
    require(opened.member_paths == changed.member_paths, "member paths changed")
    for member in opened.member_paths:
        if member not in ("manifest.json", PRODUCTION):
            require(opened.read_member(member).copy_bytes() == changed.read_member(member).copy_bytes(),
                    f"unrelated member changed: {member}")
    production = opened.read_member(PRODUCTION).copy_bytes()
    expected_production = production.replace(b'"atTick":4,"value":0.25', b'"atTick":4,"value":0.125', 1)
    require(changed.read_member(PRODUCTION).copy_bytes() == expected_production,
            "another Production token changed")
    require(read_states(edited.copy_bytes()) == tuple(states), "native state changed")
    before = read_plan(source, parameters)
    after = read_plan(edited.copy_bytes(), parameters)
    require(after["clap"] == before["clap"], "the other device lane changed")
    require(render(pairs[0], after["vst3"]["input"], vst3=True) == [[1, .5, .5, .125, 12.5]],
            "VST3 did not render the saved value")
    require(render(pairs[1], after["clap"]["input"], vst3=False) == [[1, .5, .5, .25, -1, -.5, -.5, -.25, 25]],
            "the CLAP lane did not retain its output")

    with TemporaryDirectory() as workspace:
        directory = Path(workspace)
        source_path, output_path, linear_path, insert_path, remove_path = (directory / name for name in
            ("before.ostfp", "after.ostfp", "linear.ostfp", "insert.ostfp", "remove.ostfp"))
        source_path.write_bytes(source)
        linear_path.write_bytes(linear)
        subprocess.run(["node", str(HERE / "write-saved-automation.mjs"), str(source_path), str(output_path),
                        str(linear_path), str(insert_path), str(remove_path)],
                       check=True, timeout=15)
        require(output_path.read_bytes() == edited.copy_bytes(), "the writers disagree on fixture bytes")
        require(insert_path.read_bytes() == inserted.copy_bytes(), "the insertion writers disagree on fixture bytes")
        verify_insert(directory, source, inserted, identity, linear, parameters, pairs, native_tool, sync_probe)
        require(remove_path.read_bytes() == removed.copy_bytes(), "the removal writers disagree on fixture bytes")
        verify_removal(directory, source, removed, parameters, pairs, native_tool, sync_probe)
        restored, merged, undo_merged = verify_proposal(directory, original, edited, sync_probe, native_tool)
        require(restored == source, "Undo failed to recover exact OSTFP bytes")
        require(render(pairs[0], read_plan(restored, parameters)["vst3"]["input"], vst3=True) == [[1, .5, .5, .25, 25]],
                "Undo did not recover original sound")
        both_edits = read_plan(merged, parameters)
        other_only = read_plan(undo_merged, parameters)
        require(render(pairs[0], both_edits["vst3"]["input"], vst3=True) == [[1, .5, .5, .125, 12.5]],
                "fresh VST3 edit did not affect audio")
        require(both_edits["clap"] == other_only["clap"] and
                render(pairs[1], other_only["clap"]["input"], vst3=False) ==
                [[1, .5, .5, .125, -1, -.5, -.5, -.125, 12.5]], "Undo did not preserve the winning CLAP sound")
        require(read_states(merged) == read_states(undo_merged) == tuple(states), "rebasing changed native state")
    print("Saved step lane: refreshed proposals committed after external save and Undo; "
          "old revisions were refused and the competing CLAP point and sound were preserved.")
    print("Both SDKs inserted the same point at Source Tick 2. Native audio and both exact Undo paths passed.")
    print("Both SDKs matched 13 insertion checkpoints and their scoped Project Sync reads.")
    print("Both SDKs removed the same point. VST3 and CLAP held the previous value, and Undo restored exact bytes.")
    if native_tool:
        print("Live VST3 insertion offers matched both SDK encoders and passed the host transaction checks.")
    print("Negotiated removal preserved a competing point, then saved and undid the freshly reviewed removal.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs=4, metavar="HOST_OR_MODULE")
    parser.add_argument("--vst3-sync", nargs=2, metavar=("HOST", "MODULE"))
    parser.add_argument("--vst3-tool", nargs=2, metavar=("HOST", "MODULE"))
    args = parser.parse_args()
    verify(args.paths, args.vst3_sync, args.vst3_tool)
