"""Check save, restart and connection scope at an external host adapter boundary."""

from argparse import ArgumentParser, REMAINDER
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory, TemporaryFile
from threading import Timer

from check_parameter_pipe import make_typed_request


HOST = Path(__file__).with_name("parameter-pipe-host.mjs")
PROJECT = "javascript-gain-project"
DEVICES = ("lead", "backing")
ORIGINAL = {"lead": [0.375, -0.1875, 0.09375, 0], "backing": [-0.25, 0.0625, 0, 0.125]}
LEAD_LOWERED = {**ORIGINAL, "lead": [0.125, -0.0625, 0.03125, 0]}
BOTH_LOWERED = {**LEAD_LOWERED, "backing": [-0.125, 0.03125, 0, 0.0625]}


def frame(method, **fields):
    return {"method": method, **fields}


def edit(catalog, request_id):
    proposal = make_typed_request(catalog, 25).decode()
    return frame("apply-change", instanceId=catalog["instanceId"], requestId=request_id, proposal=proposal)


def run(adapter, path, requests, *, reopen=False, timeout=60):
    command = [*adapter, "--checkpoint", str(path)]
    if reopen:
        command.append("--reopen")
    replies = []
    with TemporaryFile() as observations, subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                                            stderr=observations) as child:
        deadline = Timer(timeout, child.kill)
        deadline.start()
        try:
            for entry in requests:
                request = entry(replies) if callable(entry) else entry
                child.stdin.write(json.dumps(request).encode("utf-8") + b"\n")
                child.stdin.flush()
                line = child.stdout.readline(128 * 1024 + 1)
                assert line.endswith(b"\n") and len(line) <= 128 * 1024, f"no complete reply to {request['method']}"
                replies.append(json.loads(line))
            child.stdin.close()
            assert child.wait(timeout=5) == 0, "adapter failed after end of input"
        finally:
            deadline.cancel()
            if child.poll() is None:
                child.kill()
        observations.seek(0)
        stderr = observations.read().decode("utf-8")
    prefix = "OSTF_PCM "
    return replies, [json.loads(line[len(prefix):]) for line in stderr.splitlines() if line.startswith(prefix)]


def applied(revision, value):
    return {"status": "applied", "revision": revision, "value": value}


def observation(phase, revision, pcm):
    return {"phase": phase, "revision": revision, "pcm": pcm}


def check_catalogs(replies, original, revision, lead, backing):
    for reply, key, value in zip(replies, DEVICES, (lead, backing), strict=True):
        catalog = reply["catalog"]
        initial = original[key]
        assert (catalog["projectId"], catalog["instanceId"], catalog["projectRevision"]) == (initial["projectId"], key, revision)
        initial_parameter, = initial["parameters"]
        parameter, = [row for row in catalog["parameters"] if row["id"] == initial_parameter["id"]]
        assert parameter["value"] == value


def discover(adapter, directory, timeout):
    read_catalogs = [frame("read-catalog", instanceId=key) for key in DEVICES]
    replies, pcm = run(adapter, directory / "discovery", read_catalogs, timeout=timeout)
    catalogs = {}
    for reply, key, value in zip(replies, DEVICES, (75, 50), strict=True):
        catalog = reply["catalog"]
        assert catalog["instanceId"] == key
        selected, = [row for row in catalog["parameters"] if row.get("semantic", {}).get("id") == "gain.linearMultiplier"]
        assert selected["type"] == "number" and selected["unit"] == "percent"
        assert selected["access"]["read"] and selected["access"]["write"] and selected["value"] == value
        assert selected["minimum"] <= 25 <= selected["maximum"]
        catalogs[key] = {**catalog, "parameters": [selected]}
    first_revision = catalogs["lead"]["projectRevision"]
    assert catalogs["backing"]["projectRevision"] == first_revision
    assert catalogs["lead"]["projectId"] == catalogs["backing"]["projectId"]
    assert pcm == [observation("open", first_revision, ORIGINAL)]
    return catalogs


