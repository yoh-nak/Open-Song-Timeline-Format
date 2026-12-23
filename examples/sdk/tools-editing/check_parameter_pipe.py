"""Run a separate local client against two live plug-ins and one host session."""

import json
from argparse import ArgumentParser, REMAINDER
from pathlib import Path
import subprocess
import sys
from threading import Timer

from check_native_parameter import open_native, require
from catalog_reply import read_catalog_reply
from immediate_parameter_replay import (
    IMMEDIATE_GAIN_CAPABILITIES, check_catalog_binding, make_typed_request, replay_immediate_gain,
)
from ostf_sdk import negotiate_draft_tool, parse_draft_tool_description
from parameter_pipe import GLOBAL_INVENTORY_METHOD, MAX_FRAME_BYTES, decode_parameter_json, serve_parameter_pipe
from plugin_parameter_host import TARGET, TYPED_OPERATION, ReferenceParameterClient, ReferencePluginSession


def exchange(method, **arguments):
    return exchange_frame(json.dumps({"method": method, **arguments}).encode("utf-8") + b"\n")


def exchange_frame(frame):
    sys.stdout.buffer.write(frame)
    sys.stdout.buffer.flush()
    return read_reply(sys.stdin.buffer)


def read_reply(stream):
    frame = stream.readline(MAX_FRAME_BYTES + 1)
    require(len(frame) <= MAX_FRAME_BYTES and frame.endswith(b"\n"), "no complete pipe reply")
    result = decode_parameter_json(frame)
    require(isinstance(result, dict), "invalid pipe reply")
    return result


