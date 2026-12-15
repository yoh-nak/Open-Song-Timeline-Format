# SPDX-License-Identifier: MIT
"""Recheck a bridged split-notes proposal and a native DAW transaction."""

from argparse import ArgumentParser
from csv import reader
import json
from pathlib import Path
import platform
from re import fullmatch
from struct import iter_unpack
import sys
import wave

from check import fixture_selection, load_fixture_inputs, read_artifact
from check_native_velocity_edit import projected_notes, snapshot, verify_preview
from check_sidechain_daw_wave import host_artifact_identity, read_wave
from host import LIMIT, run
from preflight_editing_profile import sdk


OPERATION = "split-notes"
ARTIFACTS = (
    "source.ostf", "preview.ostf", "preview-working.ostf", "description.json", "request.json", "proposal.json",
    "before.csv", "before-apply.csv", "applied.csv", "reopened.csv", "undone.csv",
    "before.project", "applied.project", "undone.project", "stale.project",
    "stale.csv", "stale-after.csv", "stale-undone-control.csv", "stale-diagnostic.json",
)


def prepare(folder, vst3=None, selection_folder=None):
    """Produce the detached reference proposal without touching a native project."""
    core, _, _ = load_fixture_inputs()
    source_bytes = json.dumps(core, ensure_ascii=False).encode("utf-8")
    selection = fixture_selection(OPERATION, "preview", False)
    if vst3:
        selection["native"] = [str(path) for path in vst3]
        expected = projected_notes(source_bytes, selection)
        take, notes = snapshot(selection_folder / "selected-notes.csv")
        if notes != expected:
            raise ValueError("The host's selected notes do not match the reference Score.")
        check_captured_group(selection_folder / "selected-group.csv", take)
        captured_revision(selection_folder / "selected-revision.txt")
    else:
        selection["stdioToolCommand"] = [sys.executable, str(Path(__file__).with_name("tool.py"))]
    selection["recordDescription"] = True
    folder.mkdir()
    source = folder / "source.ostf"
    source.write_bytes(source_bytes)
    observation = {}
    if run(source, selection, folder, observation) != "previewed" or observation["undoDepth"] != [0, 0, 0]:
        raise ValueError("The reference Tool did not produce a detached split preview.")
    before, candidate, verified = verify_preview(folder, OPERATION)
    result = {"ticksPerQuarter": 960, "target": verified["target"], "before": projected_notes(before, verified),
              "after": projected_notes(candidate, verified)}
    if vst3:
        first, second, unchanged = result["after"]
        assert unchanged == expected[1]
        projection = (first[1], second[0], second[1], first[4], second[4])
        (folder / "split-projection.csv").write_text(",".join(map(str, projection)) + "\n", encoding="ascii")
        receipt = grouped_vst3_receipt(folder, selection_folder, vst3)
        (folder / "vst3-selection.json").write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    return result


def check_captured_group(path, take):
    rows = list(reader(read_artifact(path).decode("ascii").splitlines()))
    assert len(rows) == 2 and all(len(row) == 4 for row in rows)
    target, peer = rows
    assert (target[0], peer[0]) == ("target", "peer") and target[2] == take
    assert len(set(target[1:3] + peer[1:3])) == 4 and all(target[1:3] + peer[1:3])
    assert target[3] == peer[3] and target[3].isascii() and target[3].isdecimal() and int(target[3]) > 0
    return rows


def grouped_vst3_receipt(folder, selection_folder, vst3):
    selection_paths = tuple(selection_folder / name for name in (
        "selected-notes.csv", "selected-group.csv", "selected-revision.txt",
    ))
    wire = ("source.ostf", "description.json", "request.json", "proposal.json", "preview.ostf", "split-projection.csv")
    return {
        "transport": "vst3-common-proposal",
        "binaries": {name: host_artifact_identity(path) for name, path in zip(("loader", "module"), vst3, strict=True)},
        "selection": {path.name: host_artifact_identity(path) for path in selection_paths},
        "wireAndProjection": {name: host_artifact_identity(folder / name) for name in wire},
    }


def captured_revision(path):
    text = read_artifact(path).decode("ascii").strip()
    if fullmatch(r"[0-9]{1,10}", text) is None:
        raise ValueError("Expected a bounded native project change counter.")
    return int(text)


