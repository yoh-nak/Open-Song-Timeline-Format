"""Verify an independent JavaScript fixture's save, restart and connection scope."""

import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from check_parameter_pipe import make_typed_request


HOST = Path(__file__).with_name("parameter-pipe-host.mjs")
PROJECT = "javascript-gain-project"
PARAMETERS = {"lead": "output-gain", "backing": "gain-control"}
ORIGINAL = {"lead": [0.375, -0.1875, 0.09375, 0], "backing": [-0.25, 0.0625, 0, 0.125]}
LEAD_LOWERED = {**ORIGINAL, "lead": [0.125, -0.0625, 0.03125, 0]}
BOTH_LOWERED = {**LEAD_LOWERED, "backing": [-0.125, 0.03125, 0, 0.0625]}


def frame(method, **fields):
    return {"method": method, **fields}


def edit(instance_id, before, revision, request_id):
    catalog = {"projectId": PROJECT, "instanceId": instance_id, "projectRevision": revision, "catalogRevision": 1,
               "parameters": [{"id": PARAMETERS[instance_id], "value": before, "unit": "percent"}]}
    proposal = make_typed_request(catalog, 25).decode()
    return frame("apply-change", instanceId=instance_id, requestId=request_id, proposal=proposal)


def run(path, requests, *, reopen=False):
    command = ["node", str(HOST), "--checkpoint", str(path)]
    if reopen:
        command.append("--reopen")
    data = "".join(json.dumps(request) + "\n" for request in requests)
    child = subprocess.run(command, input=data, text=True, capture_output=True, timeout=15)
    assert child.returncode == 0, child.stderr
    replies = [json.loads(line) for line in child.stdout.splitlines()]
    assert len(replies) == len(requests), child.stdout
    return replies, [json.loads(line) for line in child.stderr.splitlines()]


def applied(revision, value):
    return {"status": "applied", "revision": revision, "value": value}


def observation(phase, revision, pcm):
    return {"phase": phase, "revision": revision, "pcm": pcm}


def check_catalogs(replies, revision, lead, backing):
    for reply, (instance_id, value) in zip(replies, (("lead", lead), ("backing", backing)), strict=True):
        catalog = reply["catalog"]
        assert (catalog["projectId"], catalog["instanceId"], catalog["projectRevision"]) == (PROJECT, instance_id, revision)
        parameter, = catalog["parameters"]
        assert (parameter["id"], parameter["value"]) == (PARAMETERS[instance_id], value)


def check(directory):
    path = directory / "project.json"
    read_catalogs = [frame("read-catalog", instanceId=key) for key in PARAMETERS]
    original_edit = edit("lead", 75, 1, "lead-apply")
    original_receipt = frame("read-change-receipt", instanceId="lead", requestId="lead-apply")
    missing = {"status": "not-found"}

    replies, pcm = run(directory / "missing" / "project.json", [original_edit, original_receipt, *read_catalogs])
    assert replies[:2] == [{"status": "checkpoint-failed"}, missing]
    check_catalogs(replies[2:], 1, 75, 50)
    assert pcm == [observation("open", 1, ORIGINAL)]

    replies, pcm = run(path, [original_edit, original_edit, original_receipt, *read_catalogs])
    assert replies[:3] == [applied(2, 25)] * 3
    check_catalogs(replies[3:], 2, 25, 50)
    assert pcm == [observation("open", 1, ORIGINAL), observation("apply-change", 2, LEAD_LOWERED)]
    assert json.loads(path.read_bytes()) == {"projectId": PROJECT, "revision": 2, "gains": {"lead": 25, "backing": 50}}

    backing_edit = edit("backing", 50, 2, "backing-apply")
    backing_undo = frame("undo-change", instanceId="backing", projectRevision=3, requestId="backing-undo")
    replies, pcm = run(path, [*read_catalogs, original_receipt, original_edit, backing_edit, backing_undo, backing_undo],
                       reopen=True)
    check_catalogs(replies[:2], 2, 25, 50)
    assert replies[2:] == [missing, {"status": "stale"}, applied(3, 25), applied(4, 50), applied(4, 50)]
    assert pcm == [observation("open", 2, LEAD_LOWERED), observation("apply-change", 3, BOTH_LOWERED),
                   observation("undo-change", 4, LEAD_LOWERED)]

    undo_receipt = frame("read-change-receipt", instanceId="backing", requestId="backing-undo")
    replies, pcm = run(path, [*read_catalogs, undo_receipt, frame("undo-change", instanceId="backing")], reopen=True)
    check_catalogs(replies[:2], 4, 25, 50)
    assert replies[2:] == [missing, {"status": "no-undo"}]
    assert pcm == [observation("open", 4, LEAD_LOWERED)]
    assert json.loads(path.read_bytes()) == {"projectId": PROJECT, "revision": 4, "gains": {"lead": 25, "backing": 50}}
    assert list(directory.iterdir()) == [path]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run the checker without Python optimization")
    with TemporaryDirectory(prefix="ostf-gain-checkpoint-") as temporary:
        check(Path(temporary))
    print("JavaScript checkpoint replay preserved both PCM streams across restart, rejected stale edits and restored Undo.")
