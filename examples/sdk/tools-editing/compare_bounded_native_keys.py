# SPDX-License-Identifier: MIT
"""Compare one OSTF scale proposal against native Transit keys and REAPER MIDI key events."""

from argparse import ArgumentParser
from base64 import b64decode
from fractions import Fraction
import json
from pathlib import Path
import re
from shutil import copyfile
from struct import Struct
from tempfile import TemporaryDirectory

from ostf_sdk import SdkError

from bounded_key_projection import project_bounded_scale
from check_bounded_key_projection import NATIVE_KEYS, END, START, verify as verify_transit
from preflight_editing_profile import sdk

MIDI_RECORD = Struct("<iBI")
RPP_MIDI = re.compile(r"^      <SOURCE MIDI\n(.*?)^      >$", re.M | re.S)
EVENT = re.compile(r"^E (\d+) (?:[0-9a-f]{2} ?)+$", re.I)
EXTENDED = re.compile(r"^<X (\d+) 0$")
KEYS = {(0, 0): "C major", (0, 1): "A minor", (1, 0): "G major", (2, 0): "D major"}
PHASES = ("before", "applied", "undo", "redo", "reopened")
COMMON_FILES = ("source.ostf", "candidate.ostf", "request.json", "proposal.json", "description.json")
GUARD_PHASES = ("competing", "refused", "restored", "refused-after-undo")


def raw_midi(payload):
    cursor = position = 0
    events = []
    while cursor < len(payload):
        if len(payload) < cursor + MIDI_RECORD.size:
            raise ValueError("Incomplete raw MIDI capture header.")
        delta, flags, length = MIDI_RECORD.unpack_from(payload, cursor)
        cursor += MIDI_RECORD.size
        if flags or delta < 0 or len(payload) < cursor + length:
            raise ValueError("Unexpected ordering, flags or extent in the raw MIDI fixture.")
        position += delta
        if length:
            events.append((position, payload[cursor:cursor + length]))
        cursor += length
    return events


def saved_midi(text):
    if not text or "HASDATA 1 960 QN" not in text:
        raise ValueError("Expected a native MIDI source at 960 PPQ.")
    lines = iter(line.strip() for line in text.splitlines())
    events = []
    position = 0
    for line in lines:
        ordinary = EVENT.fullmatch(line)
        extended = EXTENDED.fullmatch(line)
        if ordinary:
            _, delta, *message = line.split()
            position += int(delta)
            events.append((position, bytes.fromhex(" ".join(message))))
        elif extended:
            position += int(extended[1])
            encoded = next(lines, "")
            if next(lines, "") != ">":
                raise ValueError("Invalid extended MIDI event in the saved project.")
            events.append((position, b64decode(encoded, validate=True)))
        elif line.startswith(("E ", "<X ")):
            raise ValueError("The fixture contains an unsupported saved MIDI event.")
    return events


def signature_rows(events):
    rows = []
    for tick, message in events:
        if message.startswith(b"\xff\x59"):
            if len(message) != 5 or message[2] != 2 or tuple(message[3:]) not in KEYS:
                raise ValueError("Unsupported MIDI key signature in the native fixture.")
            frame = Fraction(tick * 48000 * 60, 960 * 120)
            if frame.denominator != 1:
                raise ValueError("A native key signature falls between audio frames.")
            rows.append([int(frame), KEYS[tuple(message[3:])]])
    return rows


def checkpoint(folder, phase):
    project = (folder / f"{phase}.rpp").read_text(encoding="utf-8")
    if not re.search(r"^  TEMPO 120 4 4 0$", project, re.M):
        raise ValueError("The saved REAPER tempo or meter differs from the capture clock.")
    sections = RPP_MIDI.findall(project)
    if len(sections) != 2:
        raise ValueError("Expected separate harmony and peer MIDI takes.")
    harmony, peer = (raw_midi((folder / f"{phase}-{track}.bin").read_bytes()) for track in ("harmony", "peer"))
    if list(map(saved_midi, sections)) != [harmony, peer]:
        raise ValueError("The saved MIDI events differ from the native readback.")
    rows = signature_rows(harmony)
    captured = [list(map(int, line.split(","))) for line in
                (folder / f"{phase}-keys.csv").read_text(encoding="ascii").splitlines()]
    if [[frame, KEYS[(sharps, minor)]] for frame, _, sharps, minor in captured] != rows:
        raise ValueError("The observed key rows differ from the captured raw events.")
    unrelated = [row for row in harmony if not row[1].startswith(b"\xff\x59")]
    return rows, unrelated, peer