def verify(folder, host_executable):
    source, preview, selection = verify_preview(folder, OPERATION)
    before, after = projected_notes(source, selection), projected_notes(preview, selection)
    assert before[0] == [0, 1920, 0, 77, 100]
    assert after == [[0, 480, 0, 77, 72], [960, 1920, 0, 77, 88], before[1]], "Preview strokes differ."
    take, observed = snapshot(folder / "before.csv")
    assert observed == before
    for name, expected in (
        ("before-apply.csv", before), ("applied.csv", after), ("reopened.csv", after), ("undone.csv", before),
    ):
        assert snapshot(folder / name, len(expected)) == (take, expected), name
    competing = (take, [[0, 1800, 0, 77, 100], before[1]])
    assert snapshot(folder / "stale.csv") == competing, "Unexpected competing native edit."
    assert snapshot(folder / "stale-after.csv") == competing, "Stale split affected the native take."
    assert snapshot(folder / "stale-undone-control.csv") == (take, before), "Stale split affected native Undo."
    stale = json.loads(read_artifact(folder / "stale-diagnostic.json"))
    assert stale == {"code": "SDK.STALE_ARTIFACT", "pointer": "/project/selection",
                     "targetId": selection["target"]["clipId"]}
    return {
        "format": "OSTF-Native-Note-Split-Edit-1", "operation": OPERATION, "sdkVersion": sdk.SDK_VERSION,
        "scope": "bridged-native-note-transaction", "take": take, "ticksPerQuarter": 960,
        "hostExecutable": host_artifact_identity(host_executable), "before": before, "saved": after,
        "artifacts": {name: sdk.identify_bytes(read_artifact(folder / name), 4 * LIMIT).as_dict() for name in ARTIFACTS},
        "staleApply": stale, "environment": {"os": platform.system(), "architecture": platform.machine()},
    }


def verify_atomicity_control(folder, host_executable, report):
    """Check a separate-command control without granting it transaction conformance."""
    before, after = report["before"], report["saved"]
    take, original = snapshot(folder / "before-control.csv")
    assert original == before
    phases = {
        "control-applied.csv": after, "control-first-undo.csv": [after[0], before[1]],
        "control-second-undo.csv": before, "control-after.csv": before,
    }
    for name, expected in phases.items():
        assert snapshot(folder / name, len(expected)) == (take, expected), name
    host = host_artifact_identity(host_executable)
    assert host["sha256"] != report["hostExecutable"]["sha256"], "The control must use a separate host executable."
    recorded = json.loads(read_artifact(folder / "atomicity-observation.json"))
    expected = {
        "action": "separate-native-note-commands", "before": before, "afterSeparateCommands": after,
        "afterFirstUndo": phases["control-first-undo.csv"], "afterSecondUndo": before, "requiredUndoSteps": 2,
    }
    assert all(recorded[key] == value for key, value in expected.items()), "The recorded control differs."
    return {**expected, "host": host, "result": "split-requires-one-native-undo",
            "artifacts": {name: sdk.identify_bytes(read_artifact(folder / name), 4 * LIMIT).as_dict()
                          for name in ("before-control.csv", "atomicity-observation.json", *phases)}}


def verify_grouped_in_place(folder, report):
    """Check stable group and item identities and a dependency-only stale proposal."""
    names = ("before", "before-apply", "applied", "reopened", "undone", "stale", "stale-after", "stale-undone")
    raw = {name: read_artifact(folder / f"group-{name}.csv") for name in names}
    groups = {name: list(reader(data.decode("ascii").splitlines())) for name, data in raw.items()}
    original = check_captured_group(folder / "group-before.csv", report["take"])
    target, peer = original
    for name in ("before-apply", "applied", "reopened", "undone", "stale-undone"):
        assert groups[name] == original, f"The native dependency changed in {name}."

    competitor = groups["stale"]
    assert len(competitor) == 2 and competitor[0] == target and competitor[1][:3] == peer[:3]
    assert len(competitor[1]) == 4
    competing_group = competitor[1][3]
    assert competing_group != peer[3] and competing_group.isascii() and competing_group.isdecimal()
    assert int(competing_group) > 0
    assert groups["stale-after"] == competitor, "The refused Apply changed the competing group."
    note_snapshot = folder / "group-stale-notes.csv"
    assert snapshot(note_snapshot) == (report["take"], report["before"]), "The competing edit also changed notes."
    diagnostic_path = folder / "group-stale-diagnostic.json"
    diagnostic = json.loads(read_artifact(diagnostic_path))
    assert diagnostic == {**report["staleApply"], "pointer": "/project/selection/group"}

    media_phases = ("before", "applied", "reopened", "undone")
    media = {name: read_artifact(folder / f"audio-{name}.csv") for name in media_phases}
    for name, data in media.items():
        assert data.decode("ascii").splitlines() == ["48000,0,11250,19"], name
    artifacts = {f"group-{name}.csv": sdk.identify_bytes(data, LIMIT).as_dict() for name, data in raw.items()}
    artifacts.update({f"audio-{name}.csv": sdk.identify_bytes(data, LIMIT).as_dict() for name, data in media.items()})
    for path in (note_snapshot, diagnostic_path, folder / "group-stale.rpp", folder / "native-audio.wav"):
        artifacts[path.name] = host_artifact_identity(path)
    return {"scope": "bridged-in-place-split-with-native-dependency", "groupId": int(target[3]),
            "targetItemId": target[1], "peerItemId": peer[1], "peerTakeId": peer[2],
            "undoSteps": 1, "competingGroupId": int(competing_group), "staleApply": diagnostic,
            "peerAudioPlacement": {"sampleRateHz": 48000, "startFrame": 0, "endFrame": 11250, "sourceStartFrame": 19},
            "artifacts": artifacts}


