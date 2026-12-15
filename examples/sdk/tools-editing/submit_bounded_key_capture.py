# SPDX-License-Identifier: MIT
"""Connect the shared bounded-key Apply to an isolated native capture directory."""

from argparse import ArgumentParser
import json
from pathlib import Path
from time import monotonic, sleep

from apply_bounded_key_projection import apply_bounded_key_projection
from check_bounded_key_projection import sha256
from preflight_editing_profile import NATIVE_REVISION_GUARD

BRIDGE_CASES = ("bridge-stale", "bridge-fresh")


def wait_for(path, timeout=12):
    deadline = monotonic() + timeout
    while not path.is_file():
        if monotonic() >= deadline:
            raise TimeoutError(f"The native host did not publish {path.name}.")
        sleep(0.025)
    return path.read_bytes()


def replay_or_submit(folder, *, replay=False):
    source, proposal = ((folder / name).read_bytes() for name in ("source.ostf", "proposal.json"))
    reports = {}
    read = Path.read_bytes if replay else wait_for
    for label in BRIDGE_CASES:
        revision_file = folder / f"{label}-ready.txt"
        take_id, revision = read(revision_file).decode("ascii").splitlines()
        reviewed = (folder / f"{label}-snapshot.json").read_bytes()

        def compare_commit(project, expected, snapshot_digest, frame, key):
            if snapshot_digest != sha256(reviewed):
                raise ValueError("The request no longer matches the reviewed native snapshot.")
            path = folder / f"{label}-request.txt"
            request = f"{project}\n{expected}\n{frame}\n{key}\n".encode("ascii") + reviewed
            if replay:
                if path.read_bytes() != request:
                    raise ValueError("The captured native request differs from the SDK projection.")
            else:
                if path.exists():
                    raise FileExistsError(path)
                temporary = path.with_suffix(".tmp")
                with temporary.open("xb") as handle:
                    handle.write(request)
                temporary.rename(path)
            status, before, after = read(folder / f"{label}-receipt.csv").decode("ascii").strip().split(",")
            previous, resulting = int(before), int(after)
            if status == "REAPER_KEY_EDIT_STALE" and int(expected) < previous == resulting:
                return None
            if status != "APPLIED" or not int(expected) == previous < resulting:
                raise ValueError("The host receipt has inconsistent revisions.")
            return after

        result = apply_bounded_key_projection(
            source, proposal, reviewed, reviewed, project_id=take_id,
            reviewed_revision=revision, current_revision=revision,
            host_features=(NATIVE_REVISION_GUARD,), commit=compare_commit)
        if label == "bridge-stale":
            if not isinstance(result, dict) or result["diagnostic"]["code"] != "SDK.STALE_ARTIFACT":
                raise ValueError("The native host did not refuse the stale revision.")
            reports[label] = result
        else:
            report, candidate = result
            if candidate != (folder / "candidate.ostf").read_bytes():
                raise ValueError("The saved Core differs from the committed proposal.")
            reports[label] = report
    return reports


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--replay", action="store_true", help="check saved requests and receipts without dispatch")
    args = parser.parse_args()
    try:
        print(json.dumps(replay_or_submit(args.capture, replay=args.replay), indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Native key bridge failed: {error}\n")


if __name__ == "__main__":
    main()