def verify_commit_guard(folder, before, start_frame):
    competing, refused, restored = (checkpoint(folder, phase)
                                    for phase in ("competing", "refused", "restored"))
    keys, other, peer = before
    expected = sorted([*keys, [start_frame, "D major"]])
    if competing != (expected, other, peer) or refused != competing or restored != before:
        raise ValueError("A stale Tool proposal changed the competing edit or its Undo result.")
    if checkpoint(folder, "refused-after-undo") != before:
        raise ValueError("Reusing the preview after native Undo changed the restored project.")

    def history(phase):
        return (folder / f"{phase}-history.txt").read_text(encoding="utf-8").splitlines()

    competing_label = "Apply competing native key"
    if (history("competing") != [competing_label, ""] or history("refused") != history("competing")
            or history("restored") != [history("before")[0], competing_label]
            or history("refused-after-undo") != history("restored")):
        raise ValueError("A stale Tool proposal changed the native Undo or Redo history.")

    def revision_pair(name, expected_status):
        status, reviewed, live = (folder / name).read_text(encoding="ascii").strip().split(",")
        if status != expected_status:
            raise ValueError(f"Unexpected native commit status for {name}.")
        return int(reviewed), int(live)

    old, changed = revision_pair("stale-commit.csv", "REAPER_KEY_EDIT_STALE")
    old_after_undo, restored_revision = revision_pair("stale-after-undo.csv", "REAPER_KEY_EDIT_STALE")
    refreshed, accepted = revision_pair("fresh-commit.csv", "APPLIED")
    if not 0 <= old == old_after_undo < changed < restored_revision == refreshed == accepted:
        raise ValueError("The native revision did not advance at the competing edit and Undo.")
    return {"staleDiagnostic": "REAPER_KEY_EDIT_STALE", "competingKeyUnchanged": True,
            "undoHistoryUnchangedOnRefusal": True, "staleAfterUndoRejected": True, "refreshedPreviewApplied": True,
            "revisions": {"preview": old, "competing": changed, "refreshed": refreshed}}


def verify(transit, reaper, *, require_commit_guard=False, require_bridge=False):
    peer = verify_transit(transit)
    for name in COMMON_FILES:
        if (transit / name).read_bytes() != (reaper / name).read_bytes():
            raise ValueError(f"The two hosts did not use the same {name}.")
    clocks = {phase: checkpoint(reaper, phase) for phase in PHASES}
    baseline, unrelated, peer_notes = clocks["before"]
    proposal = (reaper / "proposal.json").read_bytes()
    additions = sdk.parse_draft_scale_additions(proposal, START, END)
    expected = project_bounded_scale(additions, START, END, ppq=960, bpm=120, sample_rate=48000,
                                     markers=baseline, supported=NATIVE_KEYS)
    if expected["status"] != "eligible" or expected["keySignatures"] != peer["nativeKeySignatures"]:
        raise ValueError("The two native representations disagree on the projected range or key.")
    for phase, (rows, other, notes) in clocks.items():
        keys = baseline if phase in ("before", "undo") else expected["keySignatures"]
        if rows != keys or other != unrelated or notes != peer_notes:
            raise ValueError(f"{phase}: the native harmony or unrelated notes changed unexpectedly.")
    histories = {phase: (reaper / f"{phase}-history.txt").read_text(encoding="utf-8").splitlines()
                 for phase in PHASES}
    label = "Apply bounded OSTF key change"
    if (histories["applied"] != [label, ""] or histories["redo"] != [label, ""]
            or histories["undo"] != [histories["before"][0], label]):
        raise ValueError("The host did not expose one native Undo and Redo for the projection.")
    processes = json.loads((reaper / "processes.json").read_bytes())
    if (set(processes) != {"first", "reopen"} or len(set(processes.values())) != 2
            or not all(type(n) is int and n > 0 for n in processes.values())):
        raise ValueError("Independent native save and reopen processes are required.")
    builds = {(reaper / f"{phase}.done").read_text(encoding="ascii") for phase in ("first", "reopen")}
    if len(builds) != 1 or not next(iter(builds)).strip():
        raise ValueError("The captured REAPER version changed on reopen.")
    report = {"scope": "matched-bounded-key-signature-across-two-native-hosts",
            "sdkVersion": sdk.SDK_VERSION, "reaperBuild": next(iter(builds)),
            "reaperRepresentation": "dedicated-midi-take-key-signature-meta-event",
            "transitRepresentation": "project-key-signature-lane",
            "nativeKeySignatures": expected["keySignatures"], "candidateSha256": peer["plan"]["candidateSha256"],
            "reaperProcesses": processes, "checkpoints": list(PHASES)}
    if require_commit_guard or require_bridge:
        report["reaperCommitGuard"] = verify_commit_guard(reaper, clocks["before"], expected["startFrame"])
    if require_bridge:
        from submit_bounded_key_capture import replay_or_submit

        bridge = replay_or_submit(reaper, replay=True)
        if bridge != json.loads((reaper / "bridge-report.json").read_bytes()):
            raise ValueError("The bridge report does not reproduce the native commit requests and receipts.")
        if (checkpoint(reaper, "bridge-refused") != clocks["before"]
                or (reaper / "bridge-refused-history.txt").read_bytes()
                != (reaper / "refused-after-undo-history.txt").read_bytes()):
            raise ValueError("The stale bridge request changed the native project or Undo history.")
        report["reaperBridge"] = bridge
    return report