def verify_grouped_vst3(folder, report, vst3):
    """Bind the observed native edit to the live proposal requested by the host adapter."""
    selected = folder / "selected-notes.csv"
    assert snapshot(selected) == (report["take"], report["before"])
    assert read_artifact(selected) == read_artifact(folder / "before-apply.csv")
    assert read_artifact(folder / "selected-group.csv") == read_artifact(folder / "group-before-apply.csv")
    revision = captured_revision(folder / "selected-revision.txt")
    live_revision = captured_revision(folder / "before-apply-revision.txt")
    committed_revision = captured_revision(folder / "applied-revision.txt")
    assert live_revision == revision, "The native project changed before Apply."
    assert committed_revision != live_revision, "The native edit did not change the project counter."
    receipt_path = folder / "vst3-selection.json"
    receipt = json.loads(read_artifact(receipt_path))
    assert receipt == grouped_vst3_receipt(folder, folder, vst3), "The VST3 receipt is not bound to this selection."
    first, second, _ = report["saved"]
    projection = (first[1], second[0], second[1], first[4], second[4])
    assert read_artifact(folder / "split-projection.csv").decode("ascii").splitlines() == [
        ",".join(map(str, projection)),
    ]
    transcript = folder / "host-transport.txt"
    exit_code, _, response = read_artifact(transcript).decode("utf-8").partition("\n")
    assert exit_code.strip() == "0"
    adapter = json.loads(response)
    assert (adapter["before"], adapter["after"]) == (report["before"], report["saved"])
    assert adapter["target"] == fixture_selection(OPERATION, "preview", False)["target"]
    assert adapter["ticksPerQuarter"] == report["ticksPerQuarter"]
    return {**receipt, "hostTranscript": host_artifact_identity(transcript),
            "nativeChangeCount": {"selected": revision, "beforeApply": live_revision, "applied": committed_revision}}


