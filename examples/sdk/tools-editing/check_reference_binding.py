"""Check a proposed byte pin for an explicitly supplied standalone project companion."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import re

from scan_discovery_layout import reject_constant, unique_object
from select_discovered_tool import validate_saved_reference


def inspect_reference_binding(score, companion):
    """Return references only when the companion names the exact current Score bytes."""
    document = json.loads(companion.decode("utf-8"), object_pairs_hook=unique_object, parse_constant=reject_constant)
    if not isinstance(document, dict) or type(document.get("companionVersion")) is not int or document["companionVersion"] != 1:
        raise ValueError("expected companion version 1")
    if "projectId" in document:
        raise ValueError("expected only the standalone Score binding")
    expected = document.get("scoreSha256")
    if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{64}", expected):
        raise ValueError("expected a lowercase hexadecimal Score SHA-256")
    actual = sha256(score).hexdigest()
    if expected != actual:
        return {"status": "score-mismatch", "expected": expected, "actual": actual}

    return {"status": "matched", "instances": validated_instances(document.get("instances"))}


def validated_instances(references):
    if not isinstance(references, list):
        raise ValueError("expected an array of Tool instances")
    seen = set()
    for index, reference in enumerate(references):
        identifier = reference.get("instanceId") if isinstance(reference, dict) else None
        if not isinstance(identifier, str) or not identifier or identifier in seen:
            raise ValueError("expected a unique nonempty instanceId")
        try:
            validate_saved_reference(reference)
        except ValueError as error:
            raise ValueError(f"invalid Tool reference at instances[{index}]: {error}") from error
        seen.add(identifier)
    return references


def plan_reference_recovery(current, previous, intended):
    """Compare trusted save snapshots and report a plan without modifying files.

    Each pair contains (Score bytes, companion bytes). The caller owns any lock
    and must recheck both current files before applying a recovery plan.
    """
    for label, pair in (("previous", previous), ("intended", intended)):
        try:
            binding = inspect_reference_binding(*pair)
        except (ValueError, RecursionError) as error:
            return {"status": "invalid-snapshot", "snapshot": label, "reason": str(error)}
        if binding["status"] != "matched":
            return {"status": "invalid-snapshot", "snapshot": label, "reason": "score-mismatch"}
    if current == intended:
        return {"status": "unchanged" if previous == intended else "completed"}
    if current == previous:
        return {"status": "previous-intact"}

    names = ("score", "companion")
    changes = []
    conflicts = []
    for name, observed, old, new in zip(names, current, previous, intended, strict=True):
        if observed == new:
            continue
        if observed == old:
            changes.append(name)
        else:
            conflicts.append(name)
    if conflicts:
        return {"status": "conflict", "files": conflicts}
    return {"status": "can-complete", "replaceFromIntended": changes}


def read_pair(score, companion):
    return score.read_bytes(), companion.read_bytes()


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path, help="Standalone Core path")
    parser.add_argument("companion", type=Path, help="Explicitly chosen test reference companion")
    parser.add_argument("--previous", type=Path, nargs=2, metavar=("SCORE", "COMPANION"),
                        help="Previously verified pair for a read-only recovery check")
    parser.add_argument("--intended", type=Path, nargs=2, metavar=("SCORE", "COMPANION"),
                        help="Intended pair for the same interrupted save")
    args = parser.parse_args()
    if bool(args.previous) != bool(args.intended):
        parser.error("--previous and --intended must be supplied together")
    try:
        current = read_pair(args.score, args.companion)
        if args.previous:
            result = plan_reference_recovery(current, read_pair(*args.previous), read_pair(*args.intended))
        else:
            result = inspect_reference_binding(*current)
    except (OSError, ValueError, RecursionError) as error:
        parser.error(str(error))
    if result["status"] == "matched":
        result = {"status": result["status"], "instanceIds": [row["instanceId"] for row in result["instances"]]}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
