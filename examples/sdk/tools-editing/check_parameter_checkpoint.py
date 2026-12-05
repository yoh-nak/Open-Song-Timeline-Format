"""Check save, restart and connection scope at an external host adapter boundary."""

from argparse import ArgumentParser, REMAINDER
from hashlib import sha256
import json
from pathlib import Path
from re import fullmatch
from shutil import which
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
AU_ORIGINAL = {"lead": [0.375, -0.1875, 0.09375, -0.375], "backing": [0.25, -0.125, 0.0625, -0.25]}
AU_LEAD_LOWERED = {**AU_ORIGINAL, "lead": [0.125, -0.0625, 0.03125, -0.125]}
AU_BOTH_LOWERED = {**AU_LEAD_LOWERED, "backing": AU_LEAD_LOWERED["lead"]}
VST3_CLAP_ORIGINAL = {"lead": [[0.75, -0.375, 0.1875, 0]], "backing": [[0.5, -0.25, 0.125, 0], [-0.5, 0.25, -0.125, 0]]}
VST3_CLAP_LEAD_LOWERED = {**VST3_CLAP_ORIGINAL, "lead": [[0.25, -0.125, 0.0625, 0]]}
VST3_CLAP_BOTH_LOWERED = {**VST3_CLAP_LEAD_LOWERED, "backing": [[0.25, -0.125, 0.0625, 0], [-0.25, 0.125, -0.0625, 0]]}
FIXTURE_PCM = {
    "javascript": (ORIGINAL, LEAD_LOWERED, BOTH_LOWERED),
    "au": (AU_ORIGINAL, AU_LEAD_LOWERED, AU_BOTH_LOWERED),
    "vst3-clap": (VST3_CLAP_ORIGINAL, VST3_CLAP_LEAD_LOWERED, VST3_CLAP_BOTH_LOWERED),
}


def frame(method, **fields):
    return {"method": method, **fields}


def edit(catalog, request_id):
    proposal = make_typed_request(catalog, 25).decode()
    return frame("apply-change", instanceId=catalog["instanceId"], requestId=request_id, proposal=proposal)


def file_identity(path):
    digest = sha256()
    length = 0
    with path.open("rb") as source:
        for block in iter(lambda: source.read(65536), b""):
            digest.update(block)
            length += len(block)
    return {"sha256": digest.hexdigest(), "byteLength": length}


def saved_observations(rows, pcm):
    normalized = []
    for row, audio in zip(rows, pcm, strict=True):
        assert row["phase"] == audio["phase"] and row["medium"] in ("memory", "sqlite")
        assert type(row["storageRevision"]) is int and row["storageRevision"] > 0
        artifact = row["ostfp"]
        assert fullmatch("[0-9a-f]{64}", artifact["sha256"]) is not None
        assert type(artifact["byteLength"]) is int and artifact["byteLength"] > 0
        normalized.append({"phase": row["phase"], "medium": row["medium"], "storageRevision": row["storageRevision"],
                           "ostfp": {"sha256": artifact["sha256"], "byteLength": artifact["byteLength"]}})
    return normalized


def check_saved_trace(stages):
    observations = {stage["stage"]: stage.get("adapterSavedObservations") for stage in stages}
    if not any(observations.values()):
        return
    _, first = observations["apply-and-retry"]
    reopened, changed, undone = observations["reopen-apply-and-undo"]
    final, = observations["reopen-after-undo"]
    assert reopened["ostfp"] == first["ostfp"] == undone["ostfp"] == final["ostfp"]
    assert changed["ostfp"] != first["ostfp"]
    assert [row["storageRevision"] for row in (reopened, changed, undone, final)] == [
        first["storageRevision"], first["storageRevision"] + 1,
        first["storageRevision"] + 2, first["storageRevision"] + 2,
    ]


def run(adapter, path, requests, *, reopen=False, timeout=60, record=None):
    command = [*adapter, "--checkpoint", str(path)]
    if reopen:
        command.append("--reopen")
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
                replies.append(json.loads(line))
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
        assert (catalog["projectId"], catalog["instanceId"], catalog["projectRevision"]) == (initial["projectId"], key, revision)
        initial_parameter, = initial["parameters"]
        parameter, = [row for row in catalog["parameters"] if row["id"] == initial_parameter["id"]]
        assert parameter["value"] == value