class PipeReplayClient:
    def __init__(self, call=exchange):
        self.call = call
        self._plugins = {}

    def list_instances(self):
        instances = self.call("list-instances")["instances"]
        plugins = {item["instanceId"]: dict(item["plugin"]) for item in instances}
        require(len(plugins) == len(instances), "duplicate discovered instance ID")
        self._plugins = plugins
        return instances

    def read_catalog(self, instance_id):
        catalog = self.call("read-catalog", instanceId=instance_id)["catalog"]
        if catalog is None:
            return None
        source = json.dumps(catalog, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        return read_catalog_reply(source, instance_id, plugin=self._plugins.get(instance_id))

    def preview_change(self, instance_id, proposal):
        return self.call("preview-change", instanceId=instance_id, proposal=proposal.decode("utf-8"))

    def apply_change(self, instance_id, proposal, *, request_id):
        return self.call("apply-change", instanceId=instance_id, proposal=proposal.decode("utf-8"), requestId=request_id)

    def read_change_receipt(self, instance_id, request_id):
        return self.call("read-change-receipt", instanceId=instance_id, requestId=request_id)

    def undo_change(self, instance_id, *, expected_revision, request_id):
        return self.call("undo-change", instanceId=instance_id, requestId=request_id, projectRevision=expected_revision)


def check_descriptor(descriptor, *, exact=False):
    require(descriptor["protocol"] == "ostf-tools-parameter-pipe" and descriptor["revision"] == 1
            and descriptor["maxFrameBytes"] == MAX_FRAME_BYTES, "invalid pipe descriptor")
    capabilities = descriptor.get("proposalCapabilities")
    require(isinstance(capabilities, dict) and {"revisions", "operations"} <= capabilities.keys(),
            "descriptor omitted proposal capabilities")
    source = json.dumps(capabilities, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    offer = parse_draft_tool_description(source)
    agreement = negotiate_draft_tool(IMMEDIATE_GAIN_CAPABILITIES, offer, TARGET, set())
    require(agreement == {"revision": 1, "operations": [TYPED_OPERATION]},
            "host did not offer immediate typed parameter editing at proposal revision 1")
    methods = {row["name"]: row for row in descriptor["methods"]}
    expected = {"describe", "list-instances", "read-catalog", "preview-change", "apply-change",
                "read-change-receipt", "undo-change"}
    require(expected <= methods.keys() and (not exact or expected == methods.keys()), "unexpected descriptor methods")
    require(len(methods) == len(descriptor["methods"]), "descriptor has duplicate methods")
    require(methods["apply-change"]["hostConfirmation"] is True and methods["undo-change"]["hostConfirmation"] is True
            and methods["preview-change"]["hostConfirmation"] is False
            and set(methods["apply-change"]["inputSchema"]["required"]) == {"method", "instanceId", "proposal", "requestId"},
            "descriptor omitted the host approval requirement or Apply inputs")


def replay_devices(client, gain_ids, *, require_gain_identity=False, read_only_instance=None):
    discovered = client.list_instances()
    visible = [item["instanceId"] for item in discovered]
    require(len(visible) == 2 and len(set(visible)) == 2, "use a fixture with exactly two visible instances")
    require(gain_ids.keys() <= set(visible), "a configured gain instance was not discovered")
    require(read_only_instance is None or read_only_instance in visible, "the read-only instance was not discovered")
    catalogs = {}
    selected = {}
    for instance in discovered:
        target = instance["instanceId"]
        catalog = client.read_catalog(target)
        check_catalog_binding(instance, catalog)
        rows = catalog["parameters"]
        if target in gain_ids:
            rows = [row for row in rows if row["id"] == gain_ids[target]]
        elif require_gain_identity or len(rows) != 1:
            rows = [row for row in rows if row.get("semantic", {}).get("id") == "gain.linearMultiplier"]
        require(len(rows) == 1, f"use --gain-id to identify one gain for {target}")
        parameter, = rows
        expected_write = target != read_only_instance
        require(parameter["type"] == "number" and parameter["unit"] == "percent"
                and parameter["access"]["read"] and parameter["access"]["write"] == expected_write
                and parameter["minimum"] <= 25 <= parameter["maximum"] and parameter["value"] != 25,
                f"expected a readable percentage gain for {target} with write={expected_write}, "
                "with 25 in range and a different starting value")
        catalogs[target] = catalog
        selected[target] = parameter
    first, second = visible
    require(all(catalogs[first][field] == catalogs[second][field] for field in ("projectId", "projectRevision")),
            "the discovered catalogs do not share a project revision")
    if read_only_instance is not None:
        proposal = make_typed_request({**catalogs[read_only_instance], "parameters": [selected[read_only_instance]]}, 25)
        request_id = "common-gain-read-only"
        require(client.preview_change(read_only_instance, proposal) == {"status": "denied"},
                "preview accepted an edit on the read-only instance")
        require(client.apply_change(read_only_instance, proposal, request_id=request_id) == {"status": "denied"},
                "Apply accepted an edit on the read-only instance")
        require(client.read_change_receipt(read_only_instance, request_id) == {"status": "not-found"},
                "refused edit left a receipt")
        require(all(client.read_catalog(target) == before for target, before in catalogs.items()),
                "refused edit changed an instance view or project revision")
    for target, peer in ((first, second), (second, first)):
        if target != read_only_instance:
            replay_immediate_gain(client, target, peer, selected[target]["id"], lambda _: None)


def run_child(mode, parameter_id=None):
    check_descriptor(exchange("describe"), exact=True)
    visible = [item["instanceId"] for item in exchange("list-instances")["instances"]]
    if mode == "restricted":
        require(visible == ["vocal"] and exchange("read-catalog", instanceId="bass") == {"catalog": None},
                "the second process discovered a hidden instance")
        require(exchange("read-change-receipt", instanceId="vocal", requestId="gain") == {"status": "not-found"},
                "the second process recovered the first connection's receipt")
        catalog = exchange("read-catalog", instanceId="vocal")["catalog"]
        require(not catalog["parameters"][0]["access"]["write"]
                and exchange("apply-change", instanceId="vocal", proposal=make_typed_request(catalog, 25).decode(),
                             requestId="gain") == {"status": "denied"},
                "method discovery granted writes to a read-only process")
        require(exchange_frame(b" " * MAX_FRAME_BYTES + b"\n") == {"status": "invalid-frame"},
                "the host accepted an oversized frame")
        require(sys.stdin.buffer.read(1) == b"", "the host did not close the oversized stream")
        return

    if mode == "common":
        replay_devices(PipeReplayClient(), {instance: parameter_id for instance in visible} if parameter_id else {})
        return
    if mode == "manual-during-approval":
        client = PipeReplayClient()
        target, peer = visible
        catalog = client.read_catalog(target)
        parameter, = [row for row in catalog["parameters"] if parameter_id is None or row["id"] == parameter_id]
        peer_before = client.read_catalog(peer)
        proposal = make_typed_request({**catalog, "parameters": [parameter]}, 25)
        request_id = "manual-during-approval"
        require(client.preview_change(target, proposal) == {"status": "checked"}, "initial proposal was not valid")
        require(client.apply_change(target, proposal, request_id=request_id) == {"status": "stale"},
                "Apply overwrote a native change made while approval was pending")
        require(client.read_change_receipt(target, request_id) == {"status": "not-found"},
                "the stale Apply left a receipt")
        revision = catalog["projectRevision"]
        require(client.undo_change(target, request_id="undo-stale", expected_revision=revision) == {"status": "no-undo"},
                "the stale Apply created an Undo entry")
        expected = {**catalog, "parameters": [
            {**row, "value": 12.5} if row["id"] == parameter["id"] else row for row in catalog["parameters"]
        ]}
        require(client.read_catalog(target) == expected and client.read_catalog(peer) == peer_before,
                "the rejected Apply changed the project revision, catalog or peer")
        return
    require(visible == ["vocal", "bass"], "the granted devices were not discovered")
    if mode == "abandon":
        catalog = exchange("read-catalog", instanceId="bass")["catalog"]
        exchange("apply-change", instanceId="bass", proposal=make_typed_request(catalog, 25).decode(), requestId="exit")
        raise AssertionError("the managed client should exit during confirmation")

    for frame in (b'{"method":"list-instances","method":"list-instances"}\n', b'\xff\n', b'{"method":NaN}\n'):
        require(exchange_frame(frame) == {"status": "invalid-request"}, "malformed request reached the dispatcher")
    for key in visible:
        catalog = exchange("read-catalog", instanceId=key)["catalog"]
        initial = catalog["parameters"][0]["value"]
        proposal = make_typed_request(catalog, 25).decode()
        require(exchange("preview-change", instanceId=key, proposal="{")["status"] == "sdk-error",
                "malformed proposal reached native code")
        require(exchange("apply-change", instanceId=key, proposal=proposal, requestId="gain", confirmed=True)
                == {"status": "invalid-request"}, "client-supplied confirmation reached the host")
        require(exchange("preview-change", instanceId=key, proposal=proposal) == {"status": "checked"},
                "preview failed")
        require(exchange("apply-change", instanceId=key, proposal=proposal, requestId="gain")
                == {"status": "confirmation-declined"}, "the host's refusal did not stop Apply")
        receipt = exchange("apply-change", instanceId=key, proposal=proposal, requestId="gain")
        require(receipt == {"status": "applied", "revision": catalog["projectRevision"] + 1, "value": 25}
                and exchange("read-change-receipt", instanceId=key, requestId="gain") == receipt,
                "the client could not recover the committed result")
        require(exchange("undo-change", instanceId=key)["value"] == initial, "Undo did not restore initial gain")


def run_connection(session, mode, approvals, *, parameter_id=None, review=None):
    script = Path(__file__).resolve()
    command = (["node", str(script.with_name("check-parameter-pipe-client.mjs"))] if mode == "node" else
               [sys.executable, str(script), "--client", mode])
    if parameter_id is not None:
        command.append(parameter_id)
    with subprocess.Popen(command,
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as process:
        def confirm(action, instance, _details):
            if mode == "abandon":
                process.terminate()
                process.wait(timeout=5)
                return True
            approvals.append((action, instance))
            if review is not None:
                review(action, instance)
            return (mode in {"common", "manual-during-approval"} or action != "apply"
                    or approvals.count((action, instance)) > 1)

        def connection_open():
            return process.poll() is None

        client = ReferenceParameterClient(session, lambda key: mode != "restricted" or key == "vocal",
                                          lambda _key, access, _parameter: mode != "restricted" or access == "read", confirm,
                                          active=None if mode == "abandon" else connection_open)
        deadline = Timer(20, process.kill)
        deadline.start()
        try:
            try:
                serve_parameter_pipe(client, process.stdout, process.stdin, connection_open=connection_open)
            except BrokenPipeError:
                if mode != "abandon":
                    raise
            process.stdin.close()
            code = process.wait(timeout=5)
            if mode != "abandon":
                require(code == 0, process.stderr.read().decode("utf-8", errors="replace"))
            else:
                require(code != 0, "the managed client exited normally")
            require(client.list_instances() == [] and client.read_change_receipt("vocal", "gain") == {"status": "denied"},
                    "a closed pipe retained its client grant")
        finally:
            deadline.cancel()


def check_manual_during_approval(session, backends, parameter_id=None):
    target = next(iter(backends))
    backend = backends[target]
    catalog = session.catalog(target)
    parameter, = [row for row in catalog["parameters"] if parameter_id is None or row["id"] == parameter_id]
    approvals = []

    def review(action, instance):
        require((action, instance) == ("apply", target), "unexpected approval after a rejected edit")
        result = backend.compare_and_set(catalog["catalogRevision"], parameter["id"], parameter["value"], 12.5)
        require(result["status"] == "applied" and result["value"] == 12.5, "native manual edit failed")

    run_connection(session, "manual-during-approval", approvals, parameter_id=parameter_id, review=review)
    require(approvals == [("apply", target)], "stale Apply requested extra approvals")


def check(vst_paths, clap_paths):
    with open_native(vst_paths, clap=False) as vst, open_native(clap_paths, clap=True) as clap:
        backends = {"vocal": vst, "bass": clap}
        session = ReferencePluginSession("mix", backends, lambda _: True, lambda *_: True)
        states = {key: backend.capture_state() for key, backend in backends.items()}
        initial = {key: session.catalog(key)["parameters"][0]["value"] for key in backends}
        for mode in ("editor", "node", "restricted", "abandon"):
            approvals = []
            run_connection(session, mode, approvals)
            if mode in {"editor", "node"}:
                require(approvals == [(action, key) for key in backends for action in ("apply", "apply", "undo")],
                        f"{mode} approval sequence differed")
            else:
                require(not approvals, f"{mode} unexpectedly prompted for an edit")
        for key, backend in backends.items():
            require(backend.applications == [25, initial[key], 25, initial[key]] and backend.capture_state() == states[key],
                    "a rejected or disconnected request changed native state")
        require(session.catalog("vocal")["projectRevision"] == 9, "an unexpected edit changed the revision")
        approvals = []
        run_connection(session, "common", approvals)
        require(approvals == [(action, key) for key in backends for action in ("apply", "undo")],
                "the shared replay prompted more than once per operation")
        for key, backend in backends.items():
            require(backend.applications == [25, initial[key]] * 3 and backend.capture_state() == states[key],
                    "the shared replay changed native state outside Apply and Undo")
        require(session.catalog("vocal")["projectRevision"] == 13, "the shared replay advanced an unexpected revision")
        check_manual_during_approval(session, backends)
        require(clap.capture_state() == states["bass"], "VST3 approval changed the CLAP state")
        reversed_backends = {"bass": clap, "vocal": vst}
        reversed_session = ReferencePluginSession("mix-clap-first", reversed_backends, lambda _: True, lambda *_: True)
        check_manual_during_approval(reversed_session, reversed_backends)
        for key, backend in backends.items():
            require(backend.applications == [25, initial[key]] * 3 + [12.5], "stale Apply wrote to native state")
    print("Separate Python and Node.js clients verified VST3 and CLAP proposals, receipts, Undo and scope isolation.")
    print("Shared immediate gain replay passed over local JSON pipes with native VST3 and CLAP.")
    print("Native changes made during Apply approval survived with no receipt or Undo for the stale proposals.")


def run_external(command, gain_ids, timeout, *, read_only_instance=None, require_reply_schemas=False,
                 require_global_inventory=False):
    require(__debug__, "run the checker without Python optimization so replay assertions are enabled")
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE) as process:
        validators = {}

        def call(method, **arguments):
            request = json.dumps({"method": method, **arguments}).encode("utf-8") + b"\n"
            process.stdin.write(request)
            process.stdin.flush()
            reply = read_reply(process.stdout)
            if method in validators:
                validators[method].validate(reply)
            return reply

        deadline = Timer(timeout, process.kill)
        deadline.start()
        try:
            descriptor = call("describe")
            check_descriptor(descriptor)
            if require_reply_schemas or require_global_inventory:
                from jsonschema import Draft202012Validator

                from parameter_reply_schema import global_inventory_output_schema, parameter_output_schemas

                advertised = {method["name"]: method.get("outputSchema") for method in descriptor["methods"]}
                expected = parameter_output_schemas() if require_reply_schemas else {}
                if require_global_inventory:
                    expected[GLOBAL_INVENTORY_METHOD] = global_inventory_output_schema()
                for method, schema in expected.items():
                    if method == "list-instances" and advertised.get(method) is None:
                        continue  # Earlier hosts did not advertise an instance-list reply schema.
                    require(advertised.get(method) == schema, f"{method}: reply schema differs from the reference")
                    Draft202012Validator.check_schema(schema)
                    validators[method] = Draft202012Validator(schema)
                visible = {item["instanceId"] for item in call("list-instances")["instances"]}
                unavailable = "missing-instance"
                while unavailable in visible:
                    unavailable += "-"
                require(call("read-catalog", instanceId=unavailable) == {"catalog": None},
                        "catalog lookup returned data for an unlisted instance")
                require(call("read-catalog") == {"status": "invalid-request"},
                        "catalog lookup accepted a request without an instance ID")
            def call_with_inventory(method, **arguments):
                reply = call(method, **arguments)
                if method in {"apply-change", "undo-change"} and reply["status"] == "applied":
                    check_global_inventory(call, reply["revision"])
                return reply

            if require_global_inventory:
                inventory = check_global_inventory(call)
                validator = validators[GLOBAL_INVENTORY_METHOD]
                require(not validator.is_valid({"status": "ok"}), "inventory schema accepts success without a snapshot")
                require(not validator.is_valid({"status": "denied", "inventory": inventory}),
                        "inventory schema accepts project data on denial")
                require(not validator.is_valid({"status": "ok", "inventory": {**inventory, "projectRevision": 0}}),
                        "inventory schema accepts an invalid project revision")
            replay_devices(PipeReplayClient(call_with_inventory if require_global_inventory else call),
                           gain_ids, require_gain_identity=True,
                           read_only_instance=read_only_instance)
            process.stdin.close()
            require(process.wait(timeout=5) == 0, "the external host did not close cleanly")
        finally:
            deadline.cancel()
            if process.poll() is None:
                process.kill()
    print("External host: immediate gain, receipt retries, peer isolation and Undo passed at the JSON pipe boundary.")
    if require_reply_schemas:
        print("External host advertised matching schemas and all catalog and edit replies validated.")
    if require_global_inventory:
        print("Validated global inventory replies and matched live catalogs before editing and after Apply and Undo.")
    if read_only_instance is not None:
        print(f"Read-only instance {read_only_instance}: both edit requests refused without a receipt or revision change.")


def check_global_inventory(call, revision=None):
    inventory = call(GLOBAL_INVENTORY_METHOD)["inventory"]
    if revision is not None:
        require(inventory["projectRevision"] == revision, "inventory is at a different commit revision")
    discovered = {row["instanceId"]: row["plugin"] for row in call("list-instances")["instances"]}
    plugins = [plugin for track in inventory["tracks"] for plugin in track["plugins"]]
    require(len(plugins) == len(discovered) and {row["instanceId"] for row in plugins} == discovered.keys(),
            "global inventory and discovery differ for the fixture grant")
    for plugin in plugins:
        instance = plugin["instanceId"]
        direct = call("read-catalog", instanceId=instance)["catalog"]
        require(plugin["catalog"] == direct and direct["projectRevision"] == inventory["projectRevision"]
                and direct["projectId"] == inventory["projectId"]
                and direct["plugin"] == discovered[instance] == {key: plugin[key] for key in ("format", "pluginId")},
                "global inventory catalog differs from the directly read device catalog")
    return inventory


def native_inventory_layout():
    kinds = {"vocal": "audio", "bass": "instrument", "room": "return", "sum": "bus", "main": "master"}
    routes = (("vocal", "sum", "output"), ("bass", "sum", "output"), ("vocal", "room", "send"),
              ("room", "sum", "output"), ("sum", "main", "output"))
    tracks = [{"trackId": key, "trackType": kind, "name": key, "enabled": True, "mute": False, "solo": False}
              for key, kind in kinds.items()]
    tracks[0].update(trackRole={"id": "vocal", "source": "user"}, ports=[
        {"portId": "main-out", "direction": "output", "media": "audio", "channelCount": 1},
    ])
    tracks[1]["trackRole"] = {"id": "bass", "source": "score"}
    tracks[2]["ports"] = [{"portId": "send-in", "direction": "input", "media": "audio", "channelCount": 2}]
    connections = [{"connectionId": f"{source}-{destination}", "sourceTrackId": source,
                    "destinationTrackId": destination, "kind": kind} for source, destination, kind in routes]
    connections[0]["sourcePortId"] = "main-out"
    connections[2].update(sourcePortId="main-out", destinationPortId="send-in")
    connections.extend((
        {"connectionId": "microphone-vocal", "sourceExternalEndpointId": "microphone",
         "destinationTrackId": "vocal", "kind": "input"},
        {"connectionId": "main-monitor", "sourceTrackId": "main",
         "destinationExternalEndpointId": "monitor", "kind": "output"},
    ))
    return {
        "tracks": tracks,
        "instances": [{"instanceId": key, "trackId": key, "kind": "effect", "bypass": False, "position": 0}
                      for key in ("vocal", "bass")],
        "connections": connections,
        "externalEndpoints": [
            {"endpointId": "microphone", "direction": "input", "media": "audio", "channelCount": 1},
            {"endpointId": "monitor", "direction": "output", "media": "audio", "channelCount": 2},
        ],
    }


def prepare_native_inventory_capture(backends):
    layout = native_inventory_layout()
    metadata_by_instance = {
        "vocal": {"source": "host", "manufacturer": "Fixture Audio", "productName": "Basic Device"},
        "bass": {"source": "host", "manufacturer": "OSTF contributors", "productName": "Portable DSP Gain Preview",
                 "version": "0.1.0-dev"},
    }
    for row in layout["instances"]:
        key = row["instanceId"]
        backend = backends[key]
        saved = backend.capture_state()
        require(backend.restore_state(saved) and backend.capture_state() == saved,
                "native fixture did not restore its captured state")
        row.update(metadata=metadata_by_instance[key], stateCapabilities={"capture": True, "restore": True})
    return lambda: layout


def serve_native_fixture(paths, *, read_only_instance=None, global_inventory=False):
    with open_native(paths[:2], clap=False) as vst, open_native(paths[2:], clap=True) as clap:
        backends = {"vocal": vst, "bass": clap}
        session = ReferencePluginSession("mix", backends, lambda _: True, lambda *_: True,
                                         capture_inventory_layout=prepare_native_inventory_capture(backends)
                                         if global_inventory else None)
        approvals = []

        def confirm(action, instance, _request):
            approvals.append((action, instance))
            return True

        inventory_grant = (lambda _: True) if global_inventory else None
        client = ReferenceParameterClient(session, lambda _: True,
                                          lambda key, access, _: key != read_only_instance or access == "read", confirm,
                                          allows_inventory_track=inventory_grant, allows_inventory_endpoint=inventory_grant)
        states = {key: backend.capture_state() for key, backend in backends.items()}
        initial = {key: session.catalog(key)["parameters"][0]["value"] for key in backends}
        serve_parameter_pipe(client, sys.stdin.buffer, sys.stdout.buffer)
        require(approvals == [(action, key) for key in backends if key != read_only_instance for action in ("apply", "undo")],
                "external replay unexpectedly requested host confirmation")
        for key, backend in backends.items():
            writes = [] if key == read_only_instance else [25, initial[key]]
            require(backend.applications == writes and backend.capture_state() == states[key],
                    "external replay did not restore the native fixture")


def external_args(arguments):
    parser = ArgumentParser(description="Check an external OSTF host using a disposable two-device project.")
    parser.add_argument("--gain-id", action="append", nargs=2, metavar=("INSTANCE", "PARAMETER"), default=[])
    parser.add_argument("--read-only-instance", metavar="INSTANCE", help="Expect a visible peer with a read-only gain.")
    parser.add_argument("--require-reply-schemas", action="store_true",
                        help="Validate the reference output schemas and replies (requires jsonschema).")
    parser.add_argument("--require-global-inventory", action="store_true",
                        help="Validate the mix snapshot and live catalogs across edits (requires jsonschema).")
    parser.add_argument("--timeout", type=int, default=60, help="Total time in seconds, including host confirmation")
    parser.add_argument("--host-adapter", nargs=REMAINDER, required=True, metavar="ARG",
                        help="Host executable and all of its arguments. Put this option last.")
    options = parser.parse_args(arguments)
    gain_ids = dict(options.gain_id)
    if not options.host_adapter or options.timeout <= 0 or len(gain_ids) != len(options.gain_id):
        parser.error("supply a host command, a positive timeout and at most one gain ID per instance")
    run_external(options.host_adapter, gain_ids, options.timeout, read_only_instance=options.read_only_instance,
                 require_reply_schemas=options.require_reply_schemas, require_global_inventory=options.require_global_inventory)


if __name__ == "__main__":
    arguments = sys.argv[1:]
    if (len(arguments) in (2, 3) and arguments[0] == "--client"
            and arguments[1] in {"common", "manual-during-approval"}):
        run_child(*arguments[1:])
    elif len(arguments) == 2 and arguments[0] == "--client":
        run_child(arguments[1])
    elif len(arguments) == 5 and arguments[0] in {"--serve-native-fixture", "--serve-native-read-only-fixture"}:
        read_only_instance = "bass" if arguments[0] == "--serve-native-read-only-fixture" else None
        serve_native_fixture(arguments[1:], read_only_instance=read_only_instance)
    elif len(arguments) == 5 and arguments[0] == "--serve-native-inventory":
        serve_native_fixture(arguments[1:], read_only_instance="bass", global_inventory=True)
    elif "--host-adapter" in arguments or arguments == ["--help"]:
        external_args(arguments)
    elif len(arguments) == 4:
        check(arguments[:2], arguments[2:])
    else:
        raise SystemExit("usage: check_parameter_pipe.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