def check(directory, adapter, timeout, *, reference):
    path = directory / "project.state"
    original = discover(adapter, directory, timeout)
    start = original["lead"]["projectRevision"]
    after_lead, after_backing, after_undo = range(start + 1, start + 4)
    read_catalogs = [frame("read-catalog", instanceId=key) for key in DEVICES]
    original_edit = edit(original["lead"], "lead-apply")
    original_receipt = frame("read-change-receipt", instanceId="lead", requestId="lead-apply")
    missing = {"status": "not-found"}

    replies, pcm = run(adapter, directory / "missing" / "project.state", [original_edit, original_receipt, *read_catalogs],
                       timeout=timeout)
    assert replies[:2] == [{"status": "checkpoint-failed"}, missing]
    check_catalogs(replies[2:], original, start, 75, 50)
    assert pcm == [observation("open", start, ORIGINAL)]

    replies, pcm = run(adapter, path, [original_edit, original_edit, original_receipt, *read_catalogs], timeout=timeout)
    assert replies[:3] == [applied(after_lead, 25)] * 3
    check_catalogs(replies[3:], original, after_lead, 25, 50)
    assert pcm == [observation("open", start, ORIGINAL), observation("apply-change", after_lead, LEAD_LOWERED)]
    assert path.exists(), "the adapter did not create the checkpoint at the supplied path"
    if reference:
        assert json.loads(path.read_bytes()) == {"projectId": PROJECT, "revision": 2, "gains": {"lead": 25, "backing": 50}}

    def backing_edit(reopened):
        backing = reopened[1]["catalog"]
        parameter_id = original["backing"]["parameters"][0]["id"]
        parameter, = [row for row in backing["parameters"] if row["id"] == parameter_id]
        return edit({**backing, "parameters": [parameter]}, "backing-apply")

    backing_undo = frame("undo-change", instanceId="backing", projectRevision=after_backing, requestId="backing-undo")
    replies, pcm = run(adapter, path, [*read_catalogs, original_receipt, original_edit, backing_edit, backing_undo,
                                       backing_undo], reopen=True, timeout=timeout)
    check_catalogs(replies[:2], original, after_lead, 25, 50)
    assert replies[2:] == [missing, {"status": "stale"}, applied(after_backing, 25), applied(after_undo, 50),
                           applied(after_undo, 50)]
    assert pcm == [observation("open", after_lead, LEAD_LOWERED), observation("apply-change", after_backing, BOTH_LOWERED),
                   observation("undo-change", after_undo, LEAD_LOWERED)]

    undo_receipt = frame("read-change-receipt", instanceId="backing", requestId="backing-undo")
    replies, pcm = run(adapter, path, [*read_catalogs, undo_receipt, frame("undo-change", instanceId="backing")],
                       reopen=True, timeout=timeout)
    check_catalogs(replies[:2], original, after_undo, 25, 50)
    assert replies[2:] == [missing, {"status": "no-undo"}]
    assert pcm == [observation("open", after_undo, LEAD_LOWERED)]
    if reference:
        assert json.loads(path.read_bytes()) == {"projectId": PROJECT, "revision": 4, "gains": {"lead": 25, "backing": 50}}
        assert list(directory.iterdir()) == [path]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run the checker without Python optimization")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=int, default=60, help="Deadline per host process in seconds")
    parser.add_argument("--host-adapter", nargs=REMAINDER, metavar="ARG", help="Host executable and arguments. Put this option last.")
    options = parser.parse_args()
    if options.host_adapter == [] or options.timeout <= 0:
        parser.error("supply a host command and a positive timeout")
    reference = options.host_adapter is None
    adapter = ["node", str(HOST)] if reference else options.host_adapter
    with TemporaryDirectory(prefix="ostf-gain-checkpoint-") as temporary:
        check(Path(temporary), adapter, options.timeout, reference=reference)
    print("Checkpoint replay preserved both PCM streams across restart, rejected stale edits and restored Undo.")
