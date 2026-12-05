"""Run a separate local client against two live plug-ins and one host session."""

import json
from pathlib import Path
import subprocess
import sys
from threading import Timer

from check_native_parameter import open_native, require
from immediate_parameter_replay import make_typed_request, replay_immediate_gain
from parameter_pipe import MAX_FRAME_BYTES, serve_parameter_pipe
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


def exchange(method, **arguments):
    return exchange_frame(json.dumps({"method": method, **arguments}).encode("utf-8") + b"\n")


def exchange_frame(frame):
    sys.stdout.buffer.write(frame)
    sys.stdout.buffer.flush()
    return json.loads(sys.stdin.buffer.readline(MAX_FRAME_BYTES + 1))


class PipeReplayClient:
    def list_instances(self):
        return exchange("list-instances")["instances"]

    def read_catalog(self, instance_id):
        return exchange("read-catalog", instanceId=instance_id)["catalog"]

    def preview_change(self, instance_id, proposal):
        return exchange("preview-change", instanceId=instance_id, proposal=proposal.decode("utf-8"))

    def apply_change(self, instance_id, proposal, *, request_id):
        return exchange("apply-change", instanceId=instance_id, proposal=proposal.decode("utf-8"), requestId=request_id)

    def read_change_receipt(self, instance_id, request_id):
        return exchange("read-change-receipt", instanceId=instance_id, requestId=request_id)

    def undo_change(self, instance_id, *, expected_revision, request_id):
        return exchange("undo-change", instanceId=instance_id, requestId=request_id, projectRevision=expected_revision)


def run_child(mode, parameter_id=None):
    descriptor = exchange("describe")
    require(descriptor["protocol"] == "ostf-tools-parameter-pipe" and descriptor["revision"] == 1
            and descriptor["maxFrameBytes"] == MAX_FRAME_BYTES, "invalid pipe descriptor")
    methods = {row["name"]: row for row in descriptor["methods"]}
    require(set(methods) == {"describe", "list-instances", "read-catalog", "preview-change", "apply-change",
                             "read-change-receipt", "undo-change"}, "unexpected methods in the descriptor")
    require(methods["apply-change"]["hostConfirmation"] and methods["undo-change"]["hostConfirmation"]
            and not methods["preview-change"]["hostConfirmation"]
            and methods["apply-change"]["inputSchema"]["required"] == ["method", "instanceId", "proposal", "requestId"],
            "descriptor omitted the host approval requirement or Apply inputs")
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
        client = PipeReplayClient()
        first, second = visible
        for target, peer in ((first, second), (second, first)):
            catalog = client.read_catalog(target)
            parameter, = [row for row in catalog["parameters"] if parameter_id is None or row["id"] == parameter_id]
            replay_immediate_gain(client, target, peer, parameter["id"], lambda _: None)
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
            return mode == "common" or action != "apply" or approvals.count((action, instance)) > 1

        client = ReferenceParameterClient(session, lambda key: mode != "restricted" or key == "vocal",
                                          lambda _key, access, _parameter: mode != "restricted" or access == "read", confirm,
                                          active=lambda: process.poll() is None)
        deadline = Timer(20, process.kill)
        deadline.start()
        try:
            try:
                serve_parameter_pipe(client, process.stdout, process.stdin)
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
    print("Separate Python and Node.js clients verified VST3 and CLAP proposals, receipts, Undo and scope isolation.")
    print("Shared immediate gain replay passed over local JSON pipes with native VST3 and CLAP.")


if __name__ == "__main__":
    arguments = sys.argv[1:]
    if arguments[:2] == ["--client", "common"] and len(arguments) in (2, 3):
        run_child(*arguments[1:])
    elif len(arguments) == 2 and arguments[0] == "--client":
        run_child(arguments[1])
    elif len(arguments) == 4:
        check(arguments[:2], arguments[2:])
    else:
        raise SystemExit("usage: check_parameter_pipe.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