def retain_bridge(transit, reaper, destination):
    """Copy only replay inputs and verify the copies before exposing the retained capture."""
    if destination.exists():
        raise FileExistsError(destination)
    from submit_bounded_key_capture import BRIDGE_CASES

    transit_files = (*COMMON_FILES, "capture-identity.json", "history.json", "changed-native.json",
                     "missing-end.json", *(f"{phase}.transit" for phase in PHASES))
    reaper_files = (
        *COMMON_FILES, "first.done", "reopen.done", "processes.json", "bridge-report.json",
        "stale-commit.csv", "stale-after-undo.csv", "fresh-commit.csv",
        *(phase + suffix for phase in (*PHASES, *GUARD_PHASES, "bridge-refused")
          for suffix in (".rpp", "-harmony.bin", "-peer.bin", "-keys.csv", "-history.txt")),
        *(label + suffix for label in BRIDGE_CASES
          for suffix in ("-ready.txt", "-snapshot.json", "-request.txt", "-receipt.csv")),
    )
    with TemporaryDirectory(dir=destination.parent) as temporary:
        capture = Path(temporary) / "capture"
        for name, folder, files in (("transit", transit, transit_files), ("reaper", reaper, reaper_files)):
            target = capture / name
            target.mkdir(parents=True)
            for filename in files:
                copyfile(folder / filename, target / filename)
        report = verify(capture / "transit", capture / "reaper", require_bridge=True)
        capture.rename(destination)
    return report


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("transit_capture", type=Path)
    parser.add_argument("reaper_capture", type=Path)
    parser.add_argument("--require-commit-guard", action="store_true",
                        help="also check the native competing edit, stale refusal and refreshed commit")
    parser.add_argument("--require-bridge", action="store_true",
                        help="also check the Python submission and native commit receipts")
    parser.add_argument("--retain-bridge", type=Path, metavar="OUTPUT",
                        help="verify and save only the two-host inputs needed to replay the bridge")
    args = parser.parse_args()
    try:
        if args.retain_bridge:
            report = retain_bridge(args.transit_capture, args.reaper_capture, args.retain_bridge)
        else:
            report = verify(args.transit_capture, args.reaper_capture, require_commit_guard=args.require_commit_guard,
                            require_bridge=args.require_bridge)
        print(json.dumps(report, indent=2))
    except (KeyError, OSError, SdkError, TypeError, ValueError) as error:
        parser.exit(1, f"Two-host key projection replay failed: {error}\n")


if __name__ == "__main__":
    main()