def discover(adapter, directory, timeout, initial_pcm, record):
    read_catalogs = [frame("read-catalog", instanceId=key) for key in DEVICES]
    replies, pcm = run(adapter, directory / "discovery", read_catalogs, timeout=timeout, record=record)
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
    assert pcm == [observation("open", first_revision, initial_pcm)]
    return catalogs


def check(directory, adapter, timeout, *, reference, fixture="javascript", evidence=None):
    def record(stage):
        if evidence is None:
            return None
        row = {"stage": stage}
        evidence.append(row)
        return row

    path = directory / "project.state"
    initial_pcm, lead_pcm, both_pcm = FIXTURE_PCM[fixture]
    fresh_sessions = fixture != "javascript"
    original = discover(adapter, directory, timeout, initial_pcm, record("discover"))
    start = original["lead"]["projectRevision"]
    after_lead = start + 1
    read_catalogs = [frame("read-catalog", instanceId=key) for key in DEVICES]
    original_edit = edit(original["lead"], "lead-apply")
    original_receipt = frame("read-change-receipt", instanceId="lead", requestId="lead-apply")
    missing = {"status": "not-found"}

    replies, pcm = run(adapter, directory / "missing" / "project.state", [original_edit, original_receipt, *read_catalogs],
                       timeout=timeout, record=record("save-failure"))
    assert replies[:2] == [{"status": "checkpoint-failed"}, missing]
    check_catalogs(replies[2:], original, start, 75, 50)
    assert pcm == [observation("open", start, initial_pcm)]

    replies, pcm = run(adapter, path, [original_edit, original_edit, original_receipt, *read_catalogs], timeout=timeout,
                       record=record("apply-and-retry"))
    assert replies[:3] == [applied(after_lead, 25)] * 3
    check_catalogs(replies[3:], original, after_lead, 25, 50)
    assert pcm == [observation("open", start, initial_pcm), observation("apply-change", after_lead, lead_pcm)]
    assert path.exists(), "the adapter did not create the checkpoint at the supplied path"
    if reference:
        assert json.loads(path.read_bytes()) == {"projectId": PROJECT, "revision": 2, "gains": {"lead": 25, "backing": 50}}

    def backing_edit(reopened):
        backing = reopened[1]["catalog"]
        parameter_id = original["backing"]["parameters"][0]["id"]
        parameter, = [row for row in backing["parameters"] if row["id"] == parameter_id]
        return edit({**backing, "parameters": [parameter]}, "backing-apply")

    def backing_undo(applied_replies):
        return frame("undo-change", instanceId="backing", projectRevision=applied_replies[4]["revision"],
                     requestId="backing-undo")

    replies, pcm = run(adapter, path, [*read_catalogs, original_receipt, original_edit, backing_edit, backing_undo,
                                      backing_undo], reopen=True, timeout=timeout, record=record("reopen-apply-and-undo"))
    reopened = {key: reply["catalog"] for key, reply in zip(DEVICES, replies[:2], strict=True)}
    reopened_project = reopened["lead"]["projectId"]
    reopened_revision = reopened["lead"]["projectRevision"]
    assert reopened["backing"]["projectId"] == reopened_project
    assert reopened["backing"]["projectRevision"] == reopened_revision
    if fresh_sessions:
        assert reopened_project != original["lead"]["projectId"] and reopened_revision == 1
    else:
        assert reopened_project == original["lead"]["projectId"] and reopened_revision == after_lead
    rebound = {key: {**row, "projectId": reopened_project} for key, row in original.items()}
    check_catalogs(replies[:2], rebound, reopened_revision, 25, 50)
    after_backing, after_undo = reopened_revision + 1, reopened_revision + 2
    assert replies[2:] == [missing, {"status": "wrong-target" if fresh_sessions else "stale"},
                           applied(after_backing, 25), applied(after_undo, 50),
                           applied(after_undo, 50)]
    assert pcm == [observation("open", reopened_revision, lead_pcm), observation("apply-change", after_backing, both_pcm),
                   observation("undo-change", after_undo, lead_pcm)]

    undo_receipt = frame("read-change-receipt", instanceId="backing", requestId="backing-undo")
    replies, pcm = run(adapter, path, [*read_catalogs, undo_receipt, frame("undo-change", instanceId="backing")],
                       reopen=True, timeout=timeout, record=record("reopen-after-undo"))
    final = replies[0]["catalog"]
    if fresh_sessions:
        assert final["projectId"] not in {reopened_project, original["lead"]["projectId"]}
        assert final["projectRevision"] == 1
    else:
        assert final["projectId"] == original["lead"]["projectId"] and final["projectRevision"] == after_undo
    rebound = {key: {**row, "projectId": final["projectId"]} for key, row in original.items()}
    check_catalogs(replies[:2], rebound, final["projectRevision"], 25, 50)
    assert replies[2:] == [missing, {"status": "no-undo"}]
    assert pcm == [observation("open", final["projectRevision"], lead_pcm)]
    if reference:
        assert json.loads(path.read_bytes()) == {"projectId": PROJECT, "revision": 4, "gains": {"lead": 25, "backing": 50}}
        assert list(directory.iterdir()) == [path]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run the checker without Python optimization")
    parser = ArgumentParser(description=__doc__)
    fixture_args = parser.add_mutually_exclusive_group()
    fixture_args.add_argument("--au-fixture", dest="fixture", action="store_const", const="au",
                              help="Use the AUv3 test signal and fresh Project Sync sessions")
    fixture_args.add_argument("--vst3-clap-fixture", dest="fixture", action="store_const", const="vst3-clap",
                              help="Use measured mono VST3 and stereo CLAP with fresh Project Sync sessions")
    parser.set_defaults(fixture="javascript")
    parser.add_argument("--timeout", type=int, default=60, help="Deadline per host process in seconds")
    parser.add_argument("--evidence", type=Path, help="Write a JSON trace to a new file after all checks pass")
    parser.add_argument("--host-build", help="Host build to record with the evidence")
    parser.add_argument("--identify", nargs=2, action="append", default=[], metavar=("LABEL", "FILE"),
                        help="Record an input file identity without embedding its path; may be repeated")
    parser.add_argument("--host-adapter", nargs=REMAINDER, metavar="ARG", help="Host executable and arguments. Put this option last.")
    options = parser.parse_args()
    if options.host_adapter == [] or options.timeout <= 0 or (options.fixture != "javascript" and options.host_adapter is None):
        parser.error("supply a host command and a positive timeout")
    if (options.evidence is None and (options.host_build is not None or options.identify)) or (
            options.evidence is not None and (not options.host_build or options.evidence.exists())):
        parser.error("evidence needs --host-build and a new output file; --identify requires --evidence")
    reference = options.host_adapter is None
    adapter = ["node", str(HOST)] if reference else options.host_adapter
    evidence = None
    if options.evidence is not None:
        inputs = dict(options.identify)
        if len(inputs) != len(options.identify) or any(not label for label in inputs):
            parser.error("each --identify needs a distinct, nonempty label")
        executable = which(adapter[0])
        if executable is None:
            parser.error("cannot identify the host adapter executable")
        evidence = {
            "kind": "OSTF-Tools-Parameter-Checkpoint-Trace",
            "version": 1,
            "fixture": options.fixture,
            "hostBuild": options.host_build,
            "checker": file_identity(Path(__file__)),
            "adapterExecutable": file_identity(Path(executable)),
            "inputs": {label: file_identity(Path(path)) for label, path in inputs.items()},
            "stages": [],
        }
    with TemporaryDirectory(prefix="ostf-gain-checkpoint-") as temporary:
        check(Path(temporary), adapter, options.timeout, reference=reference, fixture=options.fixture,
              evidence=evidence["stages"] if evidence is not None else None)
    if evidence is not None:
        check_saved_trace(evidence["stages"])
        with options.evidence.open("x", encoding="utf-8") as output:
            json.dump(evidence, output, ensure_ascii=False, indent=2)
            output.write("\n")
    print("Checkpoint replay preserved both PCM streams across restart, rejected stale edits and restored Undo.")
