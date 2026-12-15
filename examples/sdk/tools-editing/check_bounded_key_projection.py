# SPDX-License-Identifier: MIT
"""Project one validated scale addition onto a bounded native key-signature lane."""

from argparse import ArgumentParser
from hashlib import sha256 as hash_bytes
import json
from pathlib import Path

import ostf_sdk as sdk
from ostf_sdk import SdkError

from bounded_key_projection import project_bounded_scale, refusal

OPERATION = "edit-scale"
START, END = 480, 960
NATIVE_KEYS = {("A", 0, (0, 2, 3, 5, 7, 8, 10)): "A minor"}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode("utf-8")


def sha256(data):
    return hash_bytes(data).hexdigest()


def fixture_score():
    from check import load_fixture_inputs

    _, score, _ = load_fixture_inputs()
    score["timeline"]["tempoChanges"] = [{"at": 0, "bpm": 120}]
    return canonical(score)


def request(source):
    context = sdk.read_draft_scale_context(source, 65_536, START, END)
    return canonical({"revision": 1, "operation": OPERATION, "target": "harmony-range",
                      "input": json.loads(sdk.encode_draft_scale_context(context))})


def stage(source, proposal, reviewed, current):
    """Return a refusal or the eligible key projection with separate Core candidate bytes."""
    if sha256(reviewed) != sha256(current):
        return refusal("SDK.STALE_ARTIFACT", "/nativeProject/sha256",
                       "The saved project differs from the reviewed key lane.")
    score, project = json.loads(source), json.loads(current)
    scales = sdk.parse_draft_scale_additions(proposal, START, END)
    tempo = score["timeline"]["tempoChanges"]
    native_tempo = project["tempo"]["tempos"]
    if (tempo != [{"at": 0, "bpm": 120}] or native_tempo != [{"tick": 0, "bpm": 120}]
            or project["sample_rate"] != 48000):
        return refusal("SDK.UNSUPPORTED_FORMAT", "/nativeProject/clock",
                       "This example requires matching constant 120 BPM and a 48 kHz native timeline.")
    plan = project_bounded_scale(scales, START, END, ppq=score["ppq"], bpm=tempo[0]["bpm"],
                                 sample_rate=project["sample_rate"], markers=project["key_signatures"],
                                 supported=NATIVE_KEYS)
    if plan["status"] == "refused":
        return plan
    limit = 65_536
    identity = sdk.ByteSequence.capture(source, limit).identify()
    result = sdk.write_draft_core_scale_additions(source, identity, limit, START, END, proposal)
    candidate = result.output.copy_bytes()
    return {**plan, "reviewedProjectSha256": sha256(reviewed), "candidateSha256": sha256(candidate)}, candidate


def playable_fields(data):
    project = json.loads(data)
    project.pop("name")
    return project


def verify(directory):
    source = (directory / "source.ostf").read_bytes()
    proposal = (directory / "proposal.json").read_bytes()
    before = (directory / "before.transit").read_bytes()
    wire = (directory / "request.json").read_bytes()
    sdk.parse_draft_tool_proposal_request(wire)
    if json.loads(wire) != json.loads(request(source)):
        raise ValueError("The captured Tool request differs from the selected Core range.")
    shape = json.loads((directory / "description.json").read_bytes())
    if 1 not in shape["revisions"] or not any(
        row == {"operation": OPERATION, "target": "harmony-range", "requiredHostFeatures": ["edit-transaction"]}
        for row in shape["operations"]
    ):
        raise ValueError("The Tool did not advertise the measured harmony operation.")
    plan, candidate = stage(source, proposal, before, before)
    if candidate != (directory / "candidate.ostf").read_bytes():
        raise ValueError("The saved Core candidate differs from the Tool proposal.")
    original = playable_fields(before)
    changed = {**original, "key_signatures": plan["keySignatures"]}
    for name, expected in (("applied", changed), ("undo", original), ("redo", changed), ("reopened", changed)):
        if playable_fields((directory / f"{name}.transit").read_bytes()) != expected:
            raise ValueError(f"{name}: the saved native state differs from the scoped change.")
    fingerprint = json.loads((directory / "capture-identity.json").read_bytes())
    if (set(fingerprint) != {"host", "hostExecutableSha256", "toolSha256"}
            or any(len(fingerprint[name]) != 64 or any(c not in "0123456789abcdef" for c in fingerprint[name])
                   for name in ("hostExecutableSha256", "toolSha256"))
            or fingerprint["toolSha256"] != sha256(Path(__file__).with_name("tool.py").read_bytes())):
        raise ValueError("The recorded Tool source differs from the replay fixture.")
    history = json.loads((directory / "history.json").read_bytes())
    previous, applied, undone, redone = (history[name] for name in ("before", "applied", "undo", "redo"))
    if (len(applied["undo"]) != len(previous["undo"]) + 1 or applied["undo"][:-1] != previous["undo"]
            or undone["undo"] != previous["undo"] or undone["can_redo"] is not True
            or redone != applied or history["firstPid"] == history["reopenedPid"]
            or any(type(history[key]) is not int or history[key] <= 0 for key in ("firstPid", "reopenedPid"))):
        raise ValueError("The native edit, Undo, Redo or fresh-process proof differs.")
    for name, observed, pointer in (
        ("changed-native", (directory / "applied.transit").read_bytes(), "/nativeProject/sha256"),
        ("missing-end", canonical({**json.loads(before), "key_signatures": original["key_signatures"][:1]}),
         "/nativeProject/keySignatures"),
    ):
        reviewed = before if name == "changed-native" else observed
        result = stage(source, proposal, reviewed, observed)
        if result["diagnostic"]["pointer"] != pointer or result != json.loads((directory / f"{name}.json").read_bytes()):
            raise ValueError(f"{name}: the saved refusal does not follow from the projection.")
    return {"scope": "reference-tool-bounded-native-key-signature-with-detached-score",
            "sdkVersion": sdk.SDK_VERSION, "captureIdentity": fingerprint, "plan": plan,
            "nativeKeySignatures": changed["key_signatures"],
            "checkpoints": ["apply", "undo", "redo", "fresh-process-reopen"],
            "refusals": ["changed-native", "missing-end"]}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.capture), indent=2))
    except (KeyError, OSError, SdkError, TypeError, ValueError) as error:
        parser.exit(1, f"Bounded native key projection failed: {error}\n")


if __name__ == "__main__":
    main()
