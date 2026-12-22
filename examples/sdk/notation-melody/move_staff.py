"""Stage a display-staff edit in an exact SDK piano score. No in-place writes."""
import argparse
import hashlib
import json
import sys

from ostf_sdk.core import CoreNotePlacement, SdkError, stage_piano_score

LIMIT = 1024 * 1024


class StaffEditError(ValueError):
    pass


def move_staff(source: bytes, expected_sha256: str, note_ids: list[str], target: str) -> bytes:
    """Return candidate bytes for selected playback IDs, preserving other staff choices."""
    if not isinstance(source, bytes) or len(source) > LIMIT:
        raise StaffEditError("INVALID_SOURCE")
    if hashlib.sha256(source).hexdigest() != expected_sha256:
        raise StaffEditError("STALE_SOURCE")
    if (target not in ("upper", "lower", "home") or not isinstance(note_ids, list)
            or not 1 <= len(note_ids) <= 1024 or not all(isinstance(i, str) for i in note_ids)
            or len(set(note_ids)) != len(note_ids)):
        raise StaffEditError("INVALID_SELECTION")
    try:
        doc = json.loads(source)
        notation = doc["notation"]
        if len(notation["staves"]) != 2 or len(doc["tracks"]) != 2:
            raise StaffEditError("NOT_PIANO")
        count = len(notation["measures"])
        hands = [[CoreNotePlacement(n["id"], n["start"], n["start"] + n["duration"], n["pitch"])
                  for n in track["clips"][0]["notes"]] for track in doc["tracks"]]
        home = {n.id: staff for staff, hand in zip(("staff", "bass"), hands) for n in hand}
        # Match the whole first segment ID. A playback ID may itself contain colons.
        staff_by_event = {e["id"]: e["staffId"] for e in notation["events"] if e["kind"] == "note"}
        crossed = {key for key, staff in home.items() if staff_by_event[f"event:{key}:0"] != staff}
        # The SDK checks the original against its exact reconstruction before replacement.
        if stage_piano_score(count, *hands, sorted(crossed), source).copy_bytes() != source:
            raise StaffEditError("UNSUPPORTED_SOURCE")
    except StaffEditError:
        raise
    except (SdkError, KeyError, IndexError, TypeError, ValueError, RecursionError, OverflowError):
        raise StaffEditError("UNSUPPORTED_SOURCE") from None
    if not set(note_ids) <= home.keys():
        raise StaffEditError("UNKNOWN_NOTE")
    for key in note_ids:
        if target == "home" or home[key] == ("staff" if target == "upper" else "bass"):
            crossed.discard(key)
        else:
            crossed.add(key)
    return stage_piano_score(count, *hands, sorted(crossed), source).copy_bytes()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=["upper", "lower", "home"])
    parser.add_argument("ids", nargs="+")
    parser.add_argument("--sha256", required=True)
    args = parser.parse_args()
    try:
        candidate = move_staff(sys.stdin.buffer.read(LIMIT + 1), args.sha256, args.ids, args.target)
    except (StaffEditError, SdkError) as error:
        code = error.diagnostic.code if isinstance(error, SdkError) else str(error)
        print(json.dumps({"error": code}), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(candidate)
    return 0


if __name__ == "__main__":
    sys.exit(main())
