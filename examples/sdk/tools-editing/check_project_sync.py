"""Check the Project Sync trace and OSTFP files exported by a DAW adapter."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

FIXTURE = Path(__file__).resolve().parent.parent / "mixer-sends" / "two-sends.ostfp"
TRACK_ID, CLIP_ID, NOTE_ID = "lite.melody", "lite.clip.2", "lite.note.2.1"
SLOTS = ("editor", "observer")
STAGES = (
    ("open", 1), ("edit", 2), ("narrow", 2), ("late", 2), ("save", 2),
    ("undo", 3), ("denied", 3), ("redo", 4), ("reopen", 1),
)
VELOCITY_PROPOSAL = [{"noteId": NOTE_ID, "before": 100, "after": 90}]


def sha256(content):
    return hashlib.sha256(content).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def selected_note(score):
    track = next(track for track in score["tracks"] if track["id"] == TRACK_ID)
    clip = next(clip for clip in track["clips"] if clip["id"] == CLIP_ID)
    return next(note for note in clip["notes"] if note["id"] == NOTE_ID)


def check_trace(trace, note):
    require(type(trace["traceVersion"]) is int and trace["traceVersion"] == 1, "Unsupported Project Sync trace version")
    stages = trace["stages"]
    require([row["stage"] for row in stages] == [name for name, _ in STAGES], "Unexpected stage sequence")
    subscriptions = {}
    retired = None
    accepted_proposal_id = None
    seen = set()
    for row, (stage, revision) in zip(stages, STAGES, strict=True):
        def check(condition, detail):
            require(condition, f"{stage}: {detail}")

        current = row["subscriptions"]
        check(type(row["revision"]) is int and row["revision"] == revision, "wrong project revision")
        check(set(current) == set(SLOTS), "expected editor and observer")
        check(all(isinstance(value, str) and value for value in current.values()), "invalid subscription ID")
        check(len(set(current.values())) == 2, "editor and observer share an ID")
        if stage in {"open", "reopen"}:
            check(seen.isdisjoint(current.values()), "attachment reused an old ID")
        elif stage == "narrow":
            check(current["editor"] == subscriptions["editor"], "editor attachment changed")
            check(current["observer"] not in seen, "narrowed observer reused an ID")
            retired = subscriptions["observer"]
        else:
            check(current == subscriptions, "unexpected attachment change")
        subscriptions = current
        seen.update(current.values())

        commits = stage in {"edit", "undo", "redo"}
        notified = sorted((event["subscriptionId"], event["projectRevision"]) for event in row["notices"])
        expected = sorted((identifier, revision) for identifier in current.values()) if commits else []
        check(notified == expected and all(type(event["projectRevision"]) is int for event in row["notices"]),
              "unexpected notification recipients or revision")
        # The test drives a refresh after each action before advancing to the next stage.
        readers = SLOTS if commits or stage in {"open", "reopen"} else ("observer",) if stage == "narrow" else ()
        read_ids = sorted(read["subscriptionId"] for read in row["reads"])
        check(read_ids == sorted(current[slot] for slot in readers), "wrong reads or duplicate capture")
        value = note if stage in {"open", "undo"} else {**note, "velocity": 90}
        for read in row["reads"]:
            pitch_only = stage not in {"open", "edit"} and read["subscriptionId"] == current["observer"]
            grant = {"pitch": note["pitch"]} if pitch_only else {"notes": [value]}
            check(all(type(read[key]) is int and read[key] == revision
                      for key in ("minimumRevision", "projectRevision")),
                  "unexpected requested or captured revision")
            check(read["view"] == grant, "wrong view or data outside the grant")
        if stage == "edit":
            attempt = row["attempt"]
            accepted_proposal_id = attempt["proposalId"]
            check(isinstance(accepted_proposal_id, str) and accepted_proposal_id, "missing proposal ID")
            check(attempt == {"subscriptionId": current["editor"], "proposalId": accepted_proposal_id,
                              "outcome": "committed", "proposal": VELOCITY_PROPOSAL}, "wrong committed proposal")
        elif stage == "denied":
            attempt = row["attempt"]
            # A fresh proposal ID isolates missing permission from duplicate-ID refusal.
            denied_id = attempt["proposalId"]
            check(isinstance(denied_id, str) and denied_id and denied_id != accepted_proposal_id, "invalid refusal probe ID")
            check(attempt == {"subscriptionId": current["observer"], "proposalId": denied_id,
                              "outcome": "not-authorized", "proposal": VELOCITY_PROPOSAL}, "wrong refused proposal")
        if stage == "late":
            retired_update = {"subscriptionId": retired, "projectRevision": 2}
            check(row.get("replayed") == {"notice": retired_update,
                                         "reply": {**retired_update, "view": {"notes": [value]}}},
                  "missing replay of the retired observer's notice and reply")


def check_package(path, expected_score, original):
    with ZipFile(path) as saved:
        manifest = json.loads(original.read("manifest.json"))
        score_path = manifest["score"]["path"]
        production = next(item for item in manifest["documents"] if item["role"] == "productionSession")
        production_path = production["path"]
        require(sorted(saved.namelist()) == sorted(original.namelist()), f"{path.name}: ZIP members changed")
        for member in set(original.namelist()) - {"manifest.json", score_path, production_path}:
            require(saved.read(member) == original.read(member), f"{path.name}: changed member {member}")
        score = saved.read(score_path)
        require(json.loads(score) == expected_score, f"{path.name}: unexpected Score edit")
        manifest["score"]["sha256"] = sha256(score)
        expected_production = json.loads(original.read(production_path))
        expected_production["score"]["sha256"] = sha256(score)
        production_bytes = saved.read(production_path)
        require(json.loads(production_bytes) == expected_production, f"{path.name}: Production changed")
        production["sha256"] = sha256(production_bytes)
        require(json.loads(saved.read("manifest.json")) == manifest, f"{path.name}: Manifest changed or invalid digests")


def run_adapter(command, native, directory):
    working = directory / "work.ostfp"
    working.write_bytes(FIXTURE.read_bytes())
    case = directory / "case.json"
    case.write_text(json.dumps({
        "mode": "project-sync", "traceVersion": 1, "native": [str(path) for path in native],
        "operation": "edit-note-velocity", "target": {"trackId": TRACK_ID, "clipId": CLIP_ID},
        "noteIds": [NOTE_ID, "lite.note.2.2"],
    }), encoding="utf-8")
    subprocess.run([*command, working, case, directory], timeout=120, check=True)
    trace_path = directory / "project-sync.json"
    trace = json.loads(trace_path.read_bytes())
    with ZipFile(FIXTURE) as original:
        score_path = json.loads(original.read("manifest.json"))["score"]["path"]
        score = json.loads(original.read(score_path))
        note = selected_note(score)
        check_trace(trace, note)
        note["velocity"] = 90
        for name in ("saved.ostfp", "reopened.ostfp"):
            check_package(directory / name, score, original)
    return {
        "fixtureSha256": sha256(FIXTURE.read_bytes()),
        "outputs": {name: sha256((directory / name).read_bytes())
                    for name in ("saved.ostfp", "reopened.ostfp", "project-sync.json")},
        "trace": trace,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vst3", nargs=2, type=Path, required=True, metavar=("LOADER", "MODULE"))
    parser.add_argument("--host-adapter", type=Path, required=True)
    parser.add_argument("--adapter-arg", action="append", default=[])
    parser.add_argument("--host-build", required=True)
    parser.add_argument("--evidence", type=Path, required=True)
    args = parser.parse_args()
    if args.evidence.exists():
        parser.error("The evidence file must not already exist.")
    adapter = args.host_adapter.resolve(strict=True)
    native = tuple(path.resolve(strict=True) for path in args.vst3)
    with TemporaryDirectory(prefix="ostf-tools-project-sync-") as directory:
        result = run_adapter([adapter, *args.adapter_arg], native, Path(directory))
    with args.evidence.open("x", encoding="utf-8") as output:
        json.dump({
            "kind": "OSTF-Tools-Project-Sync-Adapter-Trace",
            "hostBuild": args.host_build,
            "adapterSha256": sha256(adapter.read_bytes()),
            "loaderSha256": sha256(native[0].read_bytes()),
            "toolSha256": sha256(native[1].read_bytes()),
            "checkerSha256": sha256(Path(__file__).read_bytes()),
            **result,
        }, output, ensure_ascii=False, indent=2)
        output.write("\n")
    print(f"{len(STAGES)} Project Sync stages and both OSTFP exports checked")


if __name__ == "__main__":
    main()
