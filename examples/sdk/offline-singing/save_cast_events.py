"""Save shared phone boundaries and an authored pitch point to a new standalone score, outside the audio callback."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cast_worker import _unique
from boundaries import adjust_boundaries, frame_boundaries
from xsampa_host import prepare, _edit_pitch
from ostf_sdk._json import SdkError, _replace_validated_array_scalars

LIMIT = 1048576


def save_boundaries(raw, request):
    if not isinstance(request, dict) or set(request) != {"sourceSha256", "rateHz", "moves"}:
        raise ValueError("expected shared frame boundaries")
    changes, offsets = frame_boundaries(raw, request)
    projected, audit = prepare(raw)
    expected, _ = adjust_boundaries(projected, dict(changes, sourceSha256=audit["renderSourceSha256"]))
    # The renderer normalizes notation and JSON. Copy only changed tick values back.
    original = json.loads(raw, object_pairs_hook=_unique)
    target = json.loads(expected)
    result = raw
    for ti, track in enumerate(original["tracks"]):
        for ci, clip in enumerate(track["clips"]):
            for pi, perf in enumerate(clip.get("vocalPerformances", [])):
                path = ("tracks", ti, "clips", ci, "vocalPerformances", pi, "phonemeEvents")
                events = perf.get("phonemeEvents", [])
                if not events:
                    continue
                revised = target["tracks"][ti]["clips"][ci]["vocalPerformances"][pi]["phonemeEvents"]
                for field in ("start", "duration"):
                    edits = {i: new[field] for i, (old, new) in enumerate(zip(events, revised, strict=True))
                             if old[field] != new[field]}
                    if edits:
                        result = _replace_validated_array_scalars(result, path, field, edits, LIMIT).copy_bytes()
    checked, _ = prepare(result)
    if checked is None or json.loads(checked) != target:
        raise ValueError("saved score differs from preview")
    return result, dict(sourceSha256=changes["sourceSha256"], resultSha256=sha256(result).hexdigest(),
                        rateHz=48000, moves=offsets)


def save_score_edits(raw, request):
    if not isinstance(request, dict) or "pitchEdit" not in request:
        return save_boundaries(raw, request)
    if (set(request) != {"sourceSha256", "rateHz", "moves", "pitchEdit"}
            or request["sourceSha256"] != sha256(raw).hexdigest()
            or type(request["rateHz"]) is not int or request["rateHz"] != 48000
            or not isinstance(request["moves"], list)):
        raise ValueError("invalid or stale pitch save")
    result = raw
    receipt = dict(sourceSha256=request["sourceSha256"], rateHz=48000, moves=[])
    if request["moves"]:
        result, receipt = save_boundaries(raw, {k: v for k, v in request.items() if k != "pitchEdit"})
    # The worker edits the projected working copy after applying boundaries.
    # Verify both proposals against the same original, never a new user file.
    projected, _ = prepare(result)
    if projected is None:
        raise ValueError("unsupported pronunciation notation")
    edit = request["pitchEdit"]
    replacements = {}
    expected = _edit_pitch(projected, edit, dict(sourceSha256=request["sourceSha256"]),
                           replacements=replacements)
    for path, values in replacements.items():
        result = _replace_validated_array_scalars(result, path, "value", values, LIMIT).copy_bytes()
    checked, _ = prepare(result)
    if checked is None or json.loads(checked) != json.loads(expected):
        raise ValueError("saved score differs from pitch preview")
    receipt.update(pitchEdit=edit, resultSha256=sha256(result).hexdigest())
    return result, receipt


def read(path):
    with path.open("rb") as stream:
        data = stream.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError("input exceeds 1 MiB")
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("score", "moves", "output"):
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    try:
        data, receipt = save_score_edits(read(args.score), json.loads(read(args.moves), object_pairs_hook=_unique))
        with args.output.open("xb") as stream:
            stream.write(data)
        print(json.dumps(receipt, allow_nan=False))
    except (SdkError, ValueError, TypeError, KeyError, IndexError, AttributeError, OverflowError,
            RecursionError, OSError) as exc:
        parser.error(str(exc))
