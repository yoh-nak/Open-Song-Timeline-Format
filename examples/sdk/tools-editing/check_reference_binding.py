"""Check a proposed byte pin for an explicitly supplied standalone project companion."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import re

from scan_discovery_layout import reject_constant, unique_object


def inspect_reference_binding(score, companion):
    """Return references only when the companion names the exact current Score bytes."""
    document = json.loads(companion.decode("utf-8"), object_pairs_hook=unique_object, parse_constant=reject_constant)
    if not isinstance(document, dict) or type(document.get("companionVersion")) is not int or document["companionVersion"] != 1:
        raise ValueError("expected companion version 1")
    expected = document.get("scoreSha256")
    if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{64}", expected):
        raise ValueError("expected a lowercase hexadecimal Score SHA-256")
    actual = sha256(score).hexdigest()
    if expected != actual:
        return {"status": "score-mismatch", "expected": expected, "actual": actual}

    references = document.get("instances")
    if not isinstance(references, list):
        raise ValueError("expected an array of Tool instances")
    seen = set()
    for reference in references:
        identifier = reference.get("instanceId") if isinstance(reference, dict) else None
        if not isinstance(identifier, str) or not identifier or identifier in seen:
            raise ValueError("expected a unique nonempty instanceId")
        seen.add(identifier)
    return {"status": "matched", "instances": references}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path, help="Standalone Core path")
    parser.add_argument("companion", type=Path, help="Explicitly chosen test reference companion")
    args = parser.parse_args()
    try:
        result = inspect_reference_binding(args.score.read_bytes(), args.companion.read_bytes())
    except (OSError, ValueError, RecursionError) as error:
        parser.error(str(error))
    if result["status"] == "matched":
        result = {"status": result["status"], "instanceIds": [row["instanceId"] for row in result["instances"]]}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