def verify_replacement_peer(folder, executable, reference, report):
    """Verify the same split using a host's single clip replacement command."""
    source, preview, selection = verify_preview(folder, OPERATION)
    for name in ("source.ostf", "preview.ostf", "description.json", "request.json", "proposal.json"):
        assert read_artifact(folder / name) == read_artifact(reference / name), name
    receipt = json.loads(read_artifact(folder / "clip-replacement.json"))
    identity = host_artifact_identity(executable)
    assert receipt["hostExecutable"] == identity and identity != report["hostExecutable"]
    phases = receipt["phases"]
    assert set(phases) == {"before", "copy", "applied", "reopened", "undone", "stale", "stale-after", "stale-undone"}
    before, applied, undone = (phases[name] for name in ("before", "applied", "undone"))
    assert before["target"]["notes"] == projected_notes(source, selection)
    assert applied["target"]["notes"] == projected_notes(preview, selection)
    assert phases["copy"] == before, "Staging changed the native project or its Undo history."
    assert phases["reopened"]["target"] == applied["target"], "Reopen changed the replacement."
    assert undone["target"] == before["target"] and undone["canRedo"] is True
    assert before["target"]["clipId"] != applied["target"]["clipId"], "Expected a newly allocated native clip."
    assert len(applied["undoHistory"]) == len(before["undoHistory"]) + 1, "Expected one native Undo entry."
    assert applied["undoHistory"][:-1] == before["undoHistory"] == undone["undoHistory"]
    assert applied["canRedo"] is False
    stale = phases["stale"]
    competing = [[0, 1800, 0, 77, 100], before["target"]["notes"][1]]
    assert stale["target"] == {**before["target"], "notes": competing}
    assert phases["stale-after"] == stale, "The refused proposal changed the competing state."
    stale_undone = phases["stale-undone"]
    assert stale_undone["target"] == before["target"] and stale_undone["canRedo"] is True
    assert stale["undoHistory"][:-1] == stale_undone["undoHistory"], "Undo did not remove only the competing edit."
    diagnostic = json.loads(read_artifact(folder / "stale-diagnostic.json"))
    assert diagnostic == {"code": "SDK.STALE_ARTIFACT", "pointer": "/project/selection",
                          "targetId": selection["target"]["clipId"]}

    assert before["staged"]["notes"] == applied["target"]["notes"]
    assert len({before[key]["trackId"] for key in ("target", "staged", "audio")}) == 3
    assert (before["target"]["start"], before["target"]["end"]) == (0, 96000)
    assert (before["audio"]["start"], before["audio"]["end"]) == (0, 24032)
    for name, phase in phases.items():
        assert (phase["ppq"], phase["sampleRateHz"]) == (960, 48000), name
        assert phase["staged"] == before["staged"] and phase["audio"] == before["audio"], name
        for key in ("trackId", "name", "start", "end"):
            assert phase["target"][key] == before["target"][key], (name, key)

    rate, audio, imported_identity, encoding = read_wave(folder / "imported-audio.wav", expected_channels=1)
    with wave.open(str(folder / "native-audio.wav"), "rb") as stream:
        assert (stream.getnchannels(), stream.getsampwidth(), stream.getframerate(), stream.getnframes()) == (1, 2, rate, 24032)
        original = tuple(value / 32768 for (value,) in iter_unpack("<h", stream.readframes(24032)))
    assert rate == 48000 and audio == original, "The imported audio differs from the PCM16 source."
    assert read_artifact(folder / "native-audio.wav") == read_artifact(reference / "native-audio.wav")
    artifacts = receipt["nativeArtifacts"]
    assert 4 <= len(artifacts) <= 64
    for name, expected in artifacts.items():
        assert fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]+", name)
        assert host_artifact_identity(folder / name) == expected, name
    return {"scope": "bridged-native-clip-replacement", "hostExecutable": identity,
            "originalClipId": before["target"]["clipId"], "savedClipId": applied["target"]["clipId"],
            "undoSteps": 1, "undoEntry": applied["undoHistory"][-1], "restoredClipId": undone["target"]["clipId"],
            "audio": {**before["audio"], "sampleRateHz": rate, "encoding": encoding, "identity": imported_identity},
            "staleApply": diagnostic, "nativeArtifacts": artifacts}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("host_executable", nargs="?", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prepare", action="store_true", help="Write the detached Tool preview in a new folder")
    mode.add_argument("--verify-report", type=Path, help="Compare the native evidence with an existing report")
    parser.add_argument("--atomicity-control", nargs=2, metavar=("FOLDER", "HOST_EXECUTABLE"), type=Path,
                        help="Check a separate host's two-command Undo control")
    parser.add_argument("--replacement-peer", nargs=2, metavar=("FOLDER", "HOST_EXECUTABLE"), type=Path,
                        help="Check a separate host's single-command clip replacement and Undo")
    parser.add_argument("--grouped", action="store_true", help="Check in-place editing with a native item group")
    parser.add_argument("--vst3", nargs=2, metavar=("LOADER", "MODULE"), type=Path,
                        help="Use or verify the real Editing Profile VST3 transport")
    parser.add_argument("--selection-folder", type=Path, help="Host snapshots for VST3 fixture preparation")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization.")
    if args.prepare:
        if args.host_executable is not None or args.atomicity_control or args.replacement_peer or args.grouped:
            parser.error("--prepare does not accept native evidence options.")
        if bool(args.vst3) != bool(args.selection_folder):
            parser.error("--vst3 and --selection-folder are required together for VST3 fixture preparation.")
        vst3 = tuple(path.resolve(strict=True) for path in args.vst3) if args.vst3 else None
        print(json.dumps(prepare(args.folder, vst3, args.selection_folder), indent=2))
        return
    if args.host_executable is None:
        parser.error("Native evidence verification requires a host executable.")
    if args.selection_folder or (args.vst3 and not args.grouped):
        parser.error("VST3 verification uses --grouped and takes host snapshots from the capture directory.")
    report = verify(args.folder, args.host_executable)
    if args.grouped:
        report["groupedInPlace"] = verify_grouped_in_place(args.folder, report)
    if args.vst3:
        report["groupedVst3"] = verify_grouped_vst3(args.folder, report, args.vst3)
    if args.atomicity_control:
        report["atomicityControl"] = verify_atomicity_control(*args.atomicity_control, report)
    if args.replacement_peer:
        report["replacementPeer"] = verify_replacement_peer(*args.replacement_peer, args.folder, report)
    if args.verify_report:
        saved = json.loads(read_artifact(args.verify_report))
        environment = saved["environment"]
        assert environment.keys() == report["environment"].keys()
        assert all(isinstance(value, str) and value for value in environment.values())
        assert {**report, "environment": environment} == saved, "Retained native split report differs."
        report = saved
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
