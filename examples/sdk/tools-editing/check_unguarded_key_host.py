# SPDX-License-Identifier: MIT
"""Replay the guarded refusal and unguarded control from a native key-lane capture."""

from argparse import ArgumentParser
import json
from pathlib import Path

from apply_bounded_key_projection import apply_bounded_key_projection
from check_bounded_key_projection import playable_fields, stage


def verify(folder):
    source, proposal = ((folder / name).read_bytes() for name in ("source.ostf", "proposal.json"))
    phases = ("reviewed", "competed", "refused", "overwritten", "restored")
    saved = {phase: (folder / f"{phase}.transit").read_bytes() for phase in phases}
    state = {phase: playable_fields(payload) for phase, payload in saved.items()}
    report = json.loads((folder / "verified.json").read_bytes())
    history = report["histories"]
    plan, _ = stage(source, proposal, saved["reviewed"], saved["reviewed"])
    opened = plan["startFrame"]
    competing_keys = sorted([*state["reviewed"]["key_signatures"], [opened, "D major"]])
    if (state["competed"] != {**state["reviewed"], "key_signatures": competing_keys}
            or state["refused"] != state["competed"] or state["restored"] != state["competed"]
            or state["overwritten"] != {**state["reviewed"], "key_signatures": plan["keySignatures"]}):
        raise ValueError("The captured refusal or unguarded control does not match the native key changes.")
    if (history["competed"]["undo"][:-1] != history["reviewed"]["undo"]
            or history["refused"] != history["competed"]
            or history["overwritten"]["undo"][:-1] != history["competed"]["undo"]
            or history["restored"]["undo"] != history["competed"]["undo"]
            or history["restored"]["can_redo"] is not True):
        raise ValueError("The captured undo history does not match the key changes.")
    refusal = apply_bounded_key_projection(
        source, proposal, saved["reviewed"], saved["competed"], project_id="isolated-key-lane",
        reviewed_revision="review-snapshot", current_revision="competing-edit", host_features=())
    if refusal != report["refusal"]:
        raise ValueError("The request does not reproduce the captured refusal.")
    commands = report["command"]
    if not any(command["id"] == "event.add_key_change" and command["params"] == "{key: 'C major', at?}"
               for command in commands):
        raise ValueError("The reported native key-edit command does not match the tested invocation.")
    return {"status": "matched", "refusal": refusal, "unguardedControl": "overwrote-competing-key",
            "hostExecutableSha256": report["hostExecutableSha256"]}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.capture), indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Native key guard replay failed: {error}\n")


if __name__ == "__main__":
    main()
