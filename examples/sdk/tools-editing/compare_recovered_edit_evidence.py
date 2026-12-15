# SPDX-License-Identifier: MIT
"""Compare the saved and undone archives from independent recovery hosts."""

from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from zipfile import ZipFile

from check import read_artifact

RUNNERS = {"ubuntu-24.04": "Linux", "windows-2022": "Windows", "macos-15": "Darwin"}
HOSTS = ("python", "javascript")
FILES = {"source.ostfp", "preset.bin"} | {
    f"{host}-{stage}.ostfp" for host in HOSTS for stage in ("first", "second", "undo")
}


def inspect_archive(source, preset):
    with ZipFile(BytesIO(source)) as archive:
        members = archive.infolist()
        if (len(members) > 64 or len({member.filename for member in members}) != len(members)
                or sum(member.file_size for member in members) > 1_000_000):
            raise ValueError("The retained archive is outside the fixture limits.")
        manifest = json.loads(archive.read("manifest.json"))
        external, = manifest["externalAssets"]
        if (external["id"] != "required-preset" or external["purpose"] != "pluginPreset"
                or external["onMissing"] != "fail" or not external["authorizationRequired"]
                or external["sha256"] != sha256(preset).hexdigest()):
            raise ValueError("The reviewed preset no longer matches its required declaration.")
        score = archive.read(manifest["score"]["path"])
        production, = (row for row in manifest["documents"] if row["role"] == "productionSession")
        production_bytes = archive.read(production["path"])
        digest = sha256(score).hexdigest()
        if (manifest["score"]["sha256"] != digest or production["sha256"] != sha256(production_bytes).hexdigest()
                or json.loads(production_bytes)["score"]["sha256"] != digest):
            raise ValueError("The Score or Production digest changed without updating its pin.")
        track, = (row for row in json.loads(score)["tracks"] if row["id"] == "lite.melody")
        clip, = (row for row in track["clips"] if row["id"] == "lite.clip.2")
        notes = {note["id"]: note["velocity"] for note in clip["notes"]}
        return external, archive.read("assets/attachment.bin"), [notes[f"lite.note.2.{i}"] for i in (1, 2)]


def inspect_capture(directory, commit, system):
    receipt = json.loads(read_artifact(directory / "report.json"))
    if (receipt["version"] != 1 or receipt["sourceCommit"] != commit or receipt["os"] != system
            or not receipt["architecture"] or not receipt["sdkVersion"] or set(receipt["files"]) != FILES):
        raise ValueError(f"{system}: wrong capture version, source, platform or files.")
    paths = receipt["paths"]
    if set(paths) != set(HOSTS):
        raise ValueError(f"{system}: both reopening directions are required.")
    for host, peer in (("python", "javascript"), ("javascript", "python")):
        if paths[host] != {"firstWriter": peer, "staleStatus": "stale-before-proposal",
                           "staleCode": "SDK.STALE_ARTIFACT", "status": "committed-and-undone",
                           "undoDepth": [0, 1, 0]}:
            raise ValueError(f"{system}: incorrect recovery observation for {host}.")
    bodies = {name: read_artifact(directory / name) for name in FILES}
    if {name: sha256(data).hexdigest() for name, data in bodies.items()} != receipt["files"]:
        raise ValueError(f"{system}: a retained archive or asset differs from its digest.")
    for stage in ("first", "second", "undo"):
        if bodies[f"python-{stage}.ostfp"] != bodies[f"javascript-{stage}.ostfp"]:
            raise ValueError(f"{system}: the hosts disagree about the {stage} archive.")
    source, first, second, undo = (bodies[name] for name in
        ("source.ostfp", "python-first.ostfp", "python-second.ostfp", "python-undo.ostfp"))
    if undo != first or len({source, first, second}) != 3:
        raise ValueError(f"{system}: the two edits or the restored first save differ from the observed history.")
    state = [inspect_archive(data, bodies["preset.bin"]) for data in (source, first, second)]
    velocities = [row[2] for row in state]
    if any(row[:2] != state[0][:2] for row in state[1:]) or velocities != [[100, 96], [90, 96], [80, 96]]:
        raise ValueError(f"{system}: the preset, attachment or edited note values differ from the recovery contract.")
    return receipt, velocities


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("--source-commit", required=True)
    parser.add_argument("--runner", choices=tuple(RUNNERS), help="Verify one capture locally.")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization.")
    if not re.fullmatch("[a-f0-9]{40}", args.source_commit):
        parser.error("Supply a full lowercase source commit SHA.")
    runners = (args.runner,) if args.runner else RUNNERS
    platforms = {}
    expected = None
    for runner in runners:
        directory = args.evidence / f"editing-profile-stdio-{runner}" / "recovered-edit"
        receipt, notes = inspect_capture(directory, args.source_commit, RUNNERS[runner])
        compared = {key: receipt[key] for key in ("sdkVersion", "files", "paths")} | {"velocities": notes}
        if expected is not None and compared != expected:
            raise ValueError(f"{runner}: recovered edit observations differ across runners.")
        expected = compared
        platforms[runner] = {"os": receipt["os"], "architecture": receipt["architecture"]}
    print(json.dumps({"version": 1, "sourceCommit": args.source_commit, "captures": platforms, **expected}, indent=2))


if __name__ == "__main__":
    main()
