"""Run a separate local client against two live plug-ins and one host session."""

import json
from pathlib import Path
import subprocess
import sys
from threading import Timer

from check_native_parameter import make_typed_request, open_native, require
from parameter_pipe import MAX_FRAME_BYTES, serve_parameter_pipe
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


def exchange(method, **arguments):
    return exchange_frame(json.dumps({"method": method, **arguments}).encode("utf-8") + b"\n")


def exchange_frame(frame):
    sys.stdout.buffer.write(frame)
    sys.stdout.buffer.flush()
    return json.loads(sys.stdin.buffer.readline(MAX_FRAME_BYTES + 1))


def run_child(mode):
    visible = [item["instanceId"] for item in exchange("list-instances")["instances"]]
    if mode == "restricted":
        require(visible == ["vocal"] and exchange("read-catalog", instanceId="bass") == {"catalog": None},
                "the second process discovered a hidden instance")
        require(exchange("read-change-receipt", instanceId="vocal", requestId="gain") == {"status": "not-found"},
                "the second process recovered the first connection's receipt")
        require(exchange_frame(b" " * MAX_FRAME_BYTES + b"\n") == {"status": "invalid-frame"},
                "the host accepted an oversized frame")
        require(sys.stdin.buffer.read(1) == b"", "the host did not close the oversized stream")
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


def run_connection(session, mode, approvals):
    with subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "--client", mode],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as process:
        def confirm(action, instance, _details):
            if mode == "abandon":
                process.terminate()
                process.wait(timeout=5)
                return True
            approvals.append((action, instance))
            return action != "apply" or approvals.count((action, instance)) > 1

        client = ReferenceParameterClient(session, lambda key: mode != "restricted" or key == "vocal",
                                          lambda *_: mode != "restricted", confirm,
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
        approvals = []
        for mode in ("editor", "restricted", "abandon"):
            run_connection(session, mode, approvals)
        for key, backend in backends.items():
            require(backend.applications == [25, initial[key]] and backend.capture_state() == states[key],
                    "a rejected or disconnected request changed native state")
            require(approvals.count(("apply", key)) == 2 and approvals.count(("undo", key)) == 1,
                    "an invalid request or receipt lookup prompted the host")
        require(session.catalog("vocal")["projectRevision"] == 5, "an unexpected edit changed the revision")
    print("Separate client processes verified VST3 and CLAP proposals, receipts, Undo, input limits and disconnect.")


if __name__ == "__main__":
    arguments = sys.argv[1:]
    if len(arguments) == 2 and arguments[0] == "--client":
        run_child(arguments[1])
    elif len(arguments) == 4:
        check(arguments[:2], arguments[2:])
    else:
        raise SystemExit("usage: check_parameter_pipe.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
